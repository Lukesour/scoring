#!/bin/bash

# 增强版雅思作文批改系统启动脚本
echo "🚀 启动增强版雅思作文批改系统..."

# 检查是否在项目根目录
if [ ! -f "backend/main.py" ] || [ ! -f "frontend/package.json" ]; then
    echo "❌ 错误：请在项目根目录运行此脚本"
    exit 1
fi

# 设置颜色输出
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

echo -e "${BLUE}📋 系统启动检查清单${NC}"

# 1. 检查Python环境
echo -e "${YELLOW}1. 检查Python环境...${NC}"
if command -v python3 &> /dev/null; then
    PYTHON_VERSION=$(python3 --version)
    echo -e "${GREEN}✓ Python已安装: $PYTHON_VERSION${NC}"
else
    echo -e "${RED}❌ Python3未安装，请先安装Python 3.8+${NC}"
    exit 1
fi

# 2. 检查Node.js环境
echo -e "${YELLOW}2. 检查Node.js环境...${NC}"
if command -v node &> /dev/null; then
    NODE_VERSION=$(node --version)
    echo -e "${GREEN}✓ Node.js已安装: $NODE_VERSION${NC}"
else
    echo -e "${RED}❌ Node.js未安装，请先安装Node.js 16+${NC}"
    exit 1
fi

# 3. 设置后端环境
echo -e "${YELLOW}3. 设置后端环境...${NC}"
cd backend

# 检查虚拟环境
if [ ! -d "venv" ]; then
    echo -e "${YELLOW}创建Python虚拟环境...${NC}"
    python3 -m venv venv
fi

# 激活虚拟环境
echo -e "${YELLOW}激活虚拟环境...${NC}"
source venv/bin/activate

# 安装依赖
echo -e "${YELLOW}安装Python依赖...${NC}"
pip install -r requirements.txt

# 4. 初始化数据库
echo -e "${YELLOW}4. 初始化数据库...${NC}"
if [ ! -f "ielts_grading.db" ]; then
    echo -e "${YELLOW}创建数据库...${NC}"
    python init_data.py
else
    echo -e "${GREEN}✓ 数据库已存在${NC}"
fi

# 5. 加载增强数据
echo -e "${YELLOW}5. 加载增强数据...${NC}"
python -c "
from app.services.data_loader import EnhancedDataLoader
loader = EnhancedDataLoader()
loader.load_all_data()
print('✓ 增强数据加载完成')
"

cd ..

# 6. 设置前端环境
echo -e "${YELLOW}6. 设置前端环境...${NC}"
cd frontend

# 检查node_modules
if [ ! -d "node_modules" ]; then
    echo -e "${YELLOW}安装前端依赖...${NC}"
    npm install
else
    echo -e "${GREEN}✓ 前端依赖已安装${NC}"
fi

cd ..

# 7. 启动服务
echo -e "${BLUE}🎯 启动服务...${NC}"

# 启动后端服务
echo -e "${YELLOW}启动后端服务 (端口 8000)...${NC}"
cd backend
source venv/bin/activate
nohup python main.py > ../backend.log 2>&1 &
BACKEND_PID=$!
echo $BACKEND_PID > ../backend.pid
cd ..

# 等待后端启动
echo -e "${YELLOW}等待后端服务启动...${NC}"
sleep 5

# 检查后端是否启动成功
if curl -s http://localhost:8000/health > /dev/null; then
    echo -e "${GREEN}✓ 后端服务启动成功${NC}"
else
    echo -e "${RED}❌ 后端服务启动失败，请检查日志${NC}"
    cat backend.log
    exit 1
fi

# 启动前端服务
echo -e "${YELLOW}启动前端服务 (端口 3000)...${NC}"
cd frontend
nohup npm run dev > ../frontend.log 2>&1 &
FRONTEND_PID=$!
echo $FRONTEND_PID > ../frontend.pid
cd ..

# 等待前端启动
echo -e "${YELLOW}等待前端服务启动...${NC}"
sleep 10

# 检查前端是否启动成功
if curl -s http://localhost:3000 > /dev/null; then
    echo -e "${GREEN}✓ 前端服务启动成功${NC}"
else
    echo -e "${YELLOW}⚠️ 前端服务可能还在启动中...${NC}"
fi

echo -e "${GREEN}🎉 系统启动完成！${NC}"
echo -e "${BLUE}📱 访问地址：${NC}"
echo -e "   前端界面: ${GREEN}http://localhost:3000${NC}"
echo -e "   后端API:  ${GREEN}http://localhost:8000${NC}"
echo -e "   API文档:  ${GREEN}http://localhost:8000/docs${NC}"

echo -e "${BLUE}📊 系统特性：${NC}"
echo -e "   ✓ 数据驱动的智能评分"
echo -e "   ✓ 基于官方评分标准的规则匹配"
echo -e "   ✓ 量化指标辅助评估"
echo -e "   ✓ 个性化改进建议"
echo -e "   ✓ 多维度详细分析"

echo -e "${BLUE}🔧 管理命令：${NC}"
echo -e "   停止服务: ${YELLOW}./stop_system.sh${NC}"
echo -e "   查看日志: ${YELLOW}tail -f backend.log frontend.log${NC}"
echo -e "   重启系统: ${YELLOW}./restart_system.sh${NC}"

echo -e "${YELLOW}💡 提示：首次启动可能需要几分钟时间，请耐心等待...${NC}"
