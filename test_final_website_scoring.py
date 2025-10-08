#!/usr/bin/env python3
"""
测试网站评分的最终效果
"""

import sys
from pathlib import Path

# 添加项目路径
sys.path.append(str(Path(__file__).parent / "backend"))

def test_website_scoring():
    """测试网站评分效果"""
    print("=== 测试网站评分最终效果 ===\n")
    
    # 测试作文1
    essay1_content = """It is true that foreign films are more popular in many countries than domestically produced films. There could be several reasons why this is the case, and I believe that governments should promote local film-making by subsidising the industry.

There are various reasons why foreign films are more popular than local films in many countries. Firstly, the established film industries in certain countries have huge budgets for producing films and, consequently, they are able to make high-quality films with famous actors, spectacular special effects and so on. The poor quality, relatively speaking, of locally produced films means that they are less likely to be successful. In addition, many countries have relatively small populations, which means that the market for local films is limited and the films are unlikely to be very profitable. In contrast, foreign films from countries such as the United States with large populations are already profitable domestically, so it does not matter much if they are not profitable when shown in other countries.

However, there are various reasons why it might be necessary for governments to help the local film industry. Firstly, if there were no local films, people would not be able to see films showing their own culture, reflecting their own values and dealing with their own history. As I see it, this would be a real pity. Secondly, the local film industry probably provides employment for many people at different levels, such as actors, directors and producers, and losing this industry would obviously be harmful to these people and to the economy generally.

In conclusion, I believe that increased financial support could help to raise the quality of locally made films and allow them to compete with the foreign productions that currently dominate the market."""

    # 测试作文2
    essay2_content = """It is true that foreign films are more popular in many countries than domestically produced films. There could be several reasons why this is the case, and I believe that governments should promote local film-making by subsidising the industry.

There are various reasons why foreign films are more popular than local films in many countries. Firstly, the established film industries in certain countries have huge budgets for producing films and, consequently, they are able to make high-quality films with famous actors, spectacular special effects and so on. The poor quality, relatively speaking, of locally produced films means that they are less likely to be successful. In addition, many countries have relatively small populations, which means that the market for local films is limited and the films are unlikely to be very profitable. In contrast, foreign films from countries such as the United States with large populations are already profitable domestically, so it does not matter much if they are not profitable when shown in other countries.

However, there are various reasons why it might be necessary for governments to help the local film industry. Firstly, if there were no local films, people would not be able to see films showing their own culture, reflecting their own values and dealing with their own history. As I see it, this would be a real pity. Secondly, the local film industry probably provides employment for many people at different levels, such as actors, directors and producers, and losing this industry would obviously be harmful to these people and to the economy generally. Furthermore, if the government were to help the industry, it could also help to increase the tourist numbers. New Zealand, for example, has seen an increase in tourism related to the 'Lord of the Rings' films, which were partly funded by government subsidies.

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
            ("作文1", SimpleEssay(title, essay1_content, "task2")),
            ("作文2", SimpleEssay(title, essay2_content, "task2"))
        ]
        
        expected_scores = {
            "TR": 9, "CC": 9, "LR": 9, "GRA": 9
        }
        
        total_mae = 0
        total_dimensions = 0
        
        for essay_name, essay in essays:
            print(f"📝 {essay_name}")
            print(f"词数: {len(essay.content.split())}")
            print("-" * 50)
            
            # 模拟题目解析和量化指标
            prompt_analysis = {
                "required_elements": ["question_one_answer", "question_two_answer", "logical_connection"],
                "question_type": "Two-part Question"
            }

            quantitative_metrics = {
                "word_count": len(essay.content.split()),
                "paragraph_count": len([p for p in essay.content.split('\n\n') if p.strip()])
            }

            # 使用增强评分服务的内部方法
            import asyncio
            result = asyncio.run(grading_service._evaluate_dimensions_enhanced(
                essay, prompt_analysis, quantitative_metrics
            ))

            print("评分结果:")
            dimension_scores = {}
            for dimension in ["TR", "CC", "LR", "GRA"]:
                score = result.get(dimension, {}).get("score", 0)
                dimension_scores[dimension] = score
                expected = expected_scores[dimension]
                diff = score - expected
                status = "✅" if abs(diff) <= 0.5 else "⚠️" if abs(diff) <= 1.0 else "❌"
                print(f"  {dimension}: {score} (期望: {expected}, 差异: {diff:+.1f}) {status}")

                total_mae += abs(diff)
                total_dimensions += 1
            
            overall_score = sum(dimension_scores.values()) / 4
            overall_expected = sum(expected_scores.values()) / 4
            overall_diff = overall_score - overall_expected
            overall_status = "✅" if abs(overall_diff) <= 0.5 else "⚠️" if abs(overall_diff) <= 1.0 else "❌"
            print(f"  总分: {overall_score:.1f} (期望: {overall_expected:.1f}, 差异: {overall_diff:+.1f}) {overall_status}")
            print()
        
        # 计算总体MAE
        mae = total_mae / total_dimensions
        print(f"📊 总体评估:")
        print(f"平均绝对误差 (MAE): {mae:.2f}")
        
        if mae <= 0.3:
            print("🎉 评分质量: 卓越")
        elif mae <= 0.5:
            print("✅ 评分质量: 优秀")
        elif mae <= 1.0:
            print("⚠️ 评分质量: 良好")
        else:
            print("❌ 评分质量: 需要改进")
            
    except Exception as e:
        print(f"❌ 测试过程中出现错误: {str(e)}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    test_website_scoring()
