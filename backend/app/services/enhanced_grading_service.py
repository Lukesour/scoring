"""
增强的评分服务 - 基于结构化数据的智能评分系统
"""
import json
import time
import logging
import re
from typing import Dict, Any, List, Tuple
from pathlib import Path
from sqlalchemy.orm import Session
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from app.core.config import settings
from app.models.essay import Essay, GradingResult
from app.services.ai_client import ai_client
from app.services.grading_helpers import GradingHelpers
from app.services.scoring_criteria_enhancer import ScoringCriteriaEnhancer
from app.services.sample_reference_service import SampleReferenceService
from app.services.training_data_analyzer import TrainingDataAnalyzer
from app.services.vocabulary_grammar_analyzer import VocabularyGrammarAnalyzer
from app.services.structure_coherence_analyzer import StructureCoherenceAnalyzer

logger = logging.getLogger(__name__)

# 创建独立的数据库会话
engine = create_engine(settings.database_url)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

class EnhancedGradingService:
    """增强的评分服务 - 数据驱动的智能评分"""

    def __init__(self):
        self.dimensions = ["TR", "CC", "LR", "GRA"]

        # 数据目录路径
        self.data_dir = Path(__file__).parent.parent.parent.parent / "data"

        # 初始化评分标准增强器
        try:
            self.criteria_enhancer = ScoringCriteriaEnhancer()
            logger.info("Scoring criteria enhancer initialized successfully")
        except Exception as e:
            logger.error(f"Failed to initialize criteria enhancer: {str(e)}")
            self.criteria_enhancer = None

        # 初始化范文参考服务
        try:
            self.sample_reference = SampleReferenceService()
            logger.info("Sample reference service initialized successfully")
        except Exception as e:
            logger.error(f"Failed to initialize sample reference service: {str(e)}")
            self.sample_reference = None

        # 初始化训练数据分析器
        try:
            self.training_analyzer = TrainingDataAnalyzer()
            logger.info("Training data analyzer initialized successfully")
        except Exception as e:
            logger.error(f"Failed to initialize training data analyzer: {str(e)}")
            self.training_analyzer = None

        # 初始化词汇语法分析器
        try:
            self.vocab_grammar_analyzer = VocabularyGrammarAnalyzer()
            logger.info("Vocabulary grammar analyzer initialized successfully")
        except Exception as e:
            logger.error(f"Failed to initialize vocabulary grammar analyzer: {str(e)}")
            self.vocab_grammar_analyzer = None

        # 初始化结构连贯性分析器
        try:
            self.structure_analyzer = StructureCoherenceAnalyzer()
            logger.info("Structure coherence analyzer initialized successfully")
        except Exception as e:
            logger.error(f"Failed to initialize structure coherence analyzer: {str(e)}")
            self.structure_analyzer = None

        # 加载结构化数据
        self._load_reference_data()

    def _load_reference_data(self):
        """加载参考数据"""
        try:
            # 加载评分标准
            criteria_file = self.data_dir / "1. 核心评分标准数据" / "cleaned_ielts_scoring_criteria.json"
            with open(criteria_file, 'r', encoding='utf-8') as f:
                self.scoring_criteria = json.load(f)

            # 加载文章结构模板
            structures_file = self.data_dir / "3. 结构与逻辑分析资源" / "essay_structures.json"
            with open(structures_file, 'r', encoding='utf-8') as f:
                self.essay_structures = json.load(f)

            # 加载连接词数据
            cohesive_file = self.data_dir / "3. 结构与逻辑分析资源" / "cohesive_devices.json"
            with open(cohesive_file, 'r', encoding='utf-8') as f:
                self.cohesive_devices = json.load(f)

            # 加载主题词汇
            vocab_file = self.data_dir / "4. 词汇资源" / "topic_vocabulary.json"
            with open(vocab_file, 'r', encoding='utf-8') as f:
                self.topic_vocabulary = json.load(f)

            # 加载词汇升级建议
            upgrade_file = self.data_dir / "4. 词汇资源" / "upgrade_suggestions.json"
            with open(upgrade_file, 'r', encoding='utf-8') as f:
                self.upgrade_suggestions = json.load(f)

            # 加载常见错误数据库
            errors_file = self.data_dir / "5. 语法广度与准确性" / "common_errors_database.json"
            with open(errors_file, 'r', encoding='utf-8') as f:
                self.common_errors = json.load(f)

            # 加载复杂句型库
            complex_structures_file = self.data_dir / "5. 语法广度与准确性" / "complex_structures_library.json"
            with open(complex_structures_file, 'r', encoding='utf-8') as f:
                self.complex_structures = json.load(f)

            # 加载学术词汇表（AWL）
            self.awl_words = set()
            awl_file = self.data_dir / "4. 词汇资源" / "academic_word_list.json"
            if awl_file.exists():
                try:
                    with open(awl_file, 'r', encoding='utf-8') as f:
                        awl_data = json.load(f)
                        # 兼容不同结构
                        if isinstance(awl_data, dict) and "words" in awl_data:
                            for item in awl_data.get("words", []):
                                w = (item.get("word") or item.get("lemma") or "").strip().lower()
                                if w:
                                    self.awl_words.add(w)
                        elif isinstance(awl_data, list):
                            for w in awl_data:
                                if isinstance(w, str):
                                    self.awl_words.add(w.strip().lower())
                except Exception as e:
                    logger.warning(f"加载AWL失败：{e}")

            # 加载搭配与习语资源（用于LR增强）
            self.collocations = []
            collocations_file = self.data_dir / "4. 词汇资源" / "collocations_database.json"
            if collocations_file.exists():
                try:
                    with open(collocations_file, 'r', encoding='utf-8') as f:
                        self.collocations = json.load(f)
                except Exception as e:
                    logger.warning(f"加载collocations失败：{e}")

            self.idiomatic_expressions = []
            idioms_file = self.data_dir / "4. 词汇资源" / "idiomatic_expressions.json"
            if idioms_file.exists():
                try:
                    with open(idioms_file, 'r', encoding='utf-8') as f:
                        self.idiomatic_expressions = json.load(f)
                except Exception as e:
                    logger.warning(f"加载idiomatic_expressions失败：{e}")

            # 加载标点规则
            self.punctuation_rules = {}
            punctuation_file = self.data_dir / "5. 语法广度与准确性" / "punctuation_rules.json"
            if punctuation_file.exists():
                try:
                    with open(punctuation_file, 'r', encoding='utf-8') as f:
                        self.punctuation_rules = json.load(f)
                except Exception as e:
                    logger.warning(f"加载标点规则失败：{e}")

            # 加载讲义清洗产物（若存在）
            self.prompt_lexicon = {}
            self.instruction_types = []
            self.cc_linking = {}
            derived_dir = self.data_dir / "derived"
            try:
                lex_file = derived_dir / "prompt_lexicon.json"
                if lex_file.exists():
                    with open(lex_file, 'r', encoding='utf-8') as f:
                        self.prompt_lexicon = json.load(f)
                inst_file = derived_dir / "instruction_types.json"
                if inst_file.exists():
                    with open(inst_file, 'r', encoding='utf-8') as f:
                        d = json.load(f)
                        self.instruction_types = d.get("types", []) if isinstance(d, dict) else []
                cc_file = derived_dir / "cc_linking_categories.json"
                if cc_file.exists():
                    with open(cc_file, 'r', encoding='utf-8') as f:
                        self.cc_linking = json.load(f)
            except Exception as e:
                logger.warning(f"加载derived数据失败：{e}")

            logger.info("Reference data loaded successfully")

        except Exception as e:
            logger.error(f"Error loading reference data: {str(e)}")
            # 设置默认空数据
            self.scoring_criteria = {}
            self.essay_structures = {}
            self.cohesive_devices = {}
            self.topic_vocabulary = {}
            self.upgrade_suggestions = {}
            self.common_errors = {}
            self.complex_structures = {}
            self.awl_words = set()
            self.collocations = []
            self.idiomatic_expressions = []
            self.punctuation_rules = {}
            self.prompt_lexicon = {}
            self.instruction_types = []
            self.cc_linking = {}

    async def grade_essay_enhanced(self, essay_id: int) -> Dict[str, Any]:
        """增强的作文评分流程"""
        db = SessionLocal()
        try:
            # 获取作文
            essay = db.query(Essay).filter(Essay.id == essay_id).first()
            if not essay:
                raise ValueError(f"Essay {essay_id} not found")

            logger.info(f"Starting enhanced grading for essay {essay_id}")
            start_time = time.time()

            # 更新状态为处理中
            essay.grading_status = "processing"
            db.commit()

            # 第一步：智能题目解析
            logger.info("Step 1: Intelligent prompt analysis")
            prompt_analysis = await self._analyze_prompt_enhanced(essay)
            essay.prompt_analysis = prompt_analysis
            db.commit()

            # 第二步：预检查
            logger.info("Step 2: Pre-flight check")
            precheck_result = self._precheck_essay_enhanced(essay)

            # 第三步：量化指标计算
            logger.info("Step 3: Calculating quantitative metrics")
            quantitative_metrics = self._calculate_quantitative_metrics(essay)

            # 第四步：数据驱动的维度评估
            logger.info("Step 4: Data-driven dimension evaluation")
            dimension_results = await self._evaluate_dimensions_enhanced(
                essay, prompt_analysis, quantitative_metrics
            )

            # 第五步：智能分数计算
            logger.info("Step 5: Intelligent score calculation")
            scores = self._calculate_scores_enhanced(dimension_results, quantitative_metrics)

            # 第六步：生成综合评语
            logger.info("Step 6: Generating comprehensive feedback")
            overall_comment_result = await self._generate_comprehensive_feedback(
                essay, prompt_analysis, dimension_results, scores, quantitative_metrics
            )

            # 第七步：生成具体改进建议
            logger.info("Step 7: Generating specific improvement suggestions")
            suggestions = self._generate_specific_suggestions(
                essay, dimension_results, quantitative_metrics
            )

            # 第八步：范文参考分析
            logger.info("Step 8: Sample reference analysis")
            sample_analysis = self._analyze_with_reference_samples(essay, scores["overall_score"], prompt_analysis)

            # 第九步：训练数据模式分析
            logger.info("Step 9: Training data pattern analysis")
            pattern_analysis = self._analyze_with_training_patterns(essay, scores["overall_score"])

            # 计算处理时间
            processing_time = time.time() - start_time

            # 保存评分结果
            grading_result = GradingResult(
                essay_id=essay_id,
                tr_score=scores["tr_score"],
                cc_score=scores["cc_score"],
                lr_score=scores["lr_score"],
                gra_score=scores["gra_score"],
                overall_score=scores["overall_score"],
                tr_analysis=dimension_results.get("TR"),
                cc_analysis=dimension_results.get("CC"),
                lr_analysis=dimension_results.get("LR"),
                gra_analysis=dimension_results.get("GRA"),
                overall_comment=overall_comment_result.get("text"),
                improvement_suggestions=suggestions,
                model_used=overall_comment_result.get("model_used", "enhanced_system"),
                processing_time=processing_time
            )

            db.add(grading_result)

            # 更新作文状态
            essay.is_graded = True
            essay.grading_status = "completed"
            db.commit()

            logger.info(f"Enhanced grading completed for essay {essay_id} in {processing_time:.2f}s")

            return {
                "success": True,
                "essay_id": essay_id,
                "overall_score": scores["overall_score"],
                "processing_time": processing_time,
                "quantitative_metrics": quantitative_metrics,
                "sample_analysis": sample_analysis,
                "pattern_analysis": pattern_analysis
            }

        except Exception as e:
            logger.error(f"Enhanced grading failed for essay {essay_id}: {str(e)}")

            # 更新状态为失败
            essay.grading_status = "failed"
            db.commit()

            return {
                "success": False,
                "essay_id": essay_id,
                "error": str(e)
            }
        finally:
            db.close()

    def _analyze_with_reference_samples(self, essay: Essay, overall_score: float, prompt_analysis: Dict) -> Dict[str, Any]:
        """使用范文参考进行分析"""
        try:
            if not self.sample_reference:
                return {"error": "Sample reference service not available"}

            # 提取题目信息
            question_type = prompt_analysis.get("question_type", "")
            topic = prompt_analysis.get("topic", "")

            # 获取参考范文
            reference_samples = self.sample_reference.get_reference_samples(
                target_score=overall_score,
                question_type=question_type,
                topic=topic,
                limit=3
            )

            # 与参考范文进行对比
            comparison_result = self.sample_reference.compare_with_reference(
                essay.content, reference_samples
            )

            # 获取分数校准建议
            essay_features = {
                "word_count": len(essay.content.split()),
                "paragraph_count": len([p for p in essay.content.split('\n\n') if p.strip()])
            }
            calibration = self.sample_reference.get_score_calibration(essay_features)

            return {
                "reference_samples_count": len(reference_samples),
                "comparison": comparison_result,
                "score_calibration": calibration,
                "matched_criteria": {
                    "question_type": question_type,
                    "topic": topic
                }
            }

        except Exception as e:
            logger.error(f"Error in sample reference analysis: {str(e)}")
            return {"error": str(e)}

    def _analyze_with_training_patterns(self, essay: Essay, overall_score: float) -> Dict[str, Any]:
        """使用训练数据模式进行分析"""
        try:
            if not self.training_analyzer:
                return {"error": "Training data analyzer not available"}

            # 基于训练模式预测分数
            pattern_prediction = self.training_analyzer.predict_score_from_patterns(essay.content)

            # 获取改进建议
            target_score = max(overall_score + 0.5, 9.0)  # 目标提升0.5分
            improvement_suggestions = self.training_analyzer.get_improvement_suggestions_from_patterns(
                essay.content, target_score
            )

            # 分数校准
            predicted_score = pattern_prediction.get("predicted_score", overall_score)
            confidence = pattern_prediction.get("confidence", 0.5)

            # 如果预测分数与计算分数差异较大且置信度高，进行调整
            score_adjustment = 0
            if confidence > 0.7 and abs(predicted_score - overall_score) > 0.5:
                score_adjustment = (predicted_score - overall_score) * 0.3  # 30%权重调整

            return {
                "pattern_prediction": pattern_prediction,
                "improvement_suggestions": improvement_suggestions,
                "score_adjustment": score_adjustment,
                "confidence": confidence,
                "training_based_suggestions": improvement_suggestions
            }

        except Exception as e:
            logger.error(f"Error in training pattern analysis: {str(e)}")
            return {"error": str(e)}

    async def _analyze_prompt_enhanced(self, essay: Essay) -> Dict[str, Any]:
        """增强的题目解析"""
        try:
            # 基础AI分析
            ai_result = await ai_client.analyze_prompt(essay.title, essay.task_type)

            # 结合结构化数据进行增强分析
            enhanced_analysis = {
                "ai_analysis": ai_result,
                "question_type": self._identify_question_type(essay.title),
                "topic": self._identify_topic(essay.title),
                "key_instructions": self._extract_key_instructions(essay.title),
                "recommended_structure": self._get_recommended_structure(essay.title),
                "required_elements": self._get_required_elements(essay.title)
            }
            # 合并前端/提交时提供的图表分析（如果存在）
            try:
                if isinstance(essay.prompt_analysis, dict) and essay.prompt_analysis.get("chart_analysis"):
                    enhanced_analysis["chart_analysis"] = essay.prompt_analysis["chart_analysis"]
            except Exception:
                pass


            return enhanced_analysis

        except Exception as e:
            logger.error(f"Error in enhanced prompt analysis: {str(e)}")
            return {"error": str(e)}

    def _identify_question_type(self, prompt: str) -> str:
        """识别题目类型（优先使用 derived/instruction_types.json）"""
        prompt_lower = (prompt or "").lower()

        # 优先：derived 指南
        try:
            for item in self.instruction_types or []:
                anchors = (item.get("anchors") or []) if isinstance(item, dict) else []
                for a in anchors:
                    if isinstance(a, str) and a.lower() in prompt_lower:
                        disp = item.get("display") if isinstance(item, dict) else None
                        if isinstance(disp, str) and disp.strip():
                            return disp
                        t = item.get("type") if isinstance(item, dict) else None
                        if isinstance(t, str):
                            mapping = {
                                "agree_disagree": "Agree or Disagree",
                                "discuss_both": "Discuss Both Views",
                                "advantages_disadvantages": "Advantages and Disadvantages",
                                "problem_solution": "Problem and Solution",
                                "two_part_question": "Two-part Question",
                            }
                            return mapping.get(t, "Opinion")
        except Exception:
            pass

        # 回退：内置关键词（优化顺序，先检查双问题）
        # 1. 双问题检测 - 最优先
        if "?" in prompt and prompt.count("?") >= 2:
            return "Two-part Question"

        # 2. 特定模式检测
        if any(phrase in prompt_lower for phrase in ["agree or disagree", "to what extent"]):
            return "Agree or Disagree"
        if "discuss both" in prompt_lower:
            return "Discuss Both Views"
        if any(phrase in prompt_lower for phrase in ["advantages and disadvantages", "benefits and drawbacks"]):
            return "Advantages and Disadvantages"
        if any(phrase in prompt_lower for phrase in ["causes", "solutions", "problems"]):
            return "Problem and Solution"

        # 3. 检查是否包含"should"类型的观点问题
        if any(phrase in prompt_lower for phrase in ["should", "ought to", "is it better"]):
            return "Opinion"

        return "Opinion"

    def _identify_topic(self, prompt: str) -> str:
        """识别题目主题"""
        prompt_lower = prompt.lower()

        # 基于主题词汇库识别主题
        for topic, data in self.topic_vocabulary.items():
            if isinstance(data, dict) and "keywords" in data:
                keywords = data["keywords"]
                if any(keyword.lower() in prompt_lower for keyword in keywords):
                    return topic

        return "general"

    def _extract_key_instructions(self, prompt: str) -> List[str]:
        """提取关键指令（优先使用 derived/prompt_lexicon.json）"""
        instructions: List[str] = []
        prompt_text = prompt or ""
        prompt_lower = prompt_text.lower()

        # 1) 问句（直接作为指令片段）
        try:
            questions = re.findall(r'[^.!?]*\?', prompt_text)
            instructions.extend([q.strip() for q in questions if q.strip()])
        except Exception:
            pass

        # 2) 讲义词表中出现的锚点
        try:
            lex = self.prompt_lexicon if isinstance(self.prompt_lexicon, dict) else {}
            for category, terms in list(lex.items())[:20]:  # 安全限制
                if not isinstance(terms, list):
                    continue
                hit = 0
                for t in terms[:200]:  # 每类最多检查200项
                    if not isinstance(t, str):
                        continue
                    tl = t.lower().strip()
                    if tl and tl in prompt_lower:
                        instructions.append(t)
                        hit += 1
                    if hit >= 10:
                        break
        except Exception:
            pass

        # 3) 英文常见指令短语（回退）
        patterns = [
            r"discuss.*",
            r"explain.*",
            r"analyze.*",
            r"compare.*",
            r"evaluate.*",
            r"to what extent.*",
        ]
        for p in patterns:
            try:
                matches = re.findall(p, prompt_text, re.IGNORECASE)
                instructions.extend([m.strip() for m in matches if m.strip()])
            except Exception:
                continue

        # 去重保序
        seen = set()
        result = []
        for s in instructions:
            if s not in seen:
                seen.add(s)
                result.append(s)
        return result

    def _get_recommended_structure(self, prompt: str) -> Dict[str, Any]:
        """获取推荐的文章结构"""
        question_type = self._identify_question_type(prompt)

        # 从结构数据中查找匹配的结构
        if "essay_structures" in self.essay_structures:
            for structure_group in self.essay_structures["essay_structures"]:
                if structure_group.get("question_type") == question_type:
                    return structure_group.get("structures", [{}])[0]  # 返回第一个推荐结构

        return {}

    def _get_required_elements(self, prompt: str) -> List[str]:
        """获取必需的回应要素"""
        question_type = self._identify_question_type(prompt)

        elements = []
        if question_type == "Agree or Disagree":
            elements = ["clear_position", "supporting_arguments", "conclusion"]
        elif question_type == "Discuss Both Views":
            elements = ["view_a_discussion", "view_b_discussion", "personal_opinion"]
        elif question_type == "Advantages and Disadvantages":
            elements = ["advantages_analysis", "disadvantages_analysis", "balanced_conclusion"]
        elif question_type == "Problem and Solution":
            elements = ["problem_identification", "solution_proposal", "implementation_discussion"]
        elif question_type == "Two-part Question":
            # 双问题需要回答两个独立的问题
            elements = ["question_one_answer", "question_two_answer", "logical_connection"]
        elif question_type == "Opinion":
            elements = ["clear_position", "supporting_arguments", "conclusion"]

        return elements

    def _precheck_essay_enhanced(self, essay: Essay) -> Dict[str, Any]:
        """增强的预检查"""
        issues = []
        warnings = []

        # 基础检查
        min_words = 150 if essay.task_type == "task1" else 250
        if essay.word_count < min_words:
            issues.append(f"字数不足：{essay.word_count} < {min_words}")
        elif essay.word_count < min_words * 1.2:
            warnings.append(f"字数偏少：建议至少 {int(min_words * 1.2)} 词")

        # 段落结构检查
        paragraphs = [p.strip() for p in essay.content.split('\n\n') if p.strip()]
        if len(paragraphs) < 3:
            issues.append("段落数量不足，建议至少3段")
        elif len(paragraphs) < 4:
            warnings.append("建议使用4-5段结构以获得更好的组织效果")

        # 句子长度检查
        sentences = re.split(r'[.!?]+', essay.content)
        sentences = [s.strip() for s in sentences if s.strip()]
        avg_sentence_length = sum(len(s.split()) for s in sentences) / len(sentences) if sentences else 0

        if avg_sentence_length < 10:
            warnings.append("平均句长较短，建议使用更多复杂句式")
        elif avg_sentence_length > 25:
            warnings.append("平均句长过长，注意句子的清晰度")

        return {
            "passed": len(issues) == 0,
            "issues": issues,
            "warnings": warnings,
            "paragraph_count": len(paragraphs),
            "sentence_count": len(sentences),
            "avg_sentence_length": avg_sentence_length
        }

    def _calculate_quantitative_metrics(self, essay: Essay) -> Dict[str, Any]:
        """计算量化指标"""
        content = essay.content.lower()
        words = content.split()
        sentences = re.split(r'[.!?]+', essay.content)
        sentences = [s.strip() for s in sentences if s.strip()]
        paragraphs = [p.strip() for p in essay.content.split('\n\n') if p.strip()]

        metrics = {
            # 基础统计
            "word_count": len(words),
            "sentence_count": len(sentences),
            "paragraph_count": len(paragraphs),
            "avg_sentence_length": len(words) / len(sentences) if sentences else 0,
            "avg_paragraph_length": len(sentences) / len(paragraphs) if paragraphs else 0,

            # 词汇多样性
            "unique_words": len(set(words)),
            "lexical_diversity": len(set(words)) / len(words) if words else 0,

            # 连接词使用
            "cohesive_devices_count": self._count_cohesive_devices(content),
            "cohesive_devices_diversity": self._calculate_cohesive_diversity(content),

            # 主题词汇覆盖
            "topic_vocabulary_coverage": self._calculate_topic_coverage(content, essay.title),

            # 学术词汇使用
            "academic_vocabulary_ratio": self._calculate_academic_vocab_ratio(content),

            # 语法复杂度
            "complex_sentences_ratio": self._calculate_complex_sentences_ratio(essay.content),

            # 词汇升级潜力
            "upgrade_potential": self._calculate_upgrade_potential(content)
        }

        return metrics

    def _count_cohesive_devices(self, content: str) -> int:
        """统计连接词使用数量"""
        count = 0
        if "cohesive_devices" in self.cohesive_devices:
            for category, data in self.cohesive_devices["cohesive_devices"].items():
                if "devices" in data:
                    for device in data["devices"]:
                        phrase = device.get("phrase", "").lower()
                        count += content.count(phrase)
        return count

    def _calculate_cohesive_diversity(self, content: str) -> float:
        """计算连接词多样性"""
        used_devices = set()
        if "cohesive_devices" in self.cohesive_devices:
            for category, data in self.cohesive_devices["cohesive_devices"].items():
                if "devices" in data:
                    for device in data["devices"]:
                        phrase = device.get("phrase", "").lower()
                        if phrase in content:
                            used_devices.add(phrase)

        total_devices = 0
        if "cohesive_devices" in self.cohesive_devices:
            for category, data in self.cohesive_devices["cohesive_devices"].items():
                if "devices" in data:
                    total_devices += len(data["devices"])

        return len(used_devices) / total_devices if total_devices > 0 else 0

    def _calculate_topic_coverage(self, content: str, prompt: str) -> float:
        """计算主题词汇覆盖度"""
        topic = self._identify_topic(prompt)

        if topic in self.topic_vocabulary:
            topic_data = self.topic_vocabulary[topic]
            if isinstance(topic_data, dict) and "keywords" in topic_data:
                keywords = topic_data["keywords"]
                used_keywords = sum(1 for keyword in keywords if keyword.lower() in content)
                return used_keywords / len(keywords) if keywords else 0

        return 0

    def _calculate_academic_vocab_ratio(self, content: str) -> float:
        """计算学术词汇比例"""
        words = [w.strip(".,;:!?()[]\"'").lower() for w in content.split()]
        total = len(words)
        if total == 0:
            return 0.0

        # 优先使用已加载的AWL词表
        if hasattr(self, 'awl_words') and self.awl_words:
            academic_count = sum(1 for w in words if w in self.awl_words)
        else:
            # 兜底：使用一小组常见学术词
            fallback = {
                "significant", "substantial", "considerable", "furthermore", "moreover",
                "consequently", "therefore", "nevertheless", "demonstrate", "indicate",
                "establish", "constitute", "facilitate", "implement", "comprehensive"
            }
            academic_count = sum(1 for w in words if w in fallback)
        return academic_count / total

    def _calculate_complex_sentences_ratio(self, content: str) -> float:
        """计算复杂句比例"""
        sentences = re.split(r'[.!?]+', content)
        sentences = [s.strip() for s in sentences if s.strip()]

        complex_indicators = [
            "which", "that", "who", "whom", "whose", "where", "when", "why",
            "although", "though", "while", "whereas", "because", "since", "as",
            "if", "unless", "provided", "given that", "despite", "in spite of"
        ]

        complex_count = 0
        for sentence in sentences:
            sentence_lower = sentence.lower()
            if any(indicator in sentence_lower for indicator in complex_indicators):
                complex_count += 1

        return complex_count / len(sentences) if sentences else 0

    def _calculate_upgrade_potential(self, content: str) -> Dict[str, int]:
        """计算词汇升级潜力"""
        upgrade_counts = {}

        for basic_word, data in self.upgrade_suggestions.items():
            if basic_word in content:
                upgrade_counts[basic_word] = content.count(basic_word)

        return upgrade_counts

    def _check_punctuation(self, content: str) -> Dict[str, Any]:
        """依据常见规则与数据，检查标点使用问题。"""
        text = content
        findings: List[str] = []
        issue_count = 0

        # 1) 逗号/分号/冒号后缺少空格
        missing_space_after = re.findall(r"[,;:](?!\s)\S", text)
        if missing_space_after:
            issue_count += len(missing_space_after)
            findings.append("逗号/分号/冒号后建议保留空格")

        # 2) 标点前多余空格
        extra_space_before = re.findall(r"\s+[,;:.!?]", text)
        if extra_space_before:
            issue_count += len(extra_space_before)
            findings.append("标点前存在多余空格")

        # 3) 重复标点如 '!!'、'??'、'..'
        repeated_punct = re.findall(r"([!?.,])\1{1,}", text)
        if repeated_punct:
            issue_count += len(repeated_punct)
            findings.append("重复标点使用")

        # 4) 括号配对与空格
        unbalanced_paren = (text.count("(") != text.count(")"))
        if unbalanced_paren:
            issue_count += 1
            findings.append("括号可能未正确配对")

        # 5) 来自数据文件的自定义规则（如果存在）
        try:
            rules = self.punctuation_rules or {}
            regexes = rules.get("regex_checks", []) if isinstance(rules, dict) else []
            for r in regexes[:10]:  # 安全限制
                pattern = r.get("pattern") if isinstance(r, dict) else None
                message = r.get("message") if isinstance(r, dict) else "标点规则建议"
                if pattern:
                    matches = re.findall(pattern, text)
                    if matches:
                        issue_count += len(matches)
                        findings.append(message)
        except Exception:
            pass

        return {
            "issues": issue_count,
            "suggestions": list(set(findings))
        }


    def _check_punctuation_detailed(self, content: str) -> Dict[str, Any]:
        """在 _check_punctuation 基础上，返回可高亮的精细定位。
        返回：{
            issues: int,
            suggestions: List[str],
            occurrences: List[{category, start, end, sentence_index, message}]
        }
        """
        text = content or ""
        out = self._check_punctuation(text)
        occurrences: List[Dict[str, Any]] = []
        bounds = self._sentence_boundaries(text)

        def sent_idx(pos: int) -> int:
            for i, b in enumerate(bounds):
                if b.get("start", 0) <= pos < b.get("end", 0):
                    return i
            return max(0, len(bounds) - 1)

        # 1) 逗号/分号/冒号后缺少空格
        try:
            for m in re.finditer(r"[,;:](?!\s)\S", text):
                s, e = m.start(), m.end()
                occurrences.append({
                    "category": "missing_space_after_punct",
                    "start": s,
                    "end": e,
                    "sentence_index": sent_idx(s),
                    "message": "标点后建议加空格"
                })
        except Exception:
            pass

        # 2) 标点前多余空格
        try:
            for m in re.finditer(r"\s+[,;:.!?]", text):
                s, e = m.start(), m.end()
                occurrences.append({
                    "category": "extra_space_before_punct",
                    "start": s,
                    "end": e,
                    "sentence_index": sent_idx(s),
                    "message": "标点前不应有空格"
                })
        except Exception:
            pass

        # 3) 重复标点
        try:
            for m in re.finditer(r"([!?.,])\1{1,}", text):
                s, e = m.start(), m.end()
                occurrences.append({
                    "category": "repeated_punctuation",
                    "start": s,
                    "end": e,
                    "sentence_index": sent_idx(s),
                    "message": "避免重复标点"
                })
        except Exception:
            pass

        # 4) 自定义规则（regex_checks）
        try:
            rules = self.punctuation_rules or {}
            for r in (rules.get("regex_checks", []) if isinstance(rules, dict) else [])[:10]:
                pattern = r.get("pattern") if isinstance(r, dict) else None
                message = r.get("message") if isinstance(r, dict) else "标点规则建议"
                if pattern:
                    for m in re.finditer(pattern, text):
                        s, e = m.start(), m.end()
                        occurrences.append({
                            "category": "custom_rule",
                            "start": s,
                            "end": e,
                            "sentence_index": sent_idx(s),
                            "message": message
                        })
        except Exception:
            pass

        out["occurrences"] = occurrences
        out["issues"] = max(out.get("issues", 0), len(occurrences))
        return out


    def _sentence_boundaries(self, text: str) -> List[Dict[str, int]]:
        """将文本按句子切分，返回每句的起止下标。简单英文句号/问号/感叹号分句。"""
        bounds: List[Dict[str, int]] = []
        if not text:
            return bounds
        start = 0
        i = 0
        n = len(text)
        while i < n:
            ch = text[i]
            if ch in ".!?":
                end = i + 1
                # 向前修剪前导空白
                while start < end and text[start].isspace():
                    start += 1
                # 向后扩展吞掉连续终止符
                j = end
                while j < n and text[j] in ".!?":
                    j += 1
                bounds.append({"start": start, "end": j})
                start = j
                i = j
                continue
            i += 1
        if start < n:
            while start < n and text[start].isspace():
                start += 1
            if start < n:
                bounds.append({"start": start, "end": n})
        return bounds

    def _find_spans(self, text: str, phrases: List[str], max_hits: int = 50) -> List[Dict[str, int | str]]:
        """在文本中查找短语位置并返回span及句序号。大小写不敏感。"""
        results: List[Dict[str, int | str]] = []
        if not text or not phrases:
            return results
        tl = text.lower()
        bounds = self._sentence_boundaries(text)
        for p in phrases[:200]:
            if not isinstance(p, str):
                continue
            q = p.strip()
            if not q:
                continue
            ql = q.lower()
            start = 0
            while True:
                idx = tl.find(ql, start)
                if idx == -1:
                    break
                end = idx + len(ql)
                # 计算句序号
                sent_idx = 0
                for bi, b in enumerate(bounds):
                    if b["start"] <= idx < b["end"]:
                        sent_idx = bi
                        break
                results.append({"text": q, "start": idx, "end": end, "sentence_index": sent_idx})
                start = end
                if len(results) >= max_hits:
                    return results
        return results

    def _check_grammar_syntax_detailed(self, content: str) -> Dict[str, Any]:
        """
        轻量级句法错误定位（启发式）：
        - 主谓一致（常见模板）
        - 时态连贯性提示（时间状语 vs 现在完成/一般过去）
        - 从句/连接词结构冗余（because...so / although...but）
        - 常见be + agree等搭配误用
        返回：{ issues:int, occurrences:[{category,start,end,sentence_index,message,suggestion}] }
        """
        text = content or ""
        bounds = self._sentence_boundaries(text)

        def sent_idx(pos: int) -> int:
            for i, b in enumerate(bounds):
                if b.get("start", 0) <= pos < b.get("end", 0):
                    return i
            return max(0, len(bounds) - 1)

        occurrences: List[Dict[str, Any]] = []

        # 1) 主谓一致（文本级别的常见固定模式）
        sv_patterns = [
            (r"\b(people|children|police|data|media)\s+is\b", "主谓一致：复数主语应使用 are"),
            (r"\b(each|every)\s+of\s+[^\s]+\s+are\b", "主谓一致：each/every of ... 应用 is"),
            (r"\ba\s+number\s+of\s+[^\s]+\s+is\b", "主谓一致：a number of ... 通常接 are"),
            (r"\bthe\s+number\s+of\s+[^\s]+\s+are\b", "主谓一致：the number of ... 通常接 is"),
            (r"\bthere\s+is\s+[A-Za-z]+s\b", "主谓一致：复数名词前建议用 there are"),
            (r"\bone\s+of\s+the\s+[^\s]+s\s+are\b", "主谓一致：one of the ... 应接 is"),
            (r"\b(neither|either)\s+of\s+[^\s]+s\s+are\b", "主谓一致：either/neither of ... 通常接 is"),
        ]
        for pat, msg in sv_patterns:
            try:
                for m in re.finditer(pat, text, flags=re.IGNORECASE):
                    s, e = m.start(), m.end()
                    occurrences.append({
                        "category": "sv_agreement",
                        "start": s, "end": e,
                        "sentence_index": sent_idx(s),
                        "message": msg,
                        "suggestion": "调整谓语形式与主语一致",
                    })
            except Exception:
                pass

        # 2) 句内结构冗余与从句连接词误用（逐句检测）
        for b in bounds:
            try:
                seg_start = b.get("start", 0); seg_end = b.get("end", 0)
                seg = text[seg_start:seg_end]
                lower = seg.lower()
                # although ... but
                m = re.search(r"\balthough\b.*\bbut\b", lower)
                if m:
                    s = seg_start + m.start(); e = seg_start + m.end()
                    occurrences.append({
                        "category": "conjunction_redundancy",
                        "start": s, "end": e,
                        "sentence_index": sent_idx(s),
                        "message": "Although 与 but 不应同时使用",
                        "suggestion": "改为 Although ..., ... / 或 ... but ...",
                    })
                # because ... so
                m = re.search(r"\bbecause\b.*\bso\b", lower)
                if m:
                    s = seg_start + m.start(); e = seg_start + m.end()
                    occurrences.append({
                        "category": "conjunction_redundancy",
                        "start": s, "end": e,
                        "sentence_index": sent_idx(s),
                        "message": "Because 与 so 冗余",
                        "suggestion": "用 Because 引导原因从句或用 so 连接结果，但不二者同现",
                    })
                # be + agree
                for m2 in re.finditer(r"\b(am|are|is)\s+agree\b", lower):
                    s = seg_start + m2.start(); e = seg_start + m2.end()
                    occurrences.append({
                        "category": "collocation_grammar",
                        "start": s, "end": e,
                        "sentence_index": sent_idx(s),
                        "message": "系动词 + agree 搭配不当",
                        "suggestion": "改为 I agree / We agree 等，不加 be",
                    })
                # 时间状语与时态冲突：含明确过去时间且出现 has/have
                if re.search(r"\b(yesterday|last\s+(year|month|week)|\d+\s+days\s+ago|in\s+\d{4})\b", lower):
                    if re.search(r"\b(has|have)\b", lower):
                        occurrences.append({
                            "category": "tense_consistency",
                            "start": seg_start, "end": seg_end,
                            "sentence_index": sent_idx(seg_start),
                            "message": "包含明确过去时间且使用现在完成时",
                            "suggestion": "考虑统一为一般过去时（did/was/were + V-ed）",
                        })
                # both ... but（误用，建议 both ... and ...）
                if re.search(r"\bboth\b.*\bbut\b", lower):
                    m3 = re.search(r"\bboth\b.*\bbut\b", lower)
                    s = seg_start + m3.start(); e = seg_start + m3.end()
                    occurrences.append({
                        "category": "correlative_conjunction",
                        "start": s, "end": e,
                        "sentence_index": sent_idx(s),
                        "message": "both ... 不能与 but 连用",
                        "suggestion": "用 both ... and ... 或移除 both",
                    })
                # either ... and（误用，应为 either ... or ...）
                if re.search(r"\beither\b.*\band\b", lower):
                    m4 = re.search(r"\beither\b.*\band\b", lower)
                    s = seg_start + m4.start(); e = seg_start + m4.end()
                    occurrences.append({
                        "category": "correlative_conjunction",
                        "start": s, "end": e,
                        "sentence_index": sent_idx(s),
                        "message": "either ... and 误用",
                        "suggestion": "用 either ... or ...",
                    })
                # neither ... or（误用，应为 neither ... nor ...）
                if re.search(r"\bneither\b.*\bor\b", lower):
                    m5 = re.search(r"\bneither\b.*\bor\b", lower)
                    s = seg_start + m5.start(); e = seg_start + m5.end()
                    occurrences.append({
                        "category": "correlative_conjunction",
                        "start": s, "end": e,
                        "sentence_index": sent_idx(s),
                        "message": "neither ... or 误用",
                        "suggestion": "用 neither ... nor ...",
                    })
            except Exception:
                pass

        # 3) since/for 与现在完成时（若句内未出现 has/have，提示使用）
        try:
            for m in re.finditer(r"\bsince\b|\bfor\s+\d+\s+(years|months|weeks|days)\b", text, flags=re.IGNORECASE):
                s, e = m.start(), m.end()
                b = bounds[sent_idx(s)] if bounds else {"start": 0, "end": len(text)}
                segment = text[b.get("start", 0): b.get("end", 0)].lower()
                if not ("has " in segment or "have " in segment):
                    occurrences.append({
                        "category": "tense_recommendation",
                        "start": s, "end": e,
                        "sentence_index": sent_idx(s),
                        "message": "含 since/for 持续时间，建议使用现在完成时（has/have + Vpp）",
                        "suggestion": "考虑使用 has/have + 过去分词",
                    })
        except Exception:
            pass

        # 4) 全文级别的常见错误匹配（不可数名词错误复数、被动态趋势动词、关系代词）
        try:
            # 不可数名词错误复数
            for m in re.finditer(r"\b(advices|informations|equipments|furnitures|evidences)\b", text, flags=re.IGNORECASE):
                s, e = m.start(), m.end()
                occurrences.append({
                    "category": "uncountable_plural",
                    "start": s, "end": e,
                    "sentence_index": sent_idx(s),
                    "message": "不可数名词不应使用复数形式",
                    "suggestion": "改为不可数名词单数形式，或使用量词短语（a piece of...）",
                })
            # 趋势动词被动态误用：was increased/decreased by
            for m in re.finditer(r"\b(?:was|were|is|are|been|be)\s+(?:increased|decreased)\s+by\b", text, flags=re.IGNORECASE):
                s, e = m.start(), m.end()
                occurrences.append({
                    "category": "passive_misuse_trend",
                    "start": s, "end": e,
                    "sentence_index": sent_idx(s),
                    "message": "趋势动词通常不与被动搭配（was increased by...）",
                    "suggestion": "用主动表述：X increased by ... / decreased by ...",
                })
            # 关系代词误用：people which -> who/that
            for m in re.finditer(r"\b(people|person|students|teachers|workers)\s+which\b", text, flags=re.IGNORECASE):
                s, e = m.start(), m.end()
                occurrences.append({
                    "category": "relative_pronoun",
                    "start": s, "end": e,
                    "sentence_index": sent_idx(s),
                    "message": "指人的先行词应使用 who/that 而非 which",
                    "suggestion": "改为 who/that",
                })
        except Exception:
            pass

        return {"issues": len(occurrences), "occurrences": occurrences}



    async def _evaluate_dimensions_enhanced(self, essay: Essay, prompt_analysis: Dict,
                                          quantitative_metrics: Dict) -> Dict[str, Any]:
        """增强的维度评估"""
        results = {}

        for dimension in self.dimensions:
            try:
                logger.info(f"Evaluating dimension: {dimension}")

                # 获取该维度的评分标准
                criteria = self._get_dimension_criteria(dimension, essay.task_type)

                # 基于规则的初步评估
                rule_based_score = self._evaluate_dimension_rule_based(
                    dimension, essay, prompt_analysis, quantitative_metrics, criteria
                )

                # AI辅助评估
                ai_result = await ai_client.evaluate_dimension(
                    essay.content,
                    essay.title,
                    dimension,
                    essay.task_type,
                    prompt_analysis
                )

                # 综合评估结果
                combined_result = self._combine_evaluation_results(
                    dimension, rule_based_score, ai_result, quantitative_metrics
                )

                results[dimension] = combined_result

            except Exception as e:
                logger.error(f"Error evaluating dimension {dimension}: {str(e)}")
                results[dimension] = {"error": str(e), "score": 5.0}

        return results

    def _get_dimension_criteria(self, dimension: str, task_type: str) -> Dict[str, Any]:
        """获取增强的维度评分标准"""
        # 基础标准
        base_criteria = {}
        if task_type in self.scoring_criteria and dimension in self.scoring_criteria[task_type]:
            base_criteria = self.scoring_criteria[task_type][dimension]

        # 使用评分标准增强器获取增强标准
        if self.criteria_enhancer:
            try:
                enhanced_criteria = self.criteria_enhancer.get_enhanced_criteria(dimension, task_type)
                return enhanced_criteria
            except Exception as e:
                logger.warning(f"Failed to get enhanced criteria: {str(e)}")

        return base_criteria

    def _evaluate_dimension_rule_based(self, dimension: str, essay: Essay,
                                     prompt_analysis: Dict, quantitative_metrics: Dict,
                                     criteria: Dict) -> Dict[str, Any]:
        """基于规则的维度评估"""

        if dimension == "TR":  # Task Response
            return self._evaluate_tr_rule_based(essay, prompt_analysis, quantitative_metrics, criteria)
        elif dimension == "CC":  # Coherence and Cohesion
            return self._evaluate_cc_rule_based(essay, quantitative_metrics, criteria)
        elif dimension == "LR":  # Lexical Resource
            return self._evaluate_lr_rule_based(essay, quantitative_metrics, criteria)
        elif dimension == "GRA":  # Grammatical Range and Accuracy
            return self._evaluate_gra_rule_based(essay, quantitative_metrics, criteria)
        else:
            return {"score": 5.0, "evidence": [], "suggestions": []}

    def _evaluate_tr_rule_based(self, essay: Essay, prompt_analysis: Dict,
                               quantitative_metrics: Dict, criteria: Dict) -> Dict[str, Any]:
        """基于规则评估TR维度"""
        score_indicators = []
        evidence = []
        suggestions = []

        # 检查是否回应了所有要求
        required_elements = prompt_analysis.get("required_elements", [])
        content_lower = essay.content.lower()

        elements_addressed = 0
        for element in required_elements:
            if GradingHelpers.check_element_addressed(element, content_lower, prompt_analysis):
                elements_addressed += 1
                evidence.append(f"回应了要求：{element}")
            else:
                suggestions.append(f"需要更好地回应：{element}")

        # 计算回应完整度分数
        if required_elements:
            response_completeness = elements_addressed / len(required_elements)
            if response_completeness >= 0.9:
                score_indicators.append(8.0)
            elif response_completeness >= 0.7:
                score_indicators.append(7.0)
            elif response_completeness >= 0.5:
                score_indicators.append(6.0)
            else:
                score_indicators.append(5.0)

        # 检查立场一致性（对于观点类题目）
        question_type = prompt_analysis.get("question_type", "")
        if "Agree" in question_type or "Opinion" in question_type:
            position_consistency = GradingHelpers.check_position_consistency(essay.content)
            if position_consistency:
                evidence.append("立场一致且明确")
                score_indicators.append(7.5)
            else:
                suggestions.append("需要保持立场的一致性")
                score_indicators.append(6.0)

        # 检查论证深度
        argument_depth = GradingHelpers.assess_argument_depth(essay.content)
        if argument_depth >= 0.8:
            evidence.append("论证深入且有说服力")
            score_indicators.append(8.5)
        elif argument_depth >= 0.6:
            evidence.append("论证较为充分")
            score_indicators.append(7.5)
        elif argument_depth >= 0.4:
            evidence.append("论证基本充分")
            score_indicators.append(6.5)
        else:
            suggestions.append("需要更深入的论证和例证")
            score_indicators.append(5.5)

        # Task1 特有：若存在图表分析结果，则检查要点覆盖与趋势表达（可证据化）
        highlights: List[Dict[str, int | str]] = []
        if getattr(essay, "task_type", "").lower() == "task1":
            chart = {}
            try:
                chart = prompt_analysis.get("chart_analysis") or {}
            except Exception:
                chart = {}
            # 关键特征与趋势词
            feature_terms: List[str] = []
            for key in ("key_features", "trends"):
                vals = chart.get(key)
                if isinstance(vals, list):
                    feature_terms.extend([v for v in vals if isinstance(v, str)])
            # 覆盖检测
            covered = [t for t in feature_terms if isinstance(t, str) and t.strip() and t.lower() in content_lower]
            if covered:
                evidence.append(f"覆盖了图表要点：{min(3, len(covered))}处")
                score_indicators.append(7.0)
                highlights = self._find_spans(essay.content, covered[:10])
                # 标注来源与类别，便于前端按来源呈现
                for h in highlights:
                    if isinstance(h, dict):
                        h.setdefault("source", "chart")
                        h.setdefault("category", "chart_feature")
            else:
                suggestions.append("建议覆盖至少2-3个图表关键特征/趋势，并进行比较")
                score_indicators.append(6.0)
            # 动/静态与时态/趋势词提示（轻量校验）
            temporal = chart.get("temporal_dimension")
            change_markers = ["increase", "decrease", "rise", "fall", "grow", "decline", "from", "to", "by", "over"]
            if temporal == "dynamic":
                if not any(m in content_lower for m in change_markers):
                    suggestions.append("图表呈时间变化，建议使用趋势动词并描述变化幅度（如 increase/decrease, from...to..., by...）")
            # 静态图建议比较词
            if temporal == "static":
                comp_markers = ["higher", "lower", "the most", "the least", "compared", "than"]
                if not any(m in content_lower for m in comp_markers):
                    suggestions.append("静态对比图建议使用比较表达（higher/lower, the most/least, compared to, than 等）")

        # 计算最终分数
        final_score = sum(score_indicators) / len(score_indicators) if score_indicators else 5.0
        final_score = round(final_score * 2) / 2  # 四舍五入到0.5

        # 使用高质量样本进行评分校准
        if self.criteria_enhancer:
            try:
                essay_features = {
                    "word_count": quantitative_metrics.get("word_count", 0),
                    "paragraph_count": quantitative_metrics.get("paragraph_count", 0),
                    "response_completeness": response_completeness if required_elements else 1.0,
                    "argument_depth": argument_depth
                }
                predicted_range = self.criteria_enhancer.predict_score_range(essay_features)

                # 如果预测分数与计算分数差异较大，进行调整
                if abs(final_score - predicted_range[0]) > 1.0:
                    adjusted_score = (final_score + predicted_range[0]) / 2
                    final_score = round(adjusted_score * 2) / 2
                    evidence.append(f"基于样本数据校准评分 (预测范围: {predicted_range[0]}-{predicted_range[1]})")

            except Exception as e:
                logger.warning(f"Failed to use sample-based calibration: {str(e)}")

        return {
            "score": final_score,
            "evidence": evidence,
            "suggestions": suggestions,
            "response_completeness": response_completeness if required_elements else 1.0,
            "argument_depth": argument_depth,
            "highlights": highlights
        }

    def _evaluate_cc_rule_based(self, essay: Essay, quantitative_metrics: Dict,
                               criteria: Dict) -> Dict[str, Any]:
        """基于增强结构分析器评估CC维度"""
        try:
            if self.structure_analyzer:
                # 使用新的结构连贯性分析器
                cc_analysis = self.structure_analyzer.analyze_coherence_cohesion(essay.content, essay.task_type)

                return {
                    "score": cc_analysis.get("final_score", 6.0),
                    "evidence": cc_analysis.get("evidence", []),
                    "suggestions": cc_analysis.get("suggestions", []),
                    "detailed_analysis": {
                        "structure_score": cc_analysis.get("structure_score", 6.0),
                        "cohesion_score": cc_analysis.get("cohesion_score", 6.0),
                        "coherence_score": cc_analysis.get("coherence_score", 6.0),
                        "structure_analysis": cc_analysis.get("structure_analysis", {}),
                        "cohesive_devices_analysis": cc_analysis.get("cohesive_devices_analysis", {}),
                        "logical_flow_analysis": cc_analysis.get("logical_flow_analysis", {})
                    }
                }
        except Exception as e:
            logger.error(f"Error in enhanced CC evaluation: {str(e)}")

        # 回退到原有方法
        from app.services.grading_helpers import GradingHelpers
        score_indicators = []
        evidence = []
        suggestions = []

        # 段落结构评估
        paragraph_count = quantitative_metrics.get("paragraph_count", 0)
        if paragraph_count >= 4:
            evidence.append("段落结构清晰")
            score_indicators.append(7.5)
        elif paragraph_count >= 3:
            evidence.append("基本段落结构合理")
            score_indicators.append(6.5)
        else:
            suggestions.append("建议使用更清晰的段落结构")
            score_indicators.append(5.5)

        # 连接词使用评估
        cohesive_count = quantitative_metrics.get("cohesive_devices_count", 0)
        cohesive_diversity = quantitative_metrics.get("cohesive_devices_diversity", 0)

        if cohesive_diversity >= 0.3 and cohesive_count >= 5:
            evidence.append("连接词使用多样且恰当")
            score_indicators.append(8.0)
        elif cohesive_diversity >= 0.2 and cohesive_count >= 3:
            evidence.append("连接词使用较好")
            score_indicators.append(7.0)
        elif cohesive_count >= 2:
            evidence.append("有使用连接词")
            score_indicators.append(6.0)
            suggestions.append("建议增加连接词的多样性")
        else:
            suggestions.append("需要使用更多连接词来提高连贯性")
            score_indicators.append(5.0)

        # 逻辑流畅度评估
        logical_flow = GradingHelpers.assess_logical_flow(essay.content)
        if logical_flow >= 0.8:
            evidence.append("逻辑发展清晰流畅")
            score_indicators.append(8.0)
        elif logical_flow >= 0.6:
            evidence.append("逻辑发展较为清晰")
            score_indicators.append(7.0)
        else:
            suggestions.append("需要改善段落间的逻辑连接")
            score_indicators.append(6.0)

        final_score = sum(score_indicators) / len(score_indicators) if score_indicators else 5.0
        final_score = round(final_score * 2) / 2

        #
        #
        #
        #
        #
        #
        #
        #
        # 生成可高亮的连接词span
        content_lower = essay.content.lower()
        phrases: List[str] = []
        try:
            if isinstance(self.cohesive_devices, dict) and "cohesive_devices" in self.cohesive_devices:
                for _, data in self.cohesive_devices["cohesive_devices"].items():
                    for device in data.get("devices", [])[:200]:
                        ph = device.get("phrase", "") if isinstance(device, dict) else ""
                        if isinstance(ph, str) and ph:
                            phrases.append(ph)
        except Exception:
            pass
        used_phrases = [p for p in phrases if isinstance(p, str) and p.lower() in content_lower]
        highlights = self._find_spans(essay.content, used_phrases[:50])

        return {
            "score": final_score,
            "evidence": evidence,
            "suggestions": suggestions,
            "cohesive_devices_count": cohesive_count,
            "cohesive_devices_diversity": cohesive_diversity,
            "logical_flow_score": logical_flow,
            "highlights": highlights
        }

    def _evaluate_lr_rule_based(self, essay: Essay, quantitative_metrics: Dict,
                               criteria: Dict) -> Dict[str, Any]:
        """基于增强词汇分析器评估LR维度"""
        try:
            if self.vocab_grammar_analyzer:
                # 使用新的词汇分析器
                topic = self._identify_topic(essay.title)
                lr_analysis = self.vocab_grammar_analyzer.analyze_lexical_resource(essay.content, topic)

                return {
                    "score": lr_analysis.get("final_score", 6.0),
                    "evidence": lr_analysis.get("evidence", []),
                    "suggestions": lr_analysis.get("suggestions", []),
                    "detailed_analysis": {
                        "vocabulary_range": lr_analysis.get("vocabulary_range", 0),
                        "academic_vocabulary": lr_analysis.get("academic_vocabulary", 0),
                        "collocations_used": lr_analysis.get("collocations_used", []),
                        "idioms_used": lr_analysis.get("idioms_used", []),
                        "upgrade_suggestions": lr_analysis.get("upgrade_suggestions", [])
                    }
                }
        except Exception as e:
            logger.error(f"Error in enhanced LR evaluation: {str(e)}")

        # 回退到原有方法
        from app.services.grading_helpers import GradingHelpers
        result = GradingHelpers.evaluate_lr_rule_based(essay, quantitative_metrics, criteria) or {}
        result.setdefault("score", 5.0)
        result.setdefault("evidence", [])
        result.setdefault("suggestions", [])

        content_lower = essay.content.lower()

        # 习语/搭配存在性与多样性（轻量级、只做存在检测，不做侵入式评分）
        def _extract_phrases(source) -> List[str]:
            phrases: List[str] = []
            try:
                if isinstance(source, list):
                    for item in source[:200]:  # 安全限制
                        if isinstance(item, str):
                            phrases.append(item.lower())
                        elif isinstance(item, dict):
                            for k in ("phrase", "collocation", "expression", "text"):
                                v = item.get(k)
                                if isinstance(v, str):
                                    phrases.append(v.lower())
                                    break
                elif isinstance(source, dict):
                    for k, v in list(source.items())[:20]:
                        if isinstance(v, list):
                            for s in v[:50]:
                                if isinstance(s, str):
                                    phrases.append(s.lower())
                                elif isinstance(s, dict):
                                    vv = s.get("phrase") or s.get("expression")
                                    if isinstance(vv, str):
                                        phrases.append(vv.lower())
                return list(dict.fromkeys(phrases))  # 去重保序
            except Exception:
                return phrases

        idiom_list = _extract_phrases(getattr(self, "idiomatic_expressions", []))
        collocation_list = _extract_phrases(getattr(self, "collocations", []))

        found_idioms = sum(1 for p in idiom_list if p and p in content_lower)
        found_collocations = sum(1 for p in collocation_list if p and p in content_lower)

        # 证据与建议
        if found_idioms > 0:
            result["evidence"].append(f"检测到{found_idioms}处地道表达/习语的使用")
        else:
            result["suggestions"].append("建议在合适位置加入1-2处地道表达以提升Lexical Resource（注意不要生硬）")

        if found_collocations > 0:
            result["evidence"].append(f"检测到{found_collocations}处恰当搭配的使用")
        else:
            result["suggestions"].append("适度使用固定搭配（如make significant progress等）提升自然度")

        # 轻微分数微调（±0.5封顶）
        score = float(result.get("score", 5.0))
        if found_idioms + found_collocations >= 3:
            score += 0.5
        elif found_idioms + found_collocations == 0:
            score -= 0.5
        result["score"] = max(1.0, min(9.0, round(score * 2) / 2))

        # 
        used_phrases: List[str] = []
        for p in (idiom_list + collocation_list):
            if p and p in content_lower:
                used_phrases.append(p)
        if used_phrases:
            # _find_spans
            result["highlights"] = self._find_spans(essay.content, used_phrases[:50])

        return result

    def _evaluate_gra_rule_based(self, essay: Essay, quantitative_metrics: Dict,
                                criteria: Dict) -> Dict[str, Any]:
        """基于增强语法分析器评估GRA维度"""
        try:
            if self.vocab_grammar_analyzer:
                # 使用新的语法分析器
                gra_analysis = self.vocab_grammar_analyzer.analyze_grammatical_accuracy(essay.content)

                return {
                    "score": gra_analysis.get("final_score", 6.0),
                    "evidence": gra_analysis.get("evidence", []),
                    "suggestions": gra_analysis.get("suggestions", []),
                    "detailed_analysis": {
                        "sentence_variety": gra_analysis.get("sentence_variety", 0),
                        "complex_structures": gra_analysis.get("complex_structures_used", []),
                        "grammar_errors": gra_analysis.get("grammar_errors", []),
                        "punctuation_errors": gra_analysis.get("punctuation_errors", [])
                    }
                }
        except Exception as e:
            logger.error(f"Error in enhanced GRA evaluation: {str(e)}")

        # 回退到原有方法
        from app.services.grading_helpers import GradingHelpers
        result = GradingHelpers.evaluate_gra_rule_based(essay, quantitative_metrics, criteria) or {}
        result.setdefault("score", 5.0)
        result.setdefault("evidence", [])
        result.setdefault("suggestions", [])

        punct = self._check_punctuation_detailed(essay.content)
        if punct.get("issues", 0) > 0:
            result["evidence"].append(f"检测到{punct['issues']}处标点相关问题")
            result["suggestions"].extend(punct.get("suggestions", [])[:3])
            # 高亮每处问题位置
            occ = punct.get("occurrences", [])
            if occ:
                result["highlights"] = occ[:50]
            new_score = float(result["score"]) - 0.5
            result["score"] = max(1.0, min(9.0, round(new_score * 2) / 2))
        else:
            result["evidence"].append("标点使用规范")

        # 句法启发式检查（主谓一致/时态提示）
        gram = self._check_grammar_syntax_detailed(essay.content)
        if gram.get("issues", 0) > 0:
            result["evidence"].append(f"检测到{gram['issues']}处句法相关问题")
            # 收集部分建议
            sug_msgs = []
            for o in gram.get("occurrences", [])[:5]:
                msg = o.get("suggestion") or o.get("message")
                if msg:
                    sug_msgs.append(msg)
            if sug_msgs:
                result["suggestions"].extend(list(dict.fromkeys(sug_msgs))[:3])
            # 合并高亮
            existing = result.get("highlights", []) or []
            merged = (existing + gram.get("occurrences", []))[:100]
            result["highlights"] = merged
            # 轻度扣分
            new_score = float(result["score"]) - 0.5
            result["score"] = max(1.0, min(9.0, round(new_score * 2) / 2))
        else:
            result.setdefault("evidence", []).append("句法总体规范")

        return result

    def _combine_evaluation_results(self, dimension: str, rule_based_result: Dict,
                                   ai_result: Dict, quantitative_metrics: Dict) -> Dict[str, Any]:
        """综合评估结果"""
        # 提取AI评估结果
        ai_analysis = {}
        if ai_result.get("success") and ai_result.get("text"):
            try:
                ai_analysis = json.loads(ai_result["text"])
            except:
                ai_analysis = {"score": 5.0, "feedback": ai_result.get("text", "")}

        # 综合分数计算（规则为主，AI为辅）
        rule_score = rule_based_result.get("score", 5.0)
        ai_score = ai_analysis.get("score", 5.0)

        # 权重：规则70%，AI 30%
        combined_score = rule_score * 0.7 + ai_score * 0.3
        combined_score = round(combined_score * 2) / 2  # 四舍五入到0.5

        # 综合证据和建议（并提供结构化条目）
        evidence = list(rule_based_result.get("evidence", []) or [])
        suggestions = list(rule_based_result.get("suggestions", []) or [])

        # 结构化条目：优先采用规则侧 *_items，否则由旧字段包一层默认结构
        ev_items = rule_based_result.get("evidence_items") or [
            {"type": "text", "source": "rule", "weight": 1.0, "text": s, "spans": []}
            for s in evidence
        ]
        sug_items = rule_based_result.get("suggestion_items") or [
            {"type": "text", "source": "rule", "weight": 1.0, "text": s, "spans": []}
            for s in suggestions
        ]

        # 将 highlights 绑定到条目：按维度与类别生成“带span”的细粒度items
        raw_highlights = rule_based_result.get("highlights", []) or []

        def make_anchor(h: Dict[str, Any]) -> str:
            si = h.get("sentence_index", "x")
            s = h.get("start", "x")
            e = h.get("end", "x")
            return f"{dimension.lower()}-{si}-{s}-{e}"

        # 标注 anchor_id，避免破坏原对象
        highlights: List[Dict[str, Any]] = []
        for h0 in raw_highlights[:200]:
            h = dict(h0) if isinstance(h0, dict) else h0
            if isinstance(h, dict) and not h.get("anchor_id"):
                h["anchor_id"] = make_anchor(h)
            highlights.append(h)

        def weight_for(h: Dict[str, Any]) -> float:
            cat = (h.get("category") or "").lower()
            if cat in {"sv_agreement", "tense_recommendation", "tense_consistency"}:  # 句法/时态建议
                return 1.2 if cat == "sv_agreement" else 1.1
            if cat in {"conjunction_redundancy", "collocation_grammar", "relative_pronoun", "correlative_conjunction", "passive_misuse_trend"}:
                return 1.1
            if cat in {"repeated_punctuation", "missing_space_after_punct", "extra_space_before_punct", "custom_rule"}:
                return 0.8
            return 1.0

        # 证据：为每个高亮生成一个 span-based 证据条目
        span_ev_items = []
        for h in highlights[:100]:
            if not isinstance(h, dict):
                continue
            text_label = h.get("message") or h.get("text") or h.get("category") or "highlight"
            w = weight_for(h)
            span_ev_items.append({
                "type": "span",
                "source": h.get("source", "rule"),
                "weight": w,
                "priority": w,
                "text": text_label,
                "spans": [h],
                "anchor_id": h.get("anchor_id"),
                "span_ids": [h.get("anchor_id")],
            })

        # 建议：GRA维度基于类别聚合，其他维度无明确建议时留空spans
        span_sug_items = []
        if dimension == "GRA" and highlights:
            by_key: Dict[str, List[Dict[str, Any]]] = {}
            for h in highlights:
                if not isinstance(h, dict):
                    continue
                key = h.get("suggestion") or h.get("message") or h.get("category") or "grammar_suggestion"
                by_key.setdefault(key, []).append(h)
            for key, hs in list(by_key.items())[:10]:
                w = max(weight_for(h) for h in hs)
                span_sug_items.append({
                    "type": "text",
                    "source": "rule",
                    "weight": w,
                    "priority": w,
                    "text": key,
                    "spans": hs[:20],
                    "anchor_id": (hs[0].get("anchor_id") if isinstance(hs[0], dict) else None),
                    "span_ids": [h.get("anchor_id") for h in hs[:20] if isinstance(h, dict)],
                })

        # 合并并做轻度去重（按 文本 + 首span起点）
        def dedup(items: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
            seen = set()
            out = []
            for it in items:
                first_span = None
                spans = it.get("spans") or []
                if spans:
                    s0 = spans[0].get("start") if isinstance(spans[0], dict) else None
                    first_span = s0 if isinstance(s0, int) else None
                key = (it.get("text"), first_span, it.get("type"))
                if key in seen:
                    continue
                seen.add(key)
                out.append(it)
            return out

        ev_items = dedup(ev_items + span_ev_items)
        # 对于建议，优先保留已有建议，再追加基于span的建议
        sug_items = dedup(sug_items + span_sug_items)

        # AI 反馈：补充为 evidence item（source=ai）
        if ai_analysis.get("feedback"):
            ev_items.append({
                "type": "text",
                "source": "ai",
                "weight": 0.5,
                "text": ai_analysis.get("feedback"),
                "spans": []
            })
            evidence.append(f"AI分析：{ai_analysis['feedback']}")

        return {
            "score": combined_score,
            "rule_based_score": rule_score,
            "ai_score": ai_score,
            # 结构化
            "evidence_items": ev_items,
            "suggestion_items": sug_items,
            # 兼容旧字段
            "evidence": evidence,
            "suggestions": suggestions,
            "highlights": highlights,
            "quantitative_data": {k: v for k, v in rule_based_result.items()
                                if k not in ["score", "evidence", "suggestions", "evidence_items", "suggestion_items", "highlights"]},
            "ai_feedback": ai_analysis.get("feedback", "")
        }

    def _calculate_scores_enhanced(self, dimension_results: Dict,
                                 quantitative_metrics: Dict) -> Dict[str, float]:
        """增强的分数计算"""
        scores = {}

        # 提取各维度分数
        for dimension in self.dimensions:
            result = dimension_results.get(dimension, {})
            if "score" in result:
                scores[f"{dimension.lower()}_score"] = float(result["score"])
            else:
                scores[f"{dimension.lower()}_score"] = 5.0
                logger.warning(f"Using default score for dimension {dimension}")

        # 计算总分（考虑量化指标的调整）
        total = sum(scores.values())
        average = total / len(scores)

        # 基于量化指标进行微调
        adjustment = self._calculate_score_adjustment(quantitative_metrics)
        adjusted_average = average + adjustment

        # 确保分数在合理范围内
        adjusted_average = max(1.0, min(9.0, adjusted_average))

        # 四舍五入到0.5
        overall_score = round(adjusted_average * 2) / 2
        scores["overall_score"] = overall_score

        return scores

    def _calculate_score_adjustment(self, metrics: Dict) -> float:
        """基于量化指标计算分数调整"""
        adjustment = 0.0

        # 词汇多样性调整
        lexical_diversity = metrics.get("lexical_diversity", 0.5)
        if lexical_diversity > 0.7:
            adjustment += 0.2
        elif lexical_diversity < 0.4:
            adjustment -= 0.2

        # 连接词使用调整
        cohesive_diversity = metrics.get("cohesive_devices_diversity", 0)
        if cohesive_diversity > 0.3:
            adjustment += 0.1
        elif cohesive_diversity < 0.1:
            adjustment -= 0.1

        # 复杂句比例调整
        complex_ratio = metrics.get("complex_sentences_ratio", 0)
        if complex_ratio > 0.5:
            adjustment += 0.1
        elif complex_ratio < 0.2:
            adjustment -= 0.1

        # 限制调整幅度
        return max(-0.5, min(0.5, adjustment))

    async def _generate_comprehensive_feedback(self, essay: Essay, prompt_analysis: Dict,
                                             dimension_results: Dict, scores: Dict,
                                             quantitative_metrics: Dict) -> Dict[str, Any]:
        """生成综合反馈"""
        try:
            # 构建结构化的评分数据
            feedback_data = {
                "essay_info": {
                    "task_type": essay.task_type,
                    "word_count": essay.word_count,
                    "topic": prompt_analysis.get("topic", "general")
                },
                "scores": scores,
                "dimension_analysis": dimension_results,
                "quantitative_metrics": quantitative_metrics,
                "prompt_analysis": prompt_analysis
            }

            # 调用AI生成综合评语
            ai_result = await ai_client.generate_overall_comment(
                essay.content,
                essay.title,
                dimension_results,
                scores["overall_score"]
            )

            # 增强AI评语
            enhanced_comment = self._enhance_ai_comment(ai_result, feedback_data)

            return {
                "text": enhanced_comment,
                "model_used": ai_result.get("model_used", "enhanced_system"),
                "feedback_data": feedback_data
            }

        except Exception as e:
            logger.error(f"Error generating comprehensive feedback: {str(e)}")
            return {
                "text": "评分完成，但生成详细评语时出现问题。",
                "model_used": "error_fallback",
                "error": str(e)
            }

    def _enhance_ai_comment(self, ai_result: Dict, feedback_data: Dict) -> str:
        """增强AI评语"""
        base_comment = ai_result.get("text") or ""

        # 如果没有基础评语，提供默认评语
        if not base_comment:
            base_comment = "本文已完成评分，各维度分析详见具体评分结果。"

        # 添加量化数据支撑
        metrics = feedback_data.get("quantitative_metrics", {})
        enhanced_parts = []

        # 添加词汇分析
        lexical_diversity = metrics.get("lexical_diversity", 0)
        if lexical_diversity > 0.6:
            enhanced_parts.append(f"词汇多样性良好（多样性指数：{lexical_diversity:.2f}）")
        elif lexical_diversity < 0.4:
            enhanced_parts.append(f"建议增加词汇多样性（当前指数：{lexical_diversity:.2f}）")

        # 添加结构分析
        paragraph_count = metrics.get("paragraph_count", 0)
        if paragraph_count >= 4:
            enhanced_parts.append(f"文章结构清晰，共{paragraph_count}段")
        elif paragraph_count < 3:
            enhanced_parts.append(f"建议增加段落数量（当前{paragraph_count}段）")

        # 组合增强评语
        if enhanced_parts:
            enhanced_comment = base_comment + "\n\n**数据分析：**\n" + "；".join(enhanced_parts) + "。"
        else:
            enhanced_comment = base_comment

        return enhanced_comment

    def _generate_specific_suggestions(self, essay: Essay, dimension_results: Dict,
                                     quantitative_metrics: Dict) -> List[Dict[str, Any]]:
        """生成具体改进建议"""
        suggestions = []

        # 从各维度收集建议
        for dimension, result in dimension_results.items():
            if result and isinstance(result, dict):
                dimension_suggestions = result.get("suggestions", [])
                if dimension_suggestions:
                    for suggestion in dimension_suggestions:
                        if suggestion:  # 确保建议不为空
                            suggestions.append({
                                "category": dimension,
                                "priority": self._calculate_suggestion_priority(dimension, result),
                                "description": str(suggestion),  # 确保是字符串
                                "dimension": dimension,
                                "type": "improvement"
                            })

        # 基于量化指标生成建议
        if quantitative_metrics:
            metric_suggestions = self._generate_metric_based_suggestions(quantitative_metrics)
            suggestions.extend(metric_suggestions)

            # 基于词汇升级潜力生成建议
            upgrade_suggestions = self._generate_upgrade_suggestions(quantitative_metrics)
            suggestions.extend(upgrade_suggestions)

        # 如果没有生成任何建议，提供默认建议
        if not suggestions:
            suggestions = [
                {
                    "category": "General",
                    "priority": "medium",
                    "description": "继续练习写作，注意文章结构和语言表达",
                    "dimension": "General",
                    "type": "improvement"
                }
            ]

        # 按优先级排序并限制数量
        suggestions.sort(key=lambda x: self._get_priority_score(x.get("priority", "medium")), reverse=True)
        return suggestions[:15]  # 限制建议数量

    def _calculate_suggestion_priority(self, dimension: str, result: Dict) -> str:
        """计算建议优先级"""
        score = result.get("score", 5.0)

        if score < 5.5:
            return "high"
        elif score < 6.5:
            return "medium"
        else:
            return "low"

    def _generate_metric_based_suggestions(self, metrics: Dict) -> List[Dict[str, Any]]:
        """基于量化指标生成建议"""
        suggestions = []

        # 词汇多样性建议
        lexical_diversity = metrics.get("lexical_diversity", 0.5)
        if lexical_diversity < 0.5:
            suggestions.append({
                "category": "LR",
                "priority": "high",
                "description": f"词汇重复较多，建议使用同义词替换（当前多样性：{lexical_diversity:.2f}）",
                "dimension": "LR",
                "type": "quantitative"
            })

        # 连接词使用建议
        cohesive_count = metrics.get("cohesive_devices_count", 0)
        if cohesive_count < 3:
            suggestions.append({
                "category": "CC",
                "priority": "medium",
                "description": f"建议增加连接词使用，提高文章连贯性（当前使用{cohesive_count}个）",
                "dimension": "CC",
                "type": "quantitative"
            })

        return suggestions

    def _generate_upgrade_suggestions(self, metrics: Dict) -> List[Dict[str, Any]]:
        """生成词汇升级建议"""
        suggestions = []
        upgrade_potential = metrics.get("upgrade_potential", {})

        for basic_word, count in list(upgrade_potential.items())[:3]:  # 只处理前3个
            if basic_word in self.upgrade_suggestions:
                upgrade_data = self.upgrade_suggestions[basic_word]
                if "suggestions" in upgrade_data and upgrade_data["suggestions"]:
                    suggestion_word = upgrade_data["suggestions"][0]["word"]
                    suggestions.append({
                        "category": "LR",
                        "priority": "medium",
                        "description": f"建议将'{basic_word}'替换为更学术化的'{suggestion_word}'",
                        "dimension": "LR",
                        "type": "vocabulary_upgrade"
                    })

        return suggestions

    def _get_priority_score(self, priority: str) -> int:
        """获取优先级分数"""
        if not priority or not isinstance(priority, str):
            return 1
        priority_scores = {"high": 3, "medium": 2, "low": 1}
        return priority_scores.get(priority.lower(), 1)

    def _identify_topic(self, title: str) -> str:
        """识别作文主题"""
        try:
            title_lower = title.lower()
            topic_keywords = {
                "environment": ["environment", "pollution", "climate", "green", "sustainable"],
                "technology": ["technology", "internet", "computer", "digital", "AI"],
                "education": ["education", "school", "university", "student", "learning"],
                "health": ["health", "medical", "hospital", "disease", "fitness"],
                "work": ["work", "job", "employment", "career", "workplace"],
                "society": ["society", "social", "community", "culture", "tradition"],
                "government": ["government", "law", "policy", "authority", "regulation"],
                "media": ["media", "television", "newspaper", "advertising", "news", "film", "films", "movie", "movies", "cinema", "entertainment", "hollywood", "industry"]
            }

            # 计算每个主题的匹配分数
            topic_scores = {}
            for topic, keywords in topic_keywords.items():
                score = sum(1 for keyword in keywords if keyword in title_lower)
                if score > 0:
                    topic_scores[topic] = score

            # 返回得分最高的主题
            if topic_scores:
                best_topic = max(topic_scores, key=topic_scores.get)
                return best_topic

            return "general"

        except Exception as e:
            logger.error(f"Error identifying topic: {str(e)}")
            return "general"

# 全局增强评分服务实例
enhanced_grading_service = EnhancedGradingService()
