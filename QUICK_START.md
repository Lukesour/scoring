# 🚀 增强版雅思作文批改系统 - 快速启动指南

## 📋 系统概述

本系统已按照您的要求进行了全面升级，实现了**数据驱动的智能评分**：

### 🎯 核心改进
- ✅ **规则匹配为主，AI辅助为辅**的混合策略
- ✅ 基于 `/data` 目录中官方评分标准的精准匹配
- ✅ 量化指标计算（词汇多样性、语法复杂度等）
- ✅ 智能题目解析（题型识别、主题分析、指令提取）
- ✅ 四维度深度评估（TR/CC/LR/GRA）
- ✅ 个性化改进建议生成
- ✅ 中文评语和建议输出

## 🚀 一键启动

### 方法1：使用增强启动脚本（推荐）
```bash
# 启动增强版系统
./start_enhanced_system.sh

# 停止系统
./stop_system.sh
```

### 方法2：手动启动
```bash
# 1. 启动后端
cd backend
source venv/bin/activate
python main.py

# 2. 启动前端（新终端）
cd frontend
npm run dev
```

## 🔧 访问地址
- **前端界面**: http://localhost:3000
- **后端API**: http://localhost:8000
- **API文档**: http://localhost:8000/docs

## 🧪 系统测试

运行测试脚本验证系统功能：
```bash
python test_enhanced_system.py
```

测试内容包括：
- 数据加载验证
- 量化指标计算
- 题目解析功能
- 增强评分流程

## 📊 核心功能展示

### 1. 智能题目解析
```python
# 自动识别题型
"To what extent do you agree?" → "Agree or Disagree"
"Discuss both views" → "Discuss Both Views"
"advantages and disadvantages" → "Advantages and Disadvantages"

# 主题识别
基于主题词汇库自动识别：环境、科技、教育、健康等

# 指令提取
精确提取题目中的关键指令要求
```

### 2. 量化指标计算
```python
metrics = {
    "lexical_diversity": 0.65,        # 词汇多样性
    "cohesive_devices_count": 8,      # 连接词数量
    "complex_sentences_ratio": 0.45,  # 复杂句比例
    "topic_vocabulary_coverage": 0.3, # 主题词汇覆盖
    "academic_vocabulary_ratio": 0.12 # 学术词汇比例
}
```

### 3. 规则匹配评分
```python
# 基于官方评分标准逐条匹配
TR_band7 = [
    "恰当地回应了问题的主要部分",
    "呈现并发展了一个清晰的观点", 
    "发展主要论点并对其进行论证"
]
# 从原文中提取证据支撑评分
```

### 4. 个性化建议生成
```python
suggestions = [
    {
        "category": "LR",
        "priority": "high", 
        "description": "建议将'good'替换为更学术化的'beneficial'",
        "type": "vocabulary_upgrade"
    },
    {
        "category": "CC",
        "priority": "medium",
        "description": "建议增加连接词使用，提高文章连贯性",
        "type": "quantitative"
    }
]
```

## 📁 数据资源利用

系统充分利用了 `/data` 目录中的结构化数据：

### 评分标准数据
- `1. 核心评分标准数据/cleaned_ielts_scoring_criteria.json`
- 官方Band Descriptors，支持精准规则匹配

### 范文数据库
- `2. 高质量范文与样本数据/task2/`
- 按题型和分数分类的高质量范文

### 结构与逻辑资源
- `3. 结构与逻辑分析资源/essay_structures.json`
- `3. 结构与逻辑分析资源/cohesive_devices.json`

### 词汇资源
- `4. 词汇资源/topic_vocabulary.json`
- `4. 词汇资源/upgrade_suggestions.json`
- `4. 词汇资源/academic_word_list.json`

### 语法资源
- `5. 语法广度与准确性/common_errors_database.json`
- `5. 语法广度与准确性/complex_structures_library.json`

## 🎮 使用流程

### 1. 用户注册/登录
- 输入目标分数、当前水平、考试时间

### 2. 作文提交
- 选择Task 1或Task 2
- 输入题目和作文内容
- 支持图片上传和OCR识别

### 3. 智能评分（约3分钟）
- **题目解析**: 识别题型、主题、关键指令
- **量化分析**: 计算各项客观指标
- **规则匹配**: 基于官方标准逐条评估
- **AI辅助**: 补充主观判断
- **综合评分**: 生成四维度分数和总分

### 4. 结果展示
- **总体评分**: 各维度分数和总分
- **详细分析**: 每个维度的具体评价和证据
- **改进建议**: 按优先级排序的具体建议
- **量化数据**: 词汇、语法、结构等客观指标

## 🔍 技术特色

### 混合评分策略
- **规则匹配70%**: 基于官方标准的客观评估
- **AI辅助30%**: 补充主观判断和语言流畅度

### 数据驱动分析
- 所有评分都有数据支撑和具体证据
- 量化指标提供客观参考
- 个性化建议基于词汇库和语法库

### 中文友好
- 主要评语和建议使用中文
- 符合中国学生使用习惯

## 🛠️ 故障排除

### 常见问题
1. **启动失败**: 检查Python和Node.js环境
2. **数据加载错误**: 确保 `/data` 目录完整
3. **评分异常**: 运行测试脚本检查功能

### 日志查看
```bash
# 查看系统日志
tail -f backend.log frontend.log

# 运行系统测试
python test_enhanced_system.py
```

## 📞 技术支持

如有问题，请：
1. 查看 `ENHANCED_SYSTEM_GUIDE.md` 详细文档
2. 运行 `test_enhanced_system.py` 诊断问题
3. 检查系统日志文件

---

**🎉 祝您使用愉快！增强版系统已准备就绪！**
