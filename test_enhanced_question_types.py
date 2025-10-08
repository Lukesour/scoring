#!/usr/bin/env python3
"""
测试增强的题型分类系统
验证基于讲义的6种题型识别和处理
"""

import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), 'backend'))

from app.services.enhanced_grading_service import EnhancedGradingService
from app.services.teaching_material_enhancer import TeachingMaterialEnhancer

def test_question_type_identification():
    """测试题型识别功能"""
    
    # 测试题目集合
    test_prompts = {
        "观点型 (Opinion/Argument)": [
            "Some people believe that children should start learning a foreign language at primary school rather than secondary school. To what extent do you agree or disagree?",
            "University students should pay the full cost of their studies because university education benefits individuals rather than society as a whole. Do you agree or disagree?",
            "Some people think that parents should teach children how to be good members of society. Others believe that school is the place to learn this. To what extent do you agree with this statement?"
        ],
        "好坏型 (Positive/Negative)": [
            "In many countries, people are purchasing a broader range of household items such as televisions, microwave ovens, and dish washers. Is it a positive or negative development?",
            "More and more people are becoming seriously overweight. Some people say that the price increase of fattening foods will solve this problem. Do you think this is a positive or negative development?",
            "Many people prefer to watch foreign films rather than locally produced films. Do you think this is a positive or negative trend?"
        ],
        "讨论型 (Discussion)": [
            "Some people say that the main environmental problem of our time is the loss of particular species of plants and animals. Others say that there are more important environmental problems. Discuss both these views and give your own opinion.",
            "Some people think that all university students should study whatever they like. Others believe that they should only be allowed to study subjects that will be useful in the future, such as those related to science and technology. Discuss both views and give your opinion.",
            "Some people believe that using animals for human benefit is appropriate. Others believe that exploiting animals for human purposes is wrong. Discuss both views and give your opinion."
        ],
        "比较型 (Comparison)": [
            "In some countries, the general public can watch some criminal trials on television. Do you think the advantages of this outweigh the disadvantages?",
            "In many countries, people can now purchase goods produced in other countries. To what extent do the benefits of this development outweigh the problems?",
            "Some students who graduate from high school choose to travel or work for a while before enrolling in college. Do you think the advantages of this outweigh the disadvantages?"
        ],
        "报告型 (Report)": [
            "Teenagers conduct a significant portion of crimes in many nations. Why has this happened? What can be done to deal with this?",
            "More and more people are leaving the countryside for the cities. Why has this happened? What can be done to deal with this situation?",
            "In some countries, statistics reveal a growing part of population is under the age of 15. What do you think the effect of current and future on those countries?"
        ],
        "混搭型 (Mixed)": [
            "More and more people are leaving the countryside for the cities. Why has this happened? To what extent do you think it is a good trend?",
            "Many daily activities, like shopping and paying utility bills, can now be done without having to interact with another person face to face. What causes this trend and is it a positive or negative development?",
            "In many countries, the most common solution for the problem of crime is imprisonment. However, to prevent people from turning to crime, better education is the more effective approach. What are the causes of crime and is education really the best solution?"
        ]
    }
    
    print("🎯 增强题型分类系统测试")
    print("=" * 80)
    
    # 初始化服务
    grading_service = EnhancedGradingService()
    teaching_enhancer = TeachingMaterialEnhancer()
    
    total_tests = 0
    correct_identifications = 0
    
    for expected_type, prompts in test_prompts.items():
        print(f"\n📝 测试题型: {expected_type}")
        print("-" * 60)
        
        for i, prompt in enumerate(prompts, 1):
            total_tests += 1
            
            # 使用原有系统识别
            original_type = grading_service._identify_question_type(prompt)
            
            # 使用讲义增强系统识别
            enhanced_result = teaching_enhancer.enhance_question_type_identification(prompt)
            enhanced_type = enhanced_result.get("type", "Unknown")
            confidence = enhanced_result.get("confidence", 0)
            
            print(f"   题目 {i}: {prompt[:80]}...")
            print(f"   原系统识别: {original_type}")
            print(f"   增强系统识别: {enhanced_type} (置信度: {confidence:.2f})")
            
            # 检查是否正确识别
            is_correct = False
            if expected_type == "观点型 (Opinion/Argument)" and original_type == "Agree or Disagree":
                is_correct = True
            elif expected_type == "好坏型 (Positive/Negative)" and original_type == "Positive/Negative":
                is_correct = True
            elif expected_type == "讨论型 (Discussion)" and original_type == "Discuss Both Views":
                is_correct = True
            elif expected_type == "比较型 (Comparison)" and original_type == "Comparison":
                is_correct = True
            elif expected_type == "报告型 (Report)" and original_type == "Report":
                is_correct = True
            elif expected_type == "混搭型 (Mixed)" and ("Report" in original_type or "Two-part" in original_type):
                is_correct = True
            
            if is_correct:
                correct_identifications += 1
                print("   ✅ 识别正确")
            else:
                print("   ❌ 识别错误")
            
            print()
    
    # 统计结果
    accuracy = correct_identifications / total_tests * 100
    print("=" * 80)
    print(f"📊 测试结果统计:")
    print(f"   总测试数: {total_tests}")
    print(f"   正确识别: {correct_identifications}")
    print(f"   识别准确率: {accuracy:.1f}%")
    
    if accuracy >= 80:
        print("   🎉 题型识别系统表现优秀！")
    elif accuracy >= 60:
        print("   ⚠️ 题型识别系统表现良好，仍有改进空间")
    else:
        print("   ❌ 题型识别系统需要进一步优化")

def test_required_elements():
    """测试必需要素识别"""
    
    print("\n🔍 必需要素识别测试")
    print("=" * 80)
    
    grading_service = EnhancedGradingService()
    
    test_cases = [
        {
            "prompt": "Some people believe that children should start learning a foreign language at primary school rather than secondary school. To what extent do you agree or disagree?",
            "expected_type": "Agree or Disagree",
            "expected_elements": ["clear_position", "supporting_arguments", "conclusion"]
        },
        {
            "prompt": "Some people say that the main environmental problem of our time is the loss of particular species of plants and animals. Others say that there are more important environmental problems. Discuss both these views and give your own opinion.",
            "expected_type": "Discuss Both Views",
            "expected_elements": ["view_a_discussion", "view_b_discussion", "personal_opinion"]
        },
        {
            "prompt": "In some countries, the general public can watch some criminal trials on television. Do you think the advantages of this outweigh the disadvantages?",
            "expected_type": "Comparison",
            "expected_elements": ["advantages_analysis", "disadvantages_analysis", "comparison_conclusion"]
        },
        {
            "prompt": "In many countries, people are purchasing a broader range of household items such as televisions, microwave ovens, and dish washers. Is it a positive or negative development?",
            "expected_type": "Positive/Negative",
            "expected_elements": ["clear_position", "impact_analysis", "supporting_evidence"]
        },
        {
            "prompt": "Teenagers conduct a significant portion of crimes in many nations. Why has this happened? What can be done to deal with this?",
            "expected_type": "Report",
            "expected_elements": ["problem_identification", "solution_proposal", "implementation_discussion"]
        }
    ]
    
    for i, test_case in enumerate(test_cases, 1):
        prompt = test_case["prompt"]
        expected_type = test_case["expected_type"]
        expected_elements = test_case["expected_elements"]
        
        # 识别题型
        identified_type = grading_service._identify_question_type(prompt)
        
        # 获取必需要素
        required_elements = grading_service._get_required_elements(prompt)
        
        print(f"\n测试案例 {i}:")
        print(f"题目: {prompt[:80]}...")
        print(f"期望题型: {expected_type}")
        print(f"识别题型: {identified_type}")
        print(f"期望要素: {expected_elements}")
        print(f"识别要素: {required_elements}")
        
        # 检查结果
        type_correct = identified_type == expected_type
        elements_match = set(required_elements) == set(expected_elements)
        
        if type_correct and elements_match:
            print("✅ 完全正确")
        elif type_correct:
            print("⚠️ 题型正确，要素有差异")
        else:
            print("❌ 题型识别错误")

if __name__ == "__main__":
    test_question_type_identification()
    test_required_elements()
