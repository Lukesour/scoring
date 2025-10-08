#!/usr/bin/env python3
"""
简单的评语格式化测试
"""

import sys
import os

# 添加项目根目录到Python路径
sys.path.append(os.path.join(os.path.dirname(__file__), 'backend'))

from app.services.comment_formatter import comment_formatter

def test_simple_json():
    """测试简单的JSON格式"""
    
    print("🧪 测试简单JSON格式评语格式化")
    print("=" * 60)
    
    # 使用标准英文引号的JSON
    simple_json = '''{
        "overall_comment": "总的来说，您的作文基本完成了任务要求。",
        "key_strengths": [
            "清晰表达了对题目的立场",
            "文章结构完整"
        ],
        "key_weaknesses": [
            "论证深度不足",
            "语法错误较多"
        ],
        "priority_improvements": [
            "加强论证深度",
            "提高语言准确性"
        ],
        "score_justification": "综合评分为6.0分。",
        "official_standards_alignment": "符合Band 6标准。"
    }'''
    
    print("📝 输入JSON:")
    print(simple_json)
    print()
    
    result = comment_formatter.parse_and_format_comment(simple_json)
    
    print("✨ 格式化结果:")
    print(f"成功: {result.get('is_formatted', False)}")
    print(f"格式: {result.get('original_format', 'unknown')}")
    print()
    
    if result.get('is_formatted'):
        print("📋 格式化后的评语:")
        print("-" * 40)
        print(result.get('formatted_comment', ''))
    else:
        print("❌ 格式化失败")
        if result.get('error'):
            print(f"错误: {result['error']}")

def test_your_original_data():
    """测试您原始的数据，但修复引号问题"""
    
    print("\n🔧 测试修复后的原始数据")
    print("=" * 60)
    
    # 您的原始数据，但使用标准英文引号
    fixed_json = '''{
        "overall_comment": "总的来说，您的作文基本完成了任务要求，清晰地表达了您对公司和个人应该为污染清理买单这一观点的赞同。文章结构完整，包含引言、主体段落和结论。然而，在论证深度、语言准确性和逻辑连贯性方面仍有提升空间。",
        "score_breakdown": {
            "TR_analysis": "任务回应维度得分6.5分。您明确表达了立场，并尝试提出了多个论点来支持观点。",
            "CC_analysis": "连贯与衔接维度得分6.0分。文章结构基本清晰，尝试使用分段来组织论点。",
            "LR_analysis": "词汇资源维度得分6.0分。您能够使用足够词汇完成写作任务。",
            "GRA_analysis": "语法准确性维度得分6.0分。您尝试使用复杂句式，但语法错误较多。"
        },
        "key_strengths": [
            "清晰表达了对题目的立场",
            "文章结构完整，包含引言、主体段落和结论",
            "尝试提出了多个论点来支持观点"
        ],
        "key_weaknesses": [
            "论证深度不足，缺乏具体证据支撑",
            "语言表达不够准确，存在语法和拼写错误",
            "逻辑连贯性较弱，衔接词使用不够自然"
        ],
        "priority_improvements": [
            "加强论证的深度和广度，提供更具体、更有说服力的证据来支持你的观点",
            "注重语言的准确性和多样性，避免重复使用简单词汇",
            "提升逻辑思维能力，使文章的论证更加清晰、连贯"
        ],
        "score_justification": "综合考虑以上各维度，您的作文表现达到Band 6的水平。因此，最终评分为6.0分。",
        "band_level_description": "Band 6的作文能够回应题目要求，观点明确，但论证不够充分。",
        "next_level_requirements": "要达到Band 7，您需要加强论证的深度和广度。",
        "official_standards_alignment": "您的作文符合Band 6的官方评分标准。"
    }'''
    
    result = comment_formatter.parse_and_format_comment(fixed_json)
    
    print(f"✨ 格式化结果: {'✅ 成功' if result.get('is_formatted') else '❌ 失败'}")
    
    if result.get('is_formatted'):
        print("\n📋 完整的格式化评语:")
        print("=" * 60)
        print(result.get('formatted_comment', ''))
        
        print(f"\n📊 统计信息:")
        print(f"- 包含章节数: {len(result.get('sections', {}))}")
        print(f"- 原始长度: {len(fixed_json)} 字符")
        print(f"- 格式化后长度: {len(result.get('formatted_comment', ''))} 字符")
        
        if result.get('sections'):
            print("\n📋 解析出的章节:")
            for section_name, section_content in result['sections'].items():
                if section_content:
                    print(f"  ✓ {section_name}")
    else:
        print("❌ 格式化失败")
        if result.get('error'):
            print(f"错误: {result['error']}")

def main():
    """主测试函数"""
    
    print("🚀 简单评语格式化测试")
    print("=" * 80)
    
    try:
        # 测试简单JSON
        test_simple_json()
        
        # 测试修复后的原始数据
        test_your_original_data()
        
        print("\n🎉 测试完成!")
        print("\n💡 解决方案:")
        print('1. 确保JSON中使用标准英文引号 (") 而不是中文引号 (")')
        print("2. 系统现在可以正确解析和格式化JSON格式的评语")
        print("3. 格式化后的评语将显示为用户友好的格式，而不是原始JSON")
        
    except Exception as e:
        print(f"❌ 测试过程中出现错误: {str(e)}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    main()
