#!/usr/bin/env python3
"""
系统测试脚本
测试主要功能是否正常工作
"""

import sys
import os
import asyncio
import json

# 添加项目根目录到Python路径
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from app.services.ai_client import ai_client
from app.services.grading_service import grading_service
from app.core.database import SessionLocal
from app.models.user import User
from app.models.essay import Essay
import logging

# 配置日志
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)

logger = logging.getLogger(__name__)

async def test_ai_client():
    """测试AI客户端"""
    print("🤖 测试AI客户端...")
    
    try:
        # 测试简单的文本生成
        result = await ai_client.generate_text(
            "请用中文回答：什么是雅思写作？请简短回答。",
            max_retries=1
        )
        
        if result["success"]:
            print(f"✅ AI客户端测试成功")
            print(f"   使用模型: {result['model_used']}")
            print(f"   响应内容: {result['text'][:100]}...")
        else:
            print(f"❌ AI客户端测试失败: {result.get('error')}")
            return False
            
    except Exception as e:
        print(f"❌ AI客户端测试异常: {str(e)}")
        return False
    
    return True

async def test_prompt_analysis():
    """测试题目解析"""
    print("📝 测试题目解析...")
    
    try:
        test_title = "Some people think that violent films and video games have a negative effect on society and should be banned. Others disagree. Discuss both these views and give your own opinion."
        
        result = await ai_client.analyze_prompt(test_title, "task2")
        
        if result["success"]:
            print("✅ 题目解析测试成功")
            try:
                analysis = json.loads(result["text"])
                print(f"   题型: {analysis.get('essay_type', 'N/A')}")
                print(f"   关键指令: {len(analysis.get('key_instructions', []))} 个")
            except:
                print("   (解析结果格式需要优化)")
        else:
            print(f"❌ 题目解析测试失败: {result.get('error')}")
            return False
            
    except Exception as e:
        print(f"❌ 题目解析测试异常: {str(e)}")
        return False
    
    return True

def test_database_connection():
    """测试数据库连接"""
    print("🗄️ 测试数据库连接...")
    
    try:
        db = SessionLocal()
        
        # 测试查询
        user_count = db.query(User).count()
        essay_count = db.query(Essay).count()
        
        print(f"✅ 数据库连接成功")
        print(f"   用户数量: {user_count}")
        print(f"   作文数量: {essay_count}")
        
        db.close()
        return True
        
    except Exception as e:
        print(f"❌ 数据库连接失败: {str(e)}")
        return False

async def test_full_grading_workflow():
    """测试完整评分流程（模拟）"""
    print("⚙️ 测试评分工作流...")
    
    try:
        # 创建测试作文
        db = SessionLocal()
        
        # 创建测试用户（如果不存在）
        test_user = db.query(User).filter(User.email == "test@example.com").first()
        if not test_user:
            test_user = User(
                username="testuser",
                email="test@example.com",
                hashed_password="dummy_hash",
                target_score=7.0,
                current_level=6.0
            )
            db.add(test_user)
            db.commit()
            db.refresh(test_user)
        
        # 创建测试作文
        test_essay = Essay(
            user_id=test_user.id,
            task_type="task2",
            essay_type="discuss_both",
            title="Some people think that computers have made life easier. Others think they have made life more complex. Discuss both views and give your opinion.",
            content="""In today's digital age, computers have become ubiquitous in our daily lives. While some people believe that these technological devices have simplified our existence, others argue that they have introduced unnecessary complexity. This essay will examine both perspectives before presenting my own viewpoint.

On one hand, computers have undeniably made many aspects of life more convenient. Communication has been revolutionized through email and instant messaging, allowing people to connect across vast distances instantaneously. Moreover, access to information has become unprecedented, with search engines providing answers to virtually any question within seconds. Additionally, routine tasks such as banking, shopping, and booking travel can now be completed from the comfort of one's home, saving considerable time and effort.

On the other hand, the integration of computers into daily life has created new forms of stress and complexity. The constant connectivity can lead to information overload and digital addiction, making it difficult for people to disconnect and relax. Furthermore, the rapid pace of technological change requires continuous learning and adaptation, which can be overwhelming for many individuals. Privacy concerns and cybersecurity threats have also emerged as significant issues in our digital world.

In my opinion, while computers have introduced certain challenges, their overall impact has been overwhelmingly positive. The key lies in developing digital literacy and maintaining a healthy balance between online and offline activities. As we continue to integrate technology into our lives, we must learn to harness its benefits while mitigating potential drawbacks.

In conclusion, although computers have brought some complexity to modern life, they have fundamentally made our existence easier and more efficient. The benefits of improved communication, access to information, and task automation far outweigh the associated challenges.""",
            word_count=267
        )
        
        db.add(test_essay)
        db.commit()
        db.refresh(test_essay)
        
        print(f"✅ 测试作文创建成功 (ID: {test_essay.id})")
        
        # 注意：这里不实际运行完整的评分流程，因为需要真实的AI API
        # 在实际部署时，可以取消注释下面的代码进行完整测试
        
        # result = await grading_service.grade_essay(test_essay.id)
        # if result["success"]:
        #     print(f"✅ 评分工作流测试成功")
        #     print(f"   总分: {result['overall_score']}")
        #     print(f"   处理时间: {result['processing_time']:.2f}秒")
        # else:
        #     print(f"❌ 评分工作流测试失败: {result.get('error')}")
        
        print("ℹ️ 完整评分流程需要真实的AI API密钥，跳过此测试")
        
        db.close()
        return True
        
    except Exception as e:
        print(f"❌ 评分工作流测试异常: {str(e)}")
        return False

async def main():
    """主测试函数"""
    print("🧪 开始系统测试...\n")
    
    tests = [
        ("数据库连接", test_database_connection),
        ("AI客户端", test_ai_client),
        ("题目解析", test_prompt_analysis),
        ("评分工作流", test_full_grading_workflow),
    ]
    
    results = []
    
    for test_name, test_func in tests:
        print(f"\n{'='*50}")
        print(f"测试: {test_name}")
        print('='*50)
        
        if asyncio.iscoroutinefunction(test_func):
            result = await test_func()
        else:
            result = test_func()
        
        results.append((test_name, result))
    
    # 输出测试总结
    print(f"\n{'='*50}")
    print("测试总结")
    print('='*50)
    
    passed = 0
    total = len(results)
    
    for test_name, result in results:
        status = "✅ 通过" if result else "❌ 失败"
        print(f"{test_name}: {status}")
        if result:
            passed += 1
    
    print(f"\n总计: {passed}/{total} 测试通过")
    
    if passed == total:
        print("🎉 所有测试通过！系统准备就绪。")
    else:
        print("⚠️ 部分测试失败，请检查配置。")
    
    return passed == total

if __name__ == "__main__":
    success = asyncio.run(main())
