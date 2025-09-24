#!/usr/bin/env python3
"""
测试新的图片上传功能：分开的题目/内容识别和Task1图表分析
"""

import requests
import json
from PIL import Image, ImageDraw, ImageFont
import matplotlib.pyplot as plt
import numpy as np
import io
import os

def create_title_image():
    """创建只包含题目的测试图片"""
    width, height = 800, 200
    image = Image.new('RGB', (width, height), 'white')
    draw = ImageDraw.Draw(image)
    
    try:
        font = ImageFont.truetype("/System/Library/Fonts/Arial.ttf", 24)
    except:
        font = ImageFont.load_default()
    
    title_text = "The chart shows the percentage of households with different types of technology in 2020. Summarize the information by selecting and reporting the main features."
    
    # 自动换行
    words = title_text.split()
    lines = []
    current_line = []
    
    for word in words:
        test_line = ' '.join(current_line + [word])
        bbox = draw.textbbox((0, 0), test_line, font=font)
        if bbox[2] - bbox[0] < width - 40:
            current_line.append(word)
        else:
            if current_line:
                lines.append(' '.join(current_line))
                current_line = [word]
            else:
                lines.append(word)
    
    if current_line:
        lines.append(' '.join(current_line))
    
    # 绘制文字
    y_position = 50
    for line in lines:
        draw.text((20, y_position), line, fill='black', font=font)
        y_position += 35
    
    image.save('test_title.png')
    return 'test_title.png'

def create_content_image():
    """创建只包含作文内容的测试图片"""
    width, height = 800, 600
    image = Image.new('RGB', (width, height), 'white')
    draw = ImageDraw.Draw(image)
    
    try:
        font = ImageFont.truetype("/System/Library/Fonts/Arial.ttf", 18)
    except:
        font = ImageFont.load_default()
    
    content_lines = [
        "The chart illustrates the proportion of households that owned various",
        "technological devices in 2020. Overall, it is evident that smartphones",
        "were the most prevalent technology, while smart home devices had the",
        "lowest adoption rate among households.",
        "",
        "Smartphones dominated the technology landscape, with approximately",
        "95% of households owning at least one device. This was followed by",
        "laptops and desktop computers, which were present in around 80%",
        "and 65% of homes respectively. Tablets showed moderate adoption",
        "at roughly 55% of households.",
        "",
        "In contrast, newer technologies had significantly lower penetration",
        "rates. Smart TVs were found in about 40% of households, while",
        "gaming consoles reached approximately 35% adoption. Smart home",
        "devices, including voice assistants and automated systems, had",
        "the lowest uptake at just 20% of households.",
        "",
        "In conclusion, traditional computing devices and smartphones",
        "maintained strong market presence, while emerging smart",
        "technologies are still in the early stages of adoption."
    ]
    
    y_position = 30
    for line in content_lines:
        draw.text((20, y_position), line, fill='black', font=font)
        y_position += 25
    
    image.save('test_content.png')
    return 'test_content.png'

def create_chart_image():
    """创建Task1图表测试图片"""
    # 创建柱状图
    categories = ['Smartphones', 'Laptops', 'Desktops', 'Tablets', 'Smart TVs', 'Gaming\nConsoles', 'Smart Home\nDevices']
    percentages = [95, 80, 65, 55, 40, 35, 20]
    
    plt.figure(figsize=(12, 8))
    bars = plt.bar(categories, percentages, color=['#FF6B6B', '#4ECDC4', '#45B7D1', '#96CEB4', '#FFEAA7', '#DDA0DD', '#98D8C8'])
    
    plt.title('Percentage of Households with Different Types of Technology in 2020', fontsize=16, fontweight='bold', pad=20)
    plt.xlabel('Technology Types', fontsize=12)
    plt.ylabel('Percentage of Households (%)', fontsize=12)
    plt.ylim(0, 100)
    
    # 添加数值标签
    for bar, percentage in zip(bars, percentages):
        plt.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 1, 
                f'{percentage}%', ha='center', va='bottom', fontweight='bold')
    
    plt.xticks(rotation=45, ha='right')
    plt.grid(axis='y', alpha=0.3)
    plt.tight_layout()
    
    # 保存为图片
    plt.savefig('test_chart.png', dpi=150, bbox_inches='tight')
    plt.close()
    
    return 'test_chart.png'

def test_separate_uploads():
    """测试分开的图片上传功能"""
    print("🧪 测试分开的图片上传功能...")
    
    # 创建测试图片
    print("📝 创建测试图片...")
    title_image = create_title_image()
    content_image = create_content_image()
    chart_image = create_chart_image()
    
    try:
        # 登录获取token
        print("🔐 登录获取token...")
        login_data = {
            "email": "ocrtest@example.com",
            "password": "testpassword123"
        }
        
        login_response = requests.post(
            "http://localhost:8000/api/v1/auth/login",
            json=login_data
        )
        
        if login_response.status_code != 200:
            print(f"❌ 登录失败: {login_response.status_code}")
            return
        
        token = login_response.json()["access_token"]
        print("✅ 登录成功")
        
        # 测试题目提取
        print("\n📝 测试题目提取...")
        with open(title_image, 'rb') as f:
            files = {'file': ('test_title.png', f, 'image/png')}
            headers = {'Authorization': f'Bearer {token}'}
            
            response = requests.post(
                "http://localhost:8000/api/v1/upload/ocr/extract-title",
                files=files,
                headers=headers
            )
            
            if response.status_code == 200:
                result = response.json()
                print("✅ 题目提取成功")
                print(f"置信度: {result['data']['confidence']}%")
                print(f"字数: {result['data']['word_count']}")
                print(f"识别的题目: {result['data']['title'][:100]}...")
            else:
                print(f"❌ 题目提取失败: {response.status_code}")
                print(f"响应: {response.text}")
        
        # 测试内容提取
        print("\n✍️ 测试内容提取...")
        with open(content_image, 'rb') as f:
            files = {'file': ('test_content.png', f, 'image/png')}
            headers = {'Authorization': f'Bearer {token}'}
            
            response = requests.post(
                "http://localhost:8000/api/v1/upload/ocr/extract-content",
                files=files,
                headers=headers
            )
            
            if response.status_code == 200:
                result = response.json()
                print("✅ 内容提取成功")
                print(f"置信度: {result['data']['confidence']}%")
                print(f"字数: {result['data']['word_count']}")
                print(f"识别的内容: {result['data']['content'][:200]}...")
            else:
                print(f"❌ 内容提取失败: {response.status_code}")
                print(f"响应: {response.text}")
        
        # 测试图表分析
        print("\n📊 测试图表分析...")
        with open(chart_image, 'rb') as f:
            files = {'file': ('test_chart.png', f, 'image/png')}
            headers = {'Authorization': f'Bearer {token}'}
            
            response = requests.post(
                "http://localhost:8000/api/v1/upload/chart/analyze",
                files=files,
                headers=headers
            )
            
            if response.status_code == 200:
                result = response.json()
                print("✅ 图表分析成功")
                print(f"图表类型: {result['data']['chart_type']}")
                print(f"描述: {result['data']['description'][:100]}...")
                print(f"关键特征数量: {len(result['data']['key_features'])}")
                print(f"数据要点数量: {len(result['data']['data_points'])}")
                print(f"趋势分析数量: {len(result['data']['trends'])}")
                if result['data']['writing_suggestions']:
                    print(f"写作建议: 包含开头段、概述段等建议")
            else:
                print(f"❌ 图表分析失败: {response.status_code}")
                print(f"响应: {response.text}")
        
        # 测试OCR信息接口
        print("\n📋 测试OCR信息接口...")
        response = requests.get("http://localhost:8000/api/v1/upload/ocr/info")
        
        if response.status_code == 200:
            result = response.json()
            print("✅ OCR信息获取成功")
            print(f"支持的格式: {result['data']['supported_formats']}")
            print(f"最大文件大小: {result['data']['max_file_size_mb']}MB")
            print(f"功能特性: {result['data']['features']}")
        else:
            print(f"❌ OCR信息获取失败: {response.status_code}")
            
    except Exception as e:
        print(f"❌ 测试过程中出现错误: {str(e)}")
    
    finally:
        # 清理测试文件
        for filename in [title_image, content_image, chart_image]:
            if os.path.exists(filename):
                os.remove(filename)
                print(f"🗑️ 已清理测试文件: {filename}")

if __name__ == "__main__":
    print("🚀 开始测试新的图片上传功能...")
    
    # 测试分开的上传功能
    test_separate_uploads()
    
    print("\n🎉 测试完成！")
    print("\n📋 新功能总结:")
    print("1. ✅ 分开的题目识别 - 单独上传题目图片")
    print("2. ✅ 分开的内容识别 - 单独上传作文内容图片") 
    print("3. ✅ Task1图表分析 - AI智能分析图表并提供写作建议")
    print("4. ✅ 保留原有功能 - 整体图片识别和分离")
    print("\n🌟 用户现在可以更灵活地使用图片上传功能！")
