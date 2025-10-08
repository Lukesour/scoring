#!/usr/bin/env python3
"""
测试完整的评分流程
"""

import asyncio
import sys
import os
from datetime import datetime

# 添加项目路径
sys.path.append(os.path.join(os.path.dirname(__file__), 'backend'))

from backend.app.models.essay import Essay
from backend.app.services.ai_driven_grading_service import AIDriverGradingService

async def test_full_grading():
    print("=== 测试完整的AI驱动评分流程 ===")
    
    # 创建测试作文
    test_essay = Essay(
        id=1,
        user_id=1,
        title="Some people think that universities should provide graduates with the knowledge and skills needed in the workplace. Others think that the true function of a university is to give access to knowledge for its own sake, regardless of whether the course is useful to an employer. What, in your opinion, should be the main function of a university?",
        content="""
In today's rapidly changing world, there is an ongoing debate about what should be the primary function of universities. Some people believe that universities should focus on providing practical knowledge and skills that are directly applicable in the workplace, while others argue that the true purpose of higher education is to pursue knowledge for its own sake. In my opinion, I think universities should balance both approaches.

First of all, it is very important for universities to prepare students for their future careers. In the modern job market, employers are looking for graduates who have the necessary skills and knowledge to contribute immediately to their organizations. For example, a computer science student should learn programming languages and software development techniques that are currently used in the industry. This practical approach ensures that graduates can find good jobs and contribute to the economic development of their country.

On the other hand, universities also have a responsibility to preserve and advance human knowledge. Many of the most important discoveries and innovations in history have come from research that had no immediate practical application. For instance, basic research in mathematics and physics has led to breakthroughs that have revolutionized technology and improved our understanding of the world. If universities only focus on practical skills, we might lose the opportunity to make these kinds of discoveries.

Furthermore, a well-rounded education that includes both practical and theoretical knowledge can benefit students in multiple ways. Students who have a broad knowledge base are more adaptable and can think critically about complex problems. They are also more likely to become innovative leaders who can drive progress in their fields.

In conclusion, I believe that universities should not choose between practical training and academic research, but should instead integrate both approaches. This balanced approach will ensure that graduates are prepared for the workforce while also contributing to the advancement of human knowledge and understanding.
        """.strip(),
        task_type="task2",
        created_at=datetime.now(),
        status="pending"
    )
    
    # 创建AI驱动评分服务
    grading_service = AIDriverGradingService()
    
    try:
        print("1. 开始题目分析...")
        prompt_analysis = await grading_service._analyze_prompt_ai_driven(test_essay)
        print(f"   题目分析成功: {bool(prompt_analysis and 'essay_type' in prompt_analysis)}")
        if prompt_analysis and 'essay_type' in prompt_analysis:
            print(f"   题型: {prompt_analysis.get('essay_type')}")
            print(f"   关键指令: {prompt_analysis.get('key_instructions', [])}")
        
        print("\n2. 开始维度评分...")
        dimension_results = await grading_service._evaluate_dimensions_ai_driven(test_essay, prompt_analysis)
        
        for dimension in ['TR', 'CC', 'LR', 'GRA']:
            result = dimension_results.get(dimension, {})
            score = result.get('score', 0)
            method = result.get('evaluation_method', 'unknown')
            print(f"   {dimension}: {score:.1f} (方法: {method})")
        
        print("\n3. 计算总分...")
        overall_score = grading_service._calculate_overall_score(dimension_results)
        print(f"   总分: {overall_score:.1f}")
        
        print("\n4. 生成评语...")
        comment_result = await grading_service._generate_comprehensive_comment_ai_driven(
            test_essay, dimension_results, overall_score
        )
        comment_method = comment_result.get('model_used', 'unknown')
        print(f"   评语生成方法: {comment_method}")
        print(f"   评语长度: {len(comment_result.get('text', ''))}")
        
        print("\n=== 评分流程完成 ===")
        print(f"整体成功率: AI驱动方法占主导" if all(
            dimension_results.get(dim, {}).get('evaluation_method') == 'ai_driven' 
            for dim in ['TR', 'CC', 'LR', 'GRA']
        ) else "部分使用了fallback方法")
        
    except Exception as e:
        print(f"评分过程中出现错误: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    asyncio.run(test_full_grading())
