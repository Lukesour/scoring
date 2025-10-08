#!/usr/bin/env python3
"""
测试9分范文的评分准确性
"""

import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), 'backend'))

from app.services.enhanced_grading_service import enhanced_grading_service
from app.services.grading_helpers import GradingHelpers

def test_9_band_essay():
    """测试9分范文评分"""
    
    # 9分范文
    title = "Many people prefer to watch foreign films rather than locally produced films. Why could this be? Should governments give more financial support to local film industries?"
    
    content = """It is true that foreign films are more popular in many countries than domestically produced films. There could be several reasons why this is the case, and I believe that governments should promote local film-making by subsidising the industry.

There are various reasons why many people find foreign films more enjoyable than the films produced in their own countries. Firstly, the established film industries in certain countries have huge budgets for action, special effects and to shoot scenes in spectacular locations. Hollywood blockbusters like 'Avatar' or the James Bond films are examples of such productions and the global appeal that they have. Another reason why these big-budget films are so successful is that they often star the most famous actors and actresses, and they are made by the most accomplished producers and directors. The poor quality, low-budget filmmaking in many countries suffers in comparison.

In my view, governments should support local film industries financially. In every country, there may be talented amateur film-makers who just need to be given the opportunity to prove themselves. To compete with big-budget' productions from overseas, these people need money to pay for film crews, actors and a host of other costs related to producing high-quality films. If governments did help with these costs, they would see an increase in employment in the film industry, income from film sales, and perhaps even a rise in tourist numbers. New Zealand, for example, has seen an increase in tourism related to the 'Lord of the Rings' films, which were partly funded by government subsidies.

In conclusion, I believe that increased financial support could help to raise the quality of locally made films and allow them to compete with the foreign productions that currently dominate the market."""
    
    print("🎬 测试9分范文评分系统 - 讲义知识点增强版")
    print("=" * 60)
    print(f"题目: {title}")
    print(f"字数: {len(content.split())} 词")
    print("=" * 60)
    
    # 1. 测试题目解析
    print("\n1️⃣ 题目解析测试")
    question_type = enhanced_grading_service._identify_question_type(title)
    topic = enhanced_grading_service._identify_topic(title)
    required_elements = enhanced_grading_service._get_required_elements(title)
    
    print(f"   题型识别: {question_type}")
    print(f"   主题识别: {topic}")
    print(f"   必需要素: {required_elements}")
    
    # 2. 测试要素回应检查
    print("\n2️⃣ 要素回应检查")
    content_lower = content.lower()
    for element in required_elements:
        addressed = GradingHelpers.check_element_addressed(element, content_lower, {})
        status = "✅" if addressed else "❌"
        print(f"   {status} {element}: {'已回应' if addressed else '未回应'}")
    
    # 3. 测试论证深度
    print("\n3️⃣ 论证深度评估")
    argument_depth = GradingHelpers.assess_argument_depth(content)
    print(f"   论证深度分数: {argument_depth:.3f}")
    if argument_depth >= 0.8:
        print("   ✅ 论证深入且有说服力")
    elif argument_depth >= 0.6:
        print("   ⚠️ 论证较为充分")
    else:
        print("   ❌ 论证需要加强")
    
    # 4. 测试词汇分析
    print("\n4️⃣ 词汇分析测试")
    if enhanced_grading_service.vocab_grammar_analyzer:
        lr_analysis = enhanced_grading_service.vocab_grammar_analyzer.analyze_lexical_resource(content, topic)
        print(f"   LR分数: {lr_analysis.get('final_score', 'N/A')}")
        vocab_range = lr_analysis.get('vocabulary_range', 'N/A')
        if isinstance(vocab_range, (int, float)):
            print(f"   词汇多样性: {vocab_range:.3f}")
        else:
            print(f"   词汇多样性: {vocab_range}")
        print(f"   学术词汇数: {lr_analysis.get('academic_vocabulary', 'N/A')}")
        print(f"   搭配使用: {len(lr_analysis.get('collocations_used', []))}")
    else:
        print("   ❌ 词汇分析器未初始化")
    
    # 5. 测试语法分析
    print("\n5️⃣ 语法分析测试")
    if enhanced_grading_service.vocab_grammar_analyzer:
        gra_analysis = enhanced_grading_service.vocab_grammar_analyzer.analyze_grammatical_accuracy(content)
        print(f"   GRA分数: {gra_analysis.get('final_score', 'N/A')}")
        sentence_variety = gra_analysis.get('sentence_length_variety', 'N/A')
        if isinstance(sentence_variety, (int, float)):
            print(f"   句子多样性: {sentence_variety:.3f}")
        else:
            print(f"   句子多样性: {sentence_variety}")
        print(f"   复杂结构: {len(gra_analysis.get('complex_structures_used', []))}")
        print(f"   语法错误: {len(gra_analysis.get('grammar_errors', []))}")
    else:
        print("   ❌ 语法分析器未初始化")
    
    # 6. 测试结构分析
    print("\n6️⃣ 结构分析测试")
    if enhanced_grading_service.structure_analyzer:
        cc_analysis = enhanced_grading_service.structure_analyzer.analyze_coherence_cohesion(content, "task2")
        print(f"   CC分数: {cc_analysis.get('final_score', 'N/A')}")
        print(f"   结构分数: {cc_analysis.get('structure_score', 'N/A')}")
        print(f"   连贯分数: {cc_analysis.get('cohesion_score', 'N/A')}")
        print(f"   逻辑分数: {cc_analysis.get('coherence_score', 'N/A')}")
    else:
        print("   ❌ 结构分析器未初始化")
    
    # 7. 综合评分预测
    print("\n7️⃣ 综合评分预测")
    print("   真实评分: TR/TA:9, CC:9, LR:9, GRA:9")
    
    # 模拟评分
    tr_score = 8.5 if question_type == "Two-part Question" and argument_depth >= 0.8 else 6.0
    cc_score = cc_analysis.get('final_score', 6.0) if enhanced_grading_service.structure_analyzer else 6.0
    lr_score = lr_analysis.get('final_score', 6.0) if enhanced_grading_service.vocab_grammar_analyzer else 6.0
    gra_score = gra_analysis.get('final_score', 6.0) if enhanced_grading_service.vocab_grammar_analyzer else 6.0
    
    print(f"   预测评分: TR/TA:{tr_score}, CC:{cc_score}, LR:{lr_score}, GRA:{gra_score}")
    
    overall_predicted = (tr_score + cc_score + lr_score + gra_score) / 4
    print(f"   预测总分: {overall_predicted:.1f}")
    
    # 8. 问题诊断
    print("\n8️⃣ 问题诊断")
    issues = []
    
    if question_type != "Two-part Question":
        issues.append("❌ 题型识别错误")
    
    if topic != "media":
        issues.append("❌ 主题识别错误")
    
    if argument_depth < 0.8:
        issues.append("❌ 论证深度评估偏低")
    
    if lr_score < 8.0:
        issues.append("❌ 词汇评分偏低")
    
    if gra_score < 8.0:
        issues.append("❌ 语法评分偏低")
    
    if cc_score < 8.0:
        issues.append("❌ 结构评分偏低")
    
    if issues:
        print("   发现问题:")
        for issue in issues:
            print(f"     {issue}")
    else:
        print("   ✅ 评分系统表现良好")
    
    print("\n" + "=" * 60)
    print("测试完成")

if __name__ == "__main__":
    test_9_band_essay()
