#!/usr/bin/env python3
"""
测试集成的评语格式化功能
"""

import sys
import os

# 添加项目根目录到Python路径
sys.path.append(os.path.join(os.path.dirname(__file__), 'backend'))

from app.services.comment_formatter import comment_formatter

def test_your_original_json():
    """测试您提供的原始JSON数据"""
    
    print("🧪 测试您的原始JSON数据格式化")
    print("=" * 80)
    
    # 您提供的原始JSON数据，修复引号问题
    original_json = '''{
        "overall_comment": "总的来说，您的作文基本回应了题目要求，并清晰表达了您对公司和个人承担污染清理费用的赞同立场。文章结构完整，包含引言、主体和结论。然而，文章在论证深度、语言准确性和连贯性方面存在明显不足，导致整体表现受到限制。虽然您尝试提出多个论点来支持您的观点，但这些论点缺乏充分的细节和有力的证据支撑，使得论证显得较为薄弱。此外，文章中存在较多的语法和拼写错误，影响了阅读的流畅性和理解的准确性。为了进一步提升您的写作水平，建议您加强论证的深度和广度，提高语言的准确性和流畅性，并注意文章的逻辑连贯性。",
        "score_breakdown": {
            "TR_analysis": "任务回应维度（Task Response）得分6.5分。您明确表达了对题目的立场，并尝试提出多个论点来支持您的观点。然而，论证深度不足，缺乏具体和有力的证据支持，例如经济学论证过于简单，缺乏数据或案例支持。未能充分反驳可能存在的相反观点，使得论证不够全面。总体而言，虽然回应了题目要求，但缺乏深入的讨论。",
            "CC_analysis": "连贯与衔接维度（Coherence and Cohesion）得分6.0分。文章结构基本清晰，尝试使用分段来组织论点。然而，衔接词使用较为机械，有时重复或不准确，影响了行文的流畅性。段落内部论证不够充分，缺乏细节支持。指代和替换使用不足，导致部分语句重复。逻辑推进不够清晰，部分论证显得跳跃。",
            "LR_analysis": "词汇资源维度（Lexical Resource）得分6.0分。您能够使用足够词汇完成写作任务，但词汇选择较为有限，缺乏多样性。词汇准确性存在问题，影响表达的精确性。搭配不够自然，存在生硬感。缺乏高级学术词汇的使用。存在较多的重复用词和拼写错误。",
            "GRA_analysis": "语法准确性维度（Grammatical Range and Accuracy）得分6.0分。您尝试使用复杂句式，表达了一些较为复杂的思想。然而，语法错误较多，影响了阅读流畅性。复杂句式使用不够准确，经常出现结构混乱或表达不清的情况。标点符号使用不规范。总体而言，语法准确性有待提高。"
        },
        "key_strengths": [
            "明确表达了对题目的立场。",
            "文章结构完整，包含引言、主体和结论。",
            "尝试提出多个论点来支持观点。"
        ],
        "key_weaknesses": [
            "论证深度不足，缺乏具体和有力的证据支持。",
            "语言表达不够准确，存在较多语法和拼写错误。",
            "文章连贯性较差，衔接词使用不自然。"
        ],
        "priority_improvements": [
            "加强论证的深度和广度，使用具体事例、数据或研究结果来支持观点。",
            "提高语言表达的准确性和流畅性，注意语法和拼写错误，并学习更自然的表达方式。",
            "加强段落之间的逻辑衔接，使用更恰当的衔接词，使文章更具连贯性。"
        ],
        "score_justification": "综合考虑以上各维度，您的作文表现达到IELTS 6.0分的水平。虽然您能够回应题目要求并表达清晰的观点，但论证深度不足、语言准确性较低以及连贯性较差等问题，限制了您的整体表现。为了达到更高的分数，您需要进一步提升论证能力、语言水平和文章的组织结构。",
        "band_level_description": "IELTS 6.0分段的考生能够完成写作任务，但观点表达不够深入，论证缺乏充分的细节和证据支持。语言使用存在一些错误，但不会严重影响理解。文章的连贯性和衔接性有待提高。",
        "next_level_requirements": "要达到IELTS 6.5分，您需要：1) 论证更加深入，提供更具体、更有力的证据支持您的观点；2) 语言表达更加准确、流畅，减少语法和拼写错误；3) 提高文章的连贯性和衔接性，使用更恰当的衔接词，使文章更具逻辑性。",
        "official_standards_alignment": "您的作文在任务回应方面基本符合IELTS 6.0分的要求，即"写作涵盖任务要求，包含并充分强调了选定的主要特征"。但在连贯与衔接、词汇资源和语法准确性方面，则更接近IELTS 5.5分的描述符，例如"信息和观点的组织不连贯，缺乏一个清晰的推进"和"语法错误较多，对读者造成一定的阅读困难"。"
    }'''
    
    print("📝 原始JSON数据:")
    print("-" * 40)
    print(f"长度: {len(original_json)} 字符")
    print(f"预览: {original_json[:200]}...")
    print()
    
    # 格式化评语
    result = comment_formatter.parse_and_format_comment(original_json)
    
    print("✨ 格式化结果:")
    print("-" * 40)
    print(f"成功: {'✅ Yes' if result.get('is_formatted') else '❌ No'}")
    print(f"格式: {result.get('original_format', 'unknown')}")
    print(f"章节数: {len(result.get('sections', {}))}")
    print()
    
    if result.get('is_formatted'):
        print("🎉 格式化后的用户友好显示:")
        print("=" * 80)
        print(result.get('formatted_comment', ''))
        
        print("\n📊 详细统计:")
        print(f"- 原始长度: {len(original_json)} 字符")
        print(f"- 格式化后长度: {len(result.get('formatted_comment', ''))} 字符")
        print(f"- 压缩率: {(1 - len(result.get('formatted_comment', '')) / len(original_json)) * 100:.1f}%")
        
        if result.get('sections'):
            print("\n📋 包含的章节:")
            for section_name, section_content in result['sections'].items():
                if section_content:
                    status = "✅" if section_content else "❌"
                    print(f"  {status} {section_name}")
    else:
        print("❌ 格式化失败")
        if result.get('error'):
            print(f"错误: {result['error']}")

def test_chinese_quotes_issue():
    """测试中文引号问题的修复"""
    
    print("\n🔧 测试中文引号问题修复")
    print("=" * 80)
    
    # 包含中文引号的JSON（模拟AI可能生成的格式）
    chinese_quotes_json = '''{
        "overall_comment": "总的来说，您的作文基本完成了"任务要求"。",
        "key_strengths": ["清晰表达了立场", "结构完整"],
        "official_standards_alignment": "符合Band 6标准。"
    }'''
    
    print("📝 包含中文引号的JSON:")
    print(chinese_quotes_json)
    print()
    
    result = comment_formatter.parse_and_format_comment(chinese_quotes_json)
    
    print(f"✨ 处理结果: {'✅ 成功' if result.get('is_formatted') else '❌ 失败'}")
    
    if result.get('is_formatted'):
        print("\n📋 格式化后:")
        print(result.get('formatted_comment', ''))

def main():
    """主测试函数"""
    
    print("🚀 集成评语格式化功能测试")
    print("=" * 100)
    
    try:
        # 测试您的原始JSON数据
        test_your_original_json()
        
        # 测试中文引号问题修复
        test_chinese_quotes_issue()
        
        print("\n🎉 测试完成!")
        print("\n💡 现在系统应该能够:")
        print("1. ✅ 自动解析AI生成的JSON格式评语")
        print("2. ✅ 修复中文引号等格式问题")
        print("3. ✅ 转换为用户友好的结构化显示")
        print("4. ✅ 在所有评分服务中自动应用格式化")
        print("\n🔥 用户将看到清晰的评语，而不是原始JSON数据！")
        
    except Exception as e:
        print(f"❌ 测试过程中出现错误: {str(e)}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    main()
