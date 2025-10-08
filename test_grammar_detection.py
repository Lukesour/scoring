#!/usr/bin/env python3
"""
专门测试语法错误检测功能
"""

import sys
import os
sys.path.append(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'backend'))

from app.services.enhanced_grading_service import EnhancedGradingService
import re

# 作文2的内容（包含语法错误）
essay2_content = """It is sometimes argued that the companies and individuals should pay to clean pollution rather than governments. I completely agree with this idea.

The argument in favour of higher prices for foreign tourists would be that cultural or historical attractions often depend on state subsidies to keep them going, which means that the resident population already pays money to these sites through the tax system. However, I believe this to be a very shortsighted view. Foreign tourists contribute to the economy of the host country in many other ways. For example, a recent study found that overseas visitors to the UK spend on average £2000 each during their stay. This spending contributes to government revenue through various taxes and supports many industries, hotels, restaurants, the transport system and retail sector.

Another argument against differential pricing would be that it is counterproductive. To take Windsor Castle as an example, this is arguably one of the finest castles in the world and a hugely popular attraction for visitors from overseas. To the UK government, it would be much more sensible to charge a reasonable price that attracts thousands of visitors, rather than to charge a higher price that deters them. In addition, once overseas tourists are inside the castle, they will often buy souvenirs, guidebooks and refreshments, so the castle benefits financially from the large volume of overseas tourists that it is able to attract by charging a relatively modest fee.

From my perspectives, paying to clean pollution by the company and individuals are the bestest way to protect the environment."""

def test_grammar_detection():
    """测试语法错误检测"""
    print("=== 语法错误检测测试 ===\n")
    
    grading_service = EnhancedGradingService()
    
    print("📝 测试内容:")
    print(f"总词数: {len(essay2_content.split())}")
    print(f"最后一句: 'From my perspectives, paying to clean pollution by the company and individuals are the bestest way to protect the environment.'")
    print("\n🔍 预期错误:")
    print("1. 'bestest' -> 应该是 'best'")
    print("2. 'are the bestest way' -> 主谓不一致，应该是 'is the best way'")
    print("-" * 80)
    
    # 直接调用语法准确性评估方法
    accuracy_score = grading_service._assess_grammatical_accuracy_official(essay2_content)
    print(f"\n📊 语法准确性得分: {accuracy_score:.3f}")
    
    # 手动检测各种错误类型
    print("\n🔍 手动错误检测:")
    
    # 1. 主谓一致错误
    subject_verb_errors = [
        r'\bpeople\s+thinks?\b',  # people thinks
        r'\bcompanies?\s+thinks?\b',  # company thinks
        r'\bindividuals?\s+thinks?\b',  # individual thinks
        r'\bgovernments?\s+thinks?\b',  # government thinks
        r'\bone\s+of.*\s+(are|were)\b',  # one of ... are
        r'\beach\s+.*\s+(are|were)\b',  # each ... are
        r'\bpaying.*are\s+the\b',  # paying ... are the (should be "is the")
        r'\b(way|method|approach)\s+are\b',  # way are (should be "way is")
    ]
    
    sv_error_count = 0
    for pattern in subject_verb_errors:
        matches = re.findall(pattern, essay2_content, re.IGNORECASE)
        if matches:
            print(f"  主谓一致错误: {pattern} -> {matches}")
            sv_error_count += len(matches)
    
    if sv_error_count == 0:
        print("  主谓一致错误: 未发现")
    
    # 2. 拼写错误
    spelling_errors = [
        r'\beffiecienter\b',  # effiecienter -> more efficient
        r'\benvironement\b',  # environement -> environment
        r'\bextends\b(?=.*protect)',  # extends -> extent
        r'\bextincts\b(?=.*human)',  # extincts -> extinct
        r'\bgovernmen\b',  # governmen -> government
        r'\bcompanis\b',  # companis -> companies
        r'\bbestest\b',  # bestest -> best
    ]
    
    spell_error_count = 0
    for pattern in spelling_errors:
        matches = re.findall(pattern, essay2_content, re.IGNORECASE)
        if matches:
            print(f"  拼写错误: {pattern} -> {matches}")
            spell_error_count += len(matches)
    
    if spell_error_count == 0:
        print("  拼写错误: 未发现")
    
    # 3. 语法结构错误
    structure_errors = [
        r'\bpay\s+to\s+cleaning\b',  # pay to cleaning -> pay for cleaning
        r'\bwhat\s+cost\s+to\b',  # what cost to -> what costs
        r'\bwhat\s+they\s+produces\b',  # what they produces -> what they produce
        r'\bthe\s+will\s+maxmize\b',  # the will maxmize -> they will maximize
        r'\bthat\s+is\s+bring\b',  # that is bring -> that brings
        r'\bwhich\s+is\s+prove\b',  # which is prove -> which is proven
        r'\bto\s+best\b(?=.*protect)',  # to best -> to the best
        r'\bwill\s+damage\b(?=.*environment)',  # will damage -> will be damaged
    ]
    
    struct_error_count = 0
    for pattern in structure_errors:
        matches = re.findall(pattern, essay2_content, re.IGNORECASE)
        if matches:
            print(f"  结构错误: {pattern} -> {matches}")
            struct_error_count += len(matches)
    
    if struct_error_count == 0:
        print("  结构错误: 未发现")
    
    total_errors = sv_error_count + spell_error_count + struct_error_count
    total_words = len(essay2_content.split())
    error_rate = (total_errors / total_words) * 100 if total_words > 0 else 0
    
    print(f"\n📈 错误统计:")
    print(f"  主谓一致错误: {sv_error_count}")
    print(f"  拼写错误: {spell_error_count}")
    print(f"  结构错误: {struct_error_count}")
    print(f"  总错误数: {total_errors}")
    print(f"  总词数: {total_words}")
    print(f"  错误率: {error_rate:.2f}%")
    
    # 根据错误率判断应该的分数
    print(f"\n🎯 基于错误率的期望分数:")
    if error_rate <= 0.2:
        expected_band = 9
        print(f"  错误率 ≤ 0.2% -> Band 9")
    elif error_rate <= 0.5:
        expected_band = 8
        print(f"  错误率 ≤ 0.5% -> Band 8")
    elif error_rate <= 1.0:
        expected_band = 7
        print(f"  错误率 ≤ 1.0% -> Band 7")
    elif error_rate <= 2.0:
        expected_band = 6
        print(f"  错误率 ≤ 2.0% -> Band 6")
    elif error_rate <= 3.0:
        expected_band = 5
        print(f"  错误率 ≤ 3.0% -> Band 5")
    else:
        expected_band = 4
        print(f"  错误率 > 3.0% -> Band 4")
    
    print(f"\n📊 结论:")
    print(f"  实际语法准确性得分: {accuracy_score:.3f}")
    print(f"  期望Band: {expected_band}")
    print(f"  用户期望Band: 5")
    print(f"  匹配度: {'✅' if expected_band == 5 else '❌'}")

if __name__ == "__main__":
    test_grammar_detection()
