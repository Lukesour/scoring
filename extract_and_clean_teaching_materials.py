#!/usr/bin/env python3
"""
讲义知识点提取和清洗脚本
基于九分学长《雅思写作核心理论篇》2023 V2.0
"""

import json
import re
from pathlib import Path
from typing import Dict, List, Any

class TeachingMaterialsCleaner:
    """讲义材料清洗器"""
    
    def __init__(self):
        self.data_dir = Path("data")
        self.output_dir = self.data_dir / "6. 讲义知识点"
        self.output_dir.mkdir(exist_ok=True)
        
    def extract_task2_knowledge(self) -> Dict[str, Any]:
        """提取Task 2相关知识点"""
        
        knowledge_base = {
            "description": "基于九分学长讲义提取的IELTS Task 2写作知识点",
            "version": "2023 V2.0",
            "source": "九分学长《雅思写作核心理论篇》",
            
            # 1. 题型分类和识别（基于讲义完整分类）
            "question_types": {
                "观点型 (Opinion/Argument)": {
                    "instructions": [
                        "To what extent do you agree or disagree?",
                        "Do you agree or disagree?",
                        "What is your opinion?",
                        "To what extent do you agree with this statement?"
                    ],
                    "characteristics": "需要明确表达个人观点，支持或反对某个观点",
                    "writing_style": "主观风格",
                    "structure": "开头段 + 2-3个展开段 + 结尾段",
                    "argument_patterns": ["一边倒态度", "让步型中立", "对立型中立"],
                    "paragraph_organization": {
                        "一边倒": "开头段 + 支持论点1 + 支持论点2 + 结尾段",
                        "让步型中立": "开头段 + 让步段 + 主要观点段 + 结尾段",
                        "对立型中立": "开头段 + 观点A优点 + 观点B优点 + 结尾段"
                    },
                    "introduction_elements": ["背景介绍/题目改写", "明确表达总观点"],
                    "conclusion_elements": ["重申总观点", "结合分论点总结"],
                    "body_elements": ["主题句", "论述", "例子/细节", "小结"]
                },
                "好坏型 (Positive/Negative)": {
                    "instructions": [
                        "Do you think this is a positive or negative development?",
                        "Is this a positive or negative trend?",
                        "Is this development positive or negative?"
                    ],
                    "characteristics": "评判某个现象或发展的好坏，需要明确立场",
                    "writing_style": "主观风格",
                    "structure": "开头段 + 2-3个展开段 + 结尾段",
                    "argument_patterns": ["一边倒态度", "让步型中立", "对立型中立"],
                    "paragraph_organization": {
                        "积极态度": "开头段 + 积极影响1 + 积极影响2 + 结尾段",
                        "消极态度": "开头段 + 消极影响1 + 消极影响2 + 结尾段",
                        "中立态度": "开头段 + 积极影响 + 消极影响 + 结尾段"
                    },
                    "introduction_elements": ["背景介绍/题目改写", "明确表达总观点"],
                    "conclusion_elements": ["重申总观点", "结合分论点总结"],
                    "body_elements": ["主题句", "论述", "例子/细节", "小结"]
                },
                "讨论型 (Discussion)": {
                    "instructions": [
                        "Discuss both views and give your opinion",
                        "Discuss both sides and give your view",
                        "Some people think... Others believe... Discuss both views and give your opinion"
                    ],
                    "characteristics": "需要客观讨论两个预设观点，然后给出个人看法",
                    "writing_style": "客观+主观风格",
                    "structure": "开头段 + 观点A展开段 + 观点B展开段 + 个人观点段 + 结尾段",
                    "argument_patterns": ["共存型中立"],
                    "paragraph_organization": {
                        "标准模式": "开头段 + 观点A论述 + 观点B论述 + 个人观点 + 结尾段",
                        "延伸模式": "开头段 + 观点A论述 + 观点B论述 + 结尾段（含个人观点）"
                    },
                    "introduction_elements": ["背景介绍/题目改写", "概述两个观点", "预告个人立场"],
                    "conclusion_elements": ["总结两个观点", "明确个人立场", "给出最终判断"],
                    "body_elements": {
                        "discuss_both": ["客观论述", "支持论据", "具体例子"],
                        "personal_opinion": ["主观判断", "个人理由", "具体建议"]
                    }
                },
                "比较型 (Comparison)": {
                    "instructions": [
                        "Do you think the advantages outweigh the disadvantages?",
                        "Do the benefits outweigh the problems?",
                        "Do you think the advantages of this outweigh the disadvantages?"
                    ],
                    "characteristics": "比较利弊并判断哪方面更重要，需要明确表态",
                    "writing_style": "主观风格",
                    "structure": "开头段 + 优势段 + 劣势段 + 结尾段",
                    "argument_patterns": ["优势大于劣势", "劣势大于优势", "优劣势平衡"],
                    "paragraph_organization": {
                        "优势导向": "开头段 + 主要优势 + 次要劣势 + 结尾段",
                        "劣势导向": "开头段 + 次要优势 + 主要劣势 + 结尾段",
                        "平衡分析": "开头段 + 优势分析 + 劣势分析 + 结尾段"
                    },
                    "introduction_elements": ["背景介绍/题目改写", "明确比较立场"],
                    "conclusion_elements": ["重申比较结论", "总结主要理由"],
                    "body_elements": ["主题句", "优势/劣势论述", "具体例子", "影响分析"]
                },
                "报告型 (Report)": {
                    "instructions": [
                        "Why has this happened? What can be done?",
                        "What are the causes? What are the solutions?",
                        "What are the reasons? How can this problem be solved?",
                        "Why is this the case? What measures can be taken?"
                    ],
                    "characteristics": "客观分析原因和提出解决方案，不需要个人观点",
                    "writing_style": "客观风格",
                    "structure": "开头段 + 原因段 + 解决方案段 + 结尾段",
                    "argument_patterns": ["原因分析", "解决方案", "原因-解决方案对应"],
                    "paragraph_organization": {
                        "标准模式": "开头段 + 原因分析 + 解决方案 + 结尾段",
                        "对应模式": "开头段 + 原因1+解决方案1 + 原因2+解决方案2 + 结尾段"
                    },
                    "introduction_elements": ["背景介绍/题目改写", "概述将要讨论的内容"],
                    "conclusion_elements": ["总结主要原因", "概括解决方案", "展望未来"],
                    "body_elements": {
                        "causes": ["原因分析", "具体例子", "影响说明"],
                        "solutions": ["解决措施", "实施方法", "预期效果"]
                    }
                },
                "混搭型 (Mixed)": {
                    "instructions": [
                        "Why has this happened? Is it positive or negative?",
                        "What causes this? Do you agree?",
                        "What are the reasons? To what extent do you agree?",
                        "Why is this the case? Do you think this is a positive development?"
                    ],
                    "characteristics": "结合报告型和观点型的要求，既要分析又要评判",
                    "writing_style": "客观+主观风格",
                    "structure": "开头段 + 原因/现象段 + 观点评价段 + 结尾段",
                    "argument_patterns": ["原因+观点", "现象+评价", "分析+立场"],
                    "paragraph_organization": {
                        "原因+观点": "开头段 + 原因分析 + 个人观点 + 结尾段",
                        "现象+评价": "开头段 + 现象描述 + 好坏评价 + 结尾段"
                    },
                    "introduction_elements": ["背景介绍/题目改写", "概述讨论内容", "预告个人立场"],
                    "conclusion_elements": ["总结分析内容", "重申个人观点", "给出最终建议"],
                    "body_elements": {
                        "analysis": ["客观分析", "具体例子", "影响说明"],
                        "opinion": ["主观判断", "个人理由", "支持论据"]
                    }
                }
            },
            
            # 2. 审题要点
            "topic_analysis": {
                "key_elements": [
                    "话题关键词 (Topic Keywords)",
                    "限定词 (Limiting Words)", 
                    "指令词 (Instruction Words)",
                    "逻辑关系词 (Logical Connectors)"
                ],
                "attention_points": {
                    "并列关系": ["and", "as well as", "both...and"],
                    "比较关系": ["more...than", "better than", "rather than"],
                    "对立关系": ["instead of", "rather than", "versus"],
                    "因果关系": ["because", "since", "as a result of"],
                    "程度关键词": ["all", "every", "immediately", "completely"]
                },
                "topic_focus": "区分话题中的主要部分和次要部分，确定写作重心"
            },
            
            # 3. 观点模式（基于讲义4种模式详解）
            "argument_patterns": {
                "一边倒态度": {
                    "description": "完全同意或完全不同意某个观点",
                    "structure": "明确立场 + 2-3个支持论点",
                    "适用题型": ["观点型", "好坏型", "比较型"],
                    "写作要点": [
                        "开头段明确表达强烈立场",
                        "所有展开段都支持同一观点",
                        "避免提及对立观点的优势",
                        "结尾段强化总观点"
                    ],
                    "示例表达": [
                        "I strongly believe that...",
                        "I completely agree that...",
                        "There is no doubt that...",
                        "I am convinced that..."
                    ]
                },
                "让步型中立": {
                    "description": "承认对方观点有一定道理，但更倾向于自己的观点",
                    "structure": "让步 + 转折 + 主要观点",
                    "适用题型": ["观点型", "好坏型", "比较型"],
                    "写作要点": [
                        "先承认对立观点的合理性",
                        "使用转折词引出主要观点",
                        "主要观点的论证更充分",
                        "结尾段重申主要立场"
                    ],
                    "示例表达": [
                        "While it is true that..., I believe that...",
                        "Although some people argue..., I think...",
                        "Despite the fact that..., I would argue...",
                        "Admittedly..., however..."
                    ]
                },
                "对立型中立": {
                    "description": "认为两个方面都有道理，各有利弊",
                    "structure": "观点A的优点 + 观点B的优点",
                    "适用题型": ["观点型", "好坏型"],
                    "写作要点": [
                        "平等对待两个对立观点",
                        "分别论述各自的优势",
                        "避免明确偏向任何一方",
                        "结尾段总结两方面价值"
                    ],
                    "示例表达": [
                        "Both sides have their merits...",
                        "There are valid arguments on both sides...",
                        "Each approach has its own advantages...",
                        "Both perspectives offer valuable insights..."
                    ]
                },
                "共存型中立": {
                    "description": "认为两个观点可以并存，不冲突",
                    "structure": "观点A适用情况 + 观点B适用情况",
                    "适用题型": ["讨论型"],
                    "写作要点": [
                        "客观论述两个预设观点",
                        "分析各自的适用条件",
                        "强调两者的互补性",
                        "个人观点倾向于综合方案"
                    ],
                    "示例表达": [
                        "Both approaches can be effective depending on...",
                        "The choice between... depends on...",
                        "In some situations..., while in others...",
                        "A combination of both methods might be ideal..."
                    ]
                }
            }
        }
        
        return knowledge_base
    
    def extract_essay_structure_knowledge(self) -> Dict[str, Any]:
        """提取文章结构知识"""
        
        structure_knowledge = {
            "description": "IELTS Task 2文章结构和段落组成知识",
            
            # 段落模式选择
            "paragraph_patterns": {
                "1+2+1模式": {
                    "structure": "开头段 + 2个展开段 + 结尾段",
                    "适用情况": "观点明确，论点较少但需要深入展开",
                    "展开段要求": "每段包含主题句、论述、例子/细节、小结"
                },
                "1+3+1模式": {
                    "structure": "开头段 + 3个展开段 + 结尾段", 
                    "适用情况": "论点较多，需要分别论述",
                    "展开段要求": "每段包含主题句、论述、例子/细节"
                }
            },
            
            # 开头段写作（基于讲义详细指导）
            "introduction_writing": {
                "Argument类型": {
                    "必备内容": ["背景介绍/题目改写", "明确表达总观点"],
                    "写作步骤": [
                        "1. 改写题目背景，避免完全照抄",
                        "2. 明确表达个人立场和观点"
                    ],
                    "注意事项": ["避免模糊表态", "确保观点明确"],
                    "改写技巧": [
                        "同义词替换关键词汇",
                        "改变句式结构",
                        "概括题目主要内容",
                        "避免逐字照搬"
                    ],
                    "观点表达方式": {
                        "强烈同意": "I strongly believe that...",
                        "完全同意": "I completely agree that...",
                        "部分同意": "I partly agree that...",
                        "让步同意": "While..., I believe that...",
                        "强烈反对": "I strongly disagree that...",
                        "中立立场": "I believe both sides have merit..."
                    },
                    "示例模板": "It is said that [题目改写]. I [观点表达] that [具体立场]."
                },
                "Report类型": {
                    "必备内容": ["背景介绍/题目改写", "概述文章结构"],
                    "写作步骤": [
                        "1. 改写题目背景",
                        "2. 简要说明将要讨论的内容"
                    ],
                    "结构预告方式": [
                        "This essay will examine the causes and suggest solutions.",
                        "This essay will analyze the reasons and propose measures.",
                        "The following essay will discuss both the causes and potential remedies."
                    ],
                    "示例模板": "[题目改写]. This essay will [结构预告]."
                },
                "Discussion类型": {
                    "必备内容": ["背景介绍/题目改写", "概述两个观点", "预告个人立场"],
                    "写作步骤": [
                        "1. 改写题目背景",
                        "2. 简要概述两个对立观点",
                        "3. 预告将给出个人看法"
                    ],
                    "观点概述方式": [
                        "While some people believe..., others argue that...",
                        "There are those who think..., whereas others contend that...",
                        "Some individuals support..., while others favor..."
                    ],
                    "个人立场预告": [
                        "I will discuss both views and give my opinion.",
                        "This essay will examine both perspectives before presenting my view.",
                        "Both sides will be analyzed before I offer my personal stance."
                    ]
                }
            },
            
            # 结尾段写作（基于讲义详细指导）
            "conclusion_writing": {
                "必备内容": "重申总观点并结合分论点",
                "写作方法": "To conclude, [总观点] since [分论点1] while [分论点2]",
                "注意事项": ["不引入新观点", "与开头段呼应", "简洁有力"],
                "不同题型的结尾方式": {
                    "Argument类型": {
                        "结构": "重申总观点 + 结合分论点总结",
                        "示例模板": "To conclude, [重申观点] since [分论点1] while [分论点2].",
                        "常用开头词": ["To conclude", "In conclusion", "Overall", "To summarize"]
                    },
                    "Report类型": {
                        "结构": "总结主要原因 + 概括解决方案 + 展望未来",
                        "示例模板": "In conclusion, [主要原因总结]. [解决方案概括]. [未来展望].",
                        "常用开头词": ["In conclusion", "To summarize", "Overall", "In summary"]
                    },
                    "Discussion类型": {
                        "结构": "总结两个观点 + 明确个人立场 + 给出最终判断",
                        "示例模板": "In conclusion, while [观点A总结], [观点B总结]. In my opinion, [个人立场].",
                        "个人立场表达": ["In my opinion", "From my perspective", "I believe that", "My view is that"]
                    },
                    "Comparison类型": {
                        "结构": "重申比较结论 + 总结主要理由",
                        "示例模板": "In conclusion, I believe the [advantages/disadvantages] outweigh the [disadvantages/advantages] because [主要理由].",
                        "比较结论表达": ["outweigh", "are more significant than", "are more important than"]
                    }
                },
                "写作技巧": [
                    "使用since/because连接分论点",
                    "保持与开头段观点一致",
                    "避免重复使用相同词汇",
                    "控制在2-3句话内",
                    "语气要坚定明确"
                ]
            },
            
            # 展开段写作元素（基于讲义三大要素详解）
            "body_paragraph_elements": {
                "论述 (Reasoning)": {
                    "定义": "对观点进行逻辑分析和解释",
                    "作用": "说明为什么这个观点是正确的",
                    "写作技巧": [
                        "使用因果关系连接词",
                        "进行逻辑推理",
                        "分析深层原因",
                        "探讨广泛影响"
                    ],
                    "常用连接词": ["because", "since", "as", "due to", "owing to", "as a result", "therefore", "thus", "consequently"],
                    "示例": "To punish a very young child is both wrong and foolish, because an infant will not understand what is happening or why he or she is being punished.",
                    "论证链条延长": {
                        "基本逻辑": "A导致B，B导致C，C导致D",
                        "增强方法": ["添加具体细节", "使用对比论证", "分析深层原因", "探讨广泛影响"]
                    }
                },
                "例子 (Examples)": {
                    "定义": "具体的事例来支持论点",
                    "写作风格": ["客观描述", "避免第一人称", "使用泛指表达"],
                    "写作手法": {
                        "概括性例子": {
                            "特点": "使用宽泛的概括性表述",
                            "示例": "For example, there is severe air pollution in every major city in the world.",
                            "适用情况": "论证普遍性现象"
                        },
                        "对比性例子": {
                            "特点": "通过对比突出论点",
                            "示例": "For example, an engine can only be designed by a group of experts; conversely, even the most gifted individual would struggle to complete this task.",
                            "适用情况": "强调差异和优劣"
                        },
                        "具体性例子": {
                            "特点": "提供具体的实例描述",
                            "示例": "Some businesses, for instance, hire college interns for the summer. These interns work on assigned tasks and receive certificates upon completion.",
                            "适用情况": "增加真实感和说服力"
                        }
                    },
                    "例子引入词": ["For example", "For instance", "Such as", "Like", "Take...as an example", "A case in point is"],
                    "写作注意事项": [
                        "避免使用第一人称",
                        "使用people, individuals等泛指",
                        "确保例子与论点相关",
                        "控制例子长度适中"
                    ]
                },
                "细节 (Details)": {
                    "定义": "对论点或例子的进一步具体说明",
                    "作用": "增加论证的深度和说服力",
                    "类型": {
                        "数据细节": "提供具体数字、比例、统计信息",
                        "过程细节": "描述具体的步骤、流程、方法",
                        "影响细节": "说明具体的结果、后果、影响",
                        "背景细节": "提供相关的背景信息、历史context"
                    },
                    "写作技巧": [
                        "使用具体而非抽象的描述",
                        "提供量化信息",
                        "描述具体过程",
                        "说明具体影响"
                    ],
                    "与论述和例子的关系": [
                        "细节可以在论述之后进一步解释",
                        "细节可以对例子进行补充说明",
                        "细节可以独立作为支持论据"
                    ]
                }
            }
        }
        
        return structure_knowledge
    
    def extract_argument_construction_knowledge(self) -> Dict[str, Any]:
        """提取分论点构建知识"""
        
        argument_knowledge = {
            "description": "IELTS Task 2分论点构建方法和技巧",
            
            # 3C分解法
            "3c_method": {
                "description": "通过Cause(原因)、Consequence(结果)、Comparison(对比)三个维度构建分论点",
                "Cause": "分析某个现象或观点的原因",
                "Consequence": "分析某个现象或观点的结果/影响",
                "Comparison": "通过对比来论证观点"
            },
            
            # 不同题型的分论点构建（基于讲义详细方法）
            "argument_construction_by_type": {
                "观点型/好坏型": {
                    "基本原则": "围绕总观点构建2-3个支持性分论点",
                    "构建方法": "使用3C分解法，从不同角度支持总观点",
                    "注意事项": ["保持一致的视角", "避免自相矛盾"],
                    "分论点分配": {
                        "1+2+1模式": "2个主要分论点，每个深入展开",
                        "1+3+1模式": "3个分论点，相对简洁论述"
                    },
                    "视角要求": "使用主观视角，明确表达个人立场",
                    "论证深度": "每个分论点都要有充分的论述、例子和细节支持"
                },
                "讨论型": {
                    "Discuss both views部分": {
                        "原则": "客观公正地论述两个预设观点",
                        "方法": "为每个观点找到1-2个支持论据",
                        "视角": "使用客观视角，避免个人倾向",
                        "分论点分配": "每个预设观点至少一个展开段",
                        "论述要求": "平等对待两个观点，避免明显偏向"
                    },
                    "Give your opinion部分": {
                        "结论方式": "在结尾段简要表达个人倾向",
                        "延伸方式": "单独用一个展开段详细论述个人观点",
                        "视角转换": "从客观视角转向主观视角",
                        "立场表达": "明确表达个人倾向和理由"
                    }
                },
                "比较型": {
                    "构建原则": "分别论述优势和劣势",
                    "态度方向": "根据总观点确定哪方面论述更充分",
                    "平衡性": "确保两方面都有涉及",
                    "分论点组织": {
                        "优势导向": "优势段落更详细，劣势段落相对简洁",
                        "劣势导向": "劣势段落更详细，优势段落相对简洁",
                        "平衡分析": "优势和劣势段落篇幅相当"
                    },
                    "论证重点": "重点论证支持总观点的一方"
                },
                "报告型": {
                    "原因分析": "从多个角度分析问题产生的原因",
                    "解决方案": "针对原因提出相应的解决措施",
                    "逻辑性": "确保原因和解决方案之间的对应关系",
                    "分论点组织": {
                        "标准模式": "原因段落 + 解决方案段落",
                        "对应模式": "原因1+解决方案1，原因2+解决方案2"
                    },
                    "视角要求": "使用客观视角，避免个人观点",
                    "论证要求": "提供具体例子和实施细节"
                },
                "混搭型": {
                    "构建原则": "结合分析和评判两个方面",
                    "分论点组织": "分析段落 + 观点段落",
                    "视角转换": "从客观分析转向主观评判",
                    "论证平衡": "分析和观点部分篇幅相当",
                    "逻辑连接": "确保分析和观点之间的逻辑关系"
                }
            },
            
            # 特殊关键词处理
            "special_keywords_handling": {
                "并列关系": {
                    "关键词": ["and", "as well as", "both...and"],
                    "处理方法": "需要同时论述所有并列的要素"
                },
                "比较关系": {
                    "关键词": ["more...than", "better than"],
                    "处理方法": "重点论述比较中的主要部分"
                },
                "因果关系": {
                    "关键词": ["because", "since", "as a result"],
                    "处理方法": "可以质疑因果关系的合理性"
                },
                "程度关键词": {
                    "关键词": ["all", "every", "immediately"],
                    "处理方法": "可以从程度的合理性角度论证"
                }
            }
        }
        
        return argument_knowledge

    def extract_scoring_criteria_knowledge(self) -> Dict[str, Any]:
        """提取评分标准知识"""

        scoring_knowledge = {
            "description": "IELTS Task 2四项评分标准详解",

            "task_response": {
                "description": "任务回应 - 评估是否充分回应题目要求",
                "requirements": {
                    "基本结构正确": "合理的分段和段落内容组成",
                    "回应所有核心要素": "对题目的双重维度回应",
                    "展开充分": "展开段的写作要求",
                    "充足字数": "至少250词"
                },
                "evaluation_points": [
                    "是否明确回应题目指令",
                    "观点是否清晰一致",
                    "论证是否充分展开",
                    "是否涵盖题目所有要求"
                ]
            },

            "coherence_cohesion": {
                "description": "连贯与衔接 - 评估文章的逻辑性和连接性",
                "coherence": "思想的逻辑连贯性",
                "cohesion": "语言的衔接手段",
                "requirements": [
                    "清晰的段落结构",
                    "恰当的逻辑连接词",
                    "段落间的逻辑关系",
                    "句子间的自然衔接"
                ],
                "logical_relationships": {
                    "因果关系": ["because", "since", "as a result", "therefore", "consequently"],
                    "对比关系": ["however", "while", "whereas", "in contrast", "on the other hand"],
                    "递进关系": ["furthermore", "moreover", "in addition", "additionally"],
                    "举例关系": ["for example", "for instance", "such as", "like"],
                    "总结关系": ["in conclusion", "to summarize", "overall", "in general"],
                    "让步关系": ["although", "despite", "even though", "nevertheless"],
                    "条件关系": ["if", "unless", "provided that", "as long as"],
                    "时间关系": ["meanwhile", "subsequently", "previously", "simultaneously"]
                }
            },

            "lexical_resource": {
                "description": "词汇资源 - 评估词汇的丰富性和准确性",
                "requirements": [
                    "词汇的丰富性和多样性",
                    "词汇使用的准确性",
                    "词汇的恰当性和地道性"
                ],
                "improvement_methods": {
                    "同义词替换": "使用不同词汇表达相同概念",
                    "词性转换": "名词、动词、形容词间的灵活转换",
                    "搭配使用": "使用地道的词汇搭配"
                }
            },

            "grammatical_range_accuracy": {
                "description": "语法广度与准确性 - 评估句型多样性和语法正确性",
                "requirements": {
                    "句型多样性": "使用不同类型和长度的句子",
                    "语法正确性": "避免语法错误",
                    "标点使用": "正确使用英文标点符号"
                },
                "sentence_variety": [
                    "简单句 (Simple sentences)",
                    "并列句 (Compound sentences)",
                    "复合句 (Complex sentences)",
                    "并列复合句 (Compound-complex sentences)"
                ]
            }
        }

        return scoring_knowledge

    def extract_writing_techniques_knowledge(self) -> Dict[str, Any]:
        """提取写作技巧知识"""

        techniques_knowledge = {
            "description": "IELTS Task 2写作技巧和方法",

            # 5步写作法
            "five_step_method": {
                "description": "从无到有构建大作文的5个步骤",
                "steps": [
                    "1. 审题 - 识别题型、关键词、指令要求",
                    "2. 立意 - 确定总观点和态度",
                    "3. 构思 - 构建分论点和论证思路",
                    "4. 写作 - 按结构完成各段落",
                    "5. 检查 - 检查语法、词汇、逻辑"
                ]
            },

            # 论证链条延长技巧
            "argument_chain_extension": {
                "description": "把论证链条写长的方法",
                "basic_logic": "因果链条：A导致B，B导致C，C导致D",
                "enhancement_logic": [
                    "添加具体细节",
                    "使用对比论证",
                    "引入例子说明",
                    "分析深层原因",
                    "探讨广泛影响"
                ],
                "sentence_building": "如何写出丰满的句子 - 添加修饰成分、从句、介词短语等"
            },

            # 例子写作技巧
            "example_writing": {
                "characteristics": [
                    "客观性 - 避免使用第一人称",
                    "普遍性 - 使用people, individuals等泛指"
                ],
                "writing_methods": {
                    "概括性例子": "For example, there is severe air pollution in every major city",
                    "对比性例子": "For example, an engine can only be designed by experts; conversely, individuals would struggle",
                    "具体性例子": "Some businesses, for instance, hire college interns for the summer"
                },
                "position_relationship": [
                    "例子在论述之后 - 先论证再举例",
                    "例子在论述之前 - 先举例再分析"
                ]
            },

            # 常见错误避免
            "common_mistakes": {
                "审题错误": [
                    "忽略关键限定词",
                    "误解题目指令",
                    "偏离题目重心"
                ],
                "结构错误": [
                    "段落划分不当",
                    "缺少必要段落",
                    "段落内容混乱"
                ],
                "论证错误": [
                    "论点与总观点不一致",
                    "论证不充分",
                    "逻辑关系混乱"
                ],
                "语言错误": [
                    "词汇使用不当",
                    "语法错误频繁",
                    "句式过于单一"
                ]
            }
        }

        return techniques_knowledge

    def save_knowledge_base(self):
        """保存所有提取的知识点"""

        # 1. 保存Task 2基础知识
        task2_knowledge = self.extract_task2_knowledge()
        with open(self.output_dir / "task2_basic_knowledge.json", 'w', encoding='utf-8') as f:
            json.dump(task2_knowledge, f, ensure_ascii=False, indent=2)

        # 2. 保存文章结构知识
        structure_knowledge = self.extract_essay_structure_knowledge()
        with open(self.output_dir / "essay_structure_knowledge.json", 'w', encoding='utf-8') as f:
            json.dump(structure_knowledge, f, ensure_ascii=False, indent=2)

        # 3. 保存分论点构建知识
        argument_knowledge = self.extract_argument_construction_knowledge()
        with open(self.output_dir / "argument_construction_knowledge.json", 'w', encoding='utf-8') as f:
            json.dump(argument_knowledge, f, ensure_ascii=False, indent=2)

        # 4. 保存评分标准知识
        scoring_knowledge = self.extract_scoring_criteria_knowledge()
        with open(self.output_dir / "scoring_criteria_knowledge.json", 'w', encoding='utf-8') as f:
            json.dump(scoring_knowledge, f, ensure_ascii=False, indent=2)

        # 5. 保存写作技巧知识
        techniques_knowledge = self.extract_writing_techniques_knowledge()
        with open(self.output_dir / "writing_techniques_knowledge.json", 'w', encoding='utf-8') as f:
            json.dump(techniques_knowledge, f, ensure_ascii=False, indent=2)

        print("✅ 讲义知识点提取完成！")
        print(f"📁 输出目录: {self.output_dir}")
        print("📄 生成文件:")
        print("   - task2_basic_knowledge.json")
        print("   - essay_structure_knowledge.json")
        print("   - argument_construction_knowledge.json")
        print("   - scoring_criteria_knowledge.json")
        print("   - writing_techniques_knowledge.json")

if __name__ == "__main__":
    cleaner = TeachingMaterialsCleaner()
    cleaner.save_knowledge_base()
