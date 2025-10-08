#!/usr/bin/env python3
"""
测试模型配置是否正确加载
"""

import sys
import os

# 添加项目根目录到Python路径
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from app.core.config import settings
from app.services.ai_client import ai_client

def test_model_configuration():
    """测试模型配置"""
    print("🔧 测试模型配置...")
    
    print(f"主模型: {settings.primary_model}")
    print(f"备用模型: {settings.fallback_models}")
    
    print(f"\nAI客户端配置:")
    print(f"主模型: {ai_client.primary_model}")
    print(f"备用模型: {ai_client.fallback_models}")
    
    # 测试模型列表构建
    models_to_try = [ai_client.primary_model] + ai_client.fallback_models
    print(f"\n实际使用的模型顺序: {models_to_try}")
    
    # 验证是否优先使用gemma-3-27b-it
    if models_to_try[0] == "gemma-3-27b-it":
        print("✅ 配置正确：优先使用 gemma-3-27b-it")
    else:
        print(f"❌ 配置错误：当前优先使用 {models_to_try[0]}，应该是 gemma-3-27b-it")
    
    # 检查是否包含有问题的模型
    if "gemini-1.0-pro" in models_to_try:
        print("⚠️  警告：模型列表包含可能不存在的 gemini-1.0-pro")
    else:
        print("✅ 模型列表不包含有问题的 gemini-1.0-pro")

if __name__ == "__main__":
    test_model_configuration()
