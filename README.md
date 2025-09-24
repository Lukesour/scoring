# IELTS Essay Grading System

## 项目概述

基于大模型的雅思作文智能批改系统，采用工作流方式提供专业的评分与建议。

## 核心功能

### 1. 用户管理
- 用户注册/登录
- 目标分数、当前水平、考试时间设置

### 2. 作文分析工作流
- **题目智能解析**: 自动识别题型、提取关键指令、拆分问题点
- **预检查**: 字数统计和基础检查
- **四维度评估**:
  - TR/TA (Task Response/Achievement): 任务回应
  - CC (Coherence and Cohesion): 连贯与衔接
  - LR (Lexical Resource): 词汇资源
  - GRA (Grammatical Range and Accuracy): 语法广度与准确性
- **分数汇总**: 综合评分和总评生成
- **修改建议**: 具体的、可操作的改进建议

### 3. 评分依据
- 雅思官方评分标准
- 高质量范文库对比
- 词汇库、语法库、句式库支撑

## 技术架构

### 前端 (Next.js)
```
frontend/
├── app/
│   ├── login/
│   ├── dashboard/
│   ├── submit/
│   └── results/
├── components/
├── lib/
└── types/
```

### 后端 (FastAPI)
```
backend/
├── app/
│   ├── api/
│   ├── core/
│   ├── models/
│   ├── services/
│   └── workers/
├── data/
└── tests/
```

### 数据库设计
- PostgreSQL: 用户、作文、评分数据
- Redis: 缓存、任务队列
- 向量数据库: 范文相似度匹配

## AI模型配置

### 主模型
- Gemma-3-27B (主要评分模型)
- Gemini-1.5-Flash (备用)
- Gemini-2.5-Flash-Lite (备用)

### API配置
- API Key: AIzaSyCoFTfqOUr9K8Lg4v-mSR_Ou63YqQyv-r0
- 降级策略: Gemma-3-27B → Gemini-1.5-Flash → Gemini-2.5-Flash-Lite

## 开发计划

1. ✅ 项目架构设计
2. 🔄 数据库设计
3. ⏳ 后端API开发
4. ⏳ AI评分工作流实现
5. ⏳ 前端界面开发
6. ⏳ 数据准备与集成
7. ⏳ 测试与优化

## 快速开始

### 环境要求
- Node.js 18+
- Python 3.9+
- PostgreSQL 14+ (可选，也可使用SQLite进行开发)
- Redis 6+ (可选，用于生产环境)

### 一键启动（推荐）
```bash
# 克隆项目
git clone <repository-url>
cd english

# 运行启动脚本
./start_system.sh
```

启动脚本会自动：
- 检查系统依赖
- 设置Python虚拟环境
- 安装所有依赖
- 初始化数据库
- 启动前后端服务

### 手动安装步骤

#### 1. 后端设置
```bash
cd backend

# 创建虚拟环境
python3 -m venv venv
source venv/bin/activate  # Linux/Mac
# 或 venv\Scripts\activate  # Windows

# 安装依赖
pip install -r requirements.txt

# 配置环境变量
cp .env.example .env
# 编辑 .env 文件，配置数据库和API密钥

# 初始化数据库
python init_data.py

# 启动后端服务
python main.py
```

#### 2. 前端设置
```bash
cd frontend

# 安装依赖
npm install

# 配置环境变量
echo "NEXT_PUBLIC_API_URL=http://localhost:8000" > .env.local

# 启动前端服务
npm run dev
```

### 系统测试
```bash
cd backend
source venv/bin/activate
python test_system.py
```

## 配置说明

### 后端配置 (backend/.env)
```bash
# 数据库配置
DATABASE_URL=postgresql://username:password@localhost/ielts_grading
# 或使用SQLite (开发环境)
# DATABASE_URL=sqlite:///./ielts_grading.db

# Redis配置 (可选)
REDIS_URL=redis://localhost:6379/0

# JWT配置
SECRET_KEY=your-secret-key-here
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30

# Google AI API配置
GOOGLE_API_KEY=AIzaSyCoFTfqOUr9K8Lg4v-mSR_Ou63YqQyv-r0

# AI模型配置
PRIMARY_MODEL=gemma-3-27b
FALLBACK_MODELS=gemini-1.5-flash,gemini-2.5-flash-lite

# 应用配置
DEBUG=True
CORS_ORIGINS=http://localhost:3000,http://127.0.0.1:3000
```

### 前端配置 (frontend/.env.local)
```bash
NEXT_PUBLIC_API_URL=http://localhost:8000
```

## 使用指南

### 1. 用户注册和登录
- 访问 http://localhost:3000
- 点击"注册"创建新账户
- 填写目标分数、当前水平、考试时间等信息
- 登录后进入个人仪表板

### 2. 提交作文
- 在仪表板点击"提交作文"
- 选择Task 1或Task 2
- 输入作文题目和内容
- 系统会自动检查字数要求
- 提交后开始AI评分流程

### 3. 查看评分结果
- 评分完成后可查看详细结果
- 包含四个维度的分数和分析
- 提供具体的改进建议
- 可以查看相似范文对比

## 数据资源

### 已集成数据
- 雅思官方评分标准 (Band Descriptors)
- 示例范文库 (Sample Essays)
- 学术词汇资源 (Academic Vocabulary)
- 语法规则库 (Grammar Rules)

### 数据扩展
系统支持动态添加更多数据：
- 更多高质量范文
- 扩展词汇库
- 完善语法规则
- 添加主题分类

## 故障排除

### 常见问题

#### 1. 后端启动失败
```bash
# 检查Python版本
python3 --version

# 检查虚拟环境
source backend/venv/bin/activate
pip list

# 检查数据库连接
cd backend && python -c "from app.core.database import engine; print('Database OK')"
```

#### 2. 前端启动失败
```bash
# 检查Node.js版本
node --version
npm --version

# 清理并重新安装依赖
cd frontend
rm -rf node_modules package-lock.json
npm install
```

#### 3. AI API调用失败
- 检查API密钥是否正确配置
- 确认网络连接正常
- 查看后端日志了解具体错误

#### 4. 数据库连接问题
- 确认PostgreSQL服务正在运行
- 检查数据库URL配置
- 验证用户权限

### 性能优化

#### 后端优化
- 使用Redis缓存频繁查询的数据
- 配置数据库连接池
- 启用API响应压缩

#### 前端优化
- 启用Next.js生产模式构建
- 配置CDN加速静态资源
- 实现组件懒加载

### 日志和监控
```bash
# 查看后端日志
cd backend && python main.py

# 查看前端日志
cd frontend && npm run dev

# 系统测试
cd backend && python test_system.py
```

## 部署指南

### 开发环境
使用提供的启动脚本即可快速搭建开发环境。

### 生产环境
1. 配置生产数据库 (PostgreSQL)
2. 设置Redis缓存
3. 配置反向代理 (Nginx)
4. 启用HTTPS
5. 设置进程管理 (PM2/Supervisor)

### Docker部署 (可选)
```bash
# 构建镜像
docker-compose build

# 启动服务
docker-compose up -d
```

## 贡献指南

### 开发流程
1. Fork项目
2. 创建功能分支
3. 提交代码
4. 创建Pull Request

### 代码规范
- Python: 遵循PEP 8
- TypeScript: 使用ESLint配置
- 提交信息: 使用约定式提交

## 许可证

本项目采用 MIT 许可证。详见 [LICENSE](LICENSE) 文件。

## 联系方式

如有问题或建议，请通过以下方式联系：
- 创建 GitHub Issue
- 发送邮件至项目维护者

---

**注意**: 本系统仅供学习和研究使用，不能替代官方雅思考试评分。
