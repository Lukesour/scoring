#!/usr/bin/env python3
"""
测试中文评语输出
"""

import requests
import json

BASE_URL = "http://localhost:8000/api/v1"

def test_chinese_output():
    """测试新的中文评语功能"""
    
    # 1. 登录获取token
    print("1. 用户登录...")
    login_data = {
        "email": "testuser@example.com",
        "password": "testpassword123"
    }
    
    try:
        response = requests.post(f"{BASE_URL}/auth/login", json=login_data)
        if response.status_code == 200:
            token_data = response.json()
            access_token = token_data["access_token"]
            print("✅ 登录成功")
        else:
            print(f"❌ 登录失败: {response.status_code} - {response.text}")
            return
    except Exception as e:
        print(f"❌ 登录失败: {e}")
        return
    
    # 设置认证头
    headers = {
        "Authorization": f"Bearer {access_token}",
        "Content-Type": "application/json"
    }
    
    # 2. 提交简短作文测试中文评语
    print("2. 提交测试作文...")
    essay_data = {
        "task_type": "task2",
        "essay_type": "agree_disagree",
        "title": "Some people believe that technology has made our lives easier. Do you agree or disagree?",
        "content": """Technology has significantly transformed our daily lives in recent decades. I strongly agree that technology has made our lives much easier in many important ways.

Firstly, communication has become incredibly convenient and efficient. With smartphones and the internet, we can instantly connect with people anywhere in the world through various platforms. Video calls, messaging apps, and social media platforms allow us to maintain relationships and share information effortlessly. This level of connectivity was completely impossible just a few decades ago when people relied on letters and expensive long-distance phone calls.

Secondly, technology has simplified many routine tasks and daily activities. Online shopping saves us considerable time and effort by allowing us to purchase goods from the comfort of our homes. GPS navigation systems help us find our way easily in unfamiliar places, eliminating the stress of getting lost. Smart home devices can control lighting, temperature, and security systems automatically, making our living spaces more comfortable and secure. These technological innovations free up our valuable time for more meaningful activities like spending time with family or pursuing hobbies.

Furthermore, technology has revolutionized education and work environments. Online learning platforms provide access to knowledge and skills that were previously unavailable to many people. Remote work capabilities have given employees more flexibility and better work-life balance, especially during challenging times like the pandemic.

However, some critics argue that technology has created new problems such as digital addiction, privacy concerns, and social isolation. While these issues certainly exist and deserve attention, the overall benefits far outweigh the drawbacks. We simply need to use technology wisely and responsibly, setting appropriate boundaries and maintaining awareness of its potential negative effects.

In conclusion, technology has undoubtedly made our lives easier by improving communication, automating routine tasks, enhancing education, and providing convenient solutions to everyday challenges. The key is to embrace these benefits while being mindful of potential risks and using technology as a tool to enhance rather than replace human connections and experiences."""
    }
    
    try:
        response = requests.post(f"{BASE_URL}/essays/submit", json=essay_data, headers=headers)
        if response.status_code == 200:
            essay_response = response.json()
            essay_id = essay_response["id"]
            print(f"✅ 作文提交成功，ID: {essay_id}")
            print(f"🌐 请访问前端页面查看进度条: http://localhost:3000/essay/{essay_id}")
            print(f"📝 这篇作文将使用更新后的中文prompt进行评分")
            return essay_id
        else:
            print(f"❌ 作文提交失败: {response.status_code} - {response.text}")
            return None
    except Exception as e:
        print(f"❌ 作文提交失败: {e}")
        return None

if __name__ == "__main__":
    essay_id = test_chinese_output()
    if essay_id:
        print(f"\n🎯 测试说明:")
        print(f"1. 访问 http://localhost:3000/essay/{essay_id} 查看进度条效果")
        print(f"2. 等待3分钟后查看中文评语")
        print(f"3. 评语应该包含：")
        print(f"   - 用中文写的总体评语")
        print(f"   - 用中文列出的主要优点")
        print(f"   - 用中文列出的主要不足")
        print(f"   - 用中文写的优先改进建议")
