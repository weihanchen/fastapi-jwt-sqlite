from fastapi import APIRouter, Depends, HTTPException, status, Security
from sqlalchemy.orm import Session
from typing import List
from app.core.database import get_db
from app.core.auth import get_current_active_user
from app.models.schemas import Post, PostCreate, PostUpdate
from app.services.crud import (
    get_posts, get_post, create_post, update_post, delete_post, get_user_posts
)
from app.models.models import User

router = APIRouter(prefix="/posts", tags=["文章管理"])


@router.get("/", response_model=List[Post])
def read_posts(
    skip: int = 0,
    limit: int = 100,
    published_only: bool = True,
    db: Session = Depends(get_db)
):
    """取得文章列表"""
    posts = get_posts(db, skip=skip, limit=limit, published_only=published_only)
    return posts


@router.get("/my-posts", response_model=List[Post])
def read_my_posts(
    skip: int = 0,
    limit: int = 100,
    current_user: User = Depends(get_current_active_user),
    db: Session = Depends(get_db)
):
    """取得當前使用者的文章"""
    posts = get_user_posts(db, user_id=current_user.id, skip=skip, limit=limit)
    return posts


@router.get("/{post_id}", response_model=Post)
def read_post(post_id: int, db: Session = Depends(get_db)):
    """取得特定文章"""
    db_post = get_post(db, post_id=post_id)
    if db_post is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="文章不存在"
        )
    return db_post


@router.post("/", response_model=Post, status_code=status.HTTP_201_CREATED)
def create_new_post(
    post: PostCreate,
    current_user: User = Depends(get_current_active_user),
    db: Session = Depends(get_db)
):
    """建立新文章"""
    return create_post(db=db, post=post, author_id=current_user.id)


@router.put("/{post_id}", response_model=Post)
def update_post_info(
    post_id: int,
    post_update: PostUpdate,
    current_user: User = Depends(get_current_active_user),
    db: Session = Depends(get_db),
):
    """更新文章（僅作者可以更新）"""
    db_post = update_post(db, post_id=post_id, post_update=post_update, user_id=current_user.id)
    if db_post is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="文章不存在或您沒有權限更新"
        )
    return db_post


@router.delete("/{post_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_post_by_id(
    post_id: int,
    current_user: User = Depends(get_current_active_user),
    db: Session = Depends(get_db)
):
    """刪除文章（僅作者可以刪除）"""
    success = delete_post(db, post_id=post_id, user_id=current_user.id)
    if not success:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="文章不存在或您沒有權限刪除"
        )
