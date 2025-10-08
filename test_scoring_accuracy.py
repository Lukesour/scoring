#!/usr/bin/env python3
"""
测试IELTS评分准确性，特别是7分及以上的高分作文评分
"""

import asyncio
import json
import sys
import os
from pathlib import Path

# 添加项目根目录到Python路径
project_root = Path(__file__).parent
sys.path.insert(0, str(project_root))
sys.path.insert(0, str(project_root / "backend"))

from app.services.ai_client import ai_client

# 测试用例 - 高质量作文样本
TEST_CASES = [
    {
        "title": "Many people prefer to watch foreign films rather than locally produced films. Why could this be? Should governments give more financial support to local film industries?",
        "content": """It is true that foreign films are more popular in many countries than domestically produced films. There could be several reasons why this is the case, and I believe that governments should promote local film-making by subsidising the industry.

There are various reasons why many people find foreign films more enjoyable than the films produced in their own countries. Firstly, the established film industries in certain countries have huge budgets for action, special effects and to shoot scenes in spectacular locations. Hollywood blockbusters like 'Avatar' or the James Bond films are examples of such productions and the global appeal that they have. Another reason why these big-budget films are so successful is that they often star the most famous actors and actresses, and they are made by the most accomplished producers and directors. The poor quality, low-budget filmmaking in many countries suffers in comparison.

In my view, governments should support local film industries financially. In every country, there may be talented amateur film-makers who just need to be given the opportunity to prove themselves. To compete with big-budget productions from overseas, these people need money to pay for film crews, actors and a host of other costs related to producing high-quality films. If governments did help with these costs, they would see an increase in employment in the film industry, income from film sales, and perhaps even a rise in tourist numbers. New Zealand, for example, has seen an increase in tourism related to the 'Lord of the Rings' films, which were partly funded by government subsidies.

In conclusion, I believe that increased financial support could help to raise the quality of locally made films and allow them to compete with the foreign productions that currently dominate the market.""",
        "task_type": "task2",
        "expected_scores": {
            "TR": 9,
            "CC": 9,
            "LR": 9,
            "GRA": 9
        }
    },
    {
        "title": "We cannot help everyone in the world that needs help, so we should only be concerned with our own communities and countries. To what extent do you agree or disagree with this statement?",
        "content": """Some people believe that we should not help people in other countries as long as there are problems in our own society. I disagree with this view because I believe that we should try to help as many people as possible.

On the one hand, I accept that it is important to help our neighbours and fellow citizens. In most communities there are people who are impoverished or disadvantaged in some way. It is possible to find homeless people, for example, in even the wealthiest of cities, and for those who are concerned about this problem, there are usually opportunities to volunteer time or give money to support these people. In the UK, people can help in a variety of ways, from donating clothing to serving free food in a soup kitchen. As the problems are on our doorstep, and there are obvious ways to help, I can understand why some people feel that we should prioritise local charity.

At the same time, I believe that we have an obligation to help those who live beyond our national borders. In some countries the problems that people face are much more serious than those in our own communities, and it is often even easier to help. For example, when children are dying from curable diseases in African countries, governments and individuals in richer countries can save lives simply by paying for vaccines that already exist. A small donation to an international charity might have a much greater impact than helping in our local area.

In conclusion, it is true that we cannot help everyone, but in my opinion national boundaries should not stop us from helping those who are in need.""",
        "task_type": "task2",
        "expected_scores": {
            "TR": 9,
            "CC": 9,
            "LR": 9,
            "GRA": 9
        }
    }
]

def load_scoring_criteria():
    """加载评分标准"""
    try:
        criteria_path = project_root / "data" / "1. 核心评分标准数据" / "cleaned_ielts_scoring_criteria.json"
        with open(criteria_path, 'r', encoding='utf-8') as f:
            return json.load(f)
    except Exception as e:
        print(f"❌ 无法加载评分标准: {e}")
        return {}

async def test_single_essay(test_case, scoring_criteria):
    """测试单篇作文的评分准确性"""
    print(f"\n{'='*80}")
    print(f"📝 测试作文: {test_case['title'][:50]}...")
    print(f"{'='*80}")
    
    # 先进行题目分析
    prompt_analysis = await ai_client.analyze_prompt_with_standards(
        test_case['title'], 
        test_case['task_type'], 
        scoring_criteria
    )
    
    results = {}
    dimensions = ["TR", "CC", "LR", "GRA"]
    
    for dimension in dimensions:
        print(f"\n🔍 评估 {dimension} 维度...")
        
        try:
            # 使用基于官方标准的评估
            result = await ai_client.evaluate_dimension_with_standards(
                test_case['content'],
                test_case['title'],
                dimension,
                test_case['task_type'],
                prompt_analysis,
                scoring_criteria
            )
            
            if result.get("success") and result.get("text"):
                # 解析AI响应
                try:
                    parsed_result = json.loads(result["text"])
                    score = parsed_result.get("score", 0)
                    expected = test_case['expected_scores'][dimension]
                    
                    results[dimension] = {
                        "actual": score,
                        "expected": expected,
                        "difference": abs(score - expected),
                        "band_level": parsed_result.get("band_level", "未知"),
                        "detailed_analysis": parsed_result.get("detailed_analysis", ""),
                        "confidence": parsed_result.get("confidence", 0)
                    }
                    
                    # 显示结果
                    status = "✅" if abs(score - expected) <= 0.5 else "❌"
                    print(f"  {status} {dimension}: 实际={score}, 期望={expected}, 差异={abs(score - expected):.1f}")
                    print(f"     分数段: {parsed_result.get('band_level', '未知')}")
                    print(f"     置信度: {parsed_result.get('confidence', 0):.2f}")
                    
                except json.JSONDecodeError as e:
                    print(f"  ❌ {dimension}: JSON解析失败 - {e}")
                    results[dimension] = {"error": f"JSON解析失败: {e}"}
            else:
                print(f"  ❌ {dimension}: AI评估失败")
                results[dimension] = {"error": "AI评估失败"}
                
        except Exception as e:
            print(f"  ❌ {dimension}: 评估异常 - {e}")
            results[dimension] = {"error": f"评估异常: {e}"}
    
    return results

async def main():
    """主测试函数"""
    print("🎯 IELTS评分准确性测试")
    print("=" * 80)
    
    # 加载评分标准
    scoring_criteria = load_scoring_criteria()
    if not scoring_criteria:
        print("❌ 无法继续测试，评分标准加载失败")
        return
    
    print("✅ 评分标准加载成功")
    
    all_results = []
    
    for i, test_case in enumerate(TEST_CASES, 1):
        print(f"\n🧪 测试案例 {i}/{len(TEST_CASES)}")
        results = await test_single_essay(test_case, scoring_criteria)
        all_results.append({
            "case": i,
            "title": test_case['title'],
            "results": results
        })
    
    # 汇总分析
    print(f"\n{'='*80}")
    print("📊 测试结果汇总")
    print(f"{'='*80}")
    
    total_tests = 0
    accurate_tests = 0
    
    for case_result in all_results:
        print(f"\n📝 案例 {case_result['case']}: {case_result['title'][:50]}...")
        
        for dimension, result in case_result['results'].items():
            if 'error' not in result:
                total_tests += 1
                if result['difference'] <= 0.5:
                    accurate_tests += 1
                    status = "✅"
                else:
                    status = "❌"
                
                print(f"  {status} {dimension}: {result['actual']} (期望: {result['expected']}, 差异: {result['difference']:.1f})")
    
    if total_tests > 0:
        accuracy = (accurate_tests / total_tests) * 100
        print(f"\n🎯 总体准确性: {accurate_tests}/{total_tests} ({accuracy:.1f}%)")
        
        if accuracy < 80:
            print("⚠️  评分准确性偏低，需要改进AI提示和评分逻辑")
        else:
            print("✅ 评分准确性良好")
    else:
        print("❌ 没有有效的测试结果")

if __name__ == "__main__":
    asyncio.run(main())
