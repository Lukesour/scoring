#!/usr/bin/env python3
"""
测试网站实际使用的评分系统
模拟网站的完整评分流程
"""

import asyncio
import sys
from pathlib import Path
from dataclasses import dataclass

# 添加项目路径
sys.path.append(str(Path(__file__).parent / "backend"))

# 简化的Essay类
@dataclass
class MockEssay:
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

async def test_website_scoring():
    """测试网站实际使用的评分系统"""
    print("=== 测试网站实际使用的评分系统 ===\n")
    
    try:
        # 导入网站实际使用的评分服务
        from backend.app.services.enhanced_grading_service import enhanced_grading_service
        
        # 创建模拟数据库会话
        from backend.app.core.database import SessionLocal
        from backend.app.models.essay import Essay
        
        db = SessionLocal()
        
        for i, essay_data in enumerate(TEST_ESSAYS, 1):
            print(f"测试 {essay_data['name']}")
            print(f"题目: {essay_data['title']}")
            print(f"期望分数: TR:{essay_data['expected_scores']['TR']}, CC:{essay_data['expected_scores']['CC']}, LR:{essay_data['expected_scores']['LR']}, GRA:{essay_data['expected_scores']['GRA']}")
            print("="*80)
            
            # 创建数据库中的Essay记录
            essay = Essay(
                id=i,
                user_id=1,
                title=essay_data["title"],
                content=essay_data["content"],
                task_type="task2",
                word_count=len(essay_data["content"].split()),
                grading_status="pending"
            )
            
            # 添加到数据库
            try:
                db.add(essay)
                db.commit()
                db.refresh(essay)
                print(f"✅ Essay {essay.id} 已添加到数据库")
            except Exception as e:
                db.rollback()
                print(f"⚠️ Essay可能已存在，继续测试: {str(e)}")
            
            # 调用增强评分服务
            print("🔄 开始评分...")
            try:
                result = await enhanced_grading_service.grade_essay_enhanced(essay.id)
                
                if result.get("success", False):
                    print("✅ 评分完成")
                    
                    # 从数据库获取评分结果
                    from backend.app.models.essay import GradingResult
                    grading_result = db.query(GradingResult).filter(
                        GradingResult.essay_id == essay.id
                    ).first()
                    
                    if grading_result:
                        print(f"\n评分结果:")
                        actual_scores = {
                            "TR": grading_result.tr_score,
                            "CC": grading_result.cc_score,
                            "LR": grading_result.lr_score,
                            "GRA": grading_result.gra_score
                        }
                        
                        mae_sum = 0
                        for dimension in ["TR", "CC", "LR", "GRA"]:
                            actual = actual_scores[dimension]
                            expected = essay_data["expected_scores"][dimension]
                            difference = actual - expected
                            mae_sum += abs(difference)
                            
                            status = "✅" if abs(difference) <= 0.5 else "⚠️" if abs(difference) <= 1.0 else "❌"
                            print(f"  {dimension}: {actual:.1f} (期望: {expected}, 差异: {difference:+.1f}) {status}")
                        
                        overall_actual = grading_result.overall_score
                        overall_expected = essay_data["expected_scores"]["overall"]
                        overall_difference = overall_actual - overall_expected
                        mae_sum += abs(overall_difference)
                        
                        overall_status = "✅" if abs(overall_difference) <= 0.5 else "⚠️" if abs(overall_difference) <= 1.0 else "❌"
                        print(f"  总分: {overall_actual:.1f} (期望: {overall_expected}, 差异: {overall_difference:+.1f}) {overall_status}")
                        
                        essay_mae = mae_sum / 5
                        print(f"  MAE: {essay_mae:.2f}")
                        
                        # 显示处理时间和模型信息
                        print(f"  处理时间: {grading_result.processing_time:.2f}秒")
                        print(f"  使用模型: {grading_result.model_used}")
                        
                    else:
                        print("❌ 未找到评分结果")
                        
                else:
                    print(f"❌ 评分失败: {result.get('error', 'Unknown error')}")
                    
            except Exception as e:
                print(f"❌ 评分过程中出现错误: {str(e)}")
                import traceback
                traceback.print_exc()
            
            print("\n" + "="*80 + "\n")
        
        db.close()
        
    except Exception as e:
        print(f"❌ 测试过程中出现错误: {str(e)}")
        import traceback
        traceback.print_exc()

async def test_service_initialization():
    """测试服务初始化"""
    print("=== 测试服务初始化 ===\n")
    
    try:
        from backend.app.services.enhanced_grading_service import enhanced_grading_service
        
        print("✅ 增强评分服务导入成功")
        print(f"  维度: {enhanced_grading_service.dimensions}")
        print(f"  数据目录: {enhanced_grading_service.data_dir}")
        print(f"  评分标准增强器: {'✅' if enhanced_grading_service.criteria_enhancer else '❌'}")
        print(f"  范文参考服务: {'✅' if enhanced_grading_service.sample_reference else '❌'}")
        print(f"  词汇语法分析器: {'✅' if enhanced_grading_service.vocab_grammar_analyzer else '❌'}")
        
        # 测试评分标准增强器
        if enhanced_grading_service.criteria_enhancer:
            test_features = {
                "word_count": 289,
                "paragraph_count": 4,
                "response_completeness": 1.0,
                "argument_depth": 0.8
            }
            predicted_range = enhanced_grading_service.criteria_enhancer.predict_score_range(test_features)
            print(f"  测试预测分数范围: {predicted_range[0]:.1f} - {predicted_range[1]:.1f}")
        
    except Exception as e:
        print(f"❌ 服务初始化测试失败: {str(e)}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    print("开始测试网站评分系统...\n")
    
    # 首先测试服务初始化
    asyncio.run(test_service_initialization())
    print()
    
    # 然后测试完整评分流程
    asyncio.run(test_website_scoring())
