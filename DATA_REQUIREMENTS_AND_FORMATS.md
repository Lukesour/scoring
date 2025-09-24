# 📊 雅思作文批改系统 - 数据需求与格式说明

## 🎯 概述

本系统需要以下几类数据来提供完整的雅思作文批改服务：

1. **用户数据** - 用户账户和学习目标信息
2. **作文数据** - 用户提交的作文内容
3. **评分数据** - AI生成的评分结果和分析
4. **参考数据** - 雅思评分标准、范文、词汇、语法规则

## 📝 1. 用户数据 (Users)

### 注册时需要的数据
```json
{
  "username": "string (3-50字符)",
  "email": "valid_email@example.com",
  "password": "string (最少6字符)",
  "target_score": 7.5,  // 可选，目标分数 1.0-9.0
  "current_level": 6.0,  // 可选，当前水平 1.0-9.0
  "exam_date": "2024-12-01T00:00:00Z"  // 可选，考试日期
}
```

### 登录时需要的数据
```json
{
  "email": "user@example.com",
  "password": "userpassword"
}
```

### 用户资料更新
```json
{
  "target_score": 8.0,
  "current_level": 6.5,
  "exam_date": "2024-12-01T00:00:00Z"
}
```

## 📄 2. 作文数据 (Essays)

### 作文提交格式
```json
{
  "task_type": "task1|task2",
  "essay_type": "agree_disagree|discuss_both|advantages_disadvantages|problem_solution|two_part_question",  // 仅Task2需要
  "title": "作文题目 (最少10字符)",
  "content": "作文内容 (Task1最少150字，Task2最少250字)"
}
```

### 作文类型说明
- **task1**: 图表描述类作文
- **task2**: 议论文类作文
  - `agree_disagree`: 同意/不同意类
  - `discuss_both`: 讨论双方观点类
  - `advantages_disadvantages`: 优缺点类
  - `problem_solution`: 问题解决类
  - `two_part_question`: 双问题类

### 作文响应格式
```json
{
  "id": 123,
  "task_type": "task2",
  "essay_type": "agree_disagree",
  "title": "Some people think...",
  "content": "作文内容...",
  "word_count": 324,
  "status": "pending|processing|completed|failed",
  "created_at": "2024-01-01T12:00:00Z",
  "grading_result": null  // 评分完成后包含评分结果
}
```

## 🎯 3. 评分数据 (Grading Results)

### 评分结果格式
```json
{
  "id": 456,
  "essay_id": 123,
  "tr_score": 6.5,      // Task Response/Achievement
  "cc_score": 6.0,      // Coherence and Cohesion
  "lr_score": 6.5,      // Lexical Resource
  "gra_score": 6.0,     // Grammatical Range and Accuracy
  "overall_score": 6.25, // 四项平均分
  "tr_analysis": {
    "score": 6.5,
    "strengths": ["清晰回应题目", "观点明确"],
    "weaknesses": ["论证不够深入", "例子不够具体"],
    "evidence": ["段落1明确表达立场", "结论段总结到位"],
    "suggestions": ["增加具体例子", "深化论证过程"]
  },
  "cc_analysis": { /* 类似结构 */ },
  "lr_analysis": { /* 类似结构 */ },
  "gra_analysis": { /* 类似结构 */ },
  "overall_comment": "总体评语：本文在任务回应方面表现良好...",
  "improvement_suggestions": [
    "建议在词汇使用上增加多样性",
    "注意语法的准确性，特别是复合句的使用"
  ],
  "model_used": "gemini-1.5-flash",
  "processing_time": 45.2,
  "created_at": "2024-01-01T12:03:00Z"
}
```

### 维度分析详细格式
```json
{
  "score": 6.5,
  "strengths": [
    "观点表达清晰",
    "结构组织良好"
  ],
  "weaknesses": [
    "论证深度不够",
    "例子缺乏说服力"
  ],
  "evidence": [
    "开头段明确表达立场",
    "主体段落逻辑清晰"
  ],
  "suggestions": [
    "增加具体的实例支撑",
    "深化论证的逻辑链条"
  ]
}
```

## 📚 4. 参考数据

### 4.1 雅思评分标准 (Band Descriptors)
```json
{
  "dimension": "TR|CC|LR|GRA",
  "band_score": 6.0,
  "task_type": "task1|task2",
  "criteria_text": "官方评分标准描述文本",
  "key_features": [
    "关键特征1",
    "关键特征2"
  ]
}
```

### 4.2 范文数据 (Sample Essays)
```json
{
  "task_type": "task2",
  "essay_type": "agree_disagree",
  "topic": "教育",
  "prompt": "Some people think that...",
  "content": "范文内容...",
  "word_count": 280,
  "overall_score": 7.5,
  "tr_score": 7.5,
  "cc_score": 7.5,
  "lr_score": 7.0,
  "gra_score": 8.0,
  "examiner_comment": "考官评语",
  "structure_analysis": {
    "introduction": "引言段分析",
    "body_paragraphs": ["主体段1分析", "主体段2分析"],
    "conclusion": "结论段分析"
  },
  "vocabulary_highlights": [
    {"word": "sophisticated", "context": "使用语境", "level": "advanced"}
  ],
  "grammar_features": [
    {"structure": "复合句", "example": "例句", "complexity": "high"}
  ]
}
```

### 4.3 词汇资源 (Vocabulary Resources)
```json
{
  "word": "sophisticated",
  "word_type": "adjective",
  "definition": "复杂的，精密的",
  "category": "academic",
  "topic": "technology",
  "difficulty_level": "advanced",
  "collocations": [
    "sophisticated technology",
    "sophisticated approach"
  ],
  "synonyms": ["complex", "advanced", "refined"],
  "example_sentences": [
    "Modern smartphones use sophisticated technology.",
    "She has a sophisticated understanding of the issue."
  ],
  "frequency_score": 0.8,
  "importance_score": 0.9
}
```

### 4.4 语法规则 (Grammar Rules)
```json
{
  "rule_name": "Subject-Verb Agreement",
  "rule_category": "agreement",
  "description": "主语和谓语动词必须在人称和数上保持一致",
  "error_patterns": [
    "The students *is* studying → The students *are* studying"
  ],
  "correct_examples": [
    "The student is studying hard.",
    "The students are studying hard."
  ],
  "incorrect_examples": [
    "The student are studying hard.",
    "The students is studying hard."
  ],
  "complexity_level": "basic",
  "importance_score": 0.95
}
```

## 🖼️ 5. 图片OCR数据

### OCR文字提取请求
```
POST /api/v1/upload/ocr/extract-text
Content-Type: multipart/form-data

file: [图片文件] (支持 BMP, PNG, TIFF, JPG, JPEG, WebP)
最大文件大小: 10MB
```

### OCR响应格式
```json
{
  "success": true,
  "data": {
    "text": "提取的文字内容",
    "confidence": 95.82,  // 识别置信度百分比
    "word_count": 125
  },
  "message": "文字提取成功"
}
```

### 作文OCR专用接口
```
POST /api/v1/upload/ocr/extract-essay
```

```json
{
  "success": true,
  "data": {
    "title": "识别的题目内容",
    "content": "识别的作文内容",
    "confidence": 95.82,
    "word_count": 324
  },
  "message": "作文内容提取成功"
}
```

## 🔐 6. 认证数据

### JWT Token格式
```json
{
  "access_token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
  "token_type": "bearer"
}
```

### API请求头格式
```
Authorization: Bearer <access_token>
Content-Type: application/json
```

## 📊 7. 当前数据库状态

### 现有数据统计
- **band_descriptors**: 6条评分标准记录
- **sample_essays**: 1条范文记录
- **vocabulary_resources**: 2条词汇记录
- **grammar_rules**: 2条语法规则记录
- **users**: 3个用户账户
- **essays**: 9篇提交的作文
- **grading_results**: 8个评分结果

### 数据完整性
✅ **基础功能数据**: 用户、作文、评分数据完整
⚠️ **参考数据不足**: 需要更多范文、词汇、语法规则数据
⚠️ **评分标准**: 需要完整的9个分数段×4个维度×2个任务类型的标准

## 🚀 8. 数据导入建议

### 优先级1 - 评分标准数据
需要导入完整的雅思官方评分标准：
- 4个维度 × 9个分数段 × 2个任务类型 = 72条记录

### 优先级2 - 范文数据
建议导入：
- Task1范文: 20-30篇 (不同图表类型)
- Task2范文: 50-100篇 (不同题型和分数段)

### 优先级3 - 词汇和语法数据
- 学术词汇: 1000-2000个高频词汇
- 语法规则: 50-100个常见语法点

这些数据将显著提升系统的评分准确性和教学价值。
