#!/usr/bin/env python3
"""
测试准确的TR和GRA评分
基于官方IELTS标准重新评估
"""

import sys
from pathlib import Path

# 添加项目路径
sys.path.append(str(Path(__file__).parent / "backend"))

def test_accurate_scoring():
    """测试准确的评分"""
    print("=== 测试TR和GRA评分准确性 ===\n")
    
    # 作文1 - 高质量作文 (应该是TR:9, GRA:9)
    essay1_content = """It is sometimes argued that tourists from overseas should be charged more than local residents to visit important sites and monuments. I completely disagree with this idea.

The argument in favour of higher prices for foreign tourists would be that cultural or historical attractions often depend on state subsidies to keep them going, which means that the resident population already pays money to these sites through the tax system. However, I believe this to be a very shortsighted view. Foreign tourists contribute to the economy of the host country with the money they spend on a wide range of goods and services, including food, souvenirs, accommodation and travel. The governments and inhabitants of every country should be happy to subsidise important tourist sites and encourage people from the rest of the world to visit them.

If travellers realised that they would have to pay more to visit historical and cultural attractions in a particular nation, they would perhaps decide not to go to that country on holiday. To take the UK as an example, the tourism industry and many related jobs rely on visitors coming to the country to see places like Windsor Castle or Saint Paul's Cathedral. These two sites charge the same price regardless of nationality, and this helps to promote the nation's cultural heritage. If overseas tourists stopped coming due to higher prices, there would be a risk of insufficient funding for the maintenance of these important buildings.

In conclusion, I believe that every effort should be made to attract tourists from overseas, and it would be counterproductive to make them pay more than local residents."""

    # 作文2 - 中等质量作文 (应该是TR:7.5, GRA:5)
    essay2_content = """Some people thinks companies and individuals should pay to cleaning pollution. And I think the opinion are right especially when companies and individuals pays to what cost to the society.

Pay to clean pollution by the companies and individuals is much more effiecienter. When companies and individuals pay to clean pollution what they produces, they will considered the cost of the cleaning and the profit of the polluting, and the will maxmize it. And eventually it will produce a result that is bring the best gdp for a society which is prove by the economics.

Another reason are that it can protect the environement to the best extends. Because if nobody pay to clean the pollution, the environment will be damage and human will extincts in the end. And if the government pay to clean the pollution, it couldn't protect the environment to best. For example, a company which is very profitable but also produce some pollutions. The profits is gained by the company is enough to pay to clean the pollution. However the governmen which pay to clean the pollution shutted the company down because of lack money to pay for it. Comparing these we will easily figure it out that the way the companies and individuals pay to clean pollution are the best way.

Beside rights should always equals to responsibilities if the companis that produce extensive pollution is treated like other companies is also unfair.

From my perspectives, paying to clean pollution by the company and individuals are the bestest way to protect the environment."""

    essays = [
        ("作文1 (高质量)", essay1_content, "Foreign visitors should pay more than local visitors for cultural and historical attractions. To what extent do you agree or disagree with this opinion?", {"TR": 9, "GRA": 9}),
        ("作文2 (中等质量)", essay2_content, "The companies and individuals (not governments) should pay to clean pollution. To what extent do you agree or disagree?", {"TR": 7.5, "GRA": 5})
    ]
    
    try:
        from backend.app.services.enhanced_grading_service import EnhancedGradingService
        
        grading_service = EnhancedGradingService()
        
        # 创建简单的作文对象
        class SimpleEssay:
            def __init__(self, title, content, task_type):
                self.title = title
                self.content = content
                self.task_type = task_type
        
        for essay_name, content, title, expected_scores in essays:
            print(f"📝 {essay_name}")
            print(f"题目: {title}")
            print(f"词数: {len(content.split())}")
            print(f"期望分数: TR:{expected_scores['TR']}, GRA:{expected_scores['GRA']}")
            print("-" * 80)
            
            essay = SimpleEssay(title, content, "task2")
            
            # 模拟题目解析和量化指标
            prompt_analysis = {
                "required_elements": ["position_statement", "supporting_arguments", "conclusion"],
                "question_type": "Opinion"
            }
            
            quantitative_metrics = {
                "word_count": len(content.split()),
                "paragraph_count": len([p for p in content.split('\n\n') if p.strip()])
            }
            
            criteria = {}
            
            # 测试TR维度
            print("🎯 TR维度评估:")
            tr_result = grading_service._evaluate_tr_rule_based(
                essay, prompt_analysis, quantitative_metrics, criteria
            )
            tr_score = tr_result['score']
            print(f"  实际分数: {tr_score}")
            print(f"  期望分数: {expected_scores['TR']}")
            print(f"  差异: {tr_score - expected_scores['TR']:+.1f}")
            print(f"  证据: {tr_result['evidence'][:2]}")
            
            # 测试GRA维度
            print("\n📝 GRA维度评估:")
            gra_result = grading_service._evaluate_gra_rule_based(
                essay, quantitative_metrics, criteria
            )
            gra_score = gra_result['score']
            print(f"  实际分数: {gra_score}")
            print(f"  期望分数: {expected_scores['GRA']}")
            print(f"  差异: {gra_score - expected_scores['GRA']:+.1f}")
            print(f"  证据: {gra_result['evidence'][:2]}")
            
            # 评估准确性
            tr_accuracy = abs(tr_score - expected_scores['TR'])
            gra_accuracy = abs(gra_score - expected_scores['GRA'])
            
            print(f"\n📊 准确性评估:")
            tr_status = "✅" if tr_accuracy <= 0.5 else "⚠️" if tr_accuracy <= 1.0 else "❌"
            gra_status = "✅" if gra_accuracy <= 0.5 else "⚠️" if gra_accuracy <= 1.0 else "❌"
            
            print(f"  TR准确性: {tr_status} (误差: {tr_accuracy:.1f})")
            print(f"  GRA准确性: {gra_status} (误差: {gra_accuracy:.1f})")
            
            print("=" * 80)
            print()
        
        print("🎯 问题诊断:")
        print("1. TR评分需要更准确地识别论证质量和深度")
        print("2. GRA评分需要更准确地识别语法错误和句子复杂度")
        print("3. 需要基于官方标准重新校准评分逻辑")
        
    except Exception as e:
        print(f"❌ 测试过程中出现错误: {str(e)}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    test_accurate_scoring()
