#!/usr/bin/env python3
"""
修复JSON中的中文引号问题
"""

import json
import re

def fix_json_quotes(text):
    """修复JSON中的中文引号问题"""
    
    # 方法1: 直接字符串替换（最简单有效）
    fixed = text
    
    # 替换中文引号为英文引号
    # 但要小心不要破坏JSON结构
    
    # 先找到所有字符串值的位置
    # 使用状态机来跟踪我们是否在字符串内部
    
    result = []
    in_string = False
    escape_next = False
    
    for i, char in enumerate(text):
        if escape_next:
            result.append(char)
            escape_next = False
            continue
            
        if char == '\\':
            escape_next = True
            result.append(char)
            continue
            
        if char == '"' and not in_string:
            # 开始一个字符串
            in_string = True
            result.append(char)
        elif char == '"' and in_string:
            # 结束一个字符串
            in_string = False
            result.append(char)
        elif in_string:
            # 在字符串内部，替换中文引号
            if char == '"':
                result.append('\\"')
            elif char == '"':
                result.append('\\"')
            elif char == ''':
                result.append("\\'")
            elif char == ''':
                result.append("\\'")
            else:
                result.append(char)
        else:
            # 在字符串外部，保持原样
            result.append(char)
    
    return ''.join(result)

def test_fix():
    """测试修复功能"""
    
    # 测试数据
    test_json = '''{
        "overall_comment": "总的来说，您的作文基本完成了"任务要求"。",
        "key_strengths": ["清晰表达了立场", "结构完整"],
        "official_standards_alignment": "符合Band 6标准。"
    }'''
    
    print("原始JSON:")
    print(test_json)
    print()
    
    fixed_json = fix_json_quotes(test_json)
    
    print("修复后的JSON:")
    print(fixed_json)
    print()
    
    try:
        parsed = json.loads(fixed_json)
        print("✅ JSON解析成功!")
        print("解析结果:")
        for key, value in parsed.items():
            print(f"  {key}: {value}")
    except json.JSONDecodeError as e:
        print(f"❌ JSON解析失败: {e}")

if __name__ == "__main__":
    test_fix()
