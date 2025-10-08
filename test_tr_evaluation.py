#!/usr/bin/env python3
"""
测试TR维度评估的详细过程
"""

import sys
from pathlib import Path

# 添加项目路径
sys.path.append(str(Path(__file__).parent / "backend"))

def test_tr_evaluation():
    """测试TR维度评估"""
    print("=== 测试TR维度评估详细过程 ===\n")
    
    try:
        from backend.app.services.enhanced_grading_service import EnhancedGradingService

        # 创建简单的作文对象（避免数据库模型冲突）
        class SimpleEssay:
            def __init__(self, title, content, task_type):
                self.title = title
                self.content = content
                self.task_type = task_type

        essay_content = """It is true that foreign films are more popular in many countries than domestically produced films. There could be several reasons why this is the case, and I believe that governments should promote local film-making by subsidising the industry.

There are various reasons why foreign films are more popular than local films in many countries. Firstly, the established film industries in certain countries have huge budgets for producing films and, consequently, they are able to make high-quality films with famous actors, spectacular special effects and so on. The poor quality, relatively speaking, of locally produced films means that they are less likely to be successful. In addition, many countries have relatively small populations, which means that the market for local films is limited and the films are unlikely to be very profitable. In contrast, foreign films from countries such as the United States with large populations are already profitable domestically, so it does not matter much if they are not profitable when shown in other countries.

However, there are various reasons why it might be necessary for governments to help the local film industry. Firstly, if there were no local films, people would not be able to see films showing their own culture, reflecting their own values and dealing with their own history. As I see it, this would be a real pity. Secondly, the local film industry probably provides employment for many people at different levels, such as actors, directors and producers, and losing this industry would obviously be harmful to these people and to the economy generally.

In conclusion, I believe that increased financial support could help to raise the quality of locally made films and allow them to compete with the foreign productions that currently dominate the market."""

        essay = SimpleEssay(
            title="Many people prefer to watch foreign films rather than locally produced films. Why could this be? Should governments give more financial support to local film industries?",
            content=essay_content,
            task_type="task2"
        )
        
        grading_service = EnhancedGradingService()
        
        # 模拟题目解析
        prompt_analysis = {
            "required_elements": ["question_one_answer", "question_two_answer", "logical_connection"],
            "question_type": "Two-part Question"
        }
        
        # 模拟量化指标
        quantitative_metrics = {
            "word_count": 289,
            "paragraph_count": 4
        }
        
        # 模拟评分标准
        criteria = {}
        
        print("调用TR维度规则评估...")
        result = grading_service._evaluate_tr_rule_based(
            essay, prompt_analysis, quantitative_metrics, criteria
        )
        
        print(f"最终分数: {result['score']}")
        print(f"证据: {result['evidence']}")
        print(f"建议: {result['suggestions']}")
        print(f"详细分析: {result['detailed_analysis']}")
        
        # 检查分数指标
        score_indicators = result['detailed_analysis'].get('score_indicators', [])
        print(f"\n分数指标: {score_indicators}")
        if score_indicators:
            average_score = sum(score_indicators) / len(score_indicators)
            print(f"分数指标平均值: {average_score}")
            print(f"四舍五入后: {round(average_score * 2) / 2}")
        
        # 检查各个评估组件
        print(f"\n各组件评估:")
        print(f"- 回应完整度: {result['detailed_analysis'].get('response_completeness', 'N/A')}")
        print(f"- 论证深度: {result['detailed_analysis'].get('argument_depth', 'N/A')}")
        print(f"- 论证有效性: {result['detailed_analysis'].get('argument_effectiveness', 'N/A')}")
        print(f"- 例证质量: {result['detailed_analysis'].get('example_quality', 'N/A')}")
        print(f"- TR加分: {result['detailed_analysis'].get('tr_bonus', 'N/A')}")
        
    except Exception as e:
        print(f"❌ 测试过程中出现错误: {str(e)}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    test_tr_evaluation()
