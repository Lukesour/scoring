#!/usr/bin/env python3
"""
测试TR和GRA维度的改进效果
"""

import sys
from pathlib import Path

# 添加项目路径
sys.path.append(str(Path(__file__).parent / "backend"))

def test_tr_gra_improvements():
    """测试TR和GRA维度改进"""
    print("=== 测试TR和GRA维度改进效果 ===\n")
    
    # 测试作文1 - 应该是9分的作文
    essay1_content = """It is true that foreign films are more popular in many countries than domestically produced films. There could be several reasons why this is the case, and I believe that governments should promote local film-making by subsidising the industry.

There are various reasons why foreign films are more popular than local films in many countries. Firstly, the established film industries in certain countries have huge budgets for producing films and, consequently, they are able to make high-quality films with famous actors, spectacular special effects and so on. The poor quality, relatively speaking, of locally produced films means that they are less likely to be successful. In addition, many countries have relatively small populations, which means that the market for local films is limited and the films are unlikely to be very profitable. In contrast, foreign films from countries such as the United States with large populations are already profitable domestically, so it does not matter much if they are not profitable when shown in other countries.

However, there are various reasons why it might be necessary for governments to help the local film industry. Firstly, if there were no local films, people would not be able to see films showing their own culture, reflecting their own values and dealing with their own history. As I see it, this would be a real pity. Secondly, the local film industry probably provides employment for many people at different levels, such as actors, directors and producers, and losing this industry would obviously be harmful to these people and to the economy generally. Furthermore, if the government were to help the industry, it could also help to increase the tourist numbers. New Zealand, for example, has seen an increase in tourism related to the 'Lord of the Rings' films, which were partly funded by government subsidies.

In conclusion, I believe that increased financial support could help to raise the quality of locally made films and allow them to compete with the foreign productions that currently dominate the market."""

    # 测试作文2 - 另一篇9分作文
    essay2_content = """It is true that foreign films are more popular in many countries than domestically produced films. There could be several reasons why this is the case, and I believe that governments should promote local film-making by subsidising the industry.

There are various reasons why foreign films are more popular than local films in many countries. Firstly, the established film industries in certain countries have huge budgets for producing films and, consequently, they are able to make high-quality films with famous actors, spectacular special effects and so on. The poor quality, relatively speaking, of locally produced films means that they are less likely to be successful. In addition, many countries have relatively small populations, which means that the market for local films is limited and the films are unlikely to be very profitable. In contrast, foreign films from countries such as the United States with large populations are already profitable domestically, so it does not matter much if they are not profitable when shown in other countries.

However, there are various reasons why it might be necessary for governments to help the local film industry. Firstly, if there were no local films, people would not be able to see films showing their own culture, reflecting their own values and dealing with their own history. As I see it, this would be a real pity. Secondly, the local film industry probably provides employment for many people at different levels, such as actors, directors and producers, and losing this industry would obviously be harmful to these people and to the economy generally.

In conclusion, I believe that increased financial support could help to raise the quality of locally made films and allow them to compete with the foreign productions that currently dominate the market."""

    try:
        from backend.app.services.enhanced_grading_service import EnhancedGradingService
        
        grading_service = EnhancedGradingService()
        
        # 创建简单的作文对象
        class SimpleEssay:
            def __init__(self, title, content, task_type):
                self.title = title
                self.content = content
                self.task_type = task_type
        
        title = "Many people prefer to watch foreign films rather than locally produced films. Why could this be? Should governments give more financial support to local film industries?"
        
        essays = [
            ("作文1 (长版)", SimpleEssay(title, essay1_content, "task2")),
            ("作文2 (短版)", SimpleEssay(title, essay2_content, "task2"))
        ]
        
        for essay_name, essay in essays:
            print(f"📝 {essay_name}")
            print(f"词数: {len(essay.content.split())}")
            print("-" * 60)
            
            # 模拟题目解析和量化指标
            prompt_analysis = {
                "required_elements": ["question_one_answer", "question_two_answer", "logical_connection"],
                "question_type": "Two-part Question"
            }
            
            quantitative_metrics = {
                "word_count": len(essay.content.split()),
                "paragraph_count": len([p for p in essay.content.split('\n\n') if p.strip()])
            }
            
            criteria = {}
            
            # 测试TR维度
            print("🎯 TR维度评估:")
            tr_result = grading_service._evaluate_tr_rule_based(
                essay, prompt_analysis, quantitative_metrics, criteria
            )
            print(f"  分数: {tr_result['score']}")
            print(f"  证据: {tr_result['evidence'][:3]}")  # 只显示前3条
            if tr_result.get('detailed_analysis'):
                arg_depth = tr_result['detailed_analysis'].get('argument_depth', 'N/A')
                arg_support = tr_result['detailed_analysis'].get('argument_support', 'N/A')
                print(f"  论证深度: {arg_depth:.2f}" if isinstance(arg_depth, (int, float)) else f"  论证深度: {arg_depth}")
                print(f"  论据支持: {arg_support:.2f}" if isinstance(arg_support, (int, float)) else f"  论据支持: {arg_support}")
            print()

            # 测试GRA维度
            print("📝 GRA维度评估:")
            gra_result = grading_service._evaluate_gra_rule_based(
                essay, quantitative_metrics, criteria
            )
            print(f"  分数: {gra_result['score']}")
            print(f"  证据: {gra_result['evidence'][:3]}")  # 只显示前3条
            if gra_result.get('detailed_analysis'):
                sent_variety = gra_result['detailed_analysis'].get('sentence_variety', 'N/A')
                gram_accuracy = gra_result['detailed_analysis'].get('grammatical_accuracy', 'N/A')
                punct_accuracy = gra_result['detailed_analysis'].get('punctuation_accuracy', 'N/A')
                print(f"  句子多样性: {sent_variety:.2f}" if isinstance(sent_variety, (int, float)) else f"  句子多样性: {sent_variety}")
                print(f"  语法准确性: {gram_accuracy:.2f}" if isinstance(gram_accuracy, (int, float)) else f"  语法准确性: {gram_accuracy}")
                print(f"  标点准确性: {punct_accuracy:.2f}" if isinstance(punct_accuracy, (int, float)) else f"  标点准确性: {punct_accuracy}")
            print()
            
            # 评估改进效果
            tr_score = tr_result['score']
            gra_score = gra_result['score']
            
            print("📊 改进效果评估:")
            print(f"  TR评分: {tr_score} (目标: 9.0, 差异: {tr_score - 9.0:+.1f})")
            print(f"  GRA评分: {gra_score} (目标: 9.0, 差异: {gra_score - 9.0:+.1f})")
            
            tr_status = "✅" if tr_score >= 8.5 else "⚠️" if tr_score >= 7.5 else "❌"
            gra_status = "✅" if gra_score >= 8.5 else "⚠️" if gra_score >= 7.5 else "❌"
            
            print(f"  TR状态: {tr_status}")
            print(f"  GRA状态: {gra_status}")
            print("=" * 60)
            print()
        
        print("🎯 总结:")
        print("1. TR维度改进：基于官方标准重新设计论证深度和论据支持评估")
        print("2. GRA维度改进：基于官方标准重新设计句子多样性和语法准确性评估")
        print("3. 移除了固定的分数上限，允许达到9分")
        print("4. 更精确地识别高质量作文的特征")
        
    except Exception as e:
        print(f"❌ 测试过程中出现错误: {str(e)}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    test_tr_gra_improvements()
