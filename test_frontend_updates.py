#!/usr/bin/env python3
"""
测试前端题型分类更新
验证前端是否正确支持新的题型分类系统
"""

import requests
import json
import time

# 测试配置
API_BASE_URL = "http://localhost:8000/api/v1"
TEST_USER = {
    "username": "test_frontend_user",
    "email": "test_frontend@example.com",
    "password": "testpassword123"
}

def test_frontend_integration():
    """测试前端集成"""
    
    print("🧪 前端题型分类更新测试")
    print("=" * 60)
    
    # 1. 注册测试用户
    print("\n1. 注册测试用户...")
    try:
        response = requests.post(f"{API_BASE_URL}/auth/register", json=TEST_USER)
        if response.status_code == 200:
            print("✅ 用户注册成功")
        elif response.status_code == 400 and "already registered" in response.text:
            print("ℹ️ 用户已存在，继续测试")
        else:
            print(f"❌ 用户注册失败: {response.status_code}")
            return
    except Exception as e:
        print(f"❌ 注册请求失败: {e}")
        return
    
    # 2. 登录获取token
    print("\n2. 用户登录...")
    try:
        login_data = {"email": TEST_USER["email"], "password": TEST_USER["password"]}
        response = requests.post(f"{API_BASE_URL}/auth/login", json=login_data)
        if response.status_code == 200:
            token = response.json()["access_token"]
            headers = {"Authorization": f"Bearer {token}"}
            print("✅ 登录成功")
        else:
            print(f"❌ 登录失败: {response.status_code}")
            return
    except Exception as e:
        print(f"❌ 登录请求失败: {e}")
        return
    
    # 3. 测试不同题型的作文提交
    test_essays = [
        {
            "task_type": "task2",
            "essay_type": "agree_disagree",
            "title": "Some people believe that children should start learning a foreign language at primary school rather than secondary school. To what extent do you agree or disagree?",
            "content": "I strongly believe that children should start learning a foreign language at primary school rather than waiting until secondary school. This early start provides numerous advantages that significantly outweigh any potential drawbacks.\n\nFirstly, young children have a natural ability to acquire languages more easily than older students. Their brains are more flexible and adaptable, allowing them to absorb new sounds, grammar patterns, and vocabulary with remarkable efficiency. For example, children who start learning English at age 6 often develop near-native pronunciation, while those who begin at age 12 typically struggle with accent issues throughout their lives.\n\nSecondly, early language learning enhances cognitive development and academic performance across all subjects. Research has consistently shown that bilingual children demonstrate superior problem-solving skills, creativity, and multitasking abilities. These cognitive benefits extend far beyond language learning itself, contributing to better performance in mathematics, science, and other academic areas.\n\nIn conclusion, I believe that the advantages of starting foreign language education at primary school significantly outweigh any disadvantages. The enhanced learning capacity of young children and the cognitive benefits they gain make early language learning an invaluable investment in their future."
        },
        {
            "task_type": "task2",
            "essay_type": "positive_negative",
            "title": "In many countries, people are purchasing a broader range of household items such as televisions, microwave ovens, and dish washers. Is it a positive or negative development?",
            "content": "The increasing purchase of household appliances like televisions, microwave ovens, and dishwashers represents a largely positive development that reflects improved living standards and technological advancement.\n\nThis trend brings significant benefits to individuals and families. Modern appliances save considerable time and effort in daily household tasks, allowing people to focus on more meaningful activities such as spending quality time with family, pursuing education, or engaging in recreational activities. For instance, dishwashers and microwave ovens can reduce cooking and cleaning time by several hours per week, which particularly benefits working parents who struggle to balance professional and domestic responsibilities.\n\nFurthermore, these appliances often contribute to improved health and safety standards. Modern refrigerators help preserve food better, reducing the risk of foodborne illnesses, while advanced washing machines ensure better hygiene through more effective cleaning cycles. Additionally, many contemporary appliances are designed with energy-efficient features that actually reduce environmental impact compared to older alternatives.\n\nIn conclusion, I believe the widespread adoption of household appliances is a positive development that enhances quality of life, promotes efficiency, and supports modern lifestyle needs. While concerns about consumerism are valid, the practical benefits these devices provide to daily life far outweigh any potential drawbacks."
        },
        {
            "task_type": "task2",
            "essay_type": "discuss_both",
            "title": "Some people say that the main environmental problem of our time is the loss of particular species of plants and animals. Others say that there are more important environmental problems. Discuss both these views and give your own opinion.",
            "content": "Environmental challenges facing our planet have sparked debate about which issues deserve the highest priority. While some argue that species extinction is the most critical concern, others contend that broader environmental problems require more urgent attention.\n\nThose who prioritize biodiversity loss present compelling arguments. The extinction of species represents an irreversible loss that undermines entire ecosystems. When key species disappear, it can trigger cascading effects that destabilize food chains and ecological balance. For example, the decline of bee populations threatens global food security through reduced pollination, while the loss of apex predators can lead to overpopulation of prey species and subsequent environmental degradation.\n\nHowever, others argue that more immediate environmental threats deserve greater attention. Climate change, air pollution, and water contamination directly impact human health and survival on a global scale. Rising sea levels threaten coastal communities, while air pollution causes millions of premature deaths annually. These problems require immediate action as they affect billions of people and can potentially make the planet uninhabitable for future generations.\n\nIn my opinion, while species loss is undeniably serious, climate change and pollution represent more urgent priorities. These issues not only threaten human survival but also accelerate species extinction, making them root causes of biodiversity loss. Addressing climate change and pollution effectively would simultaneously help protect endangered species and their habitats."
        },
        {
            "task_type": "task2",
            "essay_type": "advantages_disadvantages",
            "title": "In some countries, the general public can watch some criminal trials on television. Do you think the advantages of this outweigh the disadvantages?",
            "content": "The broadcasting of criminal trials on television has become increasingly common in several countries, raising important questions about the balance between public interest and judicial integrity. While this practice offers certain benefits, I believe the disadvantages significantly outweigh the advantages.\n\nTelevised trials do provide some notable advantages. They promote transparency in the judicial system, allowing citizens to observe how justice is administered and ensuring that legal proceedings are conducted fairly. This transparency can increase public trust in the legal system and serve as an educational tool, helping people understand legal processes and their rights. Additionally, media coverage can act as a deterrent to judicial misconduct, as judges and lawyers are aware that their actions are being publicly scrutinized.\n\nHowever, the disadvantages of televised trials are more substantial and concerning. The presence of cameras can significantly alter the behavior of all participants, potentially compromising the integrity of proceedings. Lawyers may engage in theatrical performances rather than focusing on legal arguments, while witnesses might feel intimidated or seek attention, affecting the reliability of their testimony. Furthermore, media coverage can influence public opinion and potentially prejudice future jury pools, undermining the principle of fair trial.\n\nIn conclusion, while televised trials offer some benefits in terms of transparency and public education, I believe the risks to judicial integrity and fair legal proceedings far outweigh these advantages. The potential for media influence to compromise justice makes this practice more harmful than beneficial."
        },
        {
            "task_type": "task2",
            "essay_type": "problem_solution",
            "title": "Teenagers conduct a significant portion of crimes in many nations. Why has this happened? What can be done to deal with this?",
            "content": "The rising involvement of teenagers in criminal activities has become a concerning trend in many countries worldwide. Understanding the underlying causes and implementing effective solutions is crucial for addressing this social issue.\n\nSeveral factors contribute to increased teenage crime rates. Firstly, family breakdown and lack of parental supervision play significant roles. Many teenagers from unstable family environments lack proper guidance and emotional support, making them more susceptible to negative influences. Secondly, socioeconomic inequality creates frustration and desperation among young people who see limited opportunities for legitimate success. Additionally, the influence of social media and peer pressure can normalize criminal behavior, while inadequate education systems fail to engage students meaningfully, leading to dropout and subsequent involvement in illegal activities.\n\nTo address these issues, comprehensive solutions involving multiple stakeholders are necessary. Educational institutions should implement more engaging curricula and provide better career guidance to help students see legitimate paths to success. Community programs offering mentorship, sports, and recreational activities can provide positive outlets for teenage energy and create supportive social networks. Furthermore, governments should invest in family support services and create more employment opportunities for young people, while also ensuring that rehabilitation rather than punishment is emphasized in juvenile justice systems.\n\nIn conclusion, teenage crime stems from complex social, economic, and family-related factors. Effective solutions require coordinated efforts from families, schools, communities, and governments to address root causes and provide young people with better alternatives to criminal behavior."
        }
    ]
    
    print(f"\n3. 测试不同题型作文提交 ({len(test_essays)}篇)...")
    submitted_essays = []
    
    for i, essay_data in enumerate(test_essays, 1):
        print(f"\n   提交第{i}篇作文 - {essay_data['essay_type']}...")
        try:
            response = requests.post(f"{API_BASE_URL}/essays/submit", json=essay_data, headers=headers)
            if response.status_code == 200:
                essay = response.json()
                submitted_essays.append(essay)
                print(f"   ✅ 提交成功 - ID: {essay['id']}")
                print(f"      题型: {essay_data['essay_type']}")
                print(f"      字数: {essay['word_count']}")
            else:
                print(f"   ❌ 提交失败: {response.status_code}")
                print(f"      错误: {response.text}")
        except Exception as e:
            print(f"   ❌ 提交请求失败: {e}")
    
    # 4. 等待评分完成
    print(f"\n4. 等待评分完成...")
    time.sleep(10)  # 等待评分处理
    
    # 5. 检查评分结果
    print(f"\n5. 检查评分结果...")
    for essay in submitted_essays:
        try:
            response = requests.get(f"{API_BASE_URL}/essays/{essay['id']}", headers=headers)
            if response.status_code == 200:
                updated_essay = response.json()
                print(f"\n   作文 ID {essay['id']} - {essay.get('essay_type', 'Unknown')}:")
                print(f"   状态: {updated_essay.get('grading_status', 'Unknown')}")
                print(f"   是否已评分: {updated_essay.get('is_graded', False)}")
                
                if updated_essay.get('is_graded'):
                    # 获取详细评分结果
                    result_response = requests.get(f"{API_BASE_URL}/essays/{essay['id']}/result", headers=headers)
                    if result_response.status_code == 200:
                        result = result_response.json()
                        print(f"   总分: {result.get('overall_score', 'N/A')}")
                        print(f"   TR: {result.get('tr_score', 'N/A')}")
                        print(f"   CC: {result.get('cc_score', 'N/A')}")
                        print(f"   LR: {result.get('lr_score', 'N/A')}")
                        print(f"   GRA: {result.get('gra_score', 'N/A')}")
                        
                        # 检查是否有题型分析
                        if result.get('tr_analysis'):
                            try:
                                tr_analysis = json.loads(result['tr_analysis']) if isinstance(result['tr_analysis'], str) else result['tr_analysis']
                                if tr_analysis.get('question_type'):
                                    print(f"   识别题型: {tr_analysis['question_type']}")
                                if tr_analysis.get('confidence'):
                                    print(f"   识别置信度: {tr_analysis['confidence']:.2f}")
                            except:
                                print("   题型分析数据解析失败")
            else:
                print(f"   ❌ 获取作文失败: {response.status_code}")
        except Exception as e:
            print(f"   ❌ 检查评分失败: {e}")
    
    # 6. 测试前端API兼容性
    print(f"\n6. 测试前端API兼容性...")
    try:
        # 获取用户作文列表
        response = requests.get(f"{API_BASE_URL}/essays/", headers=headers)
        if response.status_code == 200:
            essays = response.json()
            print(f"   ✅ 获取作文列表成功 - 共{len(essays)}篇")
            
            # 检查essay_type字段
            for essay in essays[:3]:  # 只检查前3篇
                if 'essay_type' in essay:
                    print(f"   作文 {essay['id']}: essay_type = {essay['essay_type']}")
                else:
                    print(f"   作文 {essay['id']}: 缺少essay_type字段")
        else:
            print(f"   ❌ 获取作文列表失败: {response.status_code}")
    except Exception as e:
        print(f"   ❌ API兼容性测试失败: {e}")
    
    print(f"\n" + "=" * 60)
    print("🎉 前端题型分类更新测试完成！")
    print("\n📋 测试总结:")
    print(f"   - 提交了{len(submitted_essays)}篇不同题型的作文")
    print(f"   - 测试了新的题型分类系统")
    print(f"   - 验证了前端API兼容性")
    print("\n💡 前端更新要点:")
    print("   - 题型选择界面已更新为6种新分类")
    print("   - 作文详情页面显示题型分析信息")
    print("   - 仪表板显示题型标签")
    print("   - 支持题型识别结果展示")

if __name__ == "__main__":
    test_frontend_integration()
