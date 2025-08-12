"""
日誌配置模組
使用 loguru 提供結構化日誌功能
"""

import sys
from pathlib import Path
from loguru import logger
from app.core.config import settings


def setup_logging():
    """設定 loguru 日誌系統"""
    
    # 移除預設的 stdout 處理器
    logger.remove()
    
    # 設定日誌格式
    log_format = (
        "<green>{time:YYYY-MM-DD HH:mm:ss.SSS}</green> | "
        "<level>{level: <8}</level> | "
        "<cyan>{name}</cyan>:<cyan>{function}</cyan>:<cyan>{line}</cyan> | "
        "<level>{message}</level>"
    )
    
    # 添加控制台輸出處理器
    logger.add(
        sys.stdout,
        format=log_format,
        level="DEBUG" if settings.debug else "INFO",
        colorize=True,
        backtrace=True,
        diagnose=True
    )
    
    # 建立日誌目錄
    log_dir = Path("logs")
    log_dir.mkdir(exist_ok=True)
    
    # 添加檔案輸出處理器 - 統一日誌檔案
    logger.add(
        log_dir / "app.log",
        format=log_format,
        level="INFO",
        rotation="10 MB",
        retention="30 days",
        compression="zip",
        backtrace=True,
        diagnose=True
    )


def get_logger(name: str = None):
    """取得 logger 實例
    
    Args:
        name: logger 名稱，通常為模組名稱
        
    Returns:
        logger 實例
    """
    if name:
        return logger.bind(name=name)
    return logger


# 初始化日誌系統
setup_logging()
