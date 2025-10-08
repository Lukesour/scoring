#!/usr/bin/env python3
"""
直接解决方案 - 处理您的原始JSON数据
"""

import sys
import os

# 添加项目根目录到Python路径
sys.path.append(os.path.join(os.path.dirname(__file__), 'backend'))

def format_comment_directly(raw_json_text):
    """直接格式化评语，不依赖JSON解析"""
    
    # 既然JSON解析有问题，我们直接用字符串处理
    # 提取各个部分的内容
    
    formatted_parts = []
    
    # 提取总体评语
    if '"overall_comment":' in raw_json_text:
        start = raw_json_text.find('"overall_comment":') + len('"overall_comment":')
        # 找到下一个字段的开始
        end = raw_json_text.find('", "', start)
        if end == -1:
            end = raw_json_text.find('",', start)
        
        if end != -1:
            comment_text = raw_json_text[start:end].strip().strip('"').strip()
            formatted_parts.append("## 📋 总体评语\n")
            formatted_parts.append(comment_text)
            formatted_parts.append("\n")
    
    # 提取各维度分析
    if '"score_breakdown":' in raw_json_text:
        formatted_parts.append("## 📊 各维度详细分析\n")
        
        # TR分析
        if '"TR_analysis":' in raw_json_text:
            start = raw_json_text.find('"TR_analysis":') + len('"TR_analysis":')
            end = raw_json_text.find('",', start)
            if end != -1:
                tr_text = raw_json_text[start:end].strip().strip('"').strip()
                formatted_parts.append("### 📝 任务回应（Task Response）")
                formatted_parts.append(tr_text)
                formatted_parts.append("\n")
        
        # CC分析
        if '"CC_analysis":' in raw_json_text:
            start = raw_json_text.find('"CC_analysis":') + len('"CC_analysis":')
            end = raw_json_text.find('",', start)
            if end != -1:
                cc_text = raw_json_text[start:end].strip().strip('"').strip()
                formatted_parts.append("### 🔗 连贯与衔接（Coherence and Cohesion）")
                formatted_parts.append(cc_text)
                formatted_parts.append("\n")
        
        # LR分析
        if '"LR_analysis":' in raw_json_text:
            start = raw_json_text.find('"LR_analysis":') + len('"LR_analysis":')
            end = raw_json_text.find('",', start)
            if end != -1:
                lr_text = raw_json_text[start:end].strip().strip('"').strip()
                formatted_parts.append("### 📚 词汇资源（Lexical Resource）")
                formatted_parts.append(lr_text)
                formatted_parts.append("\n")
        
        # GRA分析
        if '"GRA_analysis":' in raw_json_text:
            start = raw_json_text.find('"GRA_analysis":') + len('"GRA_analysis":')
            end = raw_json_text.find('"', start + 1)  # 找到结束引号
            if end != -1:
                gra_text = raw_json_text[start:end].strip().strip('"').strip()
                formatted_parts.append("### ✏️ 语法准确性（Grammatical Range and Accuracy）")
                formatted_parts.append(gra_text)
                formatted_parts.append("\n")
    
    # 提取主要优点
    if '"key_strengths":' in raw_json_text:
        formatted_parts.append("## ✅ 主要优点\n")
        
        # 简单提取数组内容
        start = raw_json_text.find('"key_strengths":') + len('"key_strengths":')
        start = raw_json_text.find('[', start) + 1
        end = raw_json_text.find(']', start)
        
        if end != -1:
            strengths_text = raw_json_text[start:end]
            # 简单分割
            strengths = [s.strip().strip('"').strip() for s in strengths_text.split('",') if s.strip()]
            for strength in strengths:
                if strength:
                    # 清理最后的引号
                    strength = strength.rstrip('"').rstrip(',').strip()
                    formatted_parts.append(f"- {strength}")
            formatted_parts.append("\n")
    
    # 提取主要不足
    if '"key_weaknesses":' in raw_json_text:
        formatted_parts.append("## ⚠️ 主要不足\n")
        
        start = raw_json_text.find('"key_weaknesses":') + len('"key_weaknesses":')
        start = raw_json_text.find('[', start) + 1
        end = raw_json_text.find(']', start)
        
        if end != -1:
            weaknesses_text = raw_json_text[start:end]
            weaknesses = [w.strip().strip('"').strip() for w in weaknesses_text.split('",') if w.strip()]
            for weakness in weaknesses:
                if weakness:
                    weakness = weakness.rstrip('"').rstrip(',').strip()
                    formatted_parts.append(f"- {weakness}")
            formatted_parts.append("\n")
    
    # 提取改进建议
    if '"priority_improvements":' in raw_json_text:
        formatted_parts.append("## 🎯 优先改进建议\n")
        
        start = raw_json_text.find('"priority_improvements":') + len('"priority_improvements":')
        start = raw_json_text.find('[', start) + 1
        end = raw_json_text.find(']', start)
        
        if end != -1:
            improvements_text = raw_json_text[start:end]
            improvements = [i.strip().strip('"').strip() for i in improvements_text.split('",') if i.strip()]
            for i, improvement in enumerate(improvements, 1):
                if improvement:
                    improvement = improvement.rstrip('"').rstrip(',').strip()
                    formatted_parts.append(f"{i}. {improvement}")
            formatted_parts.append("\n")
    
    # 提取评分说明
    if '"score_justification":' in raw_json_text:
        start = raw_json_text.find('"score_justification":') + len('"score_justification":')
        end = raw_json_text.find('",', start)
        if end == -1:
            end = raw_json_text.find('"', start + 1)
        
        if end != -1:
            justification_text = raw_json_text[start:end].strip().strip('"').strip()
            formatted_parts.append("## 📈 评分说明\n")
            formatted_parts.append(justification_text)
            formatted_parts.append("\n")
    
    # 提取分数段描述
    if '"band_level_description":' in raw_json_text:
        start = raw_json_text.find('"band_level_description":') + len('"band_level_description":')
        end = raw_json_text.find('",', start)
        if end == -1:
            end = raw_json_text.find('"', start + 1)
        
        if end != -1:
            band_text = raw_json_text[start:end].strip().strip('"').strip()
            formatted_parts.append("## 🎖️ 分数段描述\n")
            formatted_parts.append(band_text)
            formatted_parts.append("\n")
    
    # 提取下一级别要求
    if '"next_level_requirements":' in raw_json_text:
        start = raw_json_text.find('"next_level_requirements":') + len('"next_level_requirements":')
        end = raw_json_text.find('",', start)
        if end == -1:
            end = raw_json_text.find('"', start + 1)
        
        if end != -1:
            next_level_text = raw_json_text[start:end].strip().strip('"').strip()
            formatted_parts.append("## 🚀 达到下一级别的要求\n")
            formatted_parts.append(next_level_text)
            formatted_parts.append("\n")
    
    # 提取官方标准对照
    if '"official_standards_alignment":' in raw_json_text:
        start = raw_json_text.find('"official_standards_alignment":') + len('"official_standards_alignment":')
        # 找到最后一个引号
        end = raw_json_text.rfind('"')
        
        if end != -1 and end > start:
            alignment_text = raw_json_text[start:end].strip().strip('"').strip()
            formatted_parts.append("## 📋 官方标准对照\n")
            formatted_parts.append(alignment_text)
            formatted_parts.append("\n")
    
    return "\n".join(formatted_parts).strip()

def test_direct_solution():
    """测试直接解决方案"""
    
    # 您的原始数据
    raw_data = '''{ "overall_comment": "总的来说，您的作文基本回应了题目要求，并清晰表达了您对公司和个人承担污染清理费用的赞同立场。文章结构完整，包含引言、主体和结论。然而，文章在论证深度、语言准确性和连贯性方面存在明显不足，导致整体表现受到限制。虽然您尝试提出多个论点来支持您的观点，但这些论点缺乏充分的细节和有力的证据支撑，使得论证显得较为薄弱。此外，文章中存在较多的语法和拼写错误，影响了阅读的流畅性和理解的准确性。为了进一步提升您的写作水平，建议您加强论证的深度和广度，提高语言的准确性和流畅性，并注意文章的逻辑连贯性。", "score_breakdown": { "TR_analysis": "任务回应维度（Task Response）得分6.5分。您明确表达了对题目的立场，并尝试提出多个论点来支持您的观点。然而，论证深度不足，缺乏具体和有力的证据支持，例如经济学论证过于简单，缺乏数据或案例支持。未能充分反驳可能存在的相反观点，使得论证不够全面。总体而言，虽然回应了题目要求，但缺乏深入的讨论。", "CC_analysis": "连贯与衔接维度（Coherence and Cohesion）得分6.0分。文章结构基本清晰，尝试使用分段来组织论点。然而，衔接词使用较为机械，有时重复或不准确，影响了行文的流畅性。段落内部论证不够充分，缺乏细节支持。指代和替换使用不足，导致部分语句重复。逻辑推进不够清晰，部分论证显得跳跃。", "LR_analysis": "词汇资源维度（Lexical Resource）得分6.0分。您能够使用足够词汇完成写作任务，但词汇选择较为有限，缺乏多样性。词汇准确性存在问题，影响表达的精确性。搭配不够自然，存在生硬感。缺乏高级学术词汇的使用。存在较多的重复用词和拼写错误。", "GRA_analysis": "语法准确性维度（Grammatical Range and Accuracy）得分6.0分。您尝试使用复杂句式，表达了一些较为复杂的思想。然而，语法错误较多，影响了阅读流畅性。复杂句式使用不够准确，经常出现结构混乱或表达不清的情况。标点符号使用不规范。总体而言，语法准确性有待提高。" }, "key_strengths": [ "明确表达了对题目的立场。", "文章结构完整，包含引言、主体和结论。", "尝试提出多个论点来支持观点。" ], "key_weaknesses": [ "论证深度不足，缺乏具体和有力的证据支持。", "语言表达不够准确，存在较多语法和拼写错误。", "文章连贯性较差，衔接词使用不自然。" ], "priority_improvements": [ "加强论证的深度和广度，使用具体事例、数据或研究结果来支持观点。", "提高语言表达的准确性和流畅性，注意语法和拼写错误，并学习更自然的表达方式。", "加强段落之间的逻辑衔接，使用更恰当的衔接词，使文章更具连贯性。" ], "score_justification": "综合考虑以上各维度，您的作文表现达到IELTS 6.0分的水平。虽然您能够回应题目要求并表达清晰的观点，但论证深度不足、语言准确性较低以及连贯性较差等问题，限制了您的整体表现。为了达到更高的分数，您需要进一步提升论证能力、语言水平和文章的组织结构。", "band_level_description": "IELTS 6.0分段的考生能够完成写作任务，但观点表达不够深入，论证缺乏充分的细节和证据支持。语言使用存在一些错误，但不会严重影响理解。文章的连贯性和衔接性有待提高。", "next_level_requirements": "要达到IELTS 6.5分，您需要：1) 论证更加深入，提供更具体、更有力的证据支持您的观点；2) 语言表达更加准确、流畅，减少语法和拼写错误；3) 提高文章的连贯性和衔接性，使用更恰当的衔接词，使文章更具逻辑性。", "official_standards_alignment": "您的作文在任务回应方面基本符合IELTS 6.0分的要求，即"写作涵盖任务要求，包含并充分强调了选定的主要特征"。但在连贯与衔接、词汇资源和语法准确性方面，则更接近IELTS 5.5分的描述符，例如"信息和观点的组织不连贯，缺乏一个清晰的推进"和"语法错误较多，对读者造成一定的阅读困难"。" }'''
    
    print("🧪 测试直接解决方案")
    print("=" * 80)
    
    print("📝 原始JSON数据:")
    print(f"长度: {len(raw_data)} 字符")
    print(f"预览: {raw_data[:200]}...")
    print()
    
    formatted_result = format_comment_directly(raw_data)
    
    print("✨ 格式化后的用户友好显示:")
    print("=" * 80)
    print(formatted_result)
    
    print(f"\n📊 统计信息:")
    print(f"- 原始长度: {len(raw_data)} 字符")
    print(f"- 格式化后长度: {len(formatted_result)} 字符")
    print(f"- 可读性提升: 🚀 显著改善")

if __name__ == "__main__":
    test_direct_solution()
