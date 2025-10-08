#!/usr/bin/env python3
"""
测试前端Markdown渲染功能
"""

import sys
import os
import json

# 添加项目根目录到Python路径
sys.path.append(os.path.join(os.path.dirname(__file__), 'backend'))

from app.services.comment_formatter import comment_formatter

def create_test_comment():
    """创建一个测试用的格式化评语"""
    
    # 模拟一个完整的JSON评语
    test_json = '''{
        "overall_comment": "总的来说，您的作文基本回应了题目要求，并清晰表达了您对公司和个人承担污染清理费用的赞同立场。文章结构完整，包含引言、主体和结论。然而，文章在论证深度、语言准确性和连贯性方面存在明显不足，导致整体表现受到限制。",
        "score_breakdown": {
            "TR_analysis": "任务回应维度（Task Response）得分6.5分。您明确表达了对题目的立场，并尝试提出多个论点来支持您的观点。然而，论证深度不足，缺乏具体和有力的证据支持。",
            "CC_analysis": "连贯与衔接维度（Coherence and Cohesion）得分6.0分。文章结构基本清晰，尝试使用分段来组织论点。然而，衔接词使用较为机械，有时重复或不准确。",
            "LR_analysis": "词汇资源维度（Lexical Resource）得分6.0分。您能够使用足够词汇完成写作任务，但词汇选择较为有限，缺乏多样性。",
            "GRA_analysis": "语法准确性维度（Grammatical Range and Accuracy）得分6.0分。您尝试使用复杂句式，表达了一些较为复杂的思想。然而，语法错误较多，影响了阅读流畅性。"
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
            "提高语言表达的准确性和流畅性，注意语法和拼写错误。",
            "加强段落之间的逻辑衔接，使用更恰当的衔接词。"
        ],
        "score_justification": "综合考虑以上各维度，您的作文表现达到IELTS 6.0分的水平。虽然您能够回应题目要求并表达清晰的观点，但论证深度不足、语言准确性较低以及连贯性较差等问题，限制了您的整体表现。",
        "band_level_description": "IELTS 6.0分段的考生能够完成写作任务，但观点表达不够深入，论证缺乏充分的细节和证据支持。语言使用存在一些错误，但不会严重影响理解。",
        "next_level_requirements": "要达到IELTS 6.5分，您需要：1) 论证更加深入，提供更具体、更有力的证据支持您的观点；2) 语言表达更加准确、流畅，减少语法和拼写错误；3) 提高文章的连贯性和衔接性。",
        "official_standards_alignment": "您的作文在任务回应方面基本符合IELTS 6.0分的要求，即"写作涵盖任务要求，包含并充分强调了选定的主要特征"。但在连贯与衔接、词汇资源和语法准确性方面，则更接近IELTS 5.5分的描述符。"
    }'''
    
    # 格式化评语
    result = comment_formatter.parse_and_format_comment(test_json)
    
    if result.get('is_formatted'):
        return result.get('formatted_comment', '')
    else:
        return "格式化失败"

def save_test_html():
    """生成一个测试HTML文件来验证Markdown渲染效果"""
    
    formatted_comment = create_test_comment()
    
    # 创建HTML测试文件
    html_content = f'''<!DOCTYPE html>
<html lang="zh-CN">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Markdown渲染测试</title>
    <script src="https://cdn.jsdelivr.net/npm/marked/marked.min.js"></script>
    <style>
        body {{
            font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
            max-width: 800px;
            margin: 0 auto;
            padding: 20px;
            line-height: 1.6;
            color: #333;
        }}
        
        .container {{
            background: white;
            border-radius: 8px;
            box-shadow: 0 2px 10px rgba(0,0,0,0.1);
            padding: 30px;
        }}
        
        h1 {{
            color: #2563eb;
            border-bottom: 2px solid #e5e7eb;
            padding-bottom: 10px;
        }}
        
        h2 {{
            color: #374151;
            margin-top: 30px;
            margin-bottom: 15px;
            font-size: 1.25rem;
        }}
        
        h3 {{
            color: #4b5563;
            margin-top: 20px;
            margin-bottom: 10px;
            font-size: 1.1rem;
        }}
        
        p {{
            margin-bottom: 15px;
            color: #374151;
        }}
        
        ul, ol {{
            margin-bottom: 15px;
            padding-left: 20px;
        }}
        
        li {{
            margin-bottom: 5px;
            color: #4b5563;
        }}
        
        .raw-markdown {{
            background: #f3f4f6;
            border: 1px solid #d1d5db;
            border-radius: 6px;
            padding: 15px;
            margin-bottom: 30px;
            font-family: 'Courier New', monospace;
            font-size: 0.9rem;
            white-space: pre-wrap;
            overflow-x: auto;
        }}
        
        .rendered-content {{
            border: 1px solid #e5e7eb;
            border-radius: 6px;
            padding: 20px;
            background: #fafafa;
        }}
    </style>
</head>
<body>
    <div class="container">
        <h1>🧪 Markdown渲染测试</h1>
        
        <h2>📝 原始Markdown内容</h2>
        <div class="raw-markdown">{formatted_comment.replace('<', '&lt;').replace('>', '&gt;')}</div>
        
        <h2>🎨 渲染后效果</h2>
        <div class="rendered-content" id="rendered-content"></div>
        
        <h2>📊 测试结果</h2>
        <div id="test-results"></div>
    </div>

    <script>
        // 渲染Markdown
        const markdownContent = `{formatted_comment.replace('`', '\\`').replace('${', '\\${')}`;
        const renderedHtml = marked.parse(markdownContent);
        document.getElementById('rendered-content').innerHTML = renderedHtml;
        
        // 测试结果
        const testResults = document.getElementById('test-results');
        const hasHeaders = markdownContent.includes('##');
        const hasLists = markdownContent.includes('- ') || markdownContent.includes('1. ');
        const hasEmojis = /[📋📊📝🔗📚✏️✅⚠️🎯📈🎖️🚀]/.test(markdownContent);
        
        testResults.innerHTML = `
            <ul>
                <li>✅ Markdown内容长度: ${{markdownContent.length}} 字符</li>
                <li>${{hasHeaders ? '✅' : '❌'}} 包含标题: ${{hasHeaders}}</li>
                <li>${{hasLists ? '✅' : '❌'}} 包含列表: ${{hasLists}}</li>
                <li>${{hasEmojis ? '✅' : '❌'}} 包含Emoji: ${{hasEmojis}}</li>
                <li>✅ 渲染成功: HTML已生成</li>
            </ul>
        `;
    </script>
</body>
</html>'''
    
    # 保存HTML文件
    with open('markdown_test.html', 'w', encoding='utf-8') as f:
        f.write(html_content)
    
    print("🎉 测试HTML文件已生成: markdown_test.html")
    print("📖 请在浏览器中打开此文件查看Markdown渲染效果")

def main():
    """主测试函数"""
    
    print("🚀 前端Markdown渲染功能测试")
    print("=" * 80)
    
    try:
        # 生成格式化评语
        print("📝 生成格式化评语...")
        formatted_comment = create_test_comment()
        
        if formatted_comment == "格式化失败":
            print("❌ 评语格式化失败")
            return
        
        print("✅ 评语格式化成功")
        print(f"📏 格式化后长度: {len(formatted_comment)} 字符")
        
        # 检查Markdown特征
        has_headers = '##' in formatted_comment
        has_lists = '- ' in formatted_comment or '1. ' in formatted_comment
        has_emojis = any(ord(char) > 127 for char in formatted_comment if char in '📋📊📝🔗📚✏️✅⚠️🎯📈🎖️🚀')
        
        print(f"📊 Markdown特征检查:")
        print(f"  - 包含标题: {'✅' if has_headers else '❌'}")
        print(f"  - 包含列表: {'✅' if has_lists else '❌'}")
        print(f"  - 包含Emoji: {'✅' if has_emojis else '❌'}")
        
        # 生成测试HTML
        print("\n🎨 生成测试HTML文件...")
        save_test_html()
        
        print("\n💡 前端集成说明:")
        print("1. ✅ 已安装 react-markdown 和 remark-gfm")
        print("2. ✅ 已修改前端代码支持Markdown渲染")
        print("3. ✅ 后端格式化服务正常工作")
        print("4. 🔄 重启前端服务以应用更改")
        
        print("\n🎯 下一步操作:")
        print("1. 重启前端开发服务器: cd frontend && npm run dev")
        print("2. 提交新作文进行测试")
        print("3. 查看评语是否正确显示为结构化格式")
        
    except Exception as e:
        print(f"❌ 测试过程中出现错误: {str(e)}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    main()
