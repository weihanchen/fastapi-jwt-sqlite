from sqlalchemy.orm import Session
from app.models.models import User, Post
from app.models.schemas import UserCreate, UserUpdate, PostCreate, PostUpdate
from app.utils.security import hash_password, verify_password_hash
from typing import List, Optional
from app.core.logging import get_logger

# 取得 logger 實例
logger = get_logger("crud")

# User CRUD operations
def get_user(db: Session, user_id: int) -> Optional[User]:
    """根據 ID 取得使用者"""
    return db.query(User).filter(User.id == user_id).first()


def get_user_by_username(db: Session, username: str) -> Optional[User]:
    """根據使用者名稱取得使用者"""
    logger.debug(f"查詢使用者：{username}")
    return db.query(User).filter(User.username == username).first()


def get_user_by_email(db: Session, email: str) -> Optional[User]:
    """根據電子郵件取得使用者"""
    logger.debug(f"查詢使用者電子郵件：{email}")
    return db.query(User).filter(User.email == email).first()


def get_users(db: Session, skip: int = 0, limit: int = 100) -> List[User]:
    """取得使用者列表"""
    logger.debug(f"查詢使用者列表，跳過：{skip}，限制：{limit}")
    return db.query(User).offset(skip).limit(limit).all()


def create_user(db: Session, user: UserCreate) -> User:
    """建立新使用者"""
    logger.info(f"正在建立使用者：{user.username}")
    try:
        hashed_password = hash_password(user.password)
        db_user = User(
            username=user.username,
            email=user.email,
            full_name=user.full_name,
            hashed_password=hashed_password
        )
        db.add(db_user)
        db.commit()
        db.refresh(db_user)
        logger.info(f"使用者 {user.username} 建立成功")
        return db_user
    except Exception as e:
        logger.error(f"建立使用者 {user.username} 時發生錯誤：{e}")
        db.rollback()
        raise


def update_user(db: Session, user_id: int, user_update: UserUpdate) -> Optional[User]:
    """更新使用者資訊"""
    db_user = get_user(db, user_id)
    if not db_user:
        return None
    
    update_data = user_update.dict(exclude_unset=True)
    for field, value in update_data.items():
        setattr(db_user, field, value)
    
    db.commit()
    db.refresh(db_user)
    return db_user


def delete_user(db: Session, user_id: int) -> bool:
    """刪除使用者"""
    db_user = get_user(db, user_id)
    if not db_user:
        return False
    
    db.delete(db_user)
    db.commit()
    return True


def authenticate_user(db: Session, username: str, password: str) -> Optional[User]:
    """驗證使用者登入"""
    user = get_user_by_username(db, username)
    if not user:
        return None
    if not verify_password_hash(password, user.hashed_password):
        return None
    return user


# Post CRUD operations
def get_post(db: Session, post_id: int) -> Optional[Post]:
    """根據 ID 取得文章"""
    logger.debug(f"查詢文章 ID：{post_id}")
    return db.query(Post).filter(Post.id == post_id).first()


def get_posts(db: Session, skip: int = 0, limit: int = 100, published_only: bool = True) -> List[Post]:
    """取得文章列表"""
    logger.debug(f"查詢文章列表，跳過：{skip}，限制：{limit}")
    query = db.query(Post)
    if published_only:
        query = query.filter(Post.is_published)
    return query.offset(skip).limit(limit).all()


def get_user_posts(db: Session, user_id: int, skip: int = 0, limit: int = 100) -> List[Post]:
    """取得特定使用者的文章"""
    logger.debug(f"查詢使用者 {user_id} 的文章，跳過：{skip}，限制：{limit}")
    return db.query(Post).filter(Post.author_id == user_id).offset(skip).limit(limit).all()


def create_post(db: Session, post: PostCreate, author_id: int) -> Post:
    """建立新文章"""
    logger.info(f"使用者 {author_id} 正在建立文章：{post.title}")
    try:
        db_post = Post(
            title=post.title,
            content=post.content,
            is_published=post.is_published,
            author_id=author_id
        )
        db.add(db_post)
        db.commit()
        db.refresh(db_post)
        logger.info(f"文章 {post.title} 建立成功")
        return db_post
    except Exception as e:
        logger.error(f"建立文章 {post.title} 時發生錯誤：{e}")
        db.rollback()
        raise


def update_post(db: Session, post_id: int, post_update: PostUpdate, user_id: int) -> Optional[Post]:
    """更新文章（只有作者可以更新）"""
    db_post = get_post(db, post_id)
    if not db_post or db_post.author_id != user_id:
        return None
    
    update_data = post_update.dict(exclude_unset=True)
    for field, value in update_data.items():
        setattr(db_post, field, value)
    
    db.commit()
    db.refresh(db_post)
    return db_post


def delete_post(db: Session, post_id: int, user_id: int) -> bool:
    """刪除文章（只有作者可以刪除）"""
    db_post = get_post(db, post_id)
    if not db_post or db_post.author_id != user_id:
        return False
    
    db.delete(db_post)
    db.commit()
    return True
