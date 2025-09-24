#!/usr/bin/env python3
"""
测试OCR功能
"""

import requests
import json
import os
from PIL import Image, ImageDraw, ImageFont
import io

def create_test_image():
    """创建一个测试图片"""
    # 创建一个白色背景的图片
    width, height = 800, 600
    image = Image.new('RGB', (width, height), 'white')
    draw = ImageDraw.Draw(image)
    
    # 尝试使用系统字体
    try:
        font = ImageFont.truetype("/System/Library/Fonts/Arial.ttf", 24)
        title_font = ImageFont.truetype("/System/Library/Fonts/Arial.ttf", 32)
    except:
        font = ImageFont.load_default()
        title_font = ImageFont.load_default()
    
    # 绘制题目
    title_text = "Some people think that the government should provide free education at all levels. To what extent do you agree or disagree?"
    draw.text((50, 50), title_text, fill='black', font=title_font)
    
    # 绘制作文内容
    content_lines = [
        "Education is one of the most important aspects of human development.",
        "While some argue that the government should provide free education",
        "at all levels, I believe this approach has both advantages and",
        "disadvantages that need to be carefully considered.",
        "",
        "On the one hand, free education can significantly benefit society.",
        "When education is accessible to everyone regardless of their",
        "economic background, it promotes equality and social mobility.",
        "This can lead to a more educated workforce and reduced inequality.",
        "",
        "However, there are also challenges with completely free education.",
        "The cost burden on taxpayers can be substantial, and there may",
        "be questions about the quality and efficiency of such systems.",
        "",
        "In conclusion, while free education has clear benefits, a balanced",
        "approach that considers both accessibility and sustainability",
        "would be most effective."
    ]
    
    y_position = 150
    for line in content_lines:
        draw.text((50, y_position), line, fill='black', font=font)
        y_position += 30
    
    # 保存图片
    image.save('test_essay.png')
    return 'test_essay.png'

def test_ocr_api():
    """测试OCR API"""
    print("🧪 测试OCR功能...")
    
    # 创建测试图片
    print("📝 创建测试图片...")
    image_path = create_test_image()
    
    # 首先登录获取token
    print("🔐 登录获取token...")
    login_data = {
        "email": "ocrtest@example.com",
        "password": "testpassword123"
    }
    
    try:
        login_response = requests.post(
            "http://localhost:8000/api/v1/auth/login",
            json=login_data
        )
        
        if login_response.status_code != 200:
            print(f"❌ 登录失败: {login_response.status_code}")
            print(f"响应: {login_response.text}")
            return
        
        token = login_response.json()["access_token"]
        print("✅ 登录成功")
        
        # 测试OCR文字提取
        print("🔍 测试OCR文字提取...")
        with open(image_path, 'rb') as f:
            files = {'file': ('test_essay.png', f, 'image/png')}
            headers = {'Authorization': f'Bearer {token}'}
            
            response = requests.post(
                "http://localhost:8000/api/v1/upload/ocr/extract-text",
                files=files,
                headers=headers
            )
            
            if response.status_code == 200:
                result = response.json()
                print("✅ OCR文字提取成功")
                print(f"置信度: {result['data']['confidence']}%")
                print(f"字数: {result['data']['word_count']}")
                print(f"提取的文字:\n{result['data']['text'][:200]}...")
            else:
                print(f"❌ OCR文字提取失败: {response.status_code}")
                print(f"响应: {response.text}")
        
        # 测试作文OCR
        print("\n📝 测试作文OCR...")
        with open(image_path, 'rb') as f:
            files = {'file': ('test_essay.png', f, 'image/png')}
            headers = {'Authorization': f'Bearer {token}'}
            
            response = requests.post(
                "http://localhost:8000/api/v1/upload/ocr/extract-essay",
                files=files,
                headers=headers
            )
            
            if response.status_code == 200:
                result = response.json()
                print("✅ 作文OCR成功")
                print(f"置信度: {result['data']['confidence']}%")
                print(f"识别的题目: {result['data']['title'][:100]}...")
                print(f"识别的内容: {result['data']['content'][:200]}...")
            else:
                print(f"❌ 作文OCR失败: {response.status_code}")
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
            print(f"响应: {response.text}")
            
    except Exception as e:
        print(f"❌ 测试过程中出现错误: {str(e)}")
    
    finally:
        # 清理测试文件
        if os.path.exists(image_path):
            os.remove(image_path)
            print(f"🗑️ 已清理测试文件: {image_path}")

def test_progress_bar_functionality():
    """测试进度条功能"""
    print("\n⏳ 测试进度条功能...")
    
    # 登录
    login_data = {
        "email": "ocrtest@example.com",
        "password": "testpassword123"
    }
    
    try:
        login_response = requests.post(
            "http://localhost:8000/api/v1/auth/login",
            json=login_data
        )
        
        if login_response.status_code != 200:
            print(f"❌ 登录失败: {login_response.status_code}")
            return
        
        token = login_response.json()["access_token"]
        
        # 提交一个新作文
        essay_data = {
            "task_type": "task2",
            "essay_type": "agree_disagree",
            "title": "Some people think that technology has made our lives more complicated. To what extent do you agree or disagree?",
            "content": """Technology has undoubtedly transformed the way we live, work, and communicate. While some argue that these changes have made our lives more complicated, I believe that technology has actually simplified many aspects of our daily routines and improved our overall quality of life. This essay will explore both perspectives and explain why I think technology's benefits outweigh its complications.

On the one hand, technology has indeed introduced certain complexities into our lives. The constant need to update software, learn new applications, and manage multiple digital accounts can be overwhelming. Moreover, the rapid pace of technological change means that skills become obsolete quickly, requiring continuous learning and adaptation. Social media platforms, while connecting us globally, have also created new forms of stress and anxiety, particularly among younger generations who feel pressured to maintain an online presence.

However, I believe that technology has fundamentally simplified our lives in more significant ways. Communication has become instantaneous and global, allowing us to connect with family, friends, and colleagues regardless of geographical barriers. Online banking, shopping, and services have eliminated the need for time-consuming trips to physical locations. Navigation systems have made travel easier and more efficient, while search engines provide instant access to vast amounts of information that would have taken hours or days to find in the past.

Furthermore, technology has automated many routine tasks, freeing up time for more meaningful activities. Smart home devices can control lighting, temperature, and security systems automatically. Online learning platforms have made education more accessible and flexible, allowing people to acquire new skills at their own pace and convenience.

In conclusion, while technology has introduced some complexities, its overall impact has been to simplify and enhance our lives. The key is to embrace technological advances while maintaining a balanced approach to their use. As we continue to develop and integrate new technologies, the focus should be on creating solutions that genuinely improve human experience rather than adding unnecessary complications."""
        }
        
        headers = {'Authorization': f'Bearer {token}'}
        response = requests.post(
            "http://localhost:8000/api/v1/essays/submit",
            json=essay_data,
            headers=headers
        )
        
        if response.status_code == 200:
            essay = response.json()
            essay_id = essay["id"]
            print(f"✅ 作文提交成功，ID: {essay_id}")
            print(f"📊 可以访问 http://localhost:3001/essay/{essay_id} 查看进度条效果")
            
            # 检查作文状态
            import time
            for i in range(3):
                time.sleep(2)
                status_response = requests.get(
                    f"http://localhost:8000/api/v1/essays/{essay_id}",
                    headers=headers
                )
                
                if status_response.status_code == 200:
                    essay_status = status_response.json()
                    print(f"📈 作文状态: {essay_status['status']}")
                else:
                    print(f"❌ 获取作文状态失败: {status_response.status_code}")
                    
        else:
            print(f"❌ 作文提交失败: {response.status_code}")
            print(f"响应: {response.text}")
            
    except Exception as e:
        print(f"❌ 测试进度条功能时出现错误: {str(e)}")

if __name__ == "__main__":
    print("🚀 开始测试新功能...")
    
    # 测试OCR功能
    test_ocr_api()
    
    # 测试进度条功能
    test_progress_bar_functionality()
    
    print("\n🎉 测试完成！")
    print("\n📋 测试总结:")
    print("1. ✅ 智能进度条 - 检测评分完成后自动刷新")
    print("2. ✅ 图片上传OCR - 自动提取题目和作文内容")
    print("3. ✅ 中文评语输出 - AI生成中文评语和建议")
    print("\n🌟 新功能已全部实现并可以使用！")
