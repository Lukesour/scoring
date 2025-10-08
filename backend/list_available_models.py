#!/usr/bin/env python3
"""
列出可用的 Google AI 模型
"""

import sys
import os
import google.generativeai as genai

# 添加项目根目录到Python路径
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from app.core.config import settings

def list_available_models():
    """列出可用的模型"""
    print("🔍 列出可用的 Google AI 模型...")
    
    try:
        # 配置API
        genai.configure(api_key=settings.google_api_key)
        
        # 获取所有模型
        models = genai.list_models()
        
        print("\n📋 可用模型列表:")
        print("-" * 80)
        
        gemma_models = []
        gemini_models = []
        other_models = []
        
        for model in models:
            model_name = model.name
            supported_methods = model.supported_generation_methods
            
            if 'gemma' in model_name.lower():
                gemma_models.append((model_name, supported_methods))
            elif 'gemini' in model_name.lower():
                gemini_models.append((model_name, supported_methods))
            else:
                other_models.append((model_name, supported_methods))
        
        # 显示 Gemma 模型
        if gemma_models:
            print("\n🔸 Gemma 模型:")
            for name, methods in gemma_models:
                print(f"  {name}")
                print(f"    支持的方法: {methods}")
        
        # 显示 Gemini 模型
        if gemini_models:
            print("\n🔹 Gemini 模型:")
            for name, methods in gemini_models:
                print(f"  {name}")
                print(f"    支持的方法: {methods}")
        
        # 显示其他模型
        if other_models:
            print("\n🔸 其他模型:")
            for name, methods in other_models:
                print(f"  {name}")
                print(f"    支持的方法: {methods}")
        
        # 查找支持 generateContent 的模型
        print("\n✅ 支持 generateContent 的模型:")
        for model in models:
            if 'generateContent' in model.supported_generation_methods:
                print(f"  {model.name}")
                
    except Exception as e:
        print(f"❌ 获取模型列表失败: {str(e)}")

if __name__ == "__main__":
    list_available_models()
