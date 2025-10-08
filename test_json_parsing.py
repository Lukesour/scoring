#!/usr/bin/env python3
"""
测试AI响应的JSON解析功能
"""

import asyncio
import sys
import json
import os

# 添加项目路径
sys.path.append(os.path.join(os.path.dirname(__file__), 'backend'))

from backend.app.services.ai_driven_grading_service import AIDriverGradingService

async def test_parsing():
    service = AIDriverGradingService()
    
    # 测试原始gemma响应格式（带markdown标记）
    test_response_markdown = '''```json
{
  "essay_type": "discuss_both",
  "key_instructions": ["Discuss both views", "Give your opinion"],
  "question_points": ["大学应该为毕业生提供工作场所所需知识和技能吗？"],
  "required_elements": ["清晰的立场", "对两种观点的充分讨论"],
  "task_requirements": {
    "minimum_words": 250,
    "structure_suggestion": "五段式结构",
    "key_focus": "平衡讨论两种观点"
  }
}
```'''
    
    print('=== Testing Markdown JSON Parsing ===')
    result1 = service._parse_ai_json_response(test_response_markdown)
    print(f'Markdown JSON parsed successfully: {bool(result1)}')
    print(f'Result keys: {list(result1.keys()) if result1 else "None"}')
    if result1:
        print(f'Essay type: {result1.get("essay_type")}')
        print(f'Key instructions: {result1.get("key_instructions")}')
    
    # 测试直接JSON格式
    test_json_direct = '{"score": 7.5, "feedback": "Good essay", "strengths": ["clear structure", "good vocabulary"]}'
    result2 = service._parse_ai_json_response(test_json_direct)
    print(f'\n=== Testing Direct JSON Parsing ===')
    print(f'Direct JSON parsed successfully: {bool(result2)}')
    print(f'Result: {result2}')
    
    # 测试无效JSON
    test_invalid = 'This is not JSON at all'
    result3 = service._parse_ai_json_response(test_invalid)
    print(f'\n=== Testing Invalid JSON ===')
    print(f'Invalid JSON handled: {result3 == {}}')
    
    # 测试实际AI调用和解析
    print(f'\n=== Testing Real AI Call ===')
    try:
        from backend.app.services.ai_client import ai_client
        ai_result = await ai_client.analyze_prompt(
            'Some people think that universities should provide graduates with the knowledge and skills needed in the workplace. What is your opinion?',
            'task2'
        )
        
        if ai_result.get("success"):
            print(f'AI call successful, model: {ai_result.get("model_used")}')
            parsed = service._parse_ai_json_response(ai_result.get("text", ""))
            print(f'AI response parsed successfully: {bool(parsed)}')
            if parsed:
                print(f'Parsed keys: {list(parsed.keys())}')
            else:
                print(f'Raw AI response: {repr(ai_result.get("text", "")[:200])}...')
        else:
            print(f'AI call failed: {ai_result.get("error")}')
            
    except Exception as e:
        print(f'Error testing AI call: {e}')

if __name__ == "__main__":
    asyncio.run(test_parsing())
