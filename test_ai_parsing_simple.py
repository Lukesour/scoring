#!/usr/bin/env python3
"""
简单测试AI解析功能
"""

import asyncio
import sys
import os

# 添加项目路径
sys.path.append(os.path.join(os.path.dirname(__file__), 'backend'))

async def test_ai_parsing():
    print("=== 测试AI解析功能 ===")
    
    try:
        from backend.app.services.ai_client import ai_client
        
        # 测试题目分析
        print("1. 测试题目分析...")
        result = await ai_client.analyze_prompt(
            "Some people think that universities should provide graduates with the knowledge and skills needed in the workplace. What is your opinion?",
            "task2"
        )
        
        print(f"   AI调用成功: {result.get('success')}")
        print(f"   使用模型: {result.get('model_used')}")
        
        if result.get('success') and result.get('text'):
            # 测试JSON解析
            import json
            try:
                parsed = json.loads(result['text'])
                print(f"   JSON解析成功: True")
                print(f"   解析结果包含字段: {list(parsed.keys())}")
                if 'essay_type' in parsed:
                    print(f"   题型: {parsed['essay_type']}")
                if 'key_instructions' in parsed:
                    print(f"   关键指令: {parsed['key_instructions']}")
            except json.JSONDecodeError as e:
                print(f"   JSON解析失败: {e}")
                print(f"   原始响应: {repr(result['text'][:200])}...")
        
        # 测试维度评分
        print("\n2. 测试维度评分...")
        tr_result = await ai_client.evaluate_dimension_with_standards(
            "Universities play a crucial role in society. I believe they should balance practical skills with theoretical knowledge.",  # essay_content
            "Some people think universities should focus on practical skills. What is your opinion?",  # essay_title
            "TR",  # dimension
            "task2",  # task_type
            {},  # prompt_analysis
            {}   # scoring_criteria
        )
        
        print(f"   TR评分调用成功: {tr_result.get('success')}")
        print(f"   使用模型: {tr_result.get('model_used')}")
        
        if tr_result.get('success') and tr_result.get('text'):
            try:
                tr_parsed = json.loads(tr_result['text'])
                print(f"   TR评分JSON解析成功: True")
                print(f"   评分结果包含字段: {list(tr_parsed.keys())}")
                if 'score' in tr_parsed:
                    print(f"   分数: {tr_parsed['score']}")
            except json.JSONDecodeError as e:
                print(f"   TR评分JSON解析失败: {e}")
                print(f"   原始响应: {repr(tr_result['text'][:200])}...")
        
        print("\n=== 测试完成 ===")
        
    except Exception as e:
        print(f"测试过程中出现错误: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    asyncio.run(test_ai_parsing())
