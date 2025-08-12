from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.openapi.docs import get_swagger_ui_html
from fastapi.openapi.utils import get_openapi
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
from contextlib import asynccontextmanager
from sqlalchemy import text
from app.core.config import settings
from app.core.database import engine, Base
from app.core.logging import get_logger
from app.api.v1 import auth, users, posts
from app.services.crud import create_user
from app.models.schemas import UserCreate

# 取得 logger 實例
logger = get_logger("main")

@asynccontextmanager
async def lifespan(app: FastAPI):
    """應用程式生命週期管理"""
    logger.info("應用程式啟動中...")
    
    # 啟動時建立資料表
    Base.metadata.create_all(bind=engine)
    logger.info("資料庫表格建立完成")
    
    # 建立預設超級使用者（如果不存在）
    from app.core.database import SessionLocal
    db = SessionLocal()
    try:
        # 檢查是否已存在超級使用者
        from app.services.crud import get_user_by_username
        admin_user = get_user_by_username(db, "admin")
        if not admin_user:
            admin_user = UserCreate(
                username="admin",
                email="admin@example.com",
                full_name="系統管理員",
                password="admin"
            )
            create_user(db, admin_user)
            # 設定為超級使用者
            admin_user_db = get_user_by_username(db, "admin")
            admin_user_db.is_superuser = True
            db.commit()
            logger.info("已建立預設超級使用者：admin / admin")
        else:
            logger.info("預設超級使用者已存在")
            # 如果超級使用者已存在，也要取得其資料庫物件
            admin_user_db = admin_user
            
        # 檢查是否有文章，如果沒有則建立一些預設文章
        from app.services.crud import get_posts, create_post
        from app.models.schemas import PostCreate
        
        existing_posts = get_posts(db, limit=1)
        if not existing_posts:
            # 建立預設文章
            sample_posts = [
                PostCreate(
                    title="歡迎使用 FastAPI JWT SQLite 專案",
                    content="這是一個完整的後端API專案，整合了FastAPI、JWT認證和SQLite資料庫。",
                    is_published=True
                ),
                PostCreate(
                    title="專案特色",
                    content="• 完整的JWT認證系統\n• 使用者管理功能\n• 文章管理系統\n• 權限控制\n• 現代化的API設計",
                    is_published=True
                ),
                PostCreate(
                    title="技術架構",
                    content="後端：FastAPI + SQLAlchemy + SQLite\n前端：HTML + CSS + JavaScript\n認證：JWT Token\n資料庫：SQLite",
                    is_published=False
                )
            ]
            
            for post_data in sample_posts:
                create_post(db, post_data, admin_user_db.id)
            
            logger.info("已建立預設文章資料")
        else:
            logger.info("文章資料已存在")
            
    except Exception as e:
        logger.error(f"建立預設使用者時發生錯誤：{e}")
    finally:
        db.close()
    
    logger.info("應用程式啟動完成")
    yield
    
    # 關閉時清理資源
    logger.info("應用程式關閉中...")
    pass


# 建立 FastAPI 應用程式
app = FastAPI(
    title=settings.app_name,
    version=settings.app_version,
    description="FastAPI + JWT + SQLite 技術展示專案",
    docs_url=None,  # 自訂 Swagger UI
    redoc_url=None,
    lifespan=lifespan
)

# 設定模板引擎
templates = Jinja2Templates(directory="app/templates")

# 設定 CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# 自訂 Swagger UI
@app.get("/docs", include_in_schema=False)
async def custom_swagger_ui_html():
    return get_swagger_ui_html(
        openapi_url=app.openapi_url,
        title=f"{app.title} - API 文件",
        swagger_js_url="https://cdn.jsdelivr.net/npm/swagger-ui-dist@5.9.0/swagger-ui-bundle.js",
        swagger_css_url="https://cdn.jsdelivr.net/npm/swagger-ui-dist@5.9.0/swagger-ui.css",
    )


# 自訂 OpenAPI 設定
def custom_openapi():
    if app.openapi_schema:
        return app.openapi_schema
    
    openapi_schema = get_openapi(
        title=app.title,
        version=app.version,
        description=app.description,
        routes=app.routes,
    )
    
    # 自訂安全設定 - 確保與 FastAPI 自動生成的安全標記匹配
    openapi_schema["components"]["securitySchemes"] = {
        "HTTPBearer": {
            "type": "http",
            "scheme": "bearer",
            "bearerFormat": "JWT",
        }
    }
    
    # 設定全域安全要求（可選，讓個別端點決定是否需要認證）
    # openapi_schema["security"] = [{"HTTPBearer": []}]
    
    app.openapi_schema = openapi_schema
    return openapi_schema


app.openapi = custom_openapi


# 包含 API 路由
app.include_router(auth.router)
app.include_router(users.router)
app.include_router(posts.router)


@app.get("/", tags=["根目錄"])
async def root():
    """根目錄端點"""
    return {
        "message": "歡迎使用 FastAPI JWT SQLite 專案！",
        "version": settings.app_version,
        "docs": "/docs",
        "ui": "/ui",
        "api_prefix": "/auth, /users, /posts"
    }


@app.get("/ui", response_class=HTMLResponse, tags=["使用者界面"])
async def ui_interface():
    """UI 測試界面端點"""
    return templates.TemplateResponse("ui.html", {"request": {}})


@app.get("/health", tags=["健康檢查"])
async def health_check():
    """健康檢查端點"""
    try:
        # 測試資料庫連接
        with engine.connect() as conn:
            conn.execute(text("SELECT 1"))
        
        return {
            "status": "healthy",
            "database": "connected",
            "timestamp": "2024-01-01T00:00:00Z"
        }
    except Exception as e:
        return {
            "status": "unhealthy",
            "database": "disconnected",
            "error": str(e),
            "timestamp": "2024-01-01T00:00:00Z"
        }


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        "app.main:app",
        host="0.0.0.0",
        port=8080,
        reload=settings.debug
    )
