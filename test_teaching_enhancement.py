#!/usr/bin/env python3
"""
测试讲义知识点增强功能
展示如何使用九分学长讲义知识点提升评分和建议质量
"""

import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), 'backend'))

from app.services.teaching_material_enhancer import TeachingMaterialEnhancer

def test_teaching_enhancement():
    """测试讲义知识点增强功能"""
    
    # 测试题目
    prompt = "Many people prefer to watch foreign films rather than locally produced films. Why could this be? Should governments give more financial support to local film industries?"
    
    # 测试文章
    essay_content = """It is true that foreign films are more popular in many countries than domestically produced films. There could be several reasons why this is the case, and I believe that governments should promote local film-making by subsidising the industry.

There are various reasons why many people find foreign films more enjoyable than locally-produced films. Firstly, the established film industries in certain countries have huge budgets for action, special effects and to hire the most famous actors and actresses. Hollywood blockbusters like the Marvel films are examples of such productions, and their global appeal is undeniable. Another reason could be that many people are fascinated by the culture, lifestyle and fashion that they see in foreign films. Indian Bollywood films, for example, do not necessarily have high production budgets, but their colorful dance scenes and music attract huge audiences across the globe.

In my view, governments should support local film industries financially. In every country, there may be talented amateur film-makers who just need to be given the opportunity to prove themselves. To compete with big-budget productions from overseas, these people need money to pay for film crews, actors and a host of other costs related to producing high-quality films. If governments did help with these costs, they would see an increase in employment in the film industry, income from film sales, and perhaps even a rise in tourist numbers. New Zealand, for example, has seen an increase in tourism related to the 'Lord of the Rings' films, which were partly funded by government subsidies.

In conclusion, I believe that increased financial support could help to raise the quality of locally made films and allow them to compete with the foreign productions that currently dominate the market."""
    
    print("🎓 讲义知识点增强功能测试")
    print("=" * 80)
    print(f"题目: {prompt}")
    print("=" * 80)
    
    # 初始化增强器
    enhancer = TeachingMaterialEnhancer()
    
    # 1. 测试题型识别增强
    print("\n1️⃣ 题型识别增强")
    type_info = enhancer.enhance_question_type_identification(prompt)
    print(f"   识别题型: {type_info.get('type', 'Unknown')}")
    print(f"   英文类型: {type_info.get('english_type', 'Unknown')}")
    print(f"   置信度: {type_info.get('confidence', 0):.2f}")
    print(f"   特征: {type_info.get('characteristics', 'N/A')}")
    print(f"   写作风格: {type_info.get('writing_style', 'N/A')}")
    print(f"   建议结构: {type_info.get('structure', 'N/A')}")
    
    # 2. 测试审题分析增强
    print("\n2️⃣ 审题分析增强")
    topic_analysis = enhancer.enhance_topic_analysis(prompt)
    
    logical_relationships = topic_analysis.get("logical_relationships", [])
    print(f"   逻辑关系词: {len(logical_relationships)}个")
    for rel in logical_relationships:
        print(f"     - {rel['type']}: '{rel['keyword']}'")
    
    instruction_words = topic_analysis.get("instruction_words", [])
    print(f"   指令词: {len(instruction_words)}个")
    for inst in instruction_words:
        print(f"     - '{inst['text']}'")
    
    analysis_suggestions = topic_analysis.get("analysis_suggestions", [])
    print(f"   审题建议: {len(analysis_suggestions)}条")
    for i, suggestion in enumerate(analysis_suggestions, 1):
        print(f"     {i}. {suggestion}")
    
    # 3. 测试分论点构建增强
    print("\n3️⃣ 分论点构建增强")
    question_type = type_info.get('english_type', 'Two-part Question')
    argument_construction = enhancer.enhance_argument_construction(question_type, prompt)
    
    construction_advice = argument_construction.get("construction_advice", {})
    print(f"   构建建议:")
    for key, value in construction_advice.items():
        if isinstance(value, str):
            print(f"     - {key}: {value}")
        elif isinstance(value, list):
            print(f"     - {key}:")
            for item in value:
                print(f"       • {item}")
    
    three_c_method = argument_construction.get("three_c_method", {})
    print(f"   3C分解法:")
    for key, value in three_c_method.items():
        if key != "description":
            print(f"     - {key}: {value}")
    
    special_keywords = argument_construction.get("special_keywords", [])
    print(f"   特殊关键词: {len(special_keywords)}个")
    for keyword in special_keywords:
        print(f"     - {keyword['category']}: '{keyword['keyword']}' - {keyword['handling_method']}")
    
    argument_suggestions = argument_construction.get("argument_suggestions", [])
    print(f"   分论点建议: {len(argument_suggestions)}条")
    for i, suggestion in enumerate(argument_suggestions, 1):
        print(f"     {i}. {suggestion}")
    
    # 4. 测试结构分析增强
    print("\n4️⃣ 结构分析增强")
    structure_analysis = enhancer.enhance_structure_analysis(essay_content, question_type)
    
    paragraph_pattern = structure_analysis.get("paragraph_pattern", "Unknown")
    print(f"   段落模式: {paragraph_pattern}")
    
    pattern_info = structure_analysis.get("pattern_info", {})
    if pattern_info:
        print(f"   模式信息:")
        print(f"     - 结构: {pattern_info.get('structure', 'N/A')}")
        print(f"     - 适用情况: {pattern_info.get('适用情况', 'N/A')}")
        print(f"     - 展开段要求: {pattern_info.get('展开段要求', 'N/A')}")
    
    # 开头段分析
    intro_analysis = structure_analysis.get("introduction_analysis", {})
    print(f"   开头段分析:")
    print(f"     - 质量分数: {intro_analysis.get('quality_score', 0):.2f}")
    print(f"     - 有背景介绍: {'✅' if intro_analysis.get('has_background') else '❌'}")
    print(f"     - 有观点表达: {'✅' if intro_analysis.get('has_position') else '❌'}")
    print(f"     - 字数: {intro_analysis.get('word_count', 0)}")
    
    # 结尾段分析
    conclusion_analysis = structure_analysis.get("conclusion_analysis", {})
    print(f"   结尾段分析:")
    print(f"     - 质量分数: {conclusion_analysis.get('quality_score', 0):.2f}")
    print(f"     - 重申观点: {'✅' if conclusion_analysis.get('has_restatement') else '❌'}")
    print(f"     - 结合分论点: {'✅' if conclusion_analysis.get('has_reasoning') else '❌'}")
    print(f"     - 字数: {conclusion_analysis.get('word_count', 0)}")
    
    # 展开段分析
    body_analysis = structure_analysis.get("body_analysis", {})
    print(f"   展开段分析:")
    print(f"     - 段落数量: {body_analysis.get('paragraph_count', 0)}")
    print(f"     - 平均质量: {body_analysis.get('average_quality', 0):.2f}")
    
    paragraph_analysis = body_analysis.get("paragraph_analysis", [])
    for para in paragraph_analysis:
        print(f"     - 第{para['paragraph_index']}段: 质量{para['quality_score']:.2f}, "
              f"字数{para['word_count']}, "
              f"论述{'✅' if para['has_reasoning'] else '❌'}, "
              f"例子{'✅' if para['has_example'] else '❌'}, "
              f"细节{'✅' if para['has_details'] else '❌'}")
    
    # 结构建议
    structure_suggestions = structure_analysis.get("structure_suggestions", [])
    print(f"   结构建议: {len(structure_suggestions)}条")
    for i, suggestion in enumerate(structure_suggestions, 1):
        print(f"     {i}. {suggestion}")
    
    print("\n" + "=" * 80)
    print("✅ 讲义知识点增强功能测试完成")
    print("\n📊 总结:")
    print(f"   - 题型识别置信度: {type_info.get('confidence', 0):.2f}")
    print(f"   - 审题建议数量: {len(analysis_suggestions)}")
    print(f"   - 分论点建议数量: {len(argument_suggestions)}")
    print(f"   - 结构建议数量: {len(structure_suggestions)}")
    print(f"   - 开头段质量: {intro_analysis.get('quality_score', 0):.2f}")
    print(f"   - 结尾段质量: {conclusion_analysis.get('quality_score', 0):.2f}")
    print(f"   - 展开段平均质量: {body_analysis.get('average_quality', 0):.2f}")

if __name__ == "__main__":
    test_teaching_enhancement()
