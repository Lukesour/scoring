#!/usr/bin/env python3
"""
调试TR评分问题
"""

import sys
from pathlib import Path

# 添加项目路径
sys.path.append(str(Path(__file__).parent / "backend"))

def debug_tr_scoring():
    """调试TR评分"""
    print("=== 调试TR评分问题 ===\n")
    
    # 高质量作文 (应该是TR:9)
    essay_content = """It is sometimes argued that tourists from overseas should be charged more than local residents to visit important sites and monuments. I completely disagree with this idea.

The argument in favour of higher prices for foreign tourists would be that cultural or historical attractions often depend on state subsidies to keep them going, which means that the resident population already pays money to these sites through the tax system. However, I believe this to be a very shortsighted view. Foreign tourists contribute to the economy of the host country with the money they spend on a wide range of goods and services, including food, souvenirs, accommodation and travel. The governments and inhabitants of every country should be happy to subsidise important tourist sites and encourage people from the rest of the world to visit them.

If travellers realised that they would have to pay more to visit historical and cultural attractions in a particular nation, they would perhaps decide not to go to that country on holiday. To take the UK as an example, the tourism industry and many related jobs rely on visitors coming to the country to see places like Windsor Castle or Saint Paul's Cathedral. These two sites charge the same price regardless of nationality, and this helps to promote the nation's cultural heritage. If overseas tourists stopped coming due to higher prices, there would be a risk of insufficient funding for the maintenance of these important buildings.

In conclusion, I believe that every effort should be made to attract tourists from overseas, and it would be counterproductive to make them pay more than local residents."""

    title = "Foreign visitors should pay more than local visitors for cultural and historical attractions. To what extent do you agree or disagree with this opinion?"
    
    try:
        from backend.app.services.enhanced_grading_service import EnhancedGradingService
        
        grading_service = EnhancedGradingService()
        
        # 创建作文对象
        class SimpleEssay:
            def __init__(self, title, content, task_type):
                self.title = title
                self.content = content
                self.task_type = task_type
        
        essay = SimpleEssay(title, essay_content, "task2")
        
        print(f"📝 作文分析:")
        print(f"词数: {len(essay_content.split())}")
        print(f"段落数: {len([p for p in essay_content.split('\\n\\n') if p.strip()])}")
        print(f"题目: {title}")
        print("-" * 80)
        
        # 模拟题目解析
        prompt_analysis = {
            "required_elements": ["position_statement", "supporting_arguments", "conclusion"],
            "question_type": "Opinion"
        }
        
        quantitative_metrics = {
            "word_count": len(essay_content.split()),
            "paragraph_count": len([p for p in essay_content.split('\\n\\n') if p.strip()])
        }
        
        criteria = {}
        
        # 详细调试TR评估过程
        print("🔍 详细TR评估过程:")
        
        # 手动检查各个评估步骤
        content_lower = essay_content.lower()
        
        # 1. 检查立场表达
        position_indicators = [
            "i completely disagree", "i disagree", "i agree", "i believe",
            "in my opinion", "from my perspective", "i think"
        ]
        has_position = any(indicator in content_lower for indicator in position_indicators)
        print(f"1. 立场表达: {'✅' if has_position else '❌'}")
        if has_position:
            found_positions = [ind for ind in position_indicators if ind in content_lower]
            print(f"   找到: {found_positions}")
        
        # 2. 检查论证结构
        paragraphs = [p.strip() for p in essay_content.split('\n\n') if p.strip()]
        print(f"2. 段落结构: {len(paragraphs)}段 {'✅' if len(paragraphs) >= 3 else '❌'}")
        for i, para in enumerate(paragraphs):
            print(f"   段落{i+1}: {len(para.split())}词")

        # 调试段落分割
        print(f"   原始内容长度: {len(essay_content)}")
        print(f"   包含\\n\\n的次数: {essay_content.count(chr(10)+chr(10))}")
        print(f"   分割后段落数: {len(essay_content.split(chr(10)+chr(10)))}")
        
        # 3. 检查结论
        conclusion_indicators = ["in conclusion", "to conclude", "in summary"]
        has_conclusion = any(indicator in content_lower for indicator in conclusion_indicators)
        print(f"3. 结论: {'✅' if has_conclusion else '❌'}")
        
        # 4. 检查具体例子
        specific_examples = [
            "uk", "united kingdom", "windsor castle", "saint paul's cathedral",
            "tourism industry"
        ]
        found_examples = [ex for ex in specific_examples if ex in content_lower]
        print(f"4. 具体例子: {len(found_examples)}个 {'✅' if found_examples else '❌'}")
        print(f"   找到: {found_examples}")
        
        # 5. 检查论证深度
        print("\\n🎯 论证深度分析:")
        grading_service_instance = grading_service
        argument_depth = grading_service_instance._assess_argument_depth_official(essay_content)
        print(f"论证深度得分: {argument_depth:.2f}")
        
        argument_support = grading_service_instance._assess_argument_support_official(essay_content)
        print(f"论据支持得分: {argument_support:.2f}")

        position_clarity = grading_service_instance._assess_position_clarity(essay_content, prompt_analysis)
        print(f"立场清晰度得分: {position_clarity:.2f}")

        print(f"\\n9分条件检查:")
        print(f"  论证深度 >= 0.8: {'✅' if argument_depth >= 0.8 else '❌'} ({argument_depth:.2f})")
        print(f"  论据支持 >= 0.8: {'✅' if argument_support >= 0.8 else '❌'} ({argument_support:.2f})")
        print(f"  立场清晰 >= 0.8: {'✅' if position_clarity >= 0.8 else '❌'} ({position_clarity:.2f})")
        
        # 执行完整的TR评估
        print("\\n📊 完整TR评估:")
        tr_result = grading_service._evaluate_tr_rule_based(essay, prompt_analysis, quantitative_metrics, criteria)
        
        print(f"最终TR分数: {tr_result['score']}")
        print(f"证据: {tr_result['evidence']}")
        print(f"建议: {tr_result.get('suggestions', [])}")
        
        if tr_result.get('detailed_analysis'):
            analysis = tr_result['detailed_analysis']
            print(f"详细分析:")
            print(f"  回应完整度: {analysis.get('response_completeness', 'N/A')}")
            print(f"  论证深度: {analysis.get('argument_depth', 'N/A')}")
            print(f"  论据支持: {analysis.get('argument_support', 'N/A')}")
            print(f"  分数指标: {analysis.get('score_indicators', 'N/A')}")

            # 计算期望的最终分数
            score_indicators = analysis.get('score_indicators', [])
            if score_indicators:
                expected_final = sum(score_indicators) / len(score_indicators)
                print(f"  期望最终分数: {expected_final:.1f}")
                print(f"  实际最终分数: {tr_result['score']}")
                print(f"  分数差异: {tr_result['score'] - expected_final:.1f}")
        
        print("\\n🎯 问题诊断:")
        if tr_result['score'] < 8.0:
            print("❌ TR评分偏低，可能的原因:")
            print("1. required_elements检查可能有问题")
            print("2. 评分逻辑可能过于严格")
            print("3. 校准机制可能拖累了分数")
        else:
            print("✅ TR评分正常")
        
    except Exception as e:
        print(f"❌ 调试过程中出现错误: {str(e)}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    debug_tr_scoring()
