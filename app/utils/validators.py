"""
資料驗證工具函數
"""
import re
from typing import Tuple


def validate_email(email: str) -> Tuple[bool, str]:
    """驗證電子郵件格式"""
    if not email:
        return False, "電子郵件不能為空"
    
    # 基本的電子郵件格式驗證
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    if not re.match(pattern, email):
        return False, "電子郵件格式不正確"
    
    return True, ""


def validate_password_strength(password: str) -> Tuple[bool, str]:
    """驗證密碼強度"""
    if not password:
        return False, "密碼不能為空"
    
    if len(password) < 8:
        return False, "密碼長度至少需要 8 個字元"
    
    if len(password) > 128:
        return False, "密碼長度不能超過 128 個字元"
    
    # 檢查是否包含數字
    if not re.search(r'\d', password):
        return False, "密碼需要包含至少一個數字"
    
    # 檢查是否包含字母
    if not re.search(r'[a-zA-Z]', password):
        return False, "密碼需要包含至少一個字母"
    
    return True, ""


def validate_username(username: str) -> Tuple[bool, str]:
    """驗證使用者名稱格式"""
    if not username:
        return False, "使用者名稱不能為空"
    
    if len(username) < 3:
        return False, "使用者名稱長度至少需要 3 個字元"
    
    if len(username) > 50:
        return False, "使用者名稱長度不能超過 50 個字元"
    
    # 只允許字母、數字、底線和連字號
    if not re.match(r'^[a-zA-Z0-9_-]+$', username):
        return False, "使用者名稱只能包含字母、數字、底線和連字號"
    
    return True, ""


def sanitize_input(text: str) -> str:
    """清理輸入文字，移除潛在的危險字元"""
    if not text:
        return ""
    
    # 移除 HTML 標籤
    text = re.sub(r'<[^>]+>', '', text)
    
    # 移除多餘的空白字元
    text = re.sub(r'\s+', ' ', text).strip()
    
    return text
