#!/usr/bin/env python3
"""
专门测试Band 9作文特征检测的脚本
"""

import asyncio
import json
import sys
import os
from pathlib import Path

# 添加项目根目录到Python路径
project_root = Path(__file__).parent
sys.path.insert(0, str(project_root))
sys.path.insert(0, str(project_root / "backend"))

from app.services.ai_client import ai_client

# 明确的Band 9作文示例
BAND_9_ESSAY = {
    "title": "Many people prefer to watch foreign films rather than locally produced films. Why could this be? Should governments give more financial support to local film industries?",
    "content": """It is true that foreign films are more popular in many countries than domestically produced films. There could be several reasons why this is the case, and I believe that governments should promote local film-making by subsidising the industry.

There are various reasons why many people find foreign films more enjoyable than the films produced in their own countries. Firstly, the established film industries in certain countries have huge budgets for action, special effects and to shoot scenes in spectacular locations. Hollywood blockbusters like 'Avatar' or the James Bond films are examples of such productions and the global appeal that they have. Another reason why these big-budget films are so successful is that they often star the most famous actors and actresses, and they are made by the most accomplished producers and directors. The poor quality, low-budget filmmaking in many countries suffers in comparison.

In my view, governments should support local film industries financially. In every country, there may be talented amateur film-makers who just need to be given the opportunity to prove themselves. To compete with big-budget productions from overseas, these people need money to pay for film crews, actors and a host of other costs related to producing high-quality films. If governments did help with these costs, they would see an increase in employment in the film industry, income from film sales, and perhaps even a rise in tourist numbers. New Zealand, for example, has seen an increase in tourism related to the 'Lord of the Rings' films, which were partly funded by government subsidies.

In conclusion, I believe that increased financial support could help to raise the quality of locally made films and allow them to compete with the foreign productions that currently dominate the market.""",
    "task_type": "task2"
}

def load_scoring_criteria():
    """加载评分标准"""
    try:
        criteria_path = project_root / "data" / "1. 核心评分标准数据" / "cleaned_ielts_scoring_criteria.json"
        with open(criteria_path, 'r', encoding='utf-8') as f:
            return json.load(f)
    except Exception as e:
        print(f"❌ 无法加载评分标准: {e}")
        return {}

async def test_band9_detection():
    """测试Band 9特征检测"""
    print("🎯 Band 9作文特征检测测试")
    print("=" * 80)
    
    # 加载评分标准
    scoring_criteria = load_scoring_criteria()
    if not scoring_criteria:
        print("❌ 无法继续测试，评分标准加载失败")
        return
    
    print("✅ 评分标准加载成功")
    
    # 分析这篇作文的Band 9特征
    print(f"\n📝 分析作文: {BAND_9_ESSAY['title'][:50]}...")
    print("=" * 80)
    
    # 先进行题目分析
    print("🔍 进行题目分析...")
    prompt_analysis = await ai_client.analyze_prompt_with_standards(
        BAND_9_ESSAY['title'], 
        BAND_9_ESSAY['task_type'], 
        scoring_criteria
    )
    
    if prompt_analysis.get("success"):
        print("✅ 题目分析完成")
    else:
        print("❌ 题目分析失败")
        return
    
    # 检查每个维度
    dimensions = ["TR", "CC", "LR", "GRA"]
    results = {}
    
    for dimension in dimensions:
        print(f"\n🔍 检测 {dimension} 维度的Band 9特征...")
        
        try:
            # 使用改进后的评估
            result = await ai_client.evaluate_dimension_with_standards(
                BAND_9_ESSAY['content'],
                BAND_9_ESSAY['title'],
                dimension,
                BAND_9_ESSAY['task_type'],
                prompt_analysis,
                scoring_criteria
            )
            
            if result.get("success") and result.get("text"):
                try:
                    parsed_result = json.loads(result["text"])
                    score = parsed_result.get("score", 0)
                    band_level = parsed_result.get("band_level", "未知")
                    high_band_features = parsed_result.get("high_band_features", [])
                    confidence = parsed_result.get("confidence", 0)
                    
                    results[dimension] = {
                        "score": score,
                        "band_level": band_level,
                        "high_band_features": high_band_features,
                        "confidence": confidence
                    }
                    
                    # 显示结果
                    if score >= 8.5:
                        status = "✅"
                        color = "绿色"
                    elif score >= 8.0:
                        status = "🟡"
                        color = "黄色"
                    else:
                        status = "❌"
                        color = "红色"
                    
                    print(f"  {status} {dimension}: {score}分 ({band_level}) - 置信度: {confidence:.2f}")
                    
                    if high_band_features:
                        print(f"     高分段特征: {', '.join(high_band_features[:3])}")
                    
                except json.JSONDecodeError as e:
                    print(f"  ❌ {dimension}: JSON解析失败 - {e}")
                    results[dimension] = {"error": f"JSON解析失败: {e}"}
            else:
                print(f"  ❌ {dimension}: AI评估失败")
                results[dimension] = {"error": "AI评估失败"}
                
        except Exception as e:
            print(f"  ❌ {dimension}: 评估异常 - {e}")
            results[dimension] = {"error": f"评估异常: {e}"}
    
    # 汇总分析
    print(f"\n{'='*80}")
    print("📊 Band 9特征检测结果汇总")
    print(f"{'='*80}")
    
    total_score = 0
    valid_dimensions = 0
    
    for dimension, result in results.items():
        if 'error' not in result:
            score = result['score']
            total_score += score
            valid_dimensions += 1
            
            if score >= 8.5:
                status = "✅ 优秀"
            elif score >= 8.0:
                status = "🟡 良好"
            elif score >= 7.5:
                status = "⚠️  一般"
            else:
                status = "❌ 偏低"
            
            print(f"{dimension}: {score}分 {status}")
            
            # 显示识别到的高分段特征
            if result.get('high_band_features'):
                print(f"   特征: {', '.join(result['high_band_features'])}")
    
    if valid_dimensions > 0:
        average_score = total_score / valid_dimensions
        print(f"\n🎯 平均分数: {average_score:.1f}")
        
        if average_score >= 8.5:
            print("✅ 成功识别为Band 9水平作文")
        elif average_score >= 8.0:
            print("🟡 识别为Band 8水平作文（接近Band 9）")
        else:
            print("❌ 未能正确识别Band 9特征，需要进一步改进")
    else:
        print("❌ 没有有效的评估结果")

if __name__ == "__main__":
    asyncio.run(test_band9_detection())
