#!/usr/bin/env python3
"""
直接测试评分算法，不涉及数据库操作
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

# 两篇9分作文测试数据
TEST_ESSAYS = [
    {
        "name": "作文1 - 电影产业",
        "title": "Many people prefer to watch foreign films rather than locally produced films. Why could this be? Should governments give more financial support to local film industries?",
        "content": """It is true that foreign films are more popular in many countries than domestically produced films. There could be several reasons why this is the case, and I believe that governments should promote local film-making by subsidising the industry.

There are various reasons why many people find foreign films more enjoyable than the films produced in their own countries. Firstly, the established film industries in certain countries have huge budgets for action, special effects and to shoot scenes in spectacular locations. Hollywood blockbusters like 'Avatar' or the James Bond films are examples of such productions and the global appeal that they have. Another reason why these big-budget films are so successful is that they often star the most famous actors and actresses, and they are made by the most accomplished producers and directors. The poor quality, low-budget filmmaking in many countries suffers in comparison.

In my view, governments should support local film industries financially. In every country, there may be talented amateur film-makers who just need to be given the opportunity to prove themselves. To compete with big-budget' productions from overseas, these people need money to pay for film crews, actors and a host of other costs related to producing high-quality films. If governments did help with these costs, they would see an increase in employment in the film industry, income from film sales, and perhaps even a rise in tourist numbers. New Zealand, for example, has seen an increase in tourism related to the 'Lord of the Rings' films, which were partly funded by government subsidies.

In conclusion, I believe that increased financial support could help to raise the quality of locally made films and allow them to compete with the foreign productions that currently dominate the market.""",
        "expected_scores": {"TR": 9, "CC": 9, "LR": 9, "GRA": 9, "overall": 9}
    },
    {
        "name": "作文2 - 旅游门票",
        "title": "Foreign visitors should pay more than local visitors for cultural and historical attractions. To what extent do you agree or disagree with this opinion?",
        "content": """It is sometimes argued that tourists from overseas should be charged more than local residents to visit important sites and monuments. I completely disagree with this idea.

The argument in favour of higher prices for foreign tourists would be that cultural or historical attractions often depend on state subsidies to keep them going, which means that the resident population already pays money to these sites through the tax system. However, I believe this to be a very shortsighted view. Foreign tourists contribute to the economy of the host country with the money they spend on a wide range of goods and services, including food, souvenirs, accommodation and travel. The governments and inhabitants of every country should be happy to subsidise important tourist sites and encourage people from the rest of the world to visit them.

If travellers realised that they would have to pay more to visit historical and cultural attractions in a particular nation, they would perhaps decide not to go to that country on holiday. To take the UK as an example, the tourism industry and many related jobs rely on visitors coming to the country to see places like Windsor Castle or Saint Paul's Cathedral. These two sites charge the same price regardless of nationality, and this helps to promote the nation's cultural heritage. If overseas tourists stopped coming due to higher prices, there would be a risk of insufficient funding for the maintenance of these important buildings.

In conclusion, I believe that every effort should be made to attract tourists from overseas, and it would be counterproductive to make them pay more than local residents.""",
        "expected_scores": {"TR": 9, "CC": 9, "LR": 9, "GRA": 9, "overall": 9}
    }
]

async def test_direct_scoring():
    """直接测试评分算法"""
    print("=== 直接测试评分算法 ===\n")
    
    try:
        # 导入增强评分服务
        from backend.app.services.enhanced_grading_service import EnhancedGradingService
        
        # 创建评分服务实例
        grading_service = EnhancedGradingService()
        
        total_mae = 0
        
        for essay_data in TEST_ESSAYS:
            print(f"测试 {essay_data['name']}")
            print(f"题目: {essay_data['title']}")
            print(f"期望分数: TR:{essay_data['expected_scores']['TR']}, CC:{essay_data['expected_scores']['CC']}, LR:{essay_data['expected_scores']['LR']}, GRA:{essay_data['expected_scores']['GRA']}")
            print("="*80)
            
            # 创建Essay对象
            essay = SimpleEssay(
                id=1,
                title=essay_data["title"],
                content=essay_data["content"],
                task_type="task2",
                word_count=len(essay_data["content"].split())
            )
            
            print(f"基本信息:")
            print(f"  词数: {essay.word_count}")
            
            # 直接调用评分方法
            try:
                # 1. 题目解析
                prompt_analysis = await grading_service._analyze_prompt_enhanced(essay)
                print(f"  题目解析: {prompt_analysis.get('topic', 'general')}")

                # 2. 量化指标分析
                quantitative_metrics = grading_service._calculate_quantitative_metrics(essay)
                print(f"  量化指标: 词汇多样性 {quantitative_metrics.get('lexical_diversity', 0):.3f}")

                # 3. 四维度评估
                dimension_results = await grading_service._evaluate_dimensions_enhanced(
                    essay, prompt_analysis, quantitative_metrics
                )

                # 4. 分数计算
                scores = grading_service._calculate_scores_enhanced(dimension_results, quantitative_metrics)
                
                print(f"\n评分结果:")
                mae_sum = 0
                for dimension in ["TR", "CC", "LR", "GRA"]:
                    actual = scores[f"{dimension.lower()}_score"]
                    expected = essay_data["expected_scores"][dimension]
                    difference = actual - expected
                    mae_sum += abs(difference)
                    
                    status = "✅" if abs(difference) <= 0.5 else "⚠️" if abs(difference) <= 1.0 else "❌"
                    print(f"  {dimension}: {actual:.1f} (期望: {expected}, 差异: {difference:+.1f}) {status}")
                
                overall_actual = scores["overall_score"]
                overall_expected = essay_data["expected_scores"]["overall"]
                overall_difference = overall_actual - overall_expected
                mae_sum += abs(overall_difference)
                
                overall_status = "✅" if abs(overall_difference) <= 0.5 else "⚠️" if abs(overall_difference) <= 1.0 else "❌"
                print(f"  总分: {overall_actual:.1f} (期望: {overall_expected}, 差异: {overall_difference:+.1f}) {overall_status}")
                
                essay_mae = mae_sum / 5
                total_mae += essay_mae
                print(f"  MAE: {essay_mae:.2f}")
                
                # 显示详细分析
                print(f"\n详细分析:")
                for dimension in ["TR", "CC", "LR", "GRA"]:
                    result = dimension_results.get(dimension, {})
                    if "score" in result:
                        evidence = result.get("evidence", [])
                        print(f"  {dimension}: {len(evidence)}条证据")
                
            except Exception as e:
                print(f"❌ 评分过程中出现错误: {str(e)}")
                import traceback
                traceback.print_exc()
            
            print("\n" + "="*80 + "\n")
        
        # 总体评估
        if len(TEST_ESSAYS) > 0:
            avg_mae = total_mae / len(TEST_ESSAYS)
            print("=== 总体评估结果 ===")
            print(f"平均绝对误差 (MAE): {avg_mae:.2f}")
            
            if avg_mae <= 0.3:
                print("🎉 评分准确性: 卓越 (MAE ≤ 0.3)")
            elif avg_mae <= 0.5:
                print("✅ 评分准确性: 优秀 (MAE ≤ 0.5)")
            elif avg_mae <= 1.0:
                print("✅ 评分准确性: 良好 (MAE ≤ 1.0)")
            else:
                print("⚠️ 评分准确性: 需要进一步改进 (MAE > 1.0)")
        
    except Exception as e:
        print(f"❌ 测试过程中出现错误: {str(e)}")
        import traceback
        traceback.print_exc()

async def test_individual_components():
    """测试各个组件"""
    print("=== 测试各个组件 ===\n")
    
    try:
        from backend.app.services.enhanced_grading_service import EnhancedGradingService
        
        grading_service = EnhancedGradingService()
        
        # 测试评分标准增强器
        if grading_service.criteria_enhancer:
            print("✅ 评分标准增强器可用")
            test_features = {
                "word_count": 289,
                "paragraph_count": 4,
                "response_completeness": 1.0,
                "argument_depth": 0.8
            }
            predicted_range = grading_service.criteria_enhancer.predict_score_range(test_features)
            quality_score = grading_service.criteria_enhancer._calculate_quality_score(
                test_features['word_count'],
                test_features['paragraph_count'],
                test_features['response_completeness'],
                test_features['argument_depth']
            )
            print(f"  预测分数范围: {predicted_range[0]:.1f} - {predicted_range[1]:.1f}")
            print(f"  综合质量分数: {quality_score:.3f}")
        else:
            print("❌ 评分标准增强器不可用")
        
        # 测试范文参考服务
        if grading_service.sample_reference:
            print("✅ 范文参考服务可用")
        else:
            print("❌ 范文参考服务不可用")
        
        # 测试词汇语法分析器
        if grading_service.vocab_grammar_analyzer:
            print("✅ 词汇语法分析器可用")
        else:
            print("❌ 词汇语法分析器不可用")
        
    except Exception as e:
        print(f"❌ 组件测试失败: {str(e)}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    print("开始直接测试评分算法...\n")
    
    # 首先测试各个组件
    asyncio.run(test_individual_components())
    print()
    
    # 然后测试完整评分流程
    asyncio.run(test_direct_scoring())
