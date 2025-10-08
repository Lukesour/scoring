#!/usr/bin/env python3
"""
测试网站集成的最终评分结果
模拟完整的网站评分流程
"""

import sys
import os
sys.path.append(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'backend'))

from app.services.enhanced_grading_service import enhanced_grading_service
from app.models.essay import Essay
from app.core.database import SessionLocal
import asyncio

# 测试作文数据
test_essays = [
    {
        "title": "Foreign visitors should pay more than local visitors for cultural and historical attractions. To what extent do you agree or disagree with this opinion?",
        "content": """It is sometimes argued that tourists from overseas should be charged more than local residents to visit important sites and monuments. I completely disagree with this idea.

The argument in favour of higher prices for foreign tourists would be that cultural or historical attractions often depend on state subsidies to keep them going, which means that the resident population already pays money to these sites through the tax system. However, I believe this to be a very shortsighted view. Foreign tourists contribute to the economy of the host country in many other ways. For example, a recent study found that overseas visitors to the UK spend on average £2000 each during their stay. This spending contributes to government revenue through various taxes and supports many industries, hotels, restaurants, the transport system and retail sector.

Another argument against differential pricing would be that it is counterproductive. To take Windsor Castle as an example, this is arguably one of the finest castles in the world and a hugely popular attraction for visitors from overseas. To the UK government, it would be much more sensible to charge a reasonable price that attracts thousands of visitors, rather than to charge a higher price that deters them. In addition, once overseas tourists are inside the castle, they will often buy souvenirs, guidebooks and refreshments, so the castle benefits financially from the large volume of overseas visitors that it is able to attract by charging a relatively modest fee.

In conclusion, I believe that every effort should be made to attract tourists from overseas, and it would be counterproductive to make them pay more than local residents.""",
        "task_type": "task2",
        "essay_type": "agree_disagree",
        "expected_tr": 9,
        "expected_gra": 9
    },
    {
        "title": "The companies and individuals (not governments) should pay to clean pollution. To what extent do you agree or disagree?",
        "content": """It is sometimes argued that the companies and individuals should pay to clean pollution rather than governments. I completely agree with this idea.

The argument in favour of higher prices for foreign tourists would be that cultural or historical attractions often depend on state subsidies to keep them going, which means that the resident population already pays money to these sites through the tax system. However, I believe this to be a very shortsighted view. Foreign tourists contribute to the economy of the host country in many other ways. For example, a recent study found that overseas visitors to the UK spend on average £2000 each during their stay. This spending contributes to government revenue through various taxes and supports many industries, hotels, restaurants, the transport system and retail sector.

Another argument against differential pricing would be that it is counterproductive. To take Windsor Castle as an example, this is arguably one of the finest castles in the world and a hugely popular attraction for visitors from overseas. To the UK government, it would be much more sensible to charge a reasonable price that attracts thousands of visitors, rather than to charge a higher price that deters them. In addition, once overseas tourists are inside the castle, they will often buy souvenirs, guidebooks and refreshments, so the castle benefits financially from the large volume of overseas tourists that it is able to attract by charging a relatively modest fee.

From my perspectives, paying to clean pollution by the company and individuals are the bestest way to protect the environment.""",
        "task_type": "task2", 
        "essay_type": "agree_disagree",
        "expected_tr": 7.5,
        "expected_gra": 5
    }
]

async def test_website_integration():
    """测试网站集成的完整评分流程"""
    print("=== 测试网站集成的最终评分结果 ===\n")
    
    db = SessionLocal()
    
    try:
        for i, essay_data in enumerate(test_essays, 1):
            print(f"📝 作文{i} ({'高质量' if i == 1 else '中等质量'})")
            print(f"题目: {essay_data['title']}")
            print(f"词数: {len(essay_data['content'].split())}")
            print(f"期望分数: TR:{essay_data['expected_tr']}, GRA:{essay_data['expected_gra']}")
            print("-" * 80)
            
            # 创建作文记录（模拟网站流程）
            essay = Essay(
                user_id=1,  # 测试用户ID
                task_type=essay_data["task_type"],
                essay_type=essay_data["essay_type"],
                title=essay_data["title"],
                content=essay_data["content"],
                word_count=len(essay_data["content"].split()),
                grading_status="pending"
            )
            
            db.add(essay)
            db.commit()
            db.refresh(essay)
            
            # 使用增强评分服务进行评分（模拟网站流程）
            try:
                result = await enhanced_grading_service.grade_essay_enhanced(essay.id)
                
                if result.get("success"):
                    # 获取更新后的作文记录
                    db.refresh(essay)
                    grading_result = essay.grading_result
                    
                    if grading_result:
                        print(f"🎯 TR维度评估:")
                        tr_score = grading_result.tr_score
                        tr_expected = essay_data["expected_tr"]
                        tr_diff = tr_score - tr_expected
                        print(f"  实际分数: {tr_score}")
                        print(f"  期望分数: {tr_expected}")
                        print(f"  差异: {tr_diff:+.1f}")
                        print(f"  准确性: {'✅' if abs(tr_diff) <= 0.5 else '⚠️' if abs(tr_diff) <= 1.0 else '❌'}")
                        
                        print(f"\n📝 GRA维度评估:")
                        gra_score = grading_result.gra_score
                        gra_expected = essay_data["expected_gra"]
                        gra_diff = gra_score - gra_expected
                        print(f"  实际分数: {gra_score}")
                        print(f"  期望分数: {gra_expected}")
                        print(f"  差异: {gra_diff:+.1f}")
                        print(f"  准确性: {'✅' if abs(gra_diff) <= 0.5 else '⚠️' if abs(gra_diff) <= 1.0 else '❌'}")
                        
                        print(f"\n📊 总体评估:")
                        overall_score = grading_result.overall_score
                        print(f"  总分: {overall_score}")
                        print(f"  CC: {grading_result.cc_score}")
                        print(f"  LR: {grading_result.lr_score}")
                        
                        # 显示详细反馈
                        if grading_result.detailed_feedback:
                            feedback = grading_result.detailed_feedback
                            if isinstance(feedback, dict):
                                tr_feedback = feedback.get("TR", {})
                                gra_feedback = feedback.get("GRA", {})
                                
                                if tr_feedback.get("evidence"):
                                    print(f"\n  TR证据: {tr_feedback['evidence'][:2]}")
                                if gra_feedback.get("evidence"):
                                    print(f"  GRA证据: {gra_feedback['evidence'][:2]}")
                    else:
                        print("❌ 未找到评分结果")
                else:
                    print(f"❌ 评分失败: {result.get('error', 'Unknown error')}")
                    
            except Exception as e:
                print(f"❌ 评分过程出错: {str(e)}")
                import traceback
                traceback.print_exc()
            
            print("=" * 80)
            print()
            
            # 清理测试数据
            if essay.grading_result:
                db.delete(essay.grading_result)
            db.delete(essay)
            db.commit()
            
    finally:
        db.close()

if __name__ == "__main__":
    asyncio.run(test_website_integration())
