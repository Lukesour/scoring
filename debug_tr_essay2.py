#!/usr/bin/env python3
"""
调试作文2的TR评分问题
"""

import sys
import os
sys.path.append(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'backend'))

from app.services.enhanced_grading_service import EnhancedGradingService
import asyncio

# 作文2的内容
essay2_content = """It is sometimes argued that the companies and individuals should pay to clean pollution rather than governments. I completely agree with this idea.

The argument in favour of higher prices for foreign tourists would be that cultural or historical attractions often depend on state subsidies to keep them going, which means that the resident population already pays money to these sites through the tax system. However, I believe this to be a very shortsighted view. Foreign tourists contribute to the economy of the host country in many other ways. For example, a recent study found that overseas visitors to the UK spend on average £2000 each during their stay. This spending contributes to government revenue through various taxes and supports many industries, hotels, restaurants, the transport system and retail sector.

Another argument against differential pricing would be that it is counterproductive. To take Windsor Castle as an example, this is arguably one of the finest castles in the world and a hugely popular attraction for visitors from overseas. To the UK government, it would be much more sensible to charge a reasonable price that attracts thousands of visitors, rather than to charge a higher price that deters them. In addition, once overseas tourists are inside the castle, they will often buy souvenirs, guidebooks and refreshments, so the castle benefits financially from the large volume of overseas tourists that it is able to attract by charging a relatively modest fee.

From my perspectives, paying to clean pollution by the company and individuals are the bestest way to protect the environment."""

essay2_title = "The companies and individuals (not governments) should pay to clean pollution. To what extent do you agree or disagree?"

class TestEssay:
    def __init__(self, title, content, task_type="task2", essay_type="agree_disagree"):
        self.title = title
        self.content = content
        self.task_type = task_type
        self.essay_type = essay_type
        self.word_count = len(content.split())
        self.id = 2

async def debug_tr_essay2():
    """调试作文2的TR评分"""
    print("=== 调试作文2的TR评分问题 ===\n")
    
    grading_service = EnhancedGradingService()
    
    print("📝 作文2分析:")
    print(f"题目: {essay2_title}")
    print(f"词数: {len(essay2_content.split())}")
    print(f"期望TR分数: 7.5")
    print("-" * 80)
    
    essay = TestEssay(
        title=essay2_title,
        content=essay2_content,
        task_type="task2",
        essay_type="agree_disagree"
    )
    
    # 1. 题目分析
    prompt_analysis = await grading_service._analyze_prompt_enhanced(essay)
    print(f"🔍 题目分析结果:")
    print(f"  问题类型: {prompt_analysis.get('question_type', 'Unknown')}")
    print(f"  必需要素: {prompt_analysis.get('required_elements', [])}")
    
    # 2. 量化指标
    quantitative_metrics = grading_service._calculate_quantitative_metrics(essay)
    print(f"\n📊 量化指标:")
    print(f"  词数: {quantitative_metrics.get('word_count', 0)}")
    print(f"  段落数: {quantitative_metrics.get('paragraph_count', 0)}")
    
    # 3. 详细TR评估
    criteria = {}
    tr_result = grading_service._evaluate_tr_rule_based(essay, prompt_analysis, quantitative_metrics, criteria)
    
    print(f"\n🎯 TR评估详情:")
    print(f"  最终分数: {tr_result['score']}")
    print(f"  证据: {tr_result.get('evidence', [])}")
    print(f"  建议: {tr_result.get('suggestions', [])}")
    
    if tr_result.get('detailed_analysis'):
        analysis = tr_result['detailed_analysis']
        print(f"\n📈 详细分析:")
        print(f"  回应完整度: {analysis.get('response_completeness', 'N/A')}")
        print(f"  论证深度: {analysis.get('argument_depth', 'N/A')}")
        print(f"  论据支持: {analysis.get('argument_support', 'N/A')}")
        print(f"  分数指标: {analysis.get('score_indicators', 'N/A')}")
    
    # 4. 内容相关性分析
    print(f"\n🔍 内容相关性分析:")
    content_lower = essay2_content.lower()
    
    # 检查是否讨论了污染话题
    pollution_keywords = ["pollution", "pollute", "environment", "environmental", "clean", "cleaning"]
    pollution_mentions = [kw for kw in pollution_keywords if kw in content_lower]
    print(f"  污染相关词汇: {pollution_mentions}")
    
    # 检查是否讨论了公司和个人责任
    responsibility_keywords = ["company", "companies", "individual", "individuals", "responsibility", "pay", "cost"]
    responsibility_mentions = [kw for kw in responsibility_keywords if kw in content_lower]
    print(f"  责任相关词汇: {responsibility_mentions}")
    
    # 检查是否有偏题内容
    tourism_keywords = ["tourist", "tourism", "castle", "attraction", "visitor", "uk"]
    tourism_mentions = [kw for kw in tourism_keywords if kw in content_lower]
    print(f"  旅游相关词汇 (偏题): {tourism_mentions}")
    
    print(f"\n🎯 问题诊断:")
    if len(tourism_mentions) > len(pollution_mentions):
        print("  ❌ 主要问题: 内容严重偏题，大部分讨论旅游而非污染")
        print("  💡 这解释了为什么TR评分只有5.0分")
        print("  💡 虽然语法有错误，但如果内容切题，TR应该能达到6-7分")
    else:
        print("  ✅ 内容基本切题")
    
    print(f"\n📊 结论:")
    print(f"  当前TR评分: {tr_result['score']}")
    print(f"  期望TR评分: 7.5")
    print(f"  主要问题: 内容偏题导致TR评分过低")
    print(f"  建议: 如果内容切题，TR评分应该能提升到6-7分")

if __name__ == "__main__":
    asyncio.run(debug_tr_essay2())
