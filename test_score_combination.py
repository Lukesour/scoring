#!/usr/bin/env python3
"""
测试分数合并逻辑
"""

import sys
from pathlib import Path

# 添加项目路径
sys.path.append(str(Path(__file__).parent / "backend"))

def test_score_combination():
    """测试分数合并逻辑"""
    print("=== 测试分数合并逻辑 ===\n")
    
    try:
        from backend.app.services.enhanced_grading_service import EnhancedGradingService
        
        grading_service = EnhancedGradingService()
        
        # 模拟规则评估结果
        rule_based_result = {
            "score": 8.0,
            "evidence": ["规则评估证据1", "规则评估证据2"],
            "suggestions": ["规则评估建议1"],
            "detailed_analysis": {
                "response_completeness": 1.0,
                "argument_depth": 1.0,
                "tr_bonus": 3.0
            }
        }
        
        # 模拟AI评估失败的情况
        ai_result_failed = {
            "success": False,
            "text": "",
            "error": "AI evaluation failed"
        }
        
        # 模拟AI评估成功但分数低的情况
        ai_result_low_score = {
            "success": True,
            "text": '{"score": 5.0, "feedback": "AI给出的低分评估"}'
        }
        
        # 模拟量化指标
        quantitative_metrics = {
            "word_count": 289,
            "paragraph_count": 4
        }
        
        print("测试场景1: AI评估失败")
        print(f"规则分数: {rule_based_result['score']}")
        print(f"AI评估: 失败")
        
        result1 = grading_service._combine_evaluation_results(
            "TR", rule_based_result, ai_result_failed, quantitative_metrics
        )
        
        print(f"合并后分数: {result1['score']}")
        print(f"规则分数: {result1['rule_based_score']}")
        print(f"AI分数: {result1['ai_score']}")
        print(f"计算过程: {result1['rule_based_score']} * 0.7 + {result1['ai_score']} * 0.3 = {result1['rule_based_score'] * 0.7 + result1['ai_score'] * 0.3}")
        print()
        
        print("测试场景2: AI评估成功但分数低")
        print(f"规则分数: {rule_based_result['score']}")
        print(f"AI分数: 5.0")
        
        result2 = grading_service._combine_evaluation_results(
            "TR", rule_based_result, ai_result_low_score, quantitative_metrics
        )
        
        print(f"合并后分数: {result2['score']}")
        print(f"规则分数: {result2['rule_based_score']}")
        print(f"AI分数: {result2['ai_score']}")
        print(f"计算过程: {result2['rule_based_score']} * 0.7 + {result2['ai_score']} * 0.3 = {result2['rule_based_score'] * 0.7 + result2['ai_score'] * 0.3}")
        print()
        
        # 验证详细分析是否保留
        print("详细分析保留情况:")
        print(f"场景1详细分析: {result1.get('detailed_analysis', {})}")
        print(f"场景2详细分析: {result2.get('detailed_analysis', {})}")
        
    except Exception as e:
        print(f"❌ 测试过程中出现错误: {str(e)}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    test_score_combination()
