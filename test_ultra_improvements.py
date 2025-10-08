#!/usr/bin/env python3
"""
超详细改进建议系统测试脚本
"""

import asyncio
import json
import sys
import os

# 添加backend目录到Python路径
sys.path.append(os.path.join(os.path.dirname(__file__), 'backend'))

from app.services.ultra_detailed_improvement_service import ultra_detailed_improvement_service

# 测试作文样本
TEST_ESSAY = {
    "title": "Some people think that universities should provide graduates with the knowledge and skills needed in the workplace. Others think that the true function of a university is to give access to knowledge for its own sake, regardless of whether the course is useful to an employer. What, in your opinion, should be the main function of a university?",
    "content": """Universities play a crucial role in shaping the future of students and society. There are different opinions about what should be the primary function of universities. Some people believe that universities should focus on providing practical knowledge and skills that are directly applicable in the workplace, while others argue that universities should prioritize academic knowledge for its own value.

I think universities should provide practical skills for workplace. In today's competitive job market, graduates need to have relevant skills to find employment. Many students spend a lot of money on their education and expect to get good jobs after graduation. If universities only teach theoretical knowledge, students may struggle to find work.

However, I also believe that academic knowledge is important. Universities have traditionally been places of learning and research. Pure academic study can lead to important discoveries and innovations that benefit society. For example, many scientific breakthroughs came from theoretical research that seemed useless at the time.

In my opinion, universities should try to balance both approaches. They should provide practical skills training while also maintaining their role as centers of academic excellence. This way, students can get jobs and society can benefit from continued research and learning.

In conclusion, I believe universities should combine practical workplace preparation with academic learning. This balanced approach will serve both students and society best.""",
    "dimension_scores": {
        "TR": 6.0,
        "CC": 5.5,
        "LR": 5.5,
        "GRA": 5.0
    },
    "overall_score": 5.5
}

async def test_comprehensive_analysis():
    """测试综合详细改进分析"""
    print("🚀 测试综合详细改进分析")
    print("="*60)
    
    try:
        result = await ultra_detailed_improvement_service.generate_complete_improvement_analysis(
            essay_content=TEST_ESSAY["content"],
            essay_title=TEST_ESSAY["title"],
            dimension_scores=TEST_ESSAY["dimension_scores"],
            overall_score=TEST_ESSAY["overall_score"],
            target_score=7.0,
            analysis_type="comprehensive"
        )
        
        if result.get("success", True):
            print("✅ 综合分析成功完成")
            
            if "text" in result:
                try:
                    parsed_result = json.loads(result["text"])
                    print(f"📊 分析结果包含 {len(parsed_result)} 个主要部分")
                    
                    if isinstance(parsed_result, dict):
                        print("🔍 主要分析部分:")
                        for key in list(parsed_result.keys())[:8]:
                            print(f"   - {key}")
                            
                except json.JSONDecodeError:
                    print("📝 分析结果为文本格式")
                    print(f"📏 结果长度: {len(result['text'])} 字符")
            
            print("✨ 综合分析完成")
            
        else:
            print(f"❌ 综合分析失败: {result.get('error', 'Unknown error')}")
            
    except Exception as e:
        print(f"❌ 综合分析出错: {str(e)}")

async def test_sentence_analysis():
    """测试逐句详细分析"""
    print("\n🔍 测试逐句详细分析")
    print("="*60)
    
    try:
        result = await ultra_detailed_improvement_service.generate_complete_improvement_analysis(
            essay_content=TEST_ESSAY["content"],
            essay_title=TEST_ESSAY["title"],
            dimension_scores=TEST_ESSAY["dimension_scores"],
            overall_score=TEST_ESSAY["overall_score"],
            analysis_type="sentence"
        )
        
        if result.get("success", True):
            print("✅ 逐句分析成功完成")
            print("✨ 逐句分析完成")
        else:
            print(f"❌ 逐句分析失败: {result.get('error', 'Unknown error')}")
            
    except Exception as e:
        print(f"❌ 逐句分析出错: {str(e)}")

async def test_error_analysis():
    """测试错误分析"""
    print("\n🐛 测试全面错误分析")
    print("="*60)
    
    try:
        result = await ultra_detailed_improvement_service.generate_complete_improvement_analysis(
            essay_content=TEST_ESSAY["content"],
            essay_title=TEST_ESSAY["title"],
            dimension_scores=TEST_ESSAY["dimension_scores"],
            overall_score=TEST_ESSAY["overall_score"],
            analysis_type="error"
        )
        
        if result.get("success", True):
            print("✅ 错误分析成功完成")
            print("✨ 错误分析完成")
        else:
            print(f"❌ 错误分析失败: {result.get('error', 'Unknown error')}")
            
    except Exception as e:
        print(f"❌ 错误分析出错: {str(e)}")

async def test_improvement_summary():
    """测试改进建议摘要"""
    print("\n📋 测试改进建议摘要")
    print("="*60)
    
    try:
        result = await ultra_detailed_improvement_service.generate_improvement_summary(
            essay_content=TEST_ESSAY["content"],
            essay_title=TEST_ESSAY["title"],
            dimension_scores=TEST_ESSAY["dimension_scores"],
            overall_score=TEST_ESSAY["overall_score"]
        )
        
        if result.get("success", True):
            print("✅ 改进建议摘要生成成功")
            summary = result.get("summary", {})
            
            print(f"📊 当前分数: {summary.get('current_score', 'N/A')}")
            print(f"🎯 改进潜力: {summary.get('improvement_potential', 'N/A')}")
            print(f"⚠️  主要问题: {', '.join(summary.get('main_issues', []))}")
            print(f"🔥 改进优先级: {', '.join(summary.get('improvement_priorities', []))}")
            
        else:
            print(f"❌ 改进建议摘要生成失败: {result.get('error', 'Unknown error')}")
            
    except Exception as e:
        print(f"❌ 改进建议摘要生成出错: {str(e)}")

def test_system_info():
    """测试系统信息"""
    print("\n📚 测试系统信息")
    print("="*60)
    
    try:
        # 测试可用分析类型
        types = ultra_detailed_improvement_service.get_available_analysis_types()
        print("✅ 可用分析类型:")
        for type_key, description in types.items():
            print(f"   - {type_key}: {description}")
        
        # 测试数据资源信息
        resources = ultra_detailed_improvement_service.get_data_resources_info()
        if "error" not in resources:
            print("\n✅ 数据资源信息:")
            available = resources.get("available_resources", {})
            for key, desc in list(available.items())[:3]:  # 显示前3个
                print(f"   - {key}: {desc}")
            if len(available) > 3:
                print(f"   - ... 还有 {len(available) - 3} 个资源")
                
    except Exception as e:
        print(f"❌ 系统信息获取出错: {str(e)}")

async def main():
    """主测试函数"""
    print("🚀 开始测试超详细改进建议系统")
    print(f"📝 测试作文: {TEST_ESSAY['title'][:50]}...")
    print(f"📊 当前分数: {TEST_ESSAY['overall_score']}")
    print(f"📈 各维度分数: {TEST_ESSAY['dimension_scores']}")
    
    # 测试系统信息
    test_system_info()
    
    # 测试改进建议摘要
    await test_improvement_summary()
    
    # 测试各种分析类型
    await test_comprehensive_analysis()
    await test_sentence_analysis()
    await test_error_analysis()
    
    print(f"\n{'='*60}")
    print("🎉 测试完成!")
    print("💡 提示: 如需测试完整分析包，请使用 analysis_type='complete'")
    print(f"{'='*60}")

if __name__ == "__main__":
    asyncio.run(main())
