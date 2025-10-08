#!/usr/bin/env python3
"""
测试评语格式化功能
"""

import asyncio
import sys
import os

# 添加项目根目录到Python路径
sys.path.append(os.path.join(os.path.dirname(__file__), 'backend'))

from app.services.comment_formatter import comment_formatter

def test_json_comment_formatting():
    """测试JSON格式评语的格式化"""
    
    print("🧪 测试JSON格式评语格式化")
    print("=" * 60)
    
    # 测试用的JSON格式评语（您提供的原始数据）
    raw_json_comment = '''
    {
        "overall_comment": "总的来说，您的作文基本完成了任务要求，清晰地表达了您对"公司和个人应该为污染清理买单"这一观点的赞同。文章结构完整，包含引言、主体段落和结论。然而，在论证深度、语言准确性和逻辑连贯性方面仍有提升空间。您的论点较为笼统，缺乏具体的案例和数据支撑，导致说服力不足。此外，文章中存在一些语法和拼写错误，影响了阅读流畅性。为了进一步提高写作水平，建议您加强论证的深度和广度，注重语言的准确性和多样性，并提升逻辑思维能力。",
        "score_breakdown": {
            "TR_analysis": "任务回应维度（Task Response）得分6.5分。您明确表达了立场，并尝试提出了多个论点来支持观点。然而，论证深度不足，缺乏具体、有力的证据支持，例如缺乏具体的污染案例或经济数据。论点较为笼统，缺乏针对性和细节。未能充分反驳可能存在的相反观点，例如政府在污染治理中的作用。",
            "CC_analysis": "连贯与衔接维度（Coherence and Cohesion）得分6.0分。文章结构基本清晰，尝试使用分段来组织论点。但衔接词使用较为机械，有时重复或缺失，影响了行文的流畅性。段落内部论证不够充分，缺乏细节支撑。指代和替换使用不灵活，存在重复表达。",
            "LR_analysis": "词汇资源维度（Lexical Resource）得分6.0分。您能够使用足够词汇完成写作任务，但词汇选择较为有限，缺乏多样性。词汇准确性存在问题，影响表达的精确性。搭配不够自然，存在生硬感。缺乏高级学术词汇的使用。",
            "GRA_analysis": "语法准确性维度（Grammatical Range and Accuracy）得分6.0分。您尝试使用复杂句式，表达了一些较为复杂的思想。但语法错误较多，影响了阅读流畅性。复杂句式使用不够准确，经常出现结构混乱或表达不清的情况。标点符号使用不规范。"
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
            "加强论证的深度和广度，提供更具体、更有说服力的证据来支持你的观点，例如引用案例、数据或研究结果。",
            "注重语言的准确性和多样性，避免重复使用简单词汇，并加强语法和拼写检查。",
            "提升逻辑思维能力，使文章的论证更加清晰、连贯，并合理运用衔接词。"
        ],
        "score_justification": "综合考虑以上各维度，您的作文表现达到Band 6的水平。虽然您能够完成任务要求，但论证深度、语言准确性和逻辑连贯性方面仍有提升空间。因此，最终评分为6.0分。",
        "band_level_description": "Band 6的作文能够回应题目要求，观点明确，但论证不够充分，语言表达不够准确，逻辑连贯性较弱。文章可能存在一些不相关、不恰当或不准确的信息。",
        "next_level_requirements": "要达到Band 7，您需要加强论证的深度和广度，提供更具体、更有说服力的证据来支持你的观点。同时，需要提高语言的准确性和多样性，并提升逻辑思维能力，使文章的论证更加清晰、连贯。",
        "official_standards_alignment": "您的作文符合Band 6的官方评分标准，即"回应了问题的主要部分，提出了一个切题的观点，多个主要论点与问题相关，但某些论点未能充分进行论证或不甚清晰；同时，有些支撑论点和证据不太相关或不充分。""
    }
    '''
    
    print("📝 原始JSON格式评语:")
    print("-" * 40)
    print(raw_json_comment[:200] + "..." if len(raw_json_comment) > 200 else raw_json_comment)
    print()
    
    # 格式化评语
    result = comment_formatter.parse_and_format_comment(raw_json_comment)
    
    print("✨ 格式化后的评语:")
    print("-" * 40)
    print(result.get("formatted_comment", "格式化失败"))
    print()
    
    print("📊 格式化结果统计:")
    print(f"- 是否成功格式化: {result.get('is_formatted', False)}")
    print(f"- 原始格式: {result.get('original_format', 'unknown')}")
    print(f"- 包含章节数: {len(result.get('sections', {}))}")
    print(f"- 原始长度: {len(raw_json_comment)} 字符")
    print(f"- 格式化后长度: {len(result.get('formatted_comment', ''))} 字符")
    
    if result.get('sections'):
        print("\n📋 解析出的章节:")
        for section_name, section_content in result['sections'].items():
            if section_content:
                content_preview = str(section_content)[:50] + "..." if len(str(section_content)) > 50 else str(section_content)
                print(f"  - {section_name}: {content_preview}")

def test_malformed_json():
    """测试格式错误的JSON"""
    
    print("\n🔧 测试格式错误的JSON处理")
    print("=" * 60)
    
    # 测试各种格式错误的情况
    test_cases = [
        # 缺少引号
        '{ overall_comment: "测试评语", key_strengths: ["优点1"] }',
        
        # 包含markdown标记
        '```json\n{ "overall_comment": "测试评语" }\n```',
        
        # 只有部分JSON
        '这是一些文本 { "overall_comment": "测试评语" } 还有更多文本',
        
        # 纯文本
        '这是一个纯文本评语，没有JSON格式。',
        
        # 空字符串
        '',
    ]
    
    for i, test_case in enumerate(test_cases, 1):
        print(f"\n测试用例 {i}:")
        print(f"输入: {test_case[:50]}{'...' if len(test_case) > 50 else ''}")
        
        result = comment_formatter.parse_and_format_comment(test_case)
        
        print(f"结果: {'✅ 成功处理' if result.get('formatted_comment') else '❌ 处理失败'}")
        print(f"格式化: {result.get('is_formatted', False)}")
        
        if result.get('error'):
            print(f"错误: {result['error']}")

def test_improvement_suggestions():
    """测试改进建议格式化"""
    
    print("\n📈 测试改进建议格式化")
    print("=" * 60)
    
    # 测试改进建议
    suggestions = """
    加强论证的深度和广度，使用具体的例子、数据或案例来支持你的观点。
    提高语言的准确性和流畅性，注意语法、拼写和词汇的运用。
    加强语法和拼写检查，减少错误。
    学习并灵活运用更多衔接词，使文章更流畅。
    扩大词汇量，学习更多同义词替换，避免重复使用。
    """
    
    print("📝 原始改进建议:")
    print(suggestions)
    
    result = comment_formatter.format_improvement_suggestions(suggestions)
    
    print("✨ 格式化后的改进建议:")
    print(result.get("formatted_suggestions", "格式化失败"))
    
    print(f"\n📊 建议条数: {len(result.get('suggestions_list', []))}")

def main():
    """主测试函数"""
    
    print("🚀 评语格式化功能测试")
    print("=" * 80)
    
    try:
        # 测试JSON格式评语
        test_json_comment_formatting()
        
        # 测试错误格式处理
        test_malformed_json()
        
        # 测试改进建议格式化
        test_improvement_suggestions()
        
        print("\n🎉 所有测试完成!")
        print("💡 提示: 您可以通过API端点 /api/v1/comment-formatter/test-format 进行在线测试")
        
    except Exception as e:
        print(f"❌ 测试过程中出现错误: {str(e)}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    main()
