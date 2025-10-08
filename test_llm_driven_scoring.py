#!/usr/bin/env python3
"""
测试LLM驱动的IELTS评分系统
验证新的评分架构是否正确工作，包括AI优先评分、规则备选、标准化提示等功能
"""

import asyncio
import sys
import os
import json
import logging
from typing import Dict, Any

# 添加项目路径
sys.path.append(os.path.join(os.path.dirname(__file__), 'backend'))

from backend.app.models.essay import Essay
from backend.app.services.grading_service import GradingService
from backend.app.services.ai_driven_grading_service import ai_driven_grading_service
from backend.app.services.standards_based_grading_service import standards_based_grading_service
from backend.app.services.enhanced_grading_service import enhanced_grading_service

# 配置日志
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

class LLMDrivenScoringTester:
    """LLM驱动评分系统测试器"""
    
    def __init__(self):
        self.grading_service = GradingService()
        
    def create_test_essay(self, title: str, content: str, task_type: str = "task2") -> Essay:
        """创建测试作文对象"""
        essay = Essay()
        essay.id = 999  # 测试ID
        essay.title = title
        essay.content = content
        essay.task_type = task_type
        essay.word_count = len(content.split())
        essay.grading_status = "pending"
        return essay
    
    async def test_ai_driven_scoring(self):
        """测试AI驱动评分"""
        print("\n" + "="*60)
        print("测试 AI 驱动评分系统")
        print("="*60)
        
        # 测试作文1：高质量作文
        high_quality_essay = self.create_test_essay(
            title="Some people believe that technology has made our lives easier, while others think it has made our lives more complicated. Discuss both views and give your own opinion.",
            content="""
            In today's rapidly evolving world, technology has become an integral part of our daily lives. While some argue that technological advancements have simplified our existence, others contend that they have introduced unnecessary complexity. This essay will examine both perspectives before presenting my own viewpoint.

            Those who believe technology has made life easier point to numerous conveniences it has brought. For instance, smartphones allow us to communicate instantly with people across the globe, access vast amounts of information, and perform multiple tasks simultaneously. Online banking has eliminated the need for physical visits to banks, while e-commerce platforms enable us to shop from the comfort of our homes. Furthermore, medical technology has revolutionized healthcare, making diagnoses more accurate and treatments more effective.

            Conversely, critics argue that technology has complicated our lives in several ways. The constant connectivity demanded by modern devices can lead to information overload and increased stress levels. Many people find themselves overwhelmed by the sheer number of applications, updates, and digital tasks they must manage daily. Additionally, the rapid pace of technological change means that skills become obsolete quickly, forcing individuals to continuously adapt and learn new systems.

            In my opinion, while technology has indeed introduced certain complexities, its benefits far outweigh the drawbacks. The key lies in learning to use technology wisely and maintaining a healthy balance. Rather than allowing technology to control our lives, we should harness its power to enhance our productivity and well-being while being mindful of its potential negative effects.

            In conclusion, although technology has brought both simplification and complexity to our lives, I believe that with proper management and awareness, it serves as a valuable tool that ultimately makes our lives easier and more efficient.
            """
        )
        
        try:
            # 测试AI驱动评分
            print("测试高质量作文的AI驱动评分...")
            result = await ai_driven_grading_service.grade_essay_ai_driven(high_quality_essay.id)
            
            if result.get("success"):
                scores = result.get("scores", {})
                print(f"✅ AI驱动评分成功")
                print(f"   TR分数: {scores.get('tr_score', 'N/A')}")
                print(f"   CC分数: {scores.get('cc_score', 'N/A')}")
                print(f"   LR分数: {scores.get('lr_score', 'N/A')}")
                print(f"   GRA分数: {scores.get('gra_score', 'N/A')}")
                print(f"   总分: {scores.get('overall_score', 'N/A')}")
                print(f"   使用模型: {result.get('model_used', 'N/A')}")
                print(f"   处理时间: {result.get('processing_time', 'N/A'):.2f}秒")
            else:
                print("❌ AI驱动评分失败")
                
        except Exception as e:
            print(f"❌ AI驱动评分出现异常: {str(e)}")
    
    async def test_standards_based_scoring(self):
        """测试基于标准的评分"""
        print("\n" + "="*60)
        print("测试基于官方标准的评分系统")
        print("="*60)
        
        # 测试作文2：中等质量作文
        medium_quality_essay = self.create_test_essay(
            title="Do you agree or disagree with the following statement: Social media has more negative effects than positive effects on society.",
            content="""
            Social media is very popular today. Many people use Facebook, Instagram and Twitter every day. Some people think social media is good, but other people think it is bad for society.

            I think social media has more bad effects than good effects. First, social media makes people spend too much time on their phones. They don't talk to their family and friends in real life. This is not good for relationships. Second, social media has fake news. People read wrong information and believe it. This causes problems in society.

            However, social media also has some good points. People can talk to friends who live far away. They can share photos and videos with family. Business can advertise their products easily. Students can learn new things from educational videos.

            But I still think the bad effects are more than good effects. Social media makes people compare themselves to others. This makes them feel sad and not confident. Also, young people spend too much time looking at their phones instead of studying or playing sports.

            In conclusion, I disagree with social media having more positive effects. The negative effects like addiction, fake news, and social comparison are more serious problems for our society.
            """
        )
        
        try:
            # 测试基于标准的评分
            print("测试中等质量作文的标准化评分...")
            result = await standards_based_grading_service.grade_essay_standards_based(medium_quality_essay.id)
            
            if result.get("success"):
                scores = result.get("scores", {})
                print(f"✅ 标准化评分成功")
                print(f"   TR分数: {scores.get('tr_score', 'N/A')}")
                print(f"   CC分数: {scores.get('cc_score', 'N/A')}")
                print(f"   LR分数: {scores.get('lr_score', 'N/A')}")
                print(f"   GRA分数: {scores.get('gra_score', 'N/A')}")
                print(f"   总分: {scores.get('overall_score', 'N/A')}")
                print(f"   使用模型: {result.get('model_used', 'N/A')}")
                print(f"   处理时间: {result.get('processing_time', 'N/A'):.2f}秒")
            else:
                print("❌ 标准化评分失败")
                
        except Exception as e:
            print(f"❌ 标准化评分出现异常: {str(e)}")
    
    async def test_enhanced_scoring_with_new_weights(self):
        """测试增强评分系统的新权重分配"""
        print("\n" + "="*60)
        print("测试增强评分系统（新权重：AI 70%, 规则 30%）")
        print("="*60)
        
        # 测试作文3：复杂题目
        complex_essay = self.create_test_essay(
            title="Some people think that governments should spend money on faster means of public transport. However, others think that there are other more important priorities for public money. Discuss both views and give your opinion.",
            content="""
            The allocation of public funds is a contentious issue, particularly when it comes to transportation infrastructure. While some advocate for investment in faster public transport systems, others argue that alternative priorities deserve greater attention. This essay will explore both perspectives before offering my personal stance.

            Proponents of investing in faster public transport present compelling arguments. Enhanced transportation systems can significantly reduce commuting times, thereby improving citizens' quality of life and productivity. For example, high-speed rail networks in countries like Japan and France have revolutionized travel, making it possible to cover vast distances efficiently. Moreover, faster public transport can reduce traffic congestion and environmental pollution by encouraging more people to abandon private vehicles in favor of public alternatives.

            However, critics contend that other areas require more urgent attention. Healthcare systems, particularly in developing nations, often suffer from inadequate funding, resulting in poor medical outcomes and reduced life expectancy. Education is another critical area where investment can yield long-term benefits for society. Additionally, addressing poverty, unemployment, and housing shortages might be considered more pressing concerns than transportation improvements.

            In my view, while faster public transport is undoubtedly beneficial, governments should prioritize based on their citizens' most immediate needs. In countries where basic healthcare and education are lacking, these should take precedence. However, in more developed nations where fundamental services are already established, investing in advanced transportation infrastructure can drive economic growth and improve living standards.

            In conclusion, the decision to invest in faster public transport should be made in the context of each country's specific circumstances and existing priorities. A balanced approach that considers both immediate needs and long-term development goals would be most appropriate.
            """
        )
        
        try:
            # 测试增强评分系统
            print("测试复杂作文的增强评分系统...")
            result = await enhanced_grading_service.grade_essay_enhanced(complex_essay.id)
            
            if result.get("success"):
                scores = result.get("scores", {})
                print(f"✅ 增强评分成功")
                print(f"   TR分数: {scores.get('tr_score', 'N/A')}")
                print(f"   CC分数: {scores.get('cc_score', 'N/A')}")
                print(f"   LR分数: {scores.get('lr_score', 'N/A')}")
                print(f"   GRA分数: {scores.get('gra_score', 'N/A')}")
                print(f"   总分: {scores.get('overall_score', 'N/A')}")
                print(f"   使用模型: {result.get('model_used', 'N/A')}")
                print(f"   处理时间: {result.get('processing_time', 'N/A'):.2f}秒")
                
                # 显示维度分析详情
                dimension_results = result.get("dimension_results", {})
                for dimension, analysis in dimension_results.items():
                    evaluation_method = analysis.get("evaluation_method", "unknown")
                    print(f"   {dimension}维度评估方法: {evaluation_method}")
                    
            else:
                print("❌ 增强评分失败")
                
        except Exception as e:
            print(f"❌ 增强评分出现异常: {str(e)}")
    
    async def test_grading_service_priority(self):
        """测试评分服务的优先级顺序"""
        print("\n" + "="*60)
        print("测试评分服务优先级（AI驱动 > 标准化 > 增强）")
        print("="*60)
        
        simple_essay = self.create_test_essay(
            title="What are the advantages and disadvantages of online learning?",
            content="""
            Online learning has become very popular, especially during COVID-19. There are good things and bad things about learning online.

            The advantages of online learning include flexibility and convenience. Students can study at home and choose their own time to learn. They don't need to travel to school, which saves time and money. Online courses are often cheaper than traditional classes.

            However, there are also disadvantages. Students might feel lonely because they don't meet other students face to face. It's also hard to ask questions immediately when they don't understand something. Some students find it difficult to concentrate at home because there are many distractions.

            In conclusion, online learning has both advantages and disadvantages. It depends on the student's situation and learning style.
            """
        )
        
        try:
            # 测试主要评分服务的优先级
            print("测试主要评分服务的优先级顺序...")
            result = await self.grading_service.grade_essay(
                simple_essay.id, 
                use_ai_driven=True, 
                use_standards_based=True, 
                use_enhanced=True
            )
            
            if result.get("success"):
                scores = result.get("scores", {})
                print(f"✅ 评分服务优先级测试成功")
                print(f"   使用的评分方法: {result.get('model_used', 'N/A')}")
                print(f"   总分: {scores.get('overall_score', 'N/A')}")
                print(f"   处理时间: {result.get('processing_time', 'N/A'):.2f}秒")
            else:
                print("❌ 评分服务优先级测试失败")
                
        except Exception as e:
            print(f"❌ 评分服务优先级测试出现异常: {str(e)}")
    
    async def run_all_tests(self):
        """运行所有测试"""
        print("🚀 开始LLM驱动评分系统测试")
        print("="*80)
        
        # 运行各项测试
        await self.test_ai_driven_scoring()
        await self.test_standards_based_scoring()
        await self.test_enhanced_scoring_with_new_weights()
        await self.test_grading_service_priority()
        
        print("\n" + "="*80)
        print("✅ LLM驱动评分系统测试完成")
        print("="*80)

async def main():
    """主函数"""
    tester = LLMDrivenScoringTester()
    await tester.run_all_tests()

if __name__ == "__main__":
    asyncio.run(main())
