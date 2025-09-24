#!/bin/bash

# 雅思作文批改系统启动脚本

echo "🚀 启动雅思作文批改系统..."

# 检查是否安装了必要的依赖
check_dependencies() {
    echo "📋 检查系统依赖..."
    
    # 检查Python
    if ! command -v python3 &> /dev/null; then
        echo "❌ Python 3 未安装，请先安装 Python 3.9+"
        exit 1
    fi
    
    # 检查Node.js
    if ! command -v node &> /dev/null; then
        echo "❌ Node.js 未安装，请先安装 Node.js 18+"
        exit 1
    fi
    
    # 检查npm
    if ! command -v npm &> /dev/null; then
        echo "❌ npm 未安装，请先安装 npm"
        exit 1
    fi
    
    echo "✅ 系统依赖检查完成"
}

# 设置后端环境
setup_backend() {
    echo "🔧 设置后端环境..."
    
    cd backend
    
    # 检查虚拟环境
    if [ ! -d "venv" ]; then
        echo "📦 创建Python虚拟环境..."
        python3 -m venv venv
    fi
    
    # 激活虚拟环境
    source venv/bin/activate
    
    # 安装依赖
    echo "📦 安装Python依赖..."
    pip install -r requirements.txt
    
    # 检查环境变量文件
    if [ ! -f ".env" ]; then
        echo "📝 创建环境变量文件..."
        cp .env.example .env
        echo "⚠️ 请编辑 backend/.env 文件，配置数据库和API密钥"
    fi
    
    cd ..
    echo "✅ 后端环境设置完成"
}

# 设置前端环境
setup_frontend() {
    echo "🔧 设置前端环境..."
    
    cd frontend
    
    # 检查node_modules
    if [ ! -d "node_modules" ]; then
        echo "📦 安装前端依赖..."
        npm install
    fi
    
    # 检查环境变量文件
    if [ ! -f ".env.local" ]; then
        echo "📝 创建前端环境变量文件..."
        echo "NEXT_PUBLIC_API_URL=http://localhost:8000" > .env.local
    fi
    
    cd ..
    echo "✅ 前端环境设置完成"
}

# 初始化数据库
init_database() {
    echo "🗄️ 初始化数据库..."
    
    cd backend
    source venv/bin/activate
    
    # 运行数据初始化脚本
    python init_data.py
    
    cd ..
    echo "✅ 数据库初始化完成"
}

# 启动后端服务
start_backend() {
    echo "🚀 启动后端服务..."
    
    cd backend
    source venv/bin/activate
    
    # 启动FastAPI服务
    python main.py &
    BACKEND_PID=$!
    
    cd ..
    echo "✅ 后端服务已启动 (PID: $BACKEND_PID)"
}

# 启动前端服务
start_frontend() {
    echo "🚀 启动前端服务..."
    
    cd frontend
    
    # 启动Next.js开发服务器
    npm run dev &
    FRONTEND_PID=$!
    
    cd ..
    echo "✅ 前端服务已启动 (PID: $FRONTEND_PID)"
}

# 等待服务启动
wait_for_services() {
    echo "⏳ 等待服务启动..."
    sleep 5
    
    # 检查后端服务
    if curl -s http://localhost:8000/health > /dev/null; then
        echo "✅ 后端服务运行正常"
    else
        echo "⚠️ 后端服务可能未正常启动"
    fi
    
    # 检查前端服务
    if curl -s http://localhost:3000 > /dev/null; then
        echo "✅ 前端服务运行正常"
    else
        echo "⚠️ 前端服务可能未正常启动"
    fi
}

# 显示访问信息
show_access_info() {
    echo ""
    echo "🎉 系统启动完成！"
    echo ""
    echo "📱 访问地址:"
    echo "   前端应用: http://localhost:3000"
    echo "   后端API: http://localhost:8000"
    echo "   API文档: http://localhost:8000/docs"
    echo ""
    echo "🔧 管理命令:"
    echo "   停止服务: Ctrl+C"
    echo "   查看日志: 检查终端输出"
    echo ""
    echo "📚 使用说明:"
    echo "   1. 访问 http://localhost:3000"
    echo "   2. 注册新账户或登录"
    echo "   3. 提交作文进行评分"
    echo ""
}

# 清理函数
cleanup() {
    echo ""
    echo "🛑 正在停止服务..."
    
    if [ ! -z "$BACKEND_PID" ]; then
        kill $BACKEND_PID 2>/dev/null
        echo "✅ 后端服务已停止"
    fi
    
    if [ ! -z "$FRONTEND_PID" ]; then
        kill $FRONTEND_PID 2>/dev/null
        echo "✅ 前端服务已停止"
    fi
    
    echo "👋 再见！"
    exit 0
}

# 设置信号处理
trap cleanup SIGINT SIGTERM

# 主函数
main() {
    check_dependencies
    setup_backend
    setup_frontend
    
    # 询问是否初始化数据库
    read -p "🗄️ 是否需要初始化数据库？(y/N): " init_db
    if [[ $init_db =~ ^[Yy]$ ]]; then
        init_database
    fi
    
    start_backend
    start_frontend
    wait_for_services
    show_access_info
    
    # 保持脚本运行
    echo "按 Ctrl+C 停止服务..."
    while true; do
        sleep 1
    done
}

# 运行主函数
main
