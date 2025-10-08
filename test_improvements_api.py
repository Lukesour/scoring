#!/usr/bin/env python3
"""
测试超详细改进建议API
"""

import asyncio
import json
import sys
import os

# 添加backend目录到Python路径
sys.path.append(os.path.join(os.path.dirname(__file__), 'backend'))

from app.services.ultra_detailed_improvement_service import ultra_detailed_improvement_service

async def test_improvement_api():
    """测试改进建议API"""
    
    # 测试数据
    test_essay_content = """
    Some people think companies and individuals should pay to clean pollution.And I think the opinion is right especially when companies and individuals pay to what cost to the society.

    Because if nobody pay to clean the pollution, the environment will be damaged and human will extinct. And if the government pay to clean the pollution, it couldn't protect the environment to best. And if companies and individuals pay to clean the pollution, it will produce a result that is bring the best gdp for the society which is proved by the economics.

    For example, the governmen which pay to clean the pollution shut the company down because of lacking money to pay for it. The profits is gained by the company but the cost is paid by the government. It is not effiecient to maxmize the gdp of the society. And if the companies and individuals pay to clean the pollution, the company will try to reduce the pollution to the best extend to reduce the cost. So it will protect the environement to the best extend.

    Besides rights should always equals to responsibilities if the companis that produce extensive pollution are treated like other companies is also unfair.

    In conclusion, companies and individuals should pay to clean the pollution.
    """
    
    test_essay_title = "The companies and individuals (not governments) should pay to clean pollution. To what extent do you agree or disagree?"
    
    test_dimension_scores = {
        "TR": 5.0,
        "CC": 4.5,
        "LR": 4.0,
        "GRA": 4.0
    }
    
    test_overall_score = 4.4
    
    print("🧪 开始测试超详细改进建议API...")
    print(f"📝 作文题目: {test_essay_title}")
    print(f"📊 总分: {test_overall_score}")
    print(f"📈 各维度分数: {test_dimension_scores}")
    print("-" * 80)
    
    # 测试不同的分析类型
    analysis_types = ["comprehensive", "sentence", "error"]
    
    for analysis_type in analysis_types:
        print(f"\n🔍 测试分析类型: {analysis_type}")
        try:
            result = await ultra_detailed_improvement_service.generate_complete_improvement_analysis(
                essay_content=test_essay_content,
                essay_title=test_essay_title,
                dimension_scores=test_dimension_scores,
                overall_score=test_overall_score,
                target_score=7.0,
                analysis_type=analysis_type
            )
            
            if result.get("success", True):
                print(f"✅ {analysis_type} 分析成功")
                if "text" in result:
                    text_length = len(result["text"]) if isinstance(result["text"], str) else 0
                    print(f"📄 生成内容长度: {text_length} 字符")
                    if text_length > 0:
                        print(f"📖 内容预览: {result['text'][:200]}...")
                else:
                    print(f"📦 返回数据结构: {list(result.keys())}")
            else:
                print(f"❌ {analysis_type} 分析失败: {result.get('error', 'Unknown error')}")
                
        except Exception as e:
            print(f"❌ {analysis_type} 分析异常: {str(e)}")
    
    print("\n" + "=" * 80)
    print("🎉 API测试完成！")

if __name__ == "__main__":
    asyncio.run(test_improvement_api())
