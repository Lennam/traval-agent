#!/bin/bash

# 当脚本退出时，自动结束所有后台任务，防止端口占用
trap "kill 0" EXIT

echo "=========================================================="
echo "🚀 正在启动智能旅行助手..."
echo "=========================================================="

# 1. 启动后端 FastAPI 服务
echo "📦 正在后台启动后端服务 (FastAPI)..."
cd backend
source venv/bin/activate
python run.py &
BACKEND_PID=$!
cd ..

# 2. 启动前端 Vite 开发服务器
echo "🎨 正在后台启动前端服务 (Vite)..."
cd frontend
npm run dev &
FRONTEND_PID=$!
cd ..

echo "=========================================================="
echo "✅ 服务已全部启动！"
echo "👉 后端 API 文档: http://localhost:8000/docs"
echo "👉 前端访问页面: http://localhost:5173"
echo "按 Ctrl+C 可以安全关闭所有服务并退出。"
echo "=========================================================="

# 等待所有子进程
wait
