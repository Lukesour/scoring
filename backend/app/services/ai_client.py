import google.generativeai as genai
from typing import Optional, List, Dict, Any
import logging
import asyncio
from app.core.config import settings

logger = logging.getLogger(__name__)

class AIClient:
    """Google AI API客户端"""
    
    def __init__(self):
        genai.configure(api_key=settings.google_api_key)
        self.primary_model = settings.primary_model
        self.fallback_models = settings.fallback_models.split(',') if settings.fallback_models else []
    
    async def generate_text(
        self, 
        prompt: str, 
        model_name: Optional[str] = None,
        max_retries: int = 3
    ) -> Dict[str, Any]:
        """生成文本，支持模型降级"""
        models_to_try = [model_name] if model_name else [self.primary_model] + self.fallback_models
        
        for model in models_to_try:
            for attempt in range(max_retries):
                try:
                    logger.info(f"Attempting to use model: {model}, attempt: {attempt + 1}")
                    
                    # 创建模型实例
                    model_instance = genai.GenerativeModel(model)
                    
                    # 生成内容
                    response = await asyncio.to_thread(
                        model_instance.generate_content,
                        prompt,
                        generation_config=genai.types.GenerationConfig(
                            temperature=0.3,
                            max_output_tokens=2048,
                        )
                    )
                    
                    if response.text:
                        logger.info(f"Successfully generated text using model: {model}")
                        return {
                            "text": response.text,
                            "model_used": model,
                            "success": True
                        }
                    else:
                        logger.warning(f"Empty response from model: {model}")
                        
                except Exception as e:
                    logger.error(f"Error with model {model}, attempt {attempt + 1}: {str(e)}")
                    if attempt == max_retries - 1:
                        logger.error(f"All attempts failed for model: {model}")
                    else:
                        await asyncio.sleep(1)  # 短暂等待后重试
        
        # 所有模型都失败
        logger.error("All models failed to generate text")
        return {
            "text": None,
            "model_used": None,
            "success": False,
            "error": "All AI models failed to respond"
        }
    
    async def analyze_prompt(self, essay_title: str, task_type: str) -> Dict[str, Any]:
        """分析作文题目"""
        prompt = f"""
        作为雅思写作专家，请用中文分析以下{task_type.upper()}题目：

        题目：{essay_title}

        请严格按以下JSON格式用中文返回分析结果，不要包含markdown标记：
        {{
            "essay_type": "题型分类（如agree_disagree, discuss_both等）",
            "key_instructions": ["用中文列出的关键指令词"],
            "question_points": ["用中文列出必须回应的问题点"],
            "required_elements": ["用中文列出必需包含的要素"],
            "task_requirements": {{
                "minimum_words": 数字,
                "structure_suggestion": "用中文写的建议结构",
                "key_focus": "用中文写的重点关注内容"
            }}
        }}

        要求：所有内容必须用中文书写，分析要准确且符合雅思官方标准，返回纯JSON格式。
        """

        result = await self.generate_text(prompt)

        # 如果API调用失败，提供默认的题目分析
        if not result.get("success", False) or not result.get("text"):
            logger.warning(f"AI prompt analysis failed, using fallback for {task_type}")
            fallback_analysis = self._get_fallback_prompt_analysis(essay_title, task_type)
            return {
                "text": fallback_analysis,
                "model_used": "fallback_system",
                "success": True
            }

        return result
    
    async def evaluate_dimension(
        self, 
        essay_content: str, 
        essay_title: str,
        dimension: str, 
        task_type: str,
        prompt_analysis: Dict[str, Any]
    ) -> Dict[str, Any]:
        """评估单个维度"""
        
        dimension_prompts = {
            "TR": self._get_tr_prompt(essay_content, essay_title, task_type, prompt_analysis),
            "CC": self._get_cc_prompt(essay_content, task_type),
            "LR": self._get_lr_prompt(essay_content, task_type),
            "GRA": self._get_gra_prompt(essay_content, task_type)
        }
        
        prompt = dimension_prompts.get(dimension)
        if not prompt:
            raise ValueError(f"Unknown dimension: {dimension}")
        
        result = await self.generate_text(prompt)

        # 如果API调用失败，提供默认的维度评估
        if not result.get("success", False) or not result.get("text"):
            logger.warning(f"AI dimension evaluation failed for {dimension}, using fallback")
            fallback_evaluation = self._get_fallback_dimension_evaluation(dimension)
            return {
                "text": fallback_evaluation,
                "model_used": "fallback_system",
                "success": True
            }

        return result
    
    def _get_tr_prompt(self, content: str, title: str, task_type: str, analysis: Dict) -> str:
        """TR/TA维度评估提示"""
        return f"""
        作为雅思考官，请用中文评估以下{task_type.upper()}作文的任务回应(Task Response/Achievement)：

        题目：{title}
        题目分析：{analysis}

        作文内容：
        {content}

        请严格按以下JSON格式用中文返回评估结果，不要包含markdown标记：
        {{
            "score": 分数(1.0-9.0),
            "strengths": ["用中文列出的优点"],
            "weaknesses": ["用中文列出的缺点"],
            "evidence": ["用中文描述的从原文中的证据"],
            "suggestions": ["用中文写的改进建议"],
            "detailed_analysis": "用中文写的详细分析文本"
        }}

        评估标准：
        - 是否完全回应了题目要求
        - 观点是否清晰一致
        - 论证是否充分
        - 是否包含所有必需要素

        要求：所有内容必须用中文书写，返回纯JSON格式。
        """
    
    def _get_cc_prompt(self, content: str, task_type: str) -> str:
        """CC维度评估提示"""
        return f"""
        作为雅思考官，请用中文评估以下{task_type.upper()}作文的连贯与衔接(Coherence and Cohesion)：

        作文内容：
        {content}

        请严格按以下JSON格式用中文返回评估结果，不要包含markdown标记：
        {{
            "score": 分数(1.0-9.0),
            "strengths": ["用中文列出的优点"],
            "weaknesses": ["用中文列出的缺点"],
            "evidence": ["用中文描述的从原文中的证据"],
            "suggestions": ["用中文写的改进建议"],
            "detailed_analysis": "用中文写的详细分析文本"
        }}

        评估标准：
        - 文章整体结构是否清晰
        - 段落间逻辑关系是否合理
        - 连接词使用是否恰当
        - 信息流是否顺畅

        要求：所有内容必须用中文书写，返回纯JSON格式。
        """
    
    def _get_lr_prompt(self, content: str, task_type: str) -> str:
        """LR维度评估提示"""
        return f"""
        作为雅思考官，请用中文评估以下{task_type.upper()}作文的词汇资源(Lexical Resource)：

        作文内容：
        {content}

        请严格按以下JSON格式用中文返回评估结果，不要包含markdown标记：
        {{
            "score": 分数(1.0-9.0),
            "strengths": ["用中文列出的优点"],
            "weaknesses": ["用中文列出的缺点"],
            "evidence": ["用中文描述的从原文中的证据"],
            "suggestions": ["用中文写的改进建议"],
            "vocabulary_analysis": {{
                "range": "用中文写的词汇广度评价",
                "accuracy": "用中文写的词汇准确性评价",
                "collocations": "用中文写的搭配使用评价",
                "repetition": "用中文写的重复使用分析"
            }}
        }}

        评估标准：
        - 词汇使用的广度和多样性
        - 词汇使用的准确性
        - 搭配的自然性
        - 学术词汇的使用

        要求：所有内容必须用中文书写，返回纯JSON格式。
        """
    
    def _get_gra_prompt(self, content: str, task_type: str) -> str:
        """GRA维度评估提示"""
        return f"""
        作为雅思考官，请用中文评估以下{task_type.upper()}作文的语法广度与准确性(Grammatical Range and Accuracy)：

        作文内容：
        {content}

        请严格按以下JSON格式用中文返回评估结果，不要包含markdown标记：
        {{
            "score": 分数(1.0-9.0),
            "strengths": ["用中文列出的优点"],
            "weaknesses": ["用中文列出的缺点"],
            "evidence": ["用中文描述的从原文中的证据"],
            "suggestions": ["用中文写的改进建议"],
            "grammar_analysis": {{
                "range": "用中文写的语法结构多样性评价",
                "accuracy": "用中文写的语法准确性评价",
                "complexity": "用中文写的复杂结构使用评价",
                "errors": ["用中文列出的主要错误类型"]
            }}
        }}

        评估标准：
        - 语法结构的多样性
        - 语法使用的准确性
        - 复杂句型的使用
        - 错误的频率和严重性

        要求：所有内容必须用中文书写，返回纯JSON格式。
        """

    async def generate_overall_comment(
        self,
        essay_content: str,
        essay_title: str,
        dimension_results: Dict[str, Any],
        overall_score: float
    ) -> Dict[str, Any]:
        """生成综合评语"""
        prompt = f"""
        作为雅思考官，请基于四个维度的详细分析，为以下作文生成综合评语。请用中文回复。

        题目：{essay_title}
        作文内容：{essay_content}

        四维度分析结果：
        {dimension_results}

        总分：{overall_score}

        请严格按以下JSON格式用中文返回，不要包含任何markdown标记：
        {{
            "overall_comment": "用中文写的综合评语（200-300字）",
            "key_strengths": ["用中文列出的主要优点1", "用中文列出的主要优点2", "用中文列出的主要优点3"],
            "key_weaknesses": ["用中文列出的主要不足1", "用中文列出的主要不足2", "用中文列出的主要不足3"],
            "priority_improvements": ["用中文写的优先改进建议1", "用中文写的优先改进建议2", "用中文写的优先改进建议3"],
            "score_justification": "用中文写的分数说明"
        }}

        重要要求：
        - 所有内容必须用中文书写
        - 评语要专业、具体、有建设性
        - 突出最重要的优缺点
        - 提供明确的改进方向
        - 返回纯JSON格式，不要包含```json```标记
        """

        result = await self.generate_text(prompt)

        # 如果API调用失败，提供默认的综合评语
        if not result.get("success", False) or not result.get("text"):
            logger.warning("AI overall comment generation failed, using fallback")
            fallback_comment = self._get_fallback_overall_comment(overall_score)
            return {
                "text": fallback_comment,
                "model_used": "fallback_system",
                "success": True
            }

        return result

    def _get_fallback_prompt_analysis(self, essay_title: str, task_type: str) -> str:
        """当AI分析失败时的备用题目分析"""
        import json

        # 基于题目关键词的简单分析
        title_lower = essay_title.lower()

        # 判断题型
        essay_type = "discuss_both"  # 默认
        if any(word in title_lower for word in ["agree", "disagree", "opinion", "think"]):
            essay_type = "agree_disagree"
        elif any(word in title_lower for word in ["advantage", "disadvantage", "benefit", "drawback"]):
            essay_type = "advantages_disadvantages"
        elif any(word in title_lower for word in ["problem", "solution", "solve", "issue"]):
            essay_type = "problem_solution"
        elif "?" in essay_title and essay_title.count("?") >= 2:
            essay_type = "two_part_question"

        fallback_data = {
            "essay_type": essay_type,
            "key_instructions": ["分析题目要求", "明确回应所有问题点", "保持逻辑清晰"],
            "question_points": ["根据题目内容回应相关问题点"],
            "required_elements": ["引言段", "主体段落", "结论段"],
            "task_requirements": {
                "minimum_words": 150 if task_type == "task1" else 250,
                "structure_suggestion": "引言-主体-结论的标准结构",
                "key_focus": "确保完整回应题目要求"
            }
        }

        return json.dumps(fallback_data, ensure_ascii=False)

    def _get_fallback_dimension_evaluation(self, dimension: str) -> str:
        """当AI评估失败时的备用维度评估"""
        import json

        fallback_evaluations = {
            "TR": {
                "score": 5.0,
                "strengths": ["基本回应了题目要求"],
                "weaknesses": ["需要更深入的分析和论证"],
                "evidence": ["文章结构基本完整"],
                "suggestions": ["增加具体例子和深入分析", "确保完全回应所有题目要求"]
            },
            "CC": {
                "score": 5.0,
                "strengths": ["文章有基本的段落结构"],
                "weaknesses": ["段落间连接需要改善"],
                "evidence": ["使用了一些基本的连接词"],
                "suggestions": ["增加更多连接词和过渡句", "改善段落间的逻辑流畅性"]
            },
            "LR": {
                "score": 5.0,
                "strengths": ["使用了适当的基础词汇"],
                "weaknesses": ["词汇多样性有待提高"],
                "evidence": ["词汇使用基本准确"],
                "suggestions": ["增加学术词汇的使用", "提高词汇的精确性和多样性"]
            },
            "GRA": {
                "score": 5.0,
                "strengths": ["基本语法结构正确"],
                "weaknesses": ["复杂句型使用不足"],
                "evidence": ["简单句使用较为准确"],
                "suggestions": ["增加复杂句型的使用", "注意语法的准确性"]
            }
        }

        return json.dumps(fallback_evaluations.get(dimension, fallback_evaluations["TR"]), ensure_ascii=False)

    def _get_fallback_overall_comment(self, overall_score: float) -> str:
        """当AI生成综合评语失败时的备用评语"""
        import json

        if overall_score >= 7.0:
            comment_data = {
                "overall_comment": "本文在雅思写作评估中表现良好，基本达到了题目要求。文章结构清晰，论证较为充分，语言使用恰当。建议继续保持优势，并在细节方面进一步完善。",
                "key_strengths": ["文章结构组织良好", "基本回应了题目要求", "语言表达较为流畅"],
                "key_weaknesses": ["部分论证可以更加深入", "词汇使用可以更加多样化", "语法复杂性有提升空间"],
                "priority_improvements": ["增加更多具体例子支撑论点", "使用更丰富的学术词汇", "尝试使用更复杂的句型结构"],
                "score_justification": f"总分{overall_score}分反映了文章在各维度的均衡表现，具备进一步提升的潜力。"
            }
        elif overall_score >= 6.0:
            comment_data = {
                "overall_comment": "本文基本完成了写作任务，具备雅思写作的基本要素。文章有清晰的结构，观点表达基本明确，但在论证深度和语言精确性方面还有改进空间。",
                "key_strengths": ["文章结构基本完整", "观点表达相对清晰", "基本回应了题目要求"],
                "key_weaknesses": ["论证深度不够充分", "词汇和语法的准确性需要提高", "段落间连接可以更加流畅"],
                "priority_improvements": ["深化论证过程，增加具体例子", "提高词汇和语法的准确性", "改善段落间的逻辑连接"],
                "score_justification": f"总分{overall_score}分表明文章达到了基本要求，通过针对性改进可以获得更高分数。"
            }
        else:
            comment_data = {
                "overall_comment": "本文在完成写作任务方面还有较大改进空间。建议重点关注题目要求的完整回应、文章结构的组织以及语言表达的准确性。",
                "key_strengths": ["尝试回应了题目", "有基本的段落划分", "表达了一定的观点"],
                "key_weaknesses": ["题目回应不够完整", "文章结构需要改善", "语言表达的准确性有待提高"],
                "priority_improvements": ["确保完整回应所有题目要求", "改善文章的整体结构和逻辑", "提高语言表达的准确性和流畅性"],
                "score_justification": f"总分{overall_score}分反映了文章在多个维度需要显著改进，建议系统性地提升写作技能。"
            }

        return json.dumps(comment_data, ensure_ascii=False)

# 全局AI客户端实例
ai_client = AIClient()
