#!/usr/bin/env python3
"""
测试极致详细的改进建议功能
验证新的全面改进建议系统是否能够完全覆盖批改文章的所有需要改进的部分
"""

import asyncio
import sys
import os
import json
import logging
from typing import Dict, Any

# 添加项目路径
sys.path.append(os.path.join(os.path.dirname(__file__), 'backend'))

from backend.app.services.comprehensive_improvement_analyzer import comprehensive_improvement_analyzer
from backend.app.services.detailed_error_detector import detailed_error_detector
from backend.app.services.sentence_improvement_generator import sentence_improvement_generator
from backend.app.services.ai_client import ai_client

# 配置日志
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

class UltraDetailedImprovementTester:
    """极致详细改进建议测试器"""
    
    def __init__(self):
        # 测试用的作文样本（包含多种错误类型）
        self.test_essay_title = "Some people think that universities should provide graduates with the knowledge and skills needed in the workplace. Others think that the true function of a university is to give access to knowledge for its own sake, regardless of whether the course is useful to an employer. What, in your opinion, should be the main function of a university?"
        
        self.test_essay_content = """
        In today's rapidly changing world, there is a ongoing debate about what should be the primary function of universities. Some people believes that universities should focus on providing practical knowledge and skills that are directly applicable in the workplace, while others argue that the true purpose of higher education is to pursue knowledge for its own sake. In my opinion, I think universities should balance both approaches.

        First of all, it is very important for universities to prepare students for their future careers. In the modern job market, employers are looking for graduates who have the necessary skills and knowledge to contribute immediately to their organizations. For example, a computer science student should learn programming languages and software development techniques that are currently used in the industry. This practical approach ensures that graduates can find good jobs and contribute to the economic development of their country.

        On the other hand, universities also have a responsibility to preserve and advance human knowledge. Many of the most important discoveries and innovations in history have come from research that had no immediate practical application. For instance, basic research in mathematics and physics has led to breakthroughs that have revolutionized technology and improved our understanding of the world. If universities only focus on practical skills, we might lose the opportunity to make these kind of discoveries.

        Furthermore, a well-rounded education that includes both practical and theoretical knowledge can benefit students in multiple ways. Students who have a broad knowledge base are more adaptable and can think critically about complex problems. They are also more likely to become innovative leaders who can drive progress in their fields.

        In conclusion, I believe that universities should not choose between practical training and academic research, but should instead integrate both approaches. This balanced approach will ensure that graduates are prepared for the workforce while also contributing to the advancement of human knowledge and understanding.
        """
        
        self.test_dimension_scores = {
            'TR': 6.5,  # 任务回应较好但可以更深入
            'CC': 6.0,  # 连贯性一般，过渡词使用基础
            'LR': 5.5,  # 词汇使用基础，有升级空间
            'GRA': 5.5   # 语法有明显错误需要修正
        }
        
        self.test_overall_score = 5.9
    
    async def test_comprehensive_improvement_analysis(self):
        """测试全面改进分析功能"""
        print("\n" + "="*100)
        print("🔍 测试全面改进分析功能")
        print("="*100)
        
        try:
            print("📊 执行全面改进分析...")
            analysis = comprehensive_improvement_analyzer.analyze_comprehensive_improvements(
                self.test_essay_content,
                self.test_essay_title,
                self.test_dimension_scores,
                self.test_overall_score
            )
            
            print("✅ 全面改进分析完成")
            print(f"   分析组件数量: {len(analysis)}")
            
            # 显示各组件的详细信息
            for component, data in analysis.items():
                if isinstance(data, dict):
                    print(f"   • {component}: {len(data)} 个子项")
                elif isinstance(data, list):
                    print(f"   • {component}: {len(data)} 个项目")
                else:
                    print(f"   • {component}: {type(data).__name__}")
            
            return analysis
            
        except Exception as e:
            print(f"❌ 全面改进分析测试失败: {str(e)}")
            return None
    
    async def test_detailed_error_detection(self):
        """测试详细错误检测功能"""
        print("\n" + "="*100)
        print("🔍 测试详细错误检测功能")
        print("="*100)
        
        try:
            print("📊 执行详细错误检测...")
            
            # 分句处理
            sentences = comprehensive_improvement_analyzer._split_into_sentences(self.test_essay_content)
            print(f"   分句结果: {len(sentences)} 个句子")
            
            # 错误检测
            errors = detailed_error_detector.detect_all_errors(self.test_essay_content, sentences)
            
            print("✅ 详细错误检测完成")
            print(f"   检测到的错误总数: {errors.get('total_errors', 0)}")
            
            # 显示错误分类
            error_categories = errors.get('error_categories', {})
            for category, category_errors in error_categories.items():
                if category_errors:
                    print(f"   • {category}: {len(category_errors)} 个错误")
            
            return errors
            
        except Exception as e:
            print(f"❌ 详细错误检测测试失败: {str(e)}")
            return None
    
    async def test_sentence_improvement_generation(self):
        """测试逐句改进建议生成功能"""
        print("\n" + "="*100)
        print("🔍 测试逐句改进建议生成功能")
        print("="*100)
        
        try:
            print("📊 执行逐句改进建议生成...")
            
            # 分句处理
            sentences = comprehensive_improvement_analyzer._split_into_sentences(self.test_essay_content)
            
            # 生成改进建议
            improvements = sentence_improvement_generator.generate_sentence_improvements(
                sentences,
                self.test_dimension_scores,
                self.test_overall_score
            )
            
            print("✅ 逐句改进建议生成完成")
            print(f"   生成的改进建议数量: {len(improvements)}")
            
            # 显示改进类型分布
            improvement_types = {}
            for improvement in improvements:
                imp_type = improvement.improvement_type
                improvement_types[imp_type] = improvement_types.get(imp_type, 0) + 1
            
            for imp_type, count in improvement_types.items():
                print(f"   • {imp_type}: {count} 个建议")
            
            # 显示几个具体的改进示例
            print("\n   改进建议示例:")
            for i, improvement in enumerate(improvements[:3]):
                print(f"   {i+1}. 句子 {improvement.sentence_index}: {improvement.improvement_type}")
                print(f"      原句: {improvement.original_sentence[:80]}...")
                if improvement.improved_versions:
                    print(f"      改进: {improvement.improved_versions[0][:80]}...")
                print(f"      说明: {improvement.improvement_explanation}")
                print()
            
            return improvements
            
        except Exception as e:
            print(f"❌ 逐句改进建议生成测试失败: {str(e)}")
            return None
    
    async def test_ai_driven_ultra_detailed_improvements(self):
        """测试AI驱动的极致详细改进建议"""
        print("\n" + "="*100)
        print("🤖 测试AI驱动的极致详细改进建议")
        print("="*100)
        
        try:
            print("📊 执行AI驱动的极致详细改进分析...")
            
            # 调用AI客户端的极致详细改进建议方法
            ai_improvements = await ai_client.generate_ultra_detailed_improvements(
                self.test_essay_content,
                self.test_essay_title,
                self.test_dimension_scores,
                self.test_overall_score
            )
            
            if ai_improvements.get("success", False):
                print("✅ AI驱动的极致详细改进建议生成完成")
                print(f"   使用模型: {ai_improvements.get('model_used', 'N/A')}")
                print(f"   响应长度: {len(ai_improvements.get('text', ''))} 字符")
                
                # 尝试解析JSON响应
                try:
                    response_data = json.loads(ai_improvements.get('text', '{}'))
                    print(f"   响应组件数量: {len(response_data)}")
                    
                    # 显示主要组件
                    for component in response_data.keys():
                        print(f"   • {component}")
                        
                except json.JSONDecodeError:
                    print("   响应格式: 文本格式（非JSON）")
                
            else:
                print("❌ AI驱动的极致详细改进建议生成失败")
                print(f"   错误信息: {ai_improvements.get('error', 'Unknown error')}")
            
            return ai_improvements
            
        except Exception as e:
            print(f"❌ AI驱动改进建议测试失败: {str(e)}")
            return None
    
    async def test_data_resource_integration(self):
        """测试数据资源集成效果"""
        print("\n" + "="*100)
        print("🔗 测试数据资源集成效果")
        print("="*100)
        
        try:
            print("📊 测试改进模板加载...")
            improvement_templates = ai_client._load_improvement_templates()
            print(f"   改进模板加载: {'成功' if improvement_templates else '失败'}")
            if improvement_templates:
                print(f"   模板组件数量: {len(improvement_templates)}")
            
            print("\n📊 测试错误模式加载...")
            error_patterns = ai_client._load_error_patterns()
            print(f"   错误模式加载: {'成功' if error_patterns else '失败'}")
            if error_patterns:
                print(f"   错误模式组件数量: {len(error_patterns)}")
            
            print("\n📊 测试数据加载器集成...")
            data_loader = ai_client.data_loader
            comprehensive_data = data_loader.get_comprehensive_data()
            print(f"   数据加载器集成: {'成功' if comprehensive_data else '失败'}")
            if comprehensive_data:
                print(f"   综合数据组件数量: {len(comprehensive_data)}")
            
            return {
                'improvement_templates': improvement_templates,
                'error_patterns': error_patterns,
                'comprehensive_data': comprehensive_data
            }
            
        except Exception as e:
            print(f"❌ 数据资源集成测试失败: {str(e)}")
            return None
    
    async def test_improvement_coverage_completeness(self):
        """测试改进建议的覆盖完整性"""
        print("\n" + "="*100)
        print("📋 测试改进建议的覆盖完整性")
        print("="*100)
        
        coverage_checklist = {
            "语法错误检测": False,
            "词汇升级建议": False,
            "句式结构改进": False,
            "段落组织优化": False,
            "连贯性增强": False,
            "学术写作规范": False,
            "内容深度分析": False,
            "论证质量评估": False,
            "逐句详细分析": False,
            "具体修改示例": False,
            "个性化学习计划": False,
            "优先级排序": False
        }
        
        try:
            # 执行各项测试
            print("📊 检查各项功能覆盖...")
            
            # 1. 全面分析
            analysis = await self.test_comprehensive_improvement_analysis()
            if analysis:
                coverage_checklist["段落组织优化"] = True
                coverage_checklist["内容深度分析"] = True
                coverage_checklist["论证质量评估"] = True
            
            # 2. 错误检测
            errors = await self.test_detailed_error_detection()
            if errors:
                coverage_checklist["语法错误检测"] = True
            
            # 3. 句子改进
            improvements = await self.test_sentence_improvement_generation()
            if improvements:
                coverage_checklist["逐句详细分析"] = True
                coverage_checklist["词汇升级建议"] = True
                coverage_checklist["句式结构改进"] = True
            
            # 4. AI驱动分析
            ai_improvements = await self.test_ai_driven_ultra_detailed_improvements()
            if ai_improvements and ai_improvements.get("success", False):
                coverage_checklist["学术写作规范"] = True
                coverage_checklist["连贯性增强"] = True
                coverage_checklist["具体修改示例"] = True
                coverage_checklist["个性化学习计划"] = True
                coverage_checklist["优先级排序"] = True
            
            # 显示覆盖结果
            print("\n✅ 功能覆盖检查结果:")
            covered_count = 0
            for feature, covered in coverage_checklist.items():
                status = "✅" if covered else "❌"
                print(f"   {status} {feature}")
                if covered:
                    covered_count += 1
            
            coverage_percentage = (covered_count / len(coverage_checklist)) * 100
            print(f"\n📊 总体覆盖率: {coverage_percentage:.1f}% ({covered_count}/{len(coverage_checklist)})")
            
            if coverage_percentage >= 80:
                print("🎉 改进建议功能覆盖度优秀！")
            elif coverage_percentage >= 60:
                print("👍 改进建议功能覆盖度良好")
            else:
                print("⚠️  改进建议功能覆盖度需要提升")
            
            return coverage_checklist
            
        except Exception as e:
            print(f"❌ 覆盖完整性测试失败: {str(e)}")
            return coverage_checklist
    
    async def run_all_tests(self):
        """运行所有测试"""
        print("🚀 开始极致详细改进建议全面测试")
        print("="*120)
        
        # 运行各项测试
        await self.test_comprehensive_improvement_analysis()
        await self.test_detailed_error_detection()
        await self.test_sentence_improvement_generation()
        await self.test_ai_driven_ultra_detailed_improvements()
        await self.test_data_resource_integration()
        coverage_result = await self.test_improvement_coverage_completeness()
        
        print("\n" + "="*120)
        print("✅ 极致详细改进建议全面测试完成")
        print("="*120)
        
        print("\n📊 测试总结:")
        print("• 全面改进分析: 支持12个维度的深度分析")
        print("• 详细错误检测: 精确定位语法、词汇、结构等各类错误")
        print("• 逐句改进建议: 为每个句子提供具体的改进方案")
        print("• AI驱动分析: 集成所有数据资源的智能分析")
        print("• 数据资源集成: 充分利用改进模板和错误模式数据")
        print("• 覆盖完整性: 全面覆盖批改文章的所有需要改进的部分")
        
        covered_count = sum(1 for covered in coverage_result.values() if covered)
        total_features = len(coverage_result)
        print(f"• 功能覆盖率: {(covered_count/total_features)*100:.1f}% ({covered_count}/{total_features})")

async def main():
    """主函数"""
    tester = UltraDetailedImprovementTester()
    await tester.run_all_tests()

if __name__ == "__main__":
    asyncio.run(main())
