#!/usr/bin/env python3
"""
诊断评分系统的详细步骤
"""

import asyncio
import sys
from pathlib import Path
from dataclasses import dataclass

# 添加项目路径
sys.path.append(str(Path(__file__).parent / "backend"))

# 简化的Essay类
@dataclass
class SimpleEssay:
    id: int
    title: str
    content: str
    task_type: str
    word_count: int
    user_id: int = 1

# 测试作文1
TEST_ESSAY = {
    "name": "作文1 - 电影产业",
    "title": "Many people prefer to watch foreign films rather than locally produced films. Why could this be? Should governments give more financial support to local film industries?",
    "content": """It is true that foreign films are more popular in many countries than domestically produced films. There could be several reasons why this is the case, and I believe that governments should promote local film-making by subsidising the industry.

There are various reasons why many people find foreign films more enjoyable than the films produced in their own countries. Firstly, the established film industries in certain countries have huge budgets for action, special effects and to shoot scenes in spectacular locations. Hollywood blockbusters like 'Avatar' or the James Bond films are examples of such productions and the global appeal that they have. Another reason why these big-budget films are so successful is that they often star the most famous actors and actresses, and they are made by the most accomplished producers and directors. The poor quality, low-budget filmmaking in many countries suffers in comparison.

In my view, governments should support local film industries financially. In every country, there may be talented amateur film-makers who just need to be given the opportunity to prove themselves. To compete with big-budget' productions from overseas, these people need money to pay for film crews, actors and a host of other costs related to producing high-quality films. If governments did help with these costs, they would see an increase in employment in the film industry, income from film sales, and perhaps even a rise in tourist numbers. New Zealand, for example, has seen an increase in tourism related to the 'Lord of the Rings' films, which were partly funded by government subsidies.

In conclusion, I believe that increased financial support could help to raise the quality of locally made films and allow them to compete with the foreign productions that currently dominate the market.""",
    "expected_scores": {"TR": 9, "CC": 9, "LR": 9, "GRA": 9, "overall": 9}
}

async def diagnose_scoring_steps():
    """诊断评分的每个步骤"""
    print("=== 诊断评分系统的详细步骤 ===\n")
    
    try:
        from backend.app.services.enhanced_grading_service import EnhancedGradingService
        
        grading_service = EnhancedGradingService()
        
        essay = SimpleEssay(
            id=1,
            title=TEST_ESSAY["title"],
            content=TEST_ESSAY["content"],
            task_type="task2",
            word_count=len(TEST_ESSAY["content"].split())
        )
        
        print(f"测试作文: {TEST_ESSAY['name']}")
        print(f"词数: {essay.word_count}")
        print("="*80)
        
        # 步骤1: 题目解析
        print("\n📋 步骤1: 题目解析")
        prompt_analysis = await grading_service._analyze_prompt_enhanced(essay)
        print(f"  题目类型: {prompt_analysis.get('topic', 'unknown')}")
        print(f"  问题类型: {prompt_analysis.get('question_type', 'unknown')}")
        
        # 步骤2: 量化指标
        print("\n📊 步骤2: 量化指标分析")
        quantitative_metrics = grading_service._calculate_quantitative_metrics(essay)
        print(f"  词汇多样性: {quantitative_metrics.get('lexical_diversity', 0):.3f}")
        print(f"  平均句长: {quantitative_metrics.get('avg_sentence_length', 0):.1f}")
        print(f"  复杂句比例: {quantitative_metrics.get('complex_sentences_ratio', 0):.3f}")
        
        # 步骤3: 评分标准增强器预测
        print("\n🎯 步骤3: 评分标准增强器预测")
        if grading_service.criteria_enhancer:
            essay_features = {
                "word_count": essay.word_count,
                "paragraph_count": len([p for p in essay.content.split('\n\n') if p.strip()]),
                "response_completeness": 1.0,
                "argument_depth": 0.8
            }
            predicted_range = grading_service.criteria_enhancer.predict_score_range(essay_features)
            quality_score = grading_service.criteria_enhancer._calculate_quality_score(
                essay_features['word_count'],
                essay_features['paragraph_count'],
                essay_features['response_completeness'],
                essay_features['argument_depth']
            )
            print(f"  预测分数范围: {predicted_range[0]:.1f} - {predicted_range[1]:.1f}")
            print(f"  综合质量分数: {quality_score:.3f}")
        
        # 步骤4: 各维度详细评估
        print("\n🔍 步骤4: 各维度详细评估")
        dimension_results = await grading_service._evaluate_dimensions_enhanced(
            essay, prompt_analysis, quantitative_metrics
        )
        
        for dimension in ["TR", "CC", "LR", "GRA"]:
            result = dimension_results.get(dimension, {})
            score = result.get("score", 0)
            evidence_count = len(result.get("evidence", []))
            
            print(f"\n  {dimension} 维度:")
            print(f"    最终分数: {score:.1f}")
            print(f"    证据数量: {evidence_count}")
            
            # 显示详细分析
            detailed = result.get("detailed_analysis", {})
            if detailed:
                print(f"    详细分析:")
                for key, value in detailed.items():
                    if isinstance(value, (int, float)):
                        print(f"      {key}: {value:.3f}")
                    elif isinstance(value, str) and len(value) < 50:
                        print(f"      {key}: {value}")
            
            # 显示前3条证据
            evidence = result.get("evidence", [])
            if evidence:
                print(f"    主要证据:")
                for i, ev in enumerate(evidence[:3]):
                    print(f"      {i+1}. {ev}")
        
        # 步骤5: 分数计算
        print("\n🧮 步骤5: 分数计算")
        scores = grading_service._calculate_scores_enhanced(dimension_results, quantitative_metrics)
        
        print(f"  各维度分数:")
        for dimension in ["TR", "CC", "LR", "GRA"]:
            actual = scores[f"{dimension.lower()}_score"]
            expected = TEST_ESSAY["expected_scores"][dimension]
            difference = actual - expected
            status = "✅" if abs(difference) <= 0.5 else "⚠️" if abs(difference) <= 1.0 else "❌"
            print(f"    {dimension}: {actual:.1f} (期望: {expected}, 差异: {difference:+.1f}) {status}")
        
        overall_actual = scores["overall_score"]
        overall_expected = TEST_ESSAY["expected_scores"]["overall"]
        overall_difference = overall_actual - overall_expected
        overall_status = "✅" if abs(overall_difference) <= 0.5 else "⚠️" if abs(overall_difference) <= 1.0 else "❌"
        print(f"    总分: {overall_actual:.1f} (期望: {overall_expected}, 差异: {overall_difference:+.1f}) {overall_status}")
        
        # 步骤6: 问题分析
        print("\n🔧 步骤6: 问题分析")
        
        # 分析哪个维度拖后腿最严重
        worst_dimension = None
        worst_difference = 0
        for dimension in ["TR", "CC", "LR", "GRA"]:
            actual = scores[f"{dimension.lower()}_score"]
            expected = TEST_ESSAY["expected_scores"][dimension]
            difference = expected - actual  # 期望 - 实际，正数表示低估
            if difference > worst_difference:
                worst_difference = difference
                worst_dimension = dimension
        
        if worst_dimension:
            print(f"  最大问题维度: {worst_dimension} (低估 {worst_difference:.1f} 分)")
            
            # 分析该维度的具体问题
            result = dimension_results.get(worst_dimension, {})
            detailed = result.get("detailed_analysis", {})

            print(f"  {worst_dimension} 维度问题分析:")
            print(f"    调试信息: result keys = {list(result.keys())}")
            print(f"    调试信息: detailed keys = {list(detailed.keys()) if detailed else 'None'}")
            if worst_dimension == "TR":
                print(f"    - 任务回应完整度: {detailed.get('response_completeness', 'N/A')}")
                print(f"    - 论证深度: {detailed.get('argument_depth', 'N/A')}")
                print(f"    - TR加分: {detailed.get('tr_bonus', 'N/A')}")
                print(f"    - 分数指标: {detailed.get('score_indicators', 'N/A')}")
                print(f"    - 论证有效性: {detailed.get('argument_effectiveness', 'N/A')}")
                print(f"    - 例证质量: {detailed.get('example_quality', 'N/A')}")
            elif worst_dimension == "CC":
                print(f"    - 自然连贯性: {detailed.get('natural_coherence', 'N/A')}")
                print(f"    - 逻辑发展: {detailed.get('logical_progression', 'N/A')}")
                print(f"    - 段落统一性: {detailed.get('paragraph_unity', 'N/A')}")
            elif worst_dimension == "LR":
                print(f"    - 词汇复杂度: {detailed.get('vocabulary_sophistication', 'N/A')}")
                print(f"    - 词汇精准度: {detailed.get('word_choice_precision', 'N/A')}")
                print(f"    - 词汇多样性: {detailed.get('lexical_variety', 'N/A')}")
            elif worst_dimension == "GRA":
                print(f"    - 句子复杂度: {detailed.get('sentence_complexity', 'N/A')}")
                print(f"    - 语法准确性: {detailed.get('grammatical_accuracy', 'N/A')}")
                print(f"    - 结构变化性: {detailed.get('structural_variety', 'N/A')}")
        
        # 总体MAE
        mae_sum = 0
        for dimension in ["TR", "CC", "LR", "GRA"]:
            actual = scores[f"{dimension.lower()}_score"]
            expected = TEST_ESSAY["expected_scores"][dimension]
            mae_sum += abs(actual - expected)
        mae_sum += abs(overall_difference)
        mae = mae_sum / 5
        
        print(f"\n📈 总体评估:")
        print(f"  MAE: {mae:.2f}")
        if mae <= 0.5:
            print(f"  评分质量: 优秀")
        elif mae <= 1.0:
            print(f"  评分质量: 良好")
        else:
            print(f"  评分质量: 需要改进")
        
    except Exception as e:
        print(f"❌ 诊断过程中出现错误: {str(e)}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    asyncio.run(diagnose_scoring_steps())
