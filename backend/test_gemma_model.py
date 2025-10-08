#!/usr/bin/env python3
"""
测试 gemma-3-27b 模型是否可用
"""

import sys
import os
import asyncio

# 添加项目根目录到Python路径
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from app.services.ai_client import ai_client

async def test_gemma_model():
    """测试 gemma-3-27b 模型"""
    print("🤖 测试 gemma-3-27b-it 模型...")
    
    try:
        # 测试简单的文本生成
        result = await ai_client.generate_text(
            "请用中文简短回答：什么是雅思写作？",
            model_name="gemma-3-27b-it",
            max_retries=1
        )
        
        if result["success"]:
            print(f"✅ gemma-3-27b-it 模型测试成功")
            print(f"   使用模型: {result['model_used']}")
            print(f"   响应内容: {result['text'][:100]}...")
        else:
            print(f"❌ gemma-3-27b-it 模型测试失败: {result.get('error')}")
            
    except Exception as e:
        print(f"❌ gemma-3-27b-it 模型测试异常: {str(e)}")

async def test_fallback_sequence():
    """测试完整的降级序列"""
    print("\n🔄 测试完整的降级序列...")
    
    try:
        # 不指定模型，让系统按配置的顺序尝试
        result = await ai_client.generate_text(
            "请用中文简短回答：什么是雅思写作？",
            max_retries=1
        )
        
        if result["success"]:
            print(f"✅ 降级序列测试成功")
            print(f"   实际使用模型: {result['model_used']}")
            print(f"   响应内容: {result['text'][:100]}...")
        else:
            print(f"❌ 降级序列测试失败: {result.get('error')}")
            
    except Exception as e:
        print(f"❌ 降级序列测试异常: {str(e)}")

async def main():
    """主测试函数"""
    await test_gemma_model()
    await test_fallback_sequence()

if __name__ == "__main__":
    asyncio.run(main())
