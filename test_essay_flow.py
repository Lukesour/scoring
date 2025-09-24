#!/usr/bin/env python3
"""
测试雅思作文批改系统的完整流程
"""

import requests
import json
import time

BASE_URL = "http://localhost:8000/api/v1"

def test_complete_flow():
    """测试完整的作文提交和评分流程"""
    
    # 1. 注册用户
    print("1. 注册测试用户...")
    register_data = {
        "username": "testuser",
        "email": "testuser@example.com",
        "password": "testpassword123",
        "target_score": 7.0,
        "current_level": 6.0,
        "exam_date": "2024-12-01"
    }
    
    try:
        response = requests.post(f"{BASE_URL}/auth/register", json=register_data)
        if response.status_code == 200:
            print("✅ 用户注册成功")
        else:
            print(f"⚠️ 用户可能已存在: {response.status_code}")
    except Exception as e:
        print(f"❌ 注册失败: {e}")
        return
    
    # 2. 登录获取token
    print("2. 用户登录...")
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
    
    # 3. 提交作文
    print("3. 提交作文...")
    essay_data = {
        "task_type": "task2",
        "essay_type": "agree_disagree",
        "title": "Some people think that the government should provide free education at all levels. To what extent do you agree or disagree?",
        "content": """Education is one of the most important aspects of human development, and there is an ongoing debate about whether governments should provide free education at all levels. I strongly agree that governments should offer free education from primary school through university level.

Firstly, free education ensures equal opportunities for all citizens regardless of their economic background. When education is free, talented students from low-income families can pursue their studies without financial barriers. This creates a more equitable society where success is based on merit rather than wealth. For example, countries like Finland and Germany have implemented free education systems that have resulted in high literacy rates and reduced social inequality.

Secondly, investing in free education benefits the entire economy. When more people have access to quality education, the workforce becomes more skilled and productive. This leads to innovation, economic growth, and increased tax revenue that can fund public services. South Korea's investment in free education has transformed it from a developing country to a technological powerhouse within a few decades.

However, some argue that free education is too expensive for governments to maintain. While it is true that education requires significant public investment, the long-term benefits far outweigh the costs. Moreover, governments can implement progressive taxation systems where those who benefit most from free education contribute more to society through higher taxes.

In conclusion, I believe that free education at all levels is not only morally right but also economically beneficial. Governments should prioritize education funding as it is an investment in the nation's future prosperity and social cohesion."""
    }
    
    try:
        response = requests.post(f"{BASE_URL}/essays/submit", json=essay_data, headers=headers)
        if response.status_code == 200:
            essay_response = response.json()
            essay_id = essay_response["id"]
            print(f"✅ 作文提交成功，ID: {essay_id}")
        else:
            print(f"❌ 作文提交失败: {response.status_code} - {response.text}")
            return
    except Exception as e:
        print(f"❌ 作文提交失败: {e}")
        return
    
    # 4. 等待评分完成
    print("4. 等待AI评分...")
    max_wait_time = 120  # 最多等待2分钟
    start_time = time.time()
    
    while time.time() - start_time < max_wait_time:
        try:
            response = requests.get(f"{BASE_URL}/essays/{essay_id}", headers=headers)
            if response.status_code == 200:
                essay_data = response.json()
                status = essay_data.get("status", "pending")
                print(f"   当前状态: {status}")
                
                if status == "completed":
                    print("✅ 评分完成！")
                    break
                elif status == "failed":
                    print("❌ 评分失败")
                    return
                else:
                    print("   评分进行中，等待10秒...")
                    time.sleep(10)
            else:
                print(f"❌ 获取作文状态失败: {response.status_code}")
                return
        except Exception as e:
            print(f"❌ 检查状态失败: {e}")
            return
    else:
        print("⏰ 评分超时")
        return
    
    # 5. 获取评分结果
    print("5. 获取评分结果...")
    try:
        response = requests.get(f"{BASE_URL}/essays/{essay_id}", headers=headers)
        if response.status_code == 200:
            essay_with_result = response.json()
            grading_result = essay_with_result.get("grading_result")
            
            if grading_result:
                print("✅ 评分结果:")
                print(f"   总分: {grading_result['overall_score']}")
                print(f"   TR分数: {grading_result['tr_score']}")
                print(f"   CC分数: {grading_result['cc_score']}")
                print(f"   LR分数: {grading_result['lr_score']}")
                print(f"   GRA分数: {grading_result['gra_score']}")
                print(f"   总体评语: {grading_result.get('overall_comment', 'N/A')}")
                
                if grading_result.get('improvement_suggestions'):
                    print("   改进建议:")
                    for i, suggestion in enumerate(grading_result['improvement_suggestions'], 1):
                        print(f"     {i}. {suggestion}")
            else:
                print("❌ 未找到评分结果")
        else:
            print(f"❌ 获取评分结果失败: {response.status_code}")
    except Exception as e:
        print(f"❌ 获取评分结果失败: {e}")
    
    # 6. 测试前端页面访问
    print("6. 测试前端页面...")
    try:
        response = requests.get(f"http://localhost:3000/essay/{essay_id}")
        if response.status_code == 200:
            print("✅ 前端页面可以正常访问")
        else:
            print(f"❌ 前端页面访问失败: {response.status_code}")
    except Exception as e:
        print(f"❌ 前端页面访问失败: {e}")
    
    print("\n🎉 测试完成！")

if __name__ == "__main__":
    test_complete_flow()
