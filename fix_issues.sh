#!/bin/bash

echo "🔧 修复系统问题..."

# 停止可能正在运行的进程
echo "🛑 停止现有进程..."
pkill -f "python main.py" 2>/dev/null || true
pkill -f "npm run dev" 2>/dev/null || true
pkill -f "next dev" 2>/dev/null || true

# 清理后端环境
echo "🧹 清理后端环境..."
cd backend
if [ -d "venv" ]; then
    rm -rf venv
fi

# 重新创建虚拟环境
echo "📦 重新创建Python虚拟环境..."
python3 -m venv venv
source venv/bin/activate

# 升级pip和安装setuptools
echo "⬆️ 升级pip和安装基础包..."
pip install --upgrade pip
pip install setuptools wheel

# 安装依赖
echo "📦 安装Python依赖..."
pip install -r requirements.txt

# 创建环境变量文件
if [ ! -f ".env" ]; then
    echo "📝 创建环境变量文件..."
    cp .env.example .env
fi

cd ..

# 清理前端环境
echo "🧹 清理前端环境..."
cd frontend
if [ -d "node_modules" ]; then
    rm -rf node_modules
fi
if [ -f "package-lock.json" ]; then
    rm package-lock.json
fi

# 重新安装前端依赖
echo "📦 重新安装前端依赖..."
npm install

cd ..

echo "✅ 修复完成！"
echo ""
echo "🚀 现在可以重新启动系统："
echo "   ./start_system.sh"
