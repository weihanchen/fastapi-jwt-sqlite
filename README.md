# FastAPI + JWT + SQLite 技術展示專案

這是一個展示後端開發技能的專案，使用 FastAPI、JWT 身份驗證和 SQLite 資料庫，並使用 Docker 容器化部署。

![UI展示_使用者管理](./assets/images/UI展示_使用者管理.png)

## 🚀 技術特色

- **FastAPI**: 現代、快速的 Python Web 框架
- **JWT 身份驗證**: 安全的無狀態身份驗證
- **SQLite**: 輕量級關聯式資料庫
- **SQLAlchemy**: Python ORM 框架
- **Docker**: 容器化部署
- **Docker Compose**: 多服務編排
- **Pydantic**: 資料驗證和序列化
- **Swagger/OpenAPI**: 自動生成 API 文件
- **Loguru**: 結構化日誌系統

## 📋 功能特性

### 身份驗證系統
- 使用者註冊和登入
- JWT 權杖管理
- 密碼雜湊加密
- 權限控制

### 使用者管理
- CRUD 操作
- 角色權限管理
- 使用者資料驗證

### 文章管理
- 文章的建立、讀取、更新、刪除
- 作者權限控制
- 公開/私有文章設定

### API 文件
- 自動生成 Swagger UI
- OpenAPI 3.0 規範
- 互動式 API 測試

## 🛠️ 安裝與執行

### 前置需求
- Python 3.13.5+
- Docker 和 Docker Compose
- Git

### 方法 1: 使用 Docker（推薦）

#### 生產環境
```bash
# 複製環境變數檔案
cp env.example .env

# 編輯 .env 檔案，設定適當的 SECRET_KEY

# 建立並啟動服務
docker compose up -d

# 查看服務狀態
docker compose ps

# 查看日誌
docker compose logs -f app
```

#### 開發環境
```bash
# 使用開發配置
docker compose -f compose.dev.yml up -d

# 啟用熱重載
docker compose -f compose.dev.yml up --build
```

### 方法 2: 本地開發

```bash
# 最佳實踐：使用conda管理Python版本，venv管理專案套件

# 步驟 1: 使用conda建立Python 3.13環境
conda create -n python3.13 python=3.13
conda activate python3.13

# 步驟 2: 在專案目錄中建立venv虛擬環境
python -m venv venv

# 步驟 3: 啟動專案的venv環境
source venv/bin/activate  # Linux/Mac
# 或
venv\Scripts\activate  # Windows

# 確認環境
python --version  # 應該顯示 Python 3.13.x
which python      # 應該指向 venv 目錄中的 Python

# 安裝依賴
pip install -r requirements.txt

# 設定環境變數
cp env.example .env
# 編輯 .env 檔案

# 執行應用程式
python -m app.main
```

## 🌐 API 端點

![API文件](./assets/images/API文件.png)

### 🎨 使用者界面
- **UI 測試界面**: `/ui` - 完整的API測試和操作界面
- **API 文件**: `/docs` - Swagger UI 互動式API文件
- **健康檢查**: `/health` - 服務狀態檢查

## 🔐 預設帳號

專案啟動時會自動建立預設超級使用者：
- **使用者名稱**: `admin`
- **密碼**: `admin`
- **電子郵件**: `admin@example.com`

## 📁 專案結構

```
fastapi-jwt-sqlite/
├── app/                    # 應用程式主目錄
│   ├── __init__.py
│   ├── main.py            # FastAPI 應用程式入口
│   ├── core/              # 核心模組
│   │   ├── __init__.py
│   │   ├── config.py      # 配置設定
│   │   ├── database.py    # 資料庫連接
│   │   └── auth.py        # JWT 身份驗證
│   ├── models/            # 資料模型
│   │   ├── __init__.py
│   │   ├── models.py      # SQLAlchemy 模型
│   │   └── schemas.py     # Pydantic 資料模型
│   ├── services/          # 業務邏輯
│   │   ├── __init__.py
│   │   └── crud.py        # CRUD 操作
│   ├── api/               # API 路由
│   │   ├── __init__.py
│   │   ├── deps.py        # 依賴注入
│   │   └── v1/            # API v1 版本
│   │       ├── __init__.py
│   │       ├── auth.py    # 身份驗證路由
│   │       ├── users.py   # 使用者管理路由
│   │       └── posts.py   # 文章管理路由
│   ├── utils/             # 工具函數
│   │   ├── __init__.py
│   │   ├── security.py    # 安全相關工具
│   │   └── validators.py  # 資料驗證工具
│   └── tests/             # 測試模組
│       ├── __init__.py
│       └── conftest.py    # 測試配置
├── data/                  # 資料庫檔案目錄
├── logs/                  # 日誌檔案目錄
├── requirements.txt       # Python 依賴
├── Dockerfile            # Docker 映像檔配置
├── compose.yml           # Docker Compose 配置
├── compose.dev.yml       # 開發環境配置
├── .dockerignore         # Docker 忽略檔案
├── env.example           # 環境變數範例
└── README.md             # 專案說明
```

## 🔧 配置選項

### 環境變數
- `SECRET_KEY`: JWT 簽名金鑰
- `DEBUG`: 除錯模式
- `DATABASE_URL`: 資料庫連接字串
- `ACCESS_TOKEN_EXPIRE_MINUTES`: JWT 權杖過期時間

## 🚀 部署建議

### 生產環境
1. 使用強密碼的 `SECRET_KEY`
2. 設定適當的 CORS 來源
3. 啟用 HTTPS
4. 設定資料庫備份
5. 監控和日誌記錄

### 擴展性
- 支援多資料庫後端
- 微服務架構準備
- 負載平衡器整合
- 容器編排（Kubernetes）