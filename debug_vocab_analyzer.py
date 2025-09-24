#!/usr/bin/env python3
"""
调试词汇分析器
"""

import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), 'backend'))

from app.services.vocabulary_grammar_analyzer import VocabularyGrammarAnalyzer

def debug_vocab_analyzer():
    """调试词汇分析器"""
    
    content = """It is true that foreign films are more popular in many countries than domestically produced films. There could be several reasons why this is the case, and I believe that governments should promote local film-making by subsidising the industry.

There are various reasons why many people find foreign films more enjoyable than the films produced in their own countries. Firstly, the established film industries in certain countries have huge budgets for action, special effects and to shoot scenes in spectacular locations. Hollywood blockbusters like 'Avatar' or the James Bond films are examples of such productions and the global appeal that they have. Another reason why these big-budget films are so successful is that they often star the most famous actors and actresses, and they are made by the most accomplished producers and directors. The poor quality, low-budget filmmaking in many countries suffers in comparison.

In my view, governments should support local film industries financially. In every country, there may be talented amateur film-makers who just need to be given the opportunity to prove themselves. To compete with big-budget' productions from overseas, these people need money to pay for film crews, actors and a host of other costs related to producing high-quality films. If governments did help with these costs, they would see an increase in employment in the film industry, income from film sales, and perhaps even a rise in tourist numbers. New Zealand, for example, has seen an increase in tourism related to the 'Lord of the Rings' films, which were partly funded by government subsidies.

In conclusion, I believe that increased financial support could help to raise the quality of locally made films and allow them to compete with the foreign productions that currently dominate the market."""
    
    topic = "media"
    
    print("🔍 调试词汇分析器")
    print("=" * 50)
    
    try:
        analyzer = VocabularyGrammarAnalyzer()
        print("✅ 词汇分析器初始化成功")
        
        # 检查学术词汇列表
        print(f"📚 学术词汇数量: {len(analyzer.academic_word_list)}")
        print(f"📚 学术词汇示例: {list(analyzer.academic_word_list)[:10]}")
        
        # 检查主题词汇
        print(f"🎯 主题词汇数据类型: {type(analyzer.topic_vocabulary)}")
        if analyzer.topic_vocabulary:
            print(f"🎯 主题词汇键: {list(analyzer.topic_vocabulary.keys())[:5]}")
            
            # 查找media相关主题
            media_keys = [k for k in analyzer.topic_vocabulary.keys() if 'media' in k.lower() or '媒体' in k]
            print(f"🎯 媒体相关主题: {media_keys}")
            
            if media_keys:
                media_key = media_keys[0]
                media_data = analyzer.topic_vocabulary[media_key]
                print(f"🎯 媒体主题数据: {media_data}")
        
        # 检查搭配数据
        print(f"🔗 搭配数量: {len(analyzer.collocations)}")
        print(f"🔗 搭配示例: {analyzer.collocations[:3] if analyzer.collocations else 'None'}")
        
        # 进行词汇分析
        print("\n🔬 开始词汇分析...")
        result = analyzer.analyze_lexical_resource(content, topic)
        print(f"✅ 分析完成，结果类型: {type(result)}")
        print(f"📊 分析结果: {result}")
        
    except Exception as e:
        print(f"❌ 错误: {str(e)}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    debug_vocab_analyzer()
