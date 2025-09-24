#!/usr/bin/env python3
"""
测试新功能：中文评语和进度条
"""

import requests
import json
import time

BASE_URL = "http://localhost:8000/api/v1"

def test_new_essay_submission():
    """测试新作文提交，查看中文评语和进度条效果"""
    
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
    
    # 2. 提交新作文
    print("2. 提交新作文...")
    essay_data = {
        "task_type": "task2",
        "essay_type": "problem_solution",
        "title": "Many cities around the world are facing serious air pollution problems. What are the causes of this problem and what solutions can you suggest?",
        "content": """Air pollution has become one of the most pressing environmental issues in urban areas worldwide. This essay will examine the primary causes of air pollution in cities and propose several practical solutions to address this growing concern.

The main causes of urban air pollution can be attributed to several factors. Firstly, vehicle emissions constitute the largest source of air pollutants in most cities. The increasing number of cars, buses, and motorcycles burning fossil fuels releases harmful substances such as carbon monoxide, nitrogen oxides, and particulate matter into the atmosphere. Secondly, industrial activities contribute significantly to air contamination. Factories and power plants that burn coal or oil emit large quantities of sulfur dioxide and other toxic chemicals. Additionally, construction activities generate dust and debris that further deteriorate air quality.

To tackle these problems, governments and individuals must work together to implement comprehensive solutions. One effective approach is to promote the use of public transportation and electric vehicles. Cities like Copenhagen and Amsterdam have successfully reduced emissions by investing in efficient public transit systems and encouraging cycling. Furthermore, governments should enforce stricter environmental regulations on industries, requiring them to install advanced filtration systems and transition to cleaner energy sources such as solar and wind power.

Another crucial solution involves urban planning and green initiatives. Creating more green spaces and parks can help absorb pollutants and improve air quality naturally. Cities should also implement car-free zones in downtown areas and promote remote working to reduce traffic congestion during peak hours.

In conclusion, while air pollution in cities stems from multiple sources including transportation and industrial activities, it can be effectively addressed through a combination of policy changes, technological improvements, and individual behavioral modifications. Only through coordinated efforts can we ensure cleaner air for future generations."""
    }
    
    try:
        response = requests.post(f"{BASE_URL}/essays/submit", json=essay_data, headers=headers)
        if response.status_code == 200:
            essay_response = response.json()
            essay_id = essay_response["id"]
            print(f"✅ 作文提交成功，ID: {essay_id}")
            print(f"🌐 请访问前端页面查看进度条: http://localhost:3000/essay/{essay_id}")
            return essay_id
        else:
            print(f"❌ 作文提交失败: {response.status_code} - {response.text}")
            return None
    except Exception as e:
        print(f"❌ 作文提交失败: {e}")
        return None

def check_chinese_output(essay_id):
    """检查评语是否为中文"""
    print(f"\n3. 等待评分完成并检查中文评语...")
    
    headers = {
        "Authorization": f"Bearer {access_token}",
        "Content-Type": "application/json"
    }
    
    max_wait_time = 300  # 最多等待5分钟
    start_time = time.time()
    
    while time.time() - start_time < max_wait_time:
        try:
            response = requests.get(f"{BASE_URL}/essays/{essay_id}", headers=headers)
            if response.status_code == 200:
                essay_data = response.json()
                status = essay_data.get("status", "pending")
                print(f"   当前状态: {status}")
                
                if status == "completed":
                    grading_result = essay_data.get("grading_result")
                    if grading_result:
                        print("✅ 评分完成！检查中文评语:")
                        comment = grading_result.get("overall_comment", "")
                        print(f"评语长度: {len(comment)} 字符")
                        print(f"评语预览: {comment[:200]}...")
                        
                        # 检查是否包含中文
                        chinese_chars = sum(1 for char in comment if '\u4e00' <= char <= '\u9fff')
                        if chinese_chars > 50:
                            print("✅ 评语包含中文内容")
                        else:
                            print("⚠️ 评语可能不是中文")
                        
                        return True
                    break
                elif status == "failed":
                    print("❌ 评分失败")
                    return False
                else:
                    print("   评分进行中，等待10秒...")
                    time.sleep(10)
            else:
                print(f"❌ 获取作文状态失败: {response.status_code}")
                return False
        except Exception as e:
            print(f"❌ 检查状态失败: {e}")
            return False
    else:
        print("⏰ 评分超时")
        return False

if __name__ == "__main__":
    essay_id = test_new_essay_submission()
    if essay_id:
        print(f"\n🎯 测试说明:")
        print(f"1. 访问 http://localhost:3000/essay/{essay_id} 查看进度条效果")
        print(f"2. 进度条会模拟3分钟的评分过程")
        print(f"3. 完成后会自动刷新显示中文评语")
        print(f"4. 评语将包含：总体评语、主要优点、主要不足、优先改进建议")
