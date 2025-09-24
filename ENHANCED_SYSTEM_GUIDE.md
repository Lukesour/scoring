# 增强版雅思作文批改系统使用指南

## 🎯 系统概述

本系统是基于数据驱动的智能雅思作文批改平台，采用"规则匹配为主，AI辅助为辅"的混合策略，提供精准、可靠的评分和建议。

## 🚀 快速启动

### 1. 系统要求
- Python 3.8+
- Node.js 16+
- 8GB+ RAM
- 2GB+ 可用磁盘空间

### 2. 一键启动
```bash
# 给启动脚本执行权限
chmod +x start_enhanced_system.sh stop_system.sh

# 启动系统
./start_enhanced_system.sh
```

### 3. 访问系统
- **前端界面**: http://localhost:3000
- **后端API**: http://localhost:8000
- **API文档**: http://localhost:8000/docs

### 4. 停止系统
```bash
./stop_system.sh
```

## 📊 核心特性

### 1. 数据驱动的评分引擎
- **官方评分标准**: 基于雅思官方Band Descriptors进行精准匹配
- **结构化数据**: 利用/data目录中的完整数据资源
- **量化指标**: 计算词汇多样性、语法复杂度等客观指标
- **规则匹配**: 逐条对照评分标准，提供具体证据

### 2. 智能题目解析
- **题型识别**: 自动识别Agree/Disagree、Discuss Both Views等题型
- **主题分析**: 基于主题词汇库识别文章主题
- **指令提取**: 精确提取题目中的关键指令要求
- **结构推荐**: 根据题型推荐最适合的文章结构

### 3. 四维度深度评估

#### TR/TA (Task Response/Achievement)
- **指令完成度检查**: 验证是否回应了所有题目要求
- **立场一致性分析**: 检查观点的一致性和清晰度
- **论证深度评估**: 分析论证的充分性和说服力
- **证据支撑**: 从原文中提取具体证据

#### CC (Coherence and Cohesion)
- **段落结构分析**: 评估段落组织的合理性
- **连接词使用**: 统计连接词的数量和多样性
- **逻辑流畅度**: 分析段落间的逻辑连接
- **信息流评估**: 检查信息的有序展开

#### LR (Lexical Resource)
- **词汇多样性**: 计算Type-Token Ratio等指标
- **主题词汇覆盖**: 检查相关主题词汇的使用
- **学术词汇比例**: 统计AWL词汇的使用情况
- **升级建议**: 识别可以升级的基础词汇

#### GRA (Grammatical Range and Accuracy)
- **复杂句比例**: 统计复杂句式的使用频率
- **语法错误检测**: 识别常见语法错误模式
- **句式多样性**: 分析句子结构的变化
- **准确性评估**: 评估语法使用的准确程度

### 4. 个性化改进建议
- **优先级排序**: 根据对分数的影响程度排序建议
- **具体可操作**: 提供具体的修改建议和示例
- **数据支撑**: 基于词汇库、语法库等数据资源
- **中文反馈**: 主要评语和建议使用中文呈现

## 🔧 技术架构

### 后端技术栈
- **FastAPI**: 高性能Web框架
- **SQLAlchemy**: ORM数据库操作
- **SQLite**: 轻量级数据库
- **Gemini API**: AI模型调用
- **Python 3.8+**: 核心开发语言

### 前端技术栈
- **Next.js**: React全栈框架
- **TypeScript**: 类型安全的JavaScript
- **Tailwind CSS**: 实用优先的CSS框架
- **React Hook Form**: 表单处理
- **Axios**: HTTP客户端

### 数据资源
- **评分标准**: 官方Band Descriptors (中文版)
- **范文库**: 按题型和分数分类的高质量范文
- **词汇资源**: 主题词汇、学术词汇、搭配词典
- **语法库**: 常见错误、复杂句型、标点规则
- **结构模板**: 不同题型的标准文章结构

## 📁 项目结构

```
IELTS/
├── backend/                 # 后端服务
│   ├── app/
│   │   ├── api/            # API路由
│   │   ├── core/           # 核心配置
│   │   ├── models/         # 数据模型
│   │   └── services/       # 业务逻辑
│   │       ├── enhanced_grading_service.py  # 增强评分服务
│   │       ├── grading_helpers.py          # 评分辅助方法
│   │       └── data_loader.py              # 数据加载器
│   ├── main.py             # 应用入口
│   └── requirements.txt    # Python依赖
├── frontend/               # 前端应用
│   ├── src/
│   │   ├── components/     # React组件
│   │   ├── pages/          # 页面路由
│   │   └── utils/          # 工具函数
│   └── package.json        # Node.js依赖
├── data/                   # 数据资源
│   ├── 1. 核心评分标准数据/
│   ├── 2. 高质量范文与样本数据/
│   ├── 3. 结构与逻辑分析资源/
│   ├── 4. 词汇资源/
│   └── 5. 语法广度与准确性/
├── start_enhanced_system.sh # 启动脚本
├── stop_system.sh          # 停止脚本
└── ENHANCED_SYSTEM_GUIDE.md # 本文档
```

## 🎮 使用流程

### 1. 用户注册/登录
- 输入目标分数、当前水平、考试时间
- 系统根据用户信息个性化评分策略

### 2. 作文提交
- 选择Task 1或Task 2
- 输入题目和作文内容
- 支持图片上传和OCR文字识别

### 3. 智能评分 (约3分钟)
- **题目解析**: 识别题型、主题、关键指令
- **预检查**: 字数、结构等基础检查
- **量化分析**: 计算各项客观指标
- **维度评估**: TR/CC/LR/GRA四维度深度分析
- **分数计算**: 基于规则和AI的综合评分
- **建议生成**: 个性化改进建议

### 4. 结果查看
- **总体评分**: 各维度分数和总分
- **详细分析**: 每个维度的具体评价
- **改进建议**: 按优先级排序的具体建议
- **量化指标**: 词汇、语法、结构等客观数据

## 🔍 故障排除

### 常见问题

1. **启动失败**
   ```bash
   # 检查端口占用
   lsof -i :3000
   lsof -i :8000
   
   # 清理进程
   ./stop_system.sh
   ```

2. **数据库错误**
   ```bash
   # 重新初始化数据库
   cd backend
   rm ielts_grading.db
   python init_data.py
   ```

3. **依赖问题**
   ```bash
   # 重新安装后端依赖
   cd backend
   pip install -r requirements.txt
   
   # 重新安装前端依赖
   cd frontend
   rm -rf node_modules
   npm install
   ```

### 日志查看
```bash
# 查看实时日志
tail -f backend.log frontend.log

# 查看错误日志
grep -i error backend.log
```

## 📈 性能优化

### 系统配置建议
- **内存**: 建议8GB+，评分过程中会加载大量数据
- **CPU**: 多核处理器，支持并行评分
- **存储**: SSD硬盘，提高数据读取速度

### 评分优化
- **批量评分**: 支持多篇作文同时评分
- **缓存机制**: 常用数据缓存，减少重复加载
- **异步处理**: 评分过程异步执行，不阻塞用户界面

## 🤝 贡献指南

欢迎提交Issue和Pull Request来改进系统！

### 开发环境设置
```bash
# 克隆项目
git clone <repository-url>
cd IELTS

# 安装开发依赖
cd backend && pip install -r requirements.txt
cd ../frontend && npm install

# 启动开发服务器
./start_enhanced_system.sh
```

## 📞 技术支持

如有问题，请查看：
1. 本文档的故障排除部分
2. 项目的Issue页面
3. 系统日志文件

---

**祝您使用愉快！🎉**
