"""FastAPI主应用"""

from fastapi import FastAPI, Request, Response
from fastapi.middleware.cors import CORSMiddleware
import httpx
import json
from ..config import get_settings, validate_config, print_config
from .routes import trip, poi, map as map_routes

# 获取配置
settings = get_settings()

# 创建FastAPI应用
app = FastAPI(
    title=settings.app_name,
    version=settings.app_version,
    description="基于HelloAgents框架的智能旅行规划助手API",
    docs_url="/docs",
    redoc_url="/redoc"
)

# 配置CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.get_cors_origins_list(),
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# 注册路由
app.include_router(trip.router, prefix="/api")
app.include_router(poi.router, prefix="/api")
app.include_router(map_routes.router, prefix="/api")


@app.get("/_AMapService/{path:path}", summary="高德地图安全代理", tags=["地图服务"])
async def amap_service_proxy(path: str, request: Request):
    """
    高德地图安全代理服务，用于在生产环境中隐藏安全密钥（jscode）。
    前端配置：window._AMapSecurityConfig = { serviceHost: 'http://localhost:8000/_AMapService' }
    """
    settings = get_settings()
    
    # 获取前端传入的请求参数
    params = dict(request.query_params)
    
    # 自动在服务端注入安全密钥，从而在客户端隐藏它
    if settings.amap_security_key:
        params["jscode"] = settings.amap_security_key
        
    # 目标高德 API 地址
    target_url = f"https://restapi.amap.com/{path}"
    
    try:
        async with httpx.AsyncClient() as client:
            resp = await client.get(target_url, params=params, timeout=10.0)
            
            # 返回原始高德数据，并保持相同的 content-type
            return Response(
                content=resp.content,
                status_code=resp.status_code,
                media_type=resp.headers.get("content-type")
            )
    except Exception as e:
        print(f"❌ 高德地图安全代理失败: {str(e)}")
        # 降级返回，确保前端不会完全卡死
        return Response(
            content=json.dumps({"status": "0", "info": f"Proxy Error: {str(e)}"}),
            status_code=500,
            media_type="application/json"
        )



@app.on_event("startup")
async def startup_event():
    """应用启动事件"""
    print("\n" + "="*60)
    print(f"🚀 {settings.app_name} v{settings.app_version}")
    print("="*60)
    
    # 打印配置信息
    print_config()
    
    # 验证配置
    try:
        validate_config()
        print("\n✅ 配置验证通过")
    except ValueError as e:
        print(f"\n❌ 配置验证失败:\n{e}")
        print("\n请检查.env文件并确保所有必要的配置项都已设置")
        raise
    
    print("\n" + "="*60)
    print("📚 API文档: http://localhost:8000/docs")
    print("📖 ReDoc文档: http://localhost:8000/redoc")
    print("="*60 + "\n")


@app.on_event("shutdown")
async def shutdown_event():
    """应用关闭事件"""
    print("\n" + "="*60)
    print("👋 应用正在关闭...")
    print("="*60 + "\n")


@app.get("/")
async def root():
    """根路径"""
    return {
        "name": settings.app_name,
        "version": settings.app_version,
        "status": "running",
        "docs": "/docs",
        "redoc": "/redoc"
    }


@app.get("/health")
async def health():
    """健康检查"""
    return {
        "status": "healthy",
        "service": settings.app_name,
        "version": settings.app_version
    }


if __name__ == "__main__":
    import uvicorn
    
    uvicorn.run(
        "app.api.main:app",
        host=settings.host,
        port=settings.port,
        reload=True
    )

