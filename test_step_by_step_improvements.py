#!/usr/bin/env python3
"""
测试分步骤改进建议API
"""

import asyncio
import json
import sys
import os

# 添加backend目录到Python路径
sys.path.append(os.path.join(os.path.dirname(__file__), 'backend'))

from app.services.step_by_step_improvement_service import step_by_step_improvement_service

async def test_step_by_step_improvements():
    """测试分步骤改进建议API"""
    
    # 测试数据 - 使用较短的作文避免token过多
    test_essay_content = """
    Some people think companies should pay to clean pollution. I agree with this opinion.

    First, if nobody pays, the environment will be damaged. Second, if government pays, it is not efficient. Third, if companies pay, they will reduce pollution.

    In conclusion, companies should pay for pollution cleanup.
    """
    
    test_essay_title = "Should companies pay to clean pollution?"
    
    test_dimension_scores = {
        "TR": 5.0,
        "CC": 4.5,
        "LR": 4.0,
        "GRA": 4.0
    }
    
    test_overall_score = 4.4
    
    print("🧪 开始测试分步骤改进建议API...")
    print(f"📝 作文题目: {test_essay_title}")
    print(f"📊 总分: {test_overall_score}")
    print(f"📈 各维度分数: {test_dimension_scores}")
    print(f"📄 作文长度: {len(test_essay_content)} 字符")
    print("-" * 80)
    
    # 估算token数量
    estimated_tokens = step_by_step_improvement_service.estimate_tokens(test_essay_content + test_essay_title)
    print(f"🔢 估算输入tokens: {estimated_tokens}")
    print()
    
    # 测试单个分析类型
    analysis_types = ["comprehensive", "sentence", "error"]
    
    for analysis_type in analysis_types:
        print(f"\n🔍 测试分析类型: {analysis_type}")
        try:
            if analysis_type == "comprehensive":
                result = await step_by_step_improvement_service.generate_comprehensive_analysis(
                    test_essay_content, test_essay_title, test_dimension_scores, test_overall_score
                )
            elif analysis_type == "sentence":
                result = await step_by_step_improvement_service.generate_sentence_analysis(
                    test_essay_content, test_essay_title, test_dimension_scores
                )
            elif analysis_type == "error":
                result = await step_by_step_improvement_service.generate_error_analysis(
                    test_essay_content, test_dimension_scores
                )
            
            if result.get("success", False):
                print(f"✅ {analysis_type} 分析成功")
                text_length = len(result.get("text", ""))
                tokens_used = result.get("tokens_used", 0)
                print(f"📄 生成内容长度: {text_length} 字符")
                print(f"🔢 使用tokens: {tokens_used}")
                if text_length > 0:
                    preview = result["text"][:200].replace('\n', ' ')
                    print(f"📖 内容预览: {preview}...")
            else:
                print(f"❌ {analysis_type} 分析失败: {result.get('error', 'Unknown error')}")
                
        except Exception as e:
            print(f"❌ {analysis_type} 分析异常: {str(e)}")
    
    print("\n" + "=" * 80)
    print("🚀 测试完整的分步骤生成...")
    
    try:
        # 测试完整的分步骤生成（只测试前3种类型避免太长）
        result = await step_by_step_improvement_service.generate_step_by_step_improvements(
            test_essay_content, 
            test_essay_title, 
            test_dimension_scores, 
            test_overall_score,
            target_score=7.0,
            analysis_types=["comprehensive", "sentence", "error"]
        )
        
        if result.get("success", False):
            print("✅ 分步骤生成成功")
            data = result.get("data", {})
            summary = data.get("generation_summary", {})
            
            print(f"📊 生成摘要:")
            print(f"   - 总步骤: {summary.get('total_steps', 0)}")
            print(f"   - 成功步骤: {summary.get('completed_steps', 0)}")
            print(f"   - 失败步骤: {summary.get('failed_steps', 0)}")
            print(f"   - 成功率: {summary.get('success_rate', 0) * 100:.1f}%")
            print(f"   - 总tokens: {summary.get('total_tokens_used', 0)}")
            
            # 显示各个分析结果的状态
            analysis_results = data.get("analysis_results", {})
            for analysis_type, analysis_result in analysis_results.items():
                status = "✅" if analysis_result.get("success", False) else "❌"
                print(f"   {status} {analysis_type}: {len(analysis_result.get('text', ''))} 字符")
        else:
            print(f"❌ 分步骤生成失败: {result.get('error', 'Unknown error')}")
            
    except Exception as e:
        print(f"❌ 分步骤生成异常: {str(e)}")
    
    print("\n" + "=" * 80)
    print("🎉 测试完成！")

if __name__ == "__main__":
    asyncio.run(test_step_by_step_improvements())
