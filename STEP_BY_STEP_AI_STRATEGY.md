# 🔄 分步骤AI调用策略设计

## 问题分析
当前API调用失败的原因是一次性发送的内容超过了15000 token的输入限制。主要问题：
1. 包含了大量的数据资源库内容
2. 一次性要求生成所有类型的详细分析
3. 包含了完整的范文和分析数据

## 解决方案：分步骤调用

### 策略1：按分析类型分步骤
将5种分析类型分别调用，每次只生成一种类型：

#### Step 1: 综合详细改进建议
- 输入：作文内容 + 评分结果 + 基础评分标准
- 输出：四维度详细分析和总体改进建议
- 预估token：~8000

#### Step 2: 逐句详细分析  
- 输入：作文内容 + 语法词汇数据
- 输出：每句话的详细分析和改进版本
- 预估token：~10000

#### Step 3: 全面错误分析
- 输入：作文内容 + 错误检测规则
- 输出：所有错误类型的详细分析
- 预估token：~8000

#### Step 4: 范文对比分析
- 输入：作文内容 + 1-2篇相关范文
- 输出：详细对比分析和学习建议
- 预估token：~12000

#### Step 5: 个性化学习计划
- 输入：评分结果 + 主要问题总结
- 输出：8周学习计划和练习建议
- 预估token：~6000

### 策略2：按内容长度分段
对于长作文，可以进一步分段处理：

#### 段落级分析
- 每次分析1-2个段落
- 避免单次输入过长

#### 句子级分析
- 每次分析5-10个句子
- 提供详细的改进建议

## 实现方案

### 后端实现
1. **创建分步骤服务类**：`StepByStepImprovementService`
2. **实现token计数**：估算输入内容的token数量
3. **智能分段**：根据token限制自动分段
4. **结果合并**：将多次调用结果合并为完整建议

### 前端实现
1. **进度显示**：显示当前执行的步骤
2. **实时更新**：每完成一步就显示结果
3. **错误处理**：单步失败不影响其他步骤
4. **缓存机制**：避免重复生成相同内容

## Token控制策略

### 输入优化
1. **精简数据**：只包含必要的数据，移除冗余信息
2. **分批发送**：将大数据分批次发送
3. **智能选择**：根据分析类型选择相关数据

### 输出控制
1. **分段生成**：要求AI分段输出结果
2. **长度限制**：设置合理的输出长度限制
3. **格式优化**：使用简洁的输出格式

## 具体实现步骤

### 1. Token估算函数
```python
def estimate_tokens(text: str) -> int:
    # 简单估算：1 token ≈ 0.75 个英文单词 ≈ 1.5 个中文字符
    chinese_chars = len([c for c in text if '\u4e00' <= c <= '\u9fff'])
    english_words = len(text.split()) - chinese_chars // 2
    return int(chinese_chars / 1.5 + english_words / 0.75)
```

### 2. 智能分段函数
```python
def split_content_by_tokens(content: str, max_tokens: int = 10000) -> List[str]:
    # 按段落、句子等自然边界分段
    # 确保每段不超过token限制
    pass
```

### 3. 分步骤生成函数
```python
async def generate_step_by_step_improvements(
    essay_content: str,
    essay_title: str,
    dimension_scores: Dict[str, float],
    overall_score: float
) -> Dict[str, Any]:
    results = {}
    
    # Step 1: 综合分析
    results['comprehensive'] = await generate_comprehensive_analysis(...)
    
    # Step 2: 逐句分析
    results['sentence'] = await generate_sentence_analysis(...)
    
    # Step 3: 错误分析
    results['error'] = await generate_error_analysis(...)
    
    # Step 4: 范文对比
    results['comparison'] = await generate_comparison_analysis(...)
    
    # Step 5: 学习计划
    results['learning'] = await generate_learning_plan(...)
    
    return results
```

## 优势分析

### 1. 解决token限制
- 每次调用都在安全范围内
- 避免API配额超限问题

### 2. 提升用户体验
- 实时显示生成进度
- 部分失败不影响整体
- 可以优先生成重要内容

### 3. 提高成功率
- 降低单次调用失败风险
- 支持重试机制
- 更好的错误处理

### 4. 灵活性强
- 用户可选择生成特定类型
- 支持增量生成
- 便于功能扩展

## 实施计划

1. **第一阶段**：实现基础的分步骤调用框架
2. **第二阶段**：优化token控制和分段逻辑  
3. **第三阶段**：完善前端进度显示和交互
4. **第四阶段**：测试和优化整体性能

这个策略既解决了token限制问题，又提升了用户体验，是一个可行的解决方案。
