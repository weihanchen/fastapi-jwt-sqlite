"""
API 依賴注入模組
提供常用的依賴函數
"""
from typing import Generator, Optional
from fastapi import Depends, HTTPException, status
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.core.auth import get_current_user, get_current_active_user, get_current_superuser
from app.models import User

# JWT Bearer 認證
security = HTTPBearer()


def get_current_user_optional(
    credentials: Optional[HTTPAuthorizationCredentials] = Depends(security),
    db: Session = Depends(get_db)
) -> Optional[User]:
    """取得當前使用者（可選，用於公開端點）"""
    if not credentials:
        return None
    
    try:
        return get_current_user(credentials, db)
    except:
        return None


def require_authentication(
    current_user: User = Depends(get_current_active_user)
) -> User:
    """要求身份驗證的依賴"""
    return current_user


def require_superuser(
    current_user: User = Depends(get_current_superuser)
) -> User:
    """要求超級使用者權限的依賴"""
    return current_user


def require_user_permission(user_id: int):
    """要求使用者權限的依賴（只能存取自己的資料）"""
    def permission_checker(
        current_user: User = Depends(get_current_active_user)
    ) -> User:
        if current_user.id != user_id and not current_user.is_superuser:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="權限不足，只能存取自己的資料"
            )
        return current_user
    
    return permission_checker
