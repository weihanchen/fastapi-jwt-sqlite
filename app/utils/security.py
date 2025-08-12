"""
安全相關工具函數
"""
from passlib.context import CryptContext
from typing import Optional

# 密碼處理上下文
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")


def hash_password(password: str) -> str:
    """產生密碼雜湊"""
    return pwd_context.hash(password)


def verify_password_hash(plain_password: str, hashed_password: str) -> bool:
    """驗證密碼雜湊"""
    return pwd_context.verify(plain_password, hashed_password)


def generate_secure_token(length: int = 32) -> str:
    """產生安全隨機權杖"""
    import secrets
    return secrets.token_urlsafe(length)


def validate_jwt_token(token: str) -> Optional[str]:
    """驗證 JWT 權杖格式"""
    if not token or len(token) < 10:
        return None
    return token
