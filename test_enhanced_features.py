#!/usr/bin/env python3
"""
测试增强功能 - 验证新的题型分析、总体评语和改进建议功能
"""

import asyncio
import sys
import os
import json
import logging
from typing import Dict, Any

# 添加项目路径
sys.path.append(os.path.join(os.path.dirname(__file__), 'backend'))

from backend.app.services.enhanced_topic_analyzer import enhanced_topic_analyzer
from backend.app.services.enhanced_comment_generator import enhanced_comment_generator
from backend.app.services.enhanced_improvement_advisor import enhanced_improvement_advisor
from backend.app.services.ai_client import ai_client

# 配置日志
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

class EnhancedFeaturesTester:
    """增强功能测试器"""
    
    def __init__(self):
        self.test_essay_title = "Some people believe that technology has made our lives easier, while others think it has made our lives more complicated. Discuss both views and give your own opinion."
        self.test_essay_content = """
        In today's rapidly evolving world, technology has become an integral part of our daily lives. While some argue that technological advancements have simplified our existence, others contend that they have introduced unnecessary complexity. This essay will examine both perspectives before presenting my own viewpoint.

        Those who believe technology has made life easier point to numerous conveniences it has brought. For instance, smartphones allow us to communicate instantly with people across the globe, access vast amounts of information, and perform multiple tasks simultaneously. Online banking has eliminated the need for physical visits to banks, while e-commerce platforms enable us to shop from the comfort of our homes. Furthermore, medical technology has revolutionized healthcare, making diagnoses more accurate and treatments more effective.

        Conversely, critics argue that technology has complicated our lives in several ways. The constant connectivity demanded by modern devices can lead to information overload and increased stress levels. Many people find themselves overwhelmed by the sheer number of applications, updates, and digital tasks they must manage daily. Additionally, the rapid pace of technological change means that skills become obsolete quickly, forcing individuals to continuously adapt and learn new systems.

        In my opinion, while technology has indeed introduced certain complexities, its benefits far outweigh the drawbacks. The key lies in learning to use technology wisely and maintaining a healthy balance. Rather than allowing technology to control our lives, we should harness its power to enhance our productivity and well-being while being mindful of its potential negative effects.

        In conclusion, although technology has brought both simplification and complexity to our lives, I believe that with proper management and awareness, it serves as a valuable tool that ultimately makes our lives easier and more efficient.
        """
        
        self.test_dimension_scores = {
            'TR': 7.0,
            'CC': 6.5,
            'LR': 6.0,
            'GRA': 6.5
        }
        
        self.test_overall_score = 6.5
    
    async def test_enhanced_topic_analysis(self):
        """测试增强的题型分析功能"""
        print("\n" + "="*80)
        print("🔍 测试增强的题型分析功能")
        print("="*80)
        
        try:
            # 测试本地题型分析
            print("📊 本地题型分析...")
            local_analysis = enhanced_topic_analyzer.analyze_comprehensive_topic(
                self.test_essay_title, 
                self.test_essay_content
            )
            
            print("✅ 本地题型分析完成")
            print(f"   识别题型: {local_analysis['topic_identification']['identified_type']}")
            print(f"   置信度: {local_analysis['topic_identification']['confidence']:.2f}")
            print(f"   结构建议: {local_analysis['structure_recommendations']['recommended_structure']}")
            print(f"   论证策略数量: {len(local_analysis['argument_strategies']['primary_strategies'])}")
            print(f"   常见陷阱数量: {len(local_analysis['common_pitfalls'])}")
            
            # 测试AI驱动的题型分析
            print("\n🤖 AI驱动的题型分析...")
            ai_analysis = await ai_client.analyze_topic_with_comprehensive_data(
                self.test_essay_title,
                self.test_essay_content
            )
            
            if ai_analysis.get("success", False):
                print("✅ AI题型分析完成")
                print(f"   使用模型: {ai_analysis.get('model_used', 'N/A')}")
                print(f"   分析内容长度: {len(ai_analysis.get('text', ''))}")
            else:
                print("❌ AI题型分析失败")
                
        except Exception as e:
            print(f"❌ 题型分析测试出现异常: {str(e)}")
    
    async def test_enhanced_comment_generation(self):
        """测试增强的总体评语生成功能"""
        print("\n" + "="*80)
        print("📝 测试增强的总体评语生成功能")
        print("="*80)
        
        try:
            # 测试本地评语生成
            print("📊 本地评语生成...")
            local_comment = enhanced_comment_generator.generate_comprehensive_comment(
                self.test_essay_content,
                self.test_essay_title,
                self.test_dimension_scores,
                self.test_overall_score
            )
            
            print("✅ 本地评语生成完成")
            print(f"   总体评估: {local_comment['overall_assessment']['performance_level']}")
            print(f"   分数段对比: {len(local_comment['band_comparison']['current_band_features'])} 个特征")
            print(f"   优势分析: {len(local_comment['strengths_analysis'])} 项")
            print(f"   弱点分析: {len(local_comment['weaknesses_analysis'])} 项")
            print(f"   改进路线图: {local_comment['improvement_roadmap']['target_level']} 分目标")
            
            # 测试AI驱动的评语生成
            print("\n🤖 AI驱动的评语生成...")
            dimension_results = {
                'TR': {'score': 7.0, 'analysis': 'Good task response'},
                'CC': {'score': 6.5, 'analysis': 'Adequate coherence'},
                'LR': {'score': 6.0, 'analysis': 'Limited vocabulary'},
                'GRA': {'score': 6.5, 'analysis': 'Some grammar issues'}
            }
            
            ai_comment = await ai_client.generate_comprehensive_comment_with_data(
                self.test_essay_content,
                self.test_essay_title,
                dimension_results,
                self.test_overall_score
            )
            
            if ai_comment.get("success", False):
                print("✅ AI评语生成完成")
                print(f"   使用模型: {ai_comment.get('model_used', 'N/A')}")
                print(f"   评语内容长度: {len(ai_comment.get('text', ''))}")
            else:
                print("❌ AI评语生成失败")
                
        except Exception as e:
            print(f"❌ 评语生成测试出现异常: {str(e)}")
    
    async def test_enhanced_improvement_suggestions(self):
        """测试增强的改进建议功能"""
        print("\n" + "="*80)
        print("🚀 测试增强的改进建议功能")
        print("="*80)
        
        try:
            # 测试本地改进建议
            print("📊 本地改进建议生成...")
            local_improvements = enhanced_improvement_advisor.generate_comprehensive_improvements(
                self.test_essay_content,
                self.test_essay_title,
                self.test_dimension_scores,
                self.test_overall_score
            )
            
            print("✅ 本地改进建议生成完成")
            print(f"   词汇改进建议: {len(local_improvements['vocabulary_improvements']['upgrade_suggestions'])} 项")
            print(f"   语法改进建议: {len(local_improvements['grammar_improvements']['complexity_suggestions'])} 项")
            print(f"   结构改进建议: {len(local_improvements['structure_improvements']['linking_improvements'])} 项")
            print(f"   具体替换建议: {len(local_improvements['specific_replacements'])} 项")
            print(f"   句子改进建议: {len(local_improvements['sentence_improvements'])} 项")
            print(f"   优先级排序: {len(local_improvements['priority_ranking'])} 项")
            
            # 显示一些具体建议
            if local_improvements['specific_replacements']:
                print("\n   具体替换建议示例:")
                for replacement in local_improvements['specific_replacements'][:3]:
                    print(f"   • {replacement['original']} → {replacement['replacement']}")
            
            if local_improvements['priority_ranking']:
                print("\n   改进优先级:")
                for priority in local_improvements['priority_ranking']:
                    print(f"   • {priority['dimension']}: {priority['priority_level']} ({priority['current_score']:.1f}分)")
                    
        except Exception as e:
            print(f"❌ 改进建议测试出现异常: {str(e)}")
    
    async def test_data_integration(self):
        """测试数据集成效果"""
        print("\n" + "="*80)
        print("🔗 测试数据集成效果")
        print("="*80)
        
        try:
            from backend.app.services.comprehensive_data_loader import comprehensive_data_loader
            
            # 测试数据加载
            print("📊 测试数据资源加载...")
            
            # 测试各类数据
            topic_data = comprehensive_data_loader.get_topic_analysis_data()
            vocabulary_data = comprehensive_data_loader.get_vocabulary_analysis_data()
            grammar_data = comprehensive_data_loader.get_grammar_analysis_data()
            scoring_data = comprehensive_data_loader.get_scoring_reference_data()
            improvement_data = comprehensive_data_loader.get_improvement_suggestions_data()
            
            print("✅ 数据资源加载完成")
            print(f"   题型分析数据: {len(topic_data)} 个数据源")
            print(f"   词汇分析数据: {len(vocabulary_data)} 个数据源")
            print(f"   语法分析数据: {len(grammar_data)} 个数据源")
            print(f"   评分参考数据: {len(scoring_data)} 个数据源")
            print(f"   改进建议数据: {len(improvement_data)} 个数据源")
            
            # 测试范文查找
            print("\n📚 测试范文查找功能...")
            relevant_essays = comprehensive_data_loader.find_relevant_sample_essays(
                topic=self.test_essay_title,
                essay_type="task2",
                target_band=self.test_overall_score
            )
            
            print(f"✅ 找到 {len(relevant_essays)} 篇相关范文")
            
            # 测试词汇升级建议
            print("\n📝 测试词汇升级建议...")
            upgrade_suggestions = improvement_data.get('upgrade_suggestions', {})
            print(f"✅ 加载了 {len(upgrade_suggestions)} 个词汇升级建议")
            
            # 显示一些示例
            if upgrade_suggestions:
                print("   词汇升级示例:")
                for word, suggestions in list(upgrade_suggestions.items())[:3]:
                    if isinstance(suggestions, dict) and 'suggestions' in suggestions:
                        suggestion_count = len(suggestions['suggestions'])
                        print(f"   • {word}: {suggestion_count} 个替换选项")
                        
        except Exception as e:
            print(f"❌ 数据集成测试出现异常: {str(e)}")
    
    async def test_comprehensive_workflow(self):
        """测试综合工作流程"""
        print("\n" + "="*80)
        print("🔄 测试综合工作流程")
        print("="*80)
        
        try:
            print("🚀 开始综合测试流程...")
            
            # 1. 题型分析
            print("\n1️⃣ 执行题型分析...")
            topic_analysis = enhanced_topic_analyzer.analyze_comprehensive_topic(
                self.test_essay_title, 
                self.test_essay_content
            )
            print(f"   ✅ 题型: {topic_analysis['topic_identification']['identified_type']}")
            
            # 2. 生成评语
            print("\n2️⃣ 生成综合评语...")
            comprehensive_comment = enhanced_comment_generator.generate_comprehensive_comment(
                self.test_essay_content,
                self.test_essay_title,
                self.test_dimension_scores,
                self.test_overall_score
            )
            print(f"   ✅ 评语生成完成，包含 {len(comprehensive_comment)} 个主要部分")
            
            # 3. 生成改进建议
            print("\n3️⃣ 生成改进建议...")
            improvement_suggestions = enhanced_improvement_advisor.generate_comprehensive_improvements(
                self.test_essay_content,
                self.test_essay_title,
                self.test_dimension_scores,
                self.test_overall_score
            )
            print(f"   ✅ 改进建议生成完成，包含 {len(improvement_suggestions)} 个改进领域")
            
            # 4. 整合结果
            print("\n4️⃣ 整合所有结果...")
            comprehensive_result = {
                'topic_analysis': topic_analysis,
                'comprehensive_comment': comprehensive_comment,
                'improvement_suggestions': improvement_suggestions,
                'metadata': {
                    'essay_title': self.test_essay_title,
                    'overall_score': self.test_overall_score,
                    'dimension_scores': self.test_dimension_scores,
                    'analysis_timestamp': 'test_run'
                }
            }
            
            print("✅ 综合工作流程测试完成")
            print(f"   总结果大小: {len(str(comprehensive_result))} 字符")
            print(f"   包含组件: {len(comprehensive_result)} 个主要组件")
            
        except Exception as e:
            print(f"❌ 综合工作流程测试出现异常: {str(e)}")
    
    async def run_all_tests(self):
        """运行所有测试"""
        print("🚀 开始增强功能全面测试")
        print("="*100)
        
        # 运行各项测试
        await self.test_enhanced_topic_analysis()
        await self.test_enhanced_comment_generation()
        await self.test_enhanced_improvement_suggestions()
        await self.test_data_integration()
        await self.test_comprehensive_workflow()
        
        print("\n" + "="*100)
        print("✅ 增强功能全面测试完成")
        print("="*100)
        
        print("\n📊 测试总结:")
        print("• 题型分析功能: 支持详细的题型识别、审题要点、结构建议、论证策略")
        print("• 总体评语功能: 支持分数段对比、具体改进方向、优秀范例参考")
        print("• 改进建议功能: 支持词汇替换、语法修正、结构优化等具体建议")
        print("• 数据驱动AI: 集成了丰富的数据资源，提供更专业的分析")
        print("• 综合工作流: 各功能模块协同工作，提供完整的评分和指导体验")

async def main():
    """主函数"""
    tester = EnhancedFeaturesTester()
    await tester.run_all_tests()

if __name__ == "__main__":
    asyncio.run(main())
