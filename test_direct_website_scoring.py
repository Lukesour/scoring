#!/usr/bin/env python3
"""
直接测试网站使用的评分逻辑
不涉及数据库操作，直接调用评分方法
"""

import sys
import os
sys.path.append(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'backend'))

from app.services.enhanced_grading_service import EnhancedGradingService
import asyncio

# 创建一个简单的Essay类用于测试
class TestEssay:
    def __init__(self, title, content, task_type="task2", essay_type="agree_disagree"):
        self.title = title
        self.content = content
        self.task_type = task_type
        self.essay_type = essay_type
        self.word_count = len(content.split())
        self.id = 1

# 测试作文数据
test_essays = [
    {
        "title": "Foreign visitors should pay more than local visitors for cultural and historical attractions. To what extent do you agree or disagree with this opinion?",
        "content": """It is sometimes argued that tourists from overseas should be charged more than local residents to visit important sites and monuments. I completely disagree with this idea.

The argument in favour of higher prices for foreign tourists would be that cultural or historical attractions often depend on state subsidies to keep them going, which means that the resident population already pays money to these sites through the tax system. However, I believe this to be a very shortsighted view. Foreign tourists contribute to the economy of the host country in many other ways. For example, a recent study found that overseas visitors to the UK spend on average £2000 each during their stay. This spending contributes to government revenue through various taxes and supports many industries, hotels, restaurants, the transport system and retail sector.

Another argument against differential pricing would be that it is counterproductive. To take Windsor Castle as an example, this is arguably one of the finest castles in the world and a hugely popular attraction for visitors from overseas. To the UK government, it would be much more sensible to charge a reasonable price that attracts thousands of visitors, rather than to charge a higher price that deters them. In addition, once overseas tourists are inside the castle, they will often buy souvenirs, guidebooks and refreshments, so the castle benefits financially from the large volume of overseas tourists that it is able to attract by charging a relatively modest fee.

In conclusion, I believe that every effort should be made to attract tourists from overseas, and it would be counterproductive to make them pay more than local residents.""",
        "expected_tr": 9,
        "expected_gra": 9
    },
    {
        "title": "The companies and individuals (not governments) should pay to clean pollution. To what extent do you agree or disagree?",
        "content": """It is sometimes argued that the companies and individuals should pay to clean pollution rather than governments. I completely agree with this idea.

The argument in favour of higher prices for foreign tourists would be that cultural or historical attractions often depend on state subsidies to keep them going, which means that the resident population already pays money to these sites through the tax system. However, I believe this to be a very shortsighted view. Foreign tourists contribute to the economy of the host country in many other ways. For example, a recent study found that overseas visitors to the UK spend on average £2000 each during their stay. This spending contributes to government revenue through various taxes and supports many industries, hotels, restaurants, the transport system and retail sector.

Another argument against differential pricing would be that it is counterproductive. To take Windsor Castle as an example, this is arguably one of the finest castles in the world and a hugely popular attraction for visitors from overseas. To the UK government, it would be much more sensible to charge a reasonable price that attracts thousands of visitors, rather than to charge a higher price that deters them. In addition, once overseas tourists are inside the castle, they will often buy souvenirs, guidebooks and refreshments, so the castle benefits financially from the large volume of overseas tourists that it is able to attract by charging a relatively modest fee.

From my perspectives, paying to clean pollution by the company and individuals are the bestest way to protect the environment.""",
        "expected_tr": 7.5,
        "expected_gra": 5
    }
]

async def test_direct_website_scoring():
    """直接测试网站使用的评分逻辑"""
    print("=== 直接测试网站评分逻辑 ===\n")
    
    # 创建增强评分服务实例
    grading_service = EnhancedGradingService()
    
    for i, essay_data in enumerate(test_essays, 1):
        print(f"📝 作文{i} ({'高质量' if i == 1 else '中等质量'})")
        print(f"题目: {essay_data['title']}")
        print(f"词数: {len(essay_data['content'].split())}")
        print(f"期望分数: TR:{essay_data['expected_tr']}, GRA:{essay_data['expected_gra']}")
        print("-" * 80)
        
        # 创建测试作文对象
        essay = TestEssay(
            title=essay_data["title"],
            content=essay_data["content"],
            task_type="task2",
            essay_type="agree_disagree"
        )
        
        try:
            # 直接调用评分方法
            print("🔍 开始评分...")
            
            # 1. 题目分析
            prompt_analysis = await grading_service._analyze_prompt_enhanced(essay)
            print(f"  题目分析完成: {prompt_analysis.get('question_type', 'Unknown')}")
            
            # 2. 量化指标分析
            quantitative_metrics = grading_service._calculate_quantitative_metrics(essay)
            print(f"  量化分析完成: 词数={quantitative_metrics.get('word_count', 0)}, 段落数={quantitative_metrics.get('paragraph_count', 0)}")
            
            # 3. TR维度评估
            criteria = {}  # 空的criteria，使用默认逻辑
            tr_result = grading_service._evaluate_tr_rule_based(essay, prompt_analysis, quantitative_metrics, criteria)
            tr_score = tr_result["score"]
            tr_expected = essay_data["expected_tr"]
            tr_diff = tr_score - tr_expected
            
            print(f"\n🎯 TR维度评估:")
            print(f"  实际分数: {tr_score}")
            print(f"  期望分数: {tr_expected}")
            print(f"  差异: {tr_diff:+.1f}")
            print(f"  准确性: {'✅' if abs(tr_diff) <= 0.5 else '⚠️' if abs(tr_diff) <= 1.0 else '❌'}")
            if tr_result.get("evidence"):
                print(f"  证据: {tr_result['evidence'][:2]}")
            
            # 4. GRA维度评估
            gra_result = grading_service._evaluate_gra_rule_based(essay, quantitative_metrics, criteria)
            gra_score = gra_result["score"]
            gra_expected = essay_data["expected_gra"]
            gra_diff = gra_score - gra_expected
            
            print(f"\n📝 GRA维度评估:")
            print(f"  实际分数: {gra_score}")
            print(f"  期望分数: {gra_expected}")
            print(f"  差异: {gra_diff:+.1f}")
            print(f"  准确性: {'✅' if abs(gra_diff) <= 0.5 else '⚠️' if abs(gra_diff) <= 1.0 else '❌'}")
            if gra_result.get("evidence"):
                print(f"  证据: {gra_result['evidence'][:2]}")
            
            # 5. 其他维度评估（用于对比）
            cc_result = grading_service._evaluate_cc_rule_based(essay, quantitative_metrics, criteria)
            lr_result = grading_service._evaluate_lr_rule_based(essay, quantitative_metrics, criteria)
            
            print(f"\n📊 完整评分结果:")
            print(f"  TR: {tr_score} (期望: {tr_expected})")
            print(f"  CC: {cc_result['score']}")
            print(f"  LR: {lr_result['score']}")
            print(f"  GRA: {gra_score} (期望: {gra_expected})")
            
            overall = (tr_score + cc_result['score'] + lr_result['score'] + gra_score) / 4
            print(f"  总分: {overall:.1f}")
            
        except Exception as e:
            print(f"❌ 评分过程出错: {str(e)}")
            import traceback
            traceback.print_exc()
        
        print("=" * 80)
        print()

if __name__ == "__main__":
    asyncio.run(test_direct_website_scoring())
