from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from fastapi import Request
from contextlib import asynccontextmanager
import logging

from app.core.config import settings
from app.core.database import create_tables
from app.api import auth, essays, upload
from app.api.v1 import ultra_improvements, comment_formatter

# 配置日志
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# 生命周期管理
@asynccontextmanager
async def lifespan(app: FastAPI):
    # 启动时执行
    logger.info("Starting IELTS Essay Grading API...")
    create_tables()
    logger.info("Database tables created/verified")
    yield
    # 关闭时执行
    logger.info("Shutting down IELTS Essay Grading API...")

# 创建FastAPI应用
app = FastAPI(
    title=settings.project_name,
    description="AI-powered IELTS essay grading system with workflow-based evaluation",
    version="1.0.0",
    docs_url="/docs",
    redoc_url="/redoc",
    lifespan=lifespan
)

# 配置CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_origins.split(',') if settings.cors_origins else ["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# 全局异常处理
@app.exception_handler(Exception)
async def global_exception_handler(request: Request, exc: Exception):
    logger.error(f"Global exception: {exc}")
    return JSONResponse(
        status_code=500,
        content={"detail": "Internal server error"}
    )

# 健康检查
@app.get("/health")
async def health_check():
    return {"status": "healthy", "service": "IELTS Essay Grading API"}

# 注册路由
app.include_router(
    auth.router,
    prefix=f"{settings.api_v1_str}/auth",
    tags=["Authentication"]
)

app.include_router(
    essays.router,
    prefix=f"{settings.api_v1_str}/essays",
    tags=["Essays"]
)

app.include_router(
    upload.router,
    prefix=f"{settings.api_v1_str}/upload",
    tags=["Upload & OCR"]
)

app.include_router(
    ultra_improvements.router,
    prefix=f"{settings.api_v1_str}/ultra-improvements",
    tags=["Ultra Detailed Improvements"]
)

app.include_router(
    comment_formatter.router,
    prefix=f"{settings.api_v1_str}/comment-formatter",
    tags=["Comment Formatter"]
)

# 注意：启动和关闭事件已经移到 lifespan 函数中

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        "main:app",
        host="0.0.0.0",
        port=8000,
        reload=settings.debug,
        log_level="info"
    )
