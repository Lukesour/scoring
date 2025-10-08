#!/usr/bin/env python3
"""
深度分析两篇9分作文的特征
找出当前评分系统的具体问题
"""

import re
from collections import Counter
from typing import Dict, List, Any

# 两篇9分作文数据
ESSAY_1 = {
    "title": "Many people prefer to watch foreign films rather than locally produced films. Why could this be? Should governments give more financial support to local film industries?",
    "content": """It is true that foreign films are more popular in many countries than domestically produced films. There could be several reasons why this is the case, and I believe that governments should promote local film-making by subsidising the industry.

There are various reasons why many people find foreign films more enjoyable than the films produced in their own countries. Firstly, the established film industries in certain countries have huge budgets for action, special effects and to shoot scenes in spectacular locations. Hollywood blockbusters like 'Avatar' or the James Bond films are examples of such productions and the global appeal that they have. Another reason why these big-budget films are so successful is that they often star the most famous actors and actresses, and they are made by the most accomplished producers and directors. The poor quality, low-budget filmmaking in many countries suffers in comparison.

In my view, governments should support local film industries financially. In every country, there may be talented amateur film-makers who just need to be given the opportunity to prove themselves. To compete with big-budget' productions from overseas, these people need money to pay for film crews, actors and a host of other costs related to producing high-quality films. If governments did help with these costs, they would see an increase in employment in the film industry, income from film sales, and perhaps even a rise in tourist numbers. New Zealand, for example, has seen an increase in tourism related to the 'Lord of the Rings' films, which were partly funded by government subsidies.

In conclusion, I believe that increased financial support could help to raise the quality of locally made films and allow them to compete with the foreign productions that currently dominate the market.""",
    "current_scores": {"TR": 7, "CC": 7, "LR": 8, "GRA": 7},
    "expected_scores": {"TR": 9, "CC": 9, "LR": 9, "GRA": 9}
}

ESSAY_2 = {
    "title": "Foreign visitors should pay more than local visitors for cultural and historical attractions. To what extent do you agree or disagree with this opinion?",
    "content": """It is sometimes argued that tourists from overseas should be charged more than local residents to visit important sites and monuments. I completely disagree with this idea.

The argument in favour of higher prices for foreign tourists would be that cultural or historical attractions often depend on state subsidies to keep them going, which means that the resident population already pays money to these sites through the tax system. However, I believe this to be a very shortsighted view. Foreign tourists contribute to the economy of the host country with the money they spend on a wide range of goods and services, including food, souvenirs, accommodation and travel. The governments and inhabitants of every country should be happy to subsidise important tourist sites and encourage people from the rest of the world to visit them.

If travellers realised that they would have to pay more to visit historical and cultural attractions in a particular nation, they would perhaps decide not to go to that country on holiday. To take the UK as an example, the tourism industry and many related jobs rely on visitors coming to the country to see places like Windsor Castle or Saint Paul's Cathedral. These two sites charge the same price regardless of nationality, and this helps to promote the nation's cultural heritage. If overseas tourists stopped coming due to higher prices, there would be a risk of insufficient funding for the maintenance of these important buildings.

In conclusion, I believe that every effort should be made to attract tourists from overseas, and it would be counterproductive to make them pay more than local residents.""",
    "current_scores": {"TR": 5.5, "CC": 6.5, "LR": 7, "GRA": 7},
    "expected_scores": {"TR": 9, "CC": 9, "LR": 9, "GRA": 9}
}

def analyze_essay_features(essay_data: Dict) -> Dict[str, Any]:
    """分析作文特征"""
    content = essay_data["content"]
    title = essay_data["title"]
    
    # 基本统计
    words = content.split()
    sentences = re.split(r'[.!?]+', content)
    paragraphs = [p.strip() for p in content.split('\n\n') if p.strip()]
    
    features = {
        "basic_stats": {
            "word_count": len(words),
            "sentence_count": len([s for s in sentences if s.strip()]),
            "paragraph_count": len(paragraphs),
            "avg_sentence_length": len(words) / max(1, len([s for s in sentences if s.strip()]))
        }
    }
    
    # TR特征分析
    features["tr_features"] = analyze_task_response(content, title)
    
    # CC特征分析
    features["cc_features"] = analyze_coherence_cohesion(content)
    
    # LR特征分析
    features["lr_features"] = analyze_lexical_resource(content)
    
    # GRA特征分析
    features["gra_features"] = analyze_grammar(content)
    
    return features

def analyze_task_response(content: str, title: str) -> Dict[str, Any]:
    """分析任务回应特征"""
    content_lower = content.lower()
    
    # 检查题目类型和要求
    question_parts = []
    if "why" in title.lower():
        question_parts.append("原因分析")
    if "should" in title.lower():
        question_parts.append("观点论述")
    if "to what extent" in title.lower():
        question_parts.append("程度讨论")
    if "agree or disagree" in title.lower():
        question_parts.append("同意与否")
    
    # 检查立场表达
    position_indicators = [
        "i believe", "i think", "in my view", "in my opinion", 
        "i completely disagree", "i agree", "i disagree"
    ]
    position_expressions = [ind for ind in position_indicators if ind in content_lower]
    
    # 检查论证结构
    argument_structure = {
        "introduction": "introduction" if any(p in content_lower[:200] for p in ["it is true", "it is sometimes argued", "many people"]) else "weak",
        "body_paragraphs": len([p for p in content.split('\n\n') if len(p.strip()) > 100 and not p.strip().lower().startswith('in conclusion')]),
        "conclusion": "strong" if "in conclusion" in content_lower else "weak"
    }
    
    # 检查具体例子和支撑
    specific_examples = []
    example_patterns = [
        r"for example[^.]*",
        r"such as[^.]*",
        r"like '[^']*'",
        r"[A-Z][a-z]+ [A-Z][a-z]+",  # 专有名词
    ]
    
    for pattern in example_patterns:
        matches = re.findall(pattern, content)
        specific_examples.extend(matches)
    
    return {
        "question_parts": question_parts,
        "position_expressions": position_expressions,
        "argument_structure": argument_structure,
        "specific_examples": specific_examples[:5],  # 前5个例子
        "example_count": len(specific_examples)
    }

def analyze_coherence_cohesion(content: str) -> Dict[str, Any]:
    """分析连贯性和衔接特征"""
    content_lower = content.lower()
    
    # 连接词分析
    cohesive_devices = {
        "sequence": ["firstly", "secondly", "finally", "first", "second", "last"],
        "addition": ["furthermore", "moreover", "in addition", "also", "additionally"],
        "contrast": ["however", "nevertheless", "on the other hand", "in contrast", "although", "while"],
        "cause_effect": ["therefore", "consequently", "as a result", "because", "since", "due to"],
        "example": ["for example", "for instance", "such as", "like", "including"],
        "conclusion": ["in conclusion", "to conclude", "in summary", "overall"]
    }
    
    found_devices = {}
    total_devices = 0
    
    for category, devices in cohesive_devices.items():
        found = [device for device in devices if device in content_lower]
        found_devices[category] = found
        total_devices += len(found)
    
    # 段落衔接分析
    paragraphs = [p.strip() for p in content.split('\n\n') if p.strip()]
    paragraph_transitions = []
    
    for i, para in enumerate(paragraphs[1:], 1):
        first_sentence = para.split('.')[0].lower()
        if any(device in first_sentence for devices in cohesive_devices.values() for device in devices):
            paragraph_transitions.append(f"段落{i+1}有衔接")
    
    return {
        "cohesive_devices": found_devices,
        "total_devices": total_devices,
        "paragraph_transitions": paragraph_transitions,
        "devices_per_100_words": (total_devices / len(content.split())) * 100
    }

def analyze_lexical_resource(content: str) -> Dict[str, Any]:
    """分析词汇资源特征"""
    words = re.findall(r'\b[a-zA-Z]+\b', content.lower())
    
    # 词汇多样性
    unique_words = set(words)
    lexical_diversity = len(unique_words) / len(words) if words else 0
    
    # 高级词汇识别
    advanced_vocabulary = [
        "established", "spectacular", "accomplished", "subsidising", "amateur",
        "dominate", "counterproductive", "insufficient", "maintenance", "heritage",
        "shortsighted", "accommodation", "regardless", "nationality", "contribute"
    ]
    
    found_advanced = [word for word in advanced_vocabulary if word in content.lower()]
    
    # 学术词汇
    academic_words = [
        "analysis", "significant", "demonstrate", "establish", "contribute",
        "maintain", "promote", "economy", "industry", "government", "policy"
    ]
    
    found_academic = [word for word in academic_words if word in content.lower()]
    
    # 词汇复杂度（长词比例）
    long_words = [word for word in words if len(word) >= 7]
    long_word_ratio = len(long_words) / len(words) if words else 0
    
    return {
        "lexical_diversity": lexical_diversity,
        "advanced_vocabulary": found_advanced,
        "academic_words": found_academic,
        "long_word_ratio": long_word_ratio,
        "vocabulary_sophistication": len(found_advanced) + len(found_academic)
    }

def analyze_grammar(content: str) -> Dict[str, Any]:
    """分析语法特征"""
    sentences = [s.strip() for s in re.split(r'[.!?]+', content) if s.strip()]
    
    # 句子长度分析
    sentence_lengths = [len(s.split()) for s in sentences]
    avg_sentence_length = sum(sentence_lengths) / len(sentence_lengths) if sentence_lengths else 0
    
    # 复杂句识别
    complex_indicators = ["which", "that", "who", "where", "when", "although", "while", "if", "because"]
    complex_sentences = 0
    
    for sentence in sentences:
        if any(indicator in sentence.lower() for indicator in complex_indicators):
            complex_sentences += 1
    
    complex_ratio = complex_sentences / len(sentences) if sentences else 0
    
    # 语法结构多样性
    grammar_structures = {
        "relative_clauses": len([s for s in sentences if any(rel in s.lower() for rel in ["which", "that", "who"])]),
        "conditional": len([s for s in sentences if "if" in s.lower()]),
        "passive_voice": len([s for s in sentences if " be " in s.lower() or " been " in s.lower()]),
        "participle": len([s for s in sentences if any(part in s.lower() for part in ["ing ", "ed "])]),
    }
    
    return {
        "avg_sentence_length": avg_sentence_length,
        "complex_ratio": complex_ratio,
        "grammar_structures": grammar_structures,
        "sentence_variety": len(set(sentence_lengths)) / len(sentence_lengths) if sentence_lengths else 0
    }

def compare_essays():
    """对比分析两篇作文"""
    print("=== 9分作文特征分析 ===\n")
    
    for i, essay in enumerate([ESSAY_1, ESSAY_2], 1):
        print(f"作文 {i}:")
        print(f"题目: {essay['title']}")
        print(f"当前评分: TR:{essay['current_scores']['TR']}, CC:{essay['current_scores']['CC']}, LR:{essay['current_scores']['LR']}, GRA:{essay['current_scores']['GRA']}")
        print(f"期望评分: TR:{essay['expected_scores']['TR']}, CC:{essay['expected_scores']['CC']}, LR:{essay['expected_scores']['LR']}, GRA:{essay['expected_scores']['GRA']}")
        
        features = analyze_essay_features(essay)
        
        print(f"\n基本统计:")
        stats = features["basic_stats"]
        print(f"  词数: {stats['word_count']}")
        print(f"  句数: {stats['sentence_count']}")
        print(f"  段落数: {stats['paragraph_count']}")
        print(f"  平均句长: {stats['avg_sentence_length']:.1f}")
        
        print(f"\nTR特征 (当前:{essay['current_scores']['TR']}, 期望:{essay['expected_scores']['TR']}):")
        tr = features["tr_features"]
        print(f"  题目要求: {tr['question_parts']}")
        print(f"  立场表达: {tr['position_expressions']}")
        print(f"  论证结构: {tr['argument_structure']}")
        print(f"  具体例子: {tr['example_count']}个")
        
        print(f"\nCC特征 (当前:{essay['current_scores']['CC']}, 期望:{essay['expected_scores']['CC']}):")
        cc = features["cc_features"]
        print(f"  连接词总数: {cc['total_devices']}")
        print(f"  连接词密度: {cc['devices_per_100_words']:.1f}/100词")
        print(f"  段落衔接: {len(cc['paragraph_transitions'])}处")
        
        print(f"\nLR特征 (当前:{essay['current_scores']['LR']}, 期望:{essay['expected_scores']['LR']}):")
        lr = features["lr_features"]
        print(f"  词汇多样性: {lr['lexical_diversity']:.3f}")
        print(f"  高级词汇: {len(lr['advanced_vocabulary'])}个")
        print(f"  学术词汇: {len(lr['academic_words'])}个")
        print(f"  长词比例: {lr['long_word_ratio']:.3f}")
        
        print(f"\nGRA特征 (当前:{essay['current_scores']['GRA']}, 期望:{essay['expected_scores']['GRA']}):")
        gra = features["gra_features"]
        print(f"  平均句长: {gra['avg_sentence_length']:.1f}")
        print(f"  复杂句比例: {gra['complex_ratio']:.3f}")
        print(f"  句式多样性: {gra['sentence_variety']:.3f}")
        
        print("\n" + "="*60 + "\n")

if __name__ == "__main__":
    compare_essays()
