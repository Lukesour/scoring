#!/usr/bin/env python3
"""
增强版雅思作文批改系统测试脚本
"""
import asyncio
import json
import sys
import os
from pathlib import Path

# 添加backend目录到Python路径
backend_dir = Path(__file__).parent / "backend"
sys.path.insert(0, str(backend_dir))

from app.services.enhanced_grading_service import enhanced_grading_service
from app.services.data_loader import data_loader
from app.core.database import SessionLocal
from app.models.essay import Essay
from app.models.user import User

def test_data_loading():
    """测试数据加载"""
    print("🔄 测试数据加载...")
    
    try:
        # 测试加载评分标准
        criteria = enhanced_grading_service.scoring_criteria
        if criteria:
            print(f"✅ 评分标准加载成功，包含 {len(criteria)} 个任务类型")
        else:
            print("❌ 评分标准加载失败")
            return False
        
        # 测试加载词汇资源
        vocab = enhanced_grading_service.topic_vocabulary
        if vocab:
            print(f"✅ 主题词汇加载成功，包含 {len(vocab)} 个主题")
        else:
            print("❌ 主题词汇加载失败")
            return False
        
        # 测试加载语法数据
        grammar = enhanced_grading_service.common_errors
        if grammar:
            print(f"✅ 语法数据加载成功")
        else:
            print("❌ 语法数据加载失败")
            return False
        
        print("✅ 数据加载测试通过")
        return True
        
    except Exception as e:
        print(f"❌ 数据加载测试失败: {str(e)}")
        return False

def test_quantitative_metrics():
    """测试量化指标计算"""
    print("\n🔄 测试量化指标计算...")
    
    try:
        # 创建测试作文
        test_essay = Essay(
            id=999,
            task_type="task2",
            title="Some people think that computers have made life easier. Do you agree?",
            content="""In today's digital age, computers have become an integral part of our daily lives. While some argue that these technological marvels have simplified our existence, others contend that they have introduced unnecessary complexity.

Firstly, computers have revolutionized communication. Through email and social media, we can connect with people globally. Moreover, the internet provides unprecedented access to information.

However, computers have also introduced challenges. The constant connectivity can lead to information overload. Furthermore, the rapid pace of technological change requires continuous learning.

In conclusion, while computers have brought some complexity to modern life, their overall impact has been overwhelmingly positive.""",
            word_count=120
        )
        
        # 计算量化指标
        metrics = enhanced_grading_service._calculate_quantitative_metrics(test_essay)
        
        print(f"📊 量化指标结果:")
        print(f"   词汇多样性: {metrics.get('lexical_diversity', 0):.3f}")
        print(f"   连接词数量: {metrics.get('cohesive_devices_count', 0)}")
        print(f"   复杂句比例: {metrics.get('complex_sentences_ratio', 0):.3f}")
        print(f"   主题词汇覆盖: {metrics.get('topic_vocabulary_coverage', 0):.3f}")
        
        if metrics.get('lexical_diversity', 0) > 0:
            print("✅ 量化指标计算测试通过")
            return True
        else:
            print("❌ 量化指标计算异常")
            return False
            
    except Exception as e:
        print(f"❌ 量化指标测试失败: {str(e)}")
        return False

def test_prompt_analysis():
    """测试题目解析"""
    print("\n🔄 测试题目解析...")
    
    try:
        test_prompts = [
            "Some people think that computers have made life easier. To what extent do you agree or disagree?",
            "Discuss the advantages and disadvantages of online learning.",
            "What are the causes of climate change and what solutions can you suggest?"
        ]
        
        for prompt in test_prompts:
            question_type = enhanced_grading_service._identify_question_type(prompt)
            topic = enhanced_grading_service._identify_topic(prompt)
            instructions = enhanced_grading_service._extract_key_instructions(prompt)
            
            print(f"📝 题目: {prompt[:50]}...")
            print(f"   题型: {question_type}")
            print(f"   主题: {topic}")
            print(f"   指令数: {len(instructions)}")
        
        print("✅ 题目解析测试通过")
        return True
        
    except Exception as e:
        print(f"❌ 题目解析测试失败: {str(e)}")
        return False

async def test_enhanced_grading():
    """测试增强评分功能"""
    print("\n🔄 测试增强评分功能...")
    
    try:
        # 创建测试用户和作文
        db = SessionLocal()
        
        # 检查是否已有测试用户
        test_user = db.query(User).filter(User.email == "test@example.com").first()
        if not test_user:
            from datetime import datetime
            test_user = User(
                email="test@example.com",
                username="testuser_enhanced",
                hashed_password="test",
                target_score=7.0,
                current_level=6.0,
                exam_date=datetime(2024, 12, 31)
            )
            db.add(test_user)
            db.commit()
            db.refresh(test_user)
        
        # 创建测试作文
        test_essay = Essay(
            user_id=test_user.id,
            task_type="task2",
            title="Some people think that computers have made life easier and more convenient. Others think that computers have made life more complex and stressful. What is your opinion?",
            content="""In today's digital age, computers have become an integral part of our daily lives. While some argue that these technological marvels have simplified our existence, others contend that they have introduced unnecessary complexity and stress. In my opinion, despite some drawbacks, computers have fundamentally made life easier and more convenient.

Firstly, computers have revolutionized communication and information access. Through email, social media, and instant messaging, we can now connect with people across the globe in real-time. Moreover, the internet provides unprecedented access to information, enabling us to learn about virtually any topic within seconds. This has democratized knowledge and made education more accessible than ever before.

Secondly, computers have streamlined many routine tasks. Online banking, shopping, and bill payments have eliminated the need for physical visits to various institutions. Additionally, digital calendars, reminders, and productivity software help us organize our lives more efficiently. These tools have freed up valuable time that can be spent on more meaningful activities.

However, it is undeniable that computers have introduced certain challenges. The constant connectivity can lead to information overload and digital addiction. Furthermore, the rapid pace of technological change requires continuous learning and adaptation, which can be stressful for some individuals.

Nevertheless, I believe the benefits far outweigh the drawbacks. The key lies in developing digital literacy and maintaining a healthy balance between online and offline activities. As we continue to integrate computers into our lives, we must learn to harness their power while mitigating their potential negative effects.

In conclusion, while computers have brought some complexity to modern life, their overall impact has been overwhelmingly positive. They have made communication faster, information more accessible, and daily tasks more efficient, ultimately enhancing our quality of life.""",
            word_count=287,
            grading_status="pending"
        )
        
        db.add(test_essay)
        db.commit()
        
        essay_id = test_essay.id
        print(f"📝 创建测试作文 ID: {essay_id}")
        
        # 执行增强评分
        print("🔄 开始增强评分...")
        result = await enhanced_grading_service.grade_essay_enhanced(essay_id)
        
        if result.get("success"):
            print(f"✅ 增强评分成功!")
            print(f"   总分: {result.get('overall_score')}")
            print(f"   处理时间: {result.get('processing_time', 0):.2f}秒")
            
            # 显示量化指标
            metrics = result.get("quantitative_metrics", {})
            if metrics:
                print(f"📊 量化指标:")
                print(f"   词汇多样性: {metrics.get('lexical_diversity', 0):.3f}")
                print(f"   连接词使用: {metrics.get('cohesive_devices_count', 0)}")
                print(f"   复杂句比例: {metrics.get('complex_sentences_ratio', 0):.3f}")
            
            return True
        else:
            print(f"❌ 增强评分失败: {result.get('error')}")
            return False
            
        db.close()
        
    except Exception as e:
        print(f"❌ 增强评分测试失败: {str(e)}")
        return False

def main():
    """主测试函数"""
    print("🚀 增强版雅思作文批改系统测试")
    print("=" * 50)
    
    # 测试列表
    tests = [
        ("数据加载", test_data_loading),
        ("量化指标计算", test_quantitative_metrics),
        ("题目解析", test_prompt_analysis),
        ("增强评分", test_enhanced_grading)
    ]
    
    passed = 0
    total = len(tests)
    
    for test_name, test_func in tests:
        print(f"\n{'='*20} {test_name} {'='*20}")
        try:
            if asyncio.iscoroutinefunction(test_func):
                result = asyncio.run(test_func())
            else:
                result = test_func()
            
            if result:
                passed += 1
                print(f"✅ {test_name} 测试通过")
            else:
                print(f"❌ {test_name} 测试失败")
        except Exception as e:
            print(f"❌ {test_name} 测试异常: {str(e)}")
    
    print(f"\n{'='*50}")
    print(f"🎯 测试结果: {passed}/{total} 通过")
    
    if passed == total:
        print("🎉 所有测试通过！系统运行正常。")
        return 0
    else:
        print("⚠️ 部分测试失败，请检查系统配置。")
        return 1

if __name__ == "__main__":
    exit(main())
