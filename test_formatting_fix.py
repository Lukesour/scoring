#!/usr/bin/env python3
"""
测试修复后的格式化效果
"""

import sys
import os

# 添加项目根目录到Python路径
sys.path.append(os.path.join(os.path.dirname(__file__), 'backend'))

from app.services.comment_formatter import comment_formatter

def test_formatting_with_proper_spacing():
    """测试修复后的格式化，确保有正确的换行和间距"""
    
    print("🧪 测试修复后的格式化效果")
    print("=" * 80)
    
    # 测试数据 - 简化版本
    test_json = '''{
        "overall_comment": "总的来说，您的作文基本完成了任务要求，清晰地表达了您对公司和个人应该为污染治理付费这一观点的赞同。文章结构完整，包含引言、主体段和结论，并尝试从效率、环境保护和责任义务三个方面进行论证。",
        "score_breakdown": {
            "TR_analysis": "任务回应维度得分6.5分。文章明确表达了立场，并尝试提出多个理由支持观点。然而，论证深度不足，缺乏具体的例子和数据支撑。",
            "CC_analysis": "连贯与衔接维度得分6.0分。文章结构基本清晰，尝试使用分段来组织论点。然而，逻辑不够清晰，论证过程较为简单。",
            "LR_analysis": "词汇资源维度得分6.0分。文章能够使用足够词汇完成写作任务，但词汇选择较为有限，缺乏多样性。",
            "GRA_analysis": "语法准确性维度得分6.0分。文章尝试使用复杂句式，表达了一些较为复杂的思想。然而，语法错误较多。"
        },
        "key_strengths": [
            "清晰表达了对题目的立场。",
            "文章结构完整，包含引言、主体段和结论。",
            "尝试从多个角度论证观点。"
        ],
        "key_weaknesses": [
            "论证深度不足，缺乏具体例子和数据支撑。",
            "语言表达不够准确流畅，存在较多语法和拼写错误。",
            "连贯性有待提高，段落之间的过渡不够自然。"
        ],
        "priority_improvements": [
            "加强论证的深度和广度，使用具体的例子、数据或案例来支持你的观点。",
            "提高语言表达的准确性和流畅性，注意语法和拼写的正确性。",
            "加强段落之间的逻辑联系，使用恰当的衔接词和过渡句。"
        ],
        "score_justification": "综合考虑以上各维度，您的作文达到了Band 6.0的水平。虽然文章能够清晰表达观点并进行一定的论证，但论证深度、语言准确性和连贯性方面存在明显不足。",
        "band_level_description": "Band 6.0的作文能够回应题目要求，并表达清晰的观点。文章的论证基本充分，但可能存在一些不足之处。",
        "next_level_requirements": "要达到Band 6.5，您需要加强论证的深度和广度，提供更充分的证据来支持您的观点。",
        "official_standards_alignment": "该评分与IELTS官方评分标准相符。Band 6.0的作文在任务回应、连贯与衔接、词汇资源和语法准确性四个维度均达到相应的要求。"
    }'''
    
    print("📝 输入JSON数据:")
    print(f"长度: {len(test_json)} 字符")
    print()
    
    # 格式化评语
    result = comment_formatter.parse_and_format_comment(test_json)
    
    print("✨ 格式化结果:")
    print(f"成功: {'✅ Yes' if result.get('is_formatted') else '❌ No'}")
    print(f"格式: {result.get('original_format', 'unknown')}")
    print()
    
    if result.get('is_formatted'):
        formatted_text = result.get('formatted_comment', '')
        
        print("🎯 格式化后的显示效果:")
        print("=" * 80)
        print(formatted_text)
        print("=" * 80)
        
        # 检查格式化质量
        print("\n📊 格式化质量检查:")
        
        # 检查标题是否正确分离
        title_count = formatted_text.count('##')
        print(f"- 主标题数量: {title_count}")
        
        subtitle_count = formatted_text.count('###')
        print(f"- 子标题数量: {subtitle_count}")
        
        # 检查换行符
        double_newlines = formatted_text.count('\n\n')
        print(f"- 段落分隔符数量: {double_newlines}")
        
        # 检查列表项
        list_items = formatted_text.count('- ')
        numbered_items = len([line for line in formatted_text.split('\n') if line.strip() and line.strip()[0].isdigit() and '. ' in line])
        print(f"- 列表项数量: {list_items}")
        print(f"- 编号项数量: {numbered_items}")
        
        # 检查是否有堆叠问题
        has_stacking = '##' in formatted_text.replace('\n##', '').replace('## ', '')
        print(f"- 是否存在标题堆叠: {'❌ Yes' if has_stacking else '✅ No'}")
        
        print(f"\n📏 文本统计:")
        print(f"- 原始长度: {len(test_json)} 字符")
        print(f"- 格式化后长度: {len(formatted_text)} 字符")
        print(f"- 行数: {len(formatted_text.split(chr(10)))}")
        
        # 显示前几行来检查格式
        print(f"\n🔍 前10行预览:")
        lines = formatted_text.split('\n')
        for i, line in enumerate(lines[:10], 1):
            print(f"{i:2d}: {repr(line)}")
        
    else:
        print("❌ 格式化失败")
        if result.get('error'):
            print(f"错误: {result['error']}")

def main():
    """主测试函数"""
    
    print("🚀 格式化修复测试")
    print("=" * 100)
    
    try:
        test_formatting_with_proper_spacing()
        
        print("\n🎉 测试完成!")
        print("\n💡 修复要点:")
        print("1. ✅ 在每个标题后添加换行符")
        print("2. ✅ 在每个段落后添加双换行符")
        print("3. ✅ 在列表项后添加换行符")
        print("4. ✅ 使用直接连接而不是join")
        
    except Exception as e:
        print(f"❌ 测试过程中出现错误: {str(e)}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    main()
