#!/usr/bin/env python3
"""
确保高质量范文在校正逻辑下能够获得慷慨的高分。

这些测试直接针对 `_correct_underestimated_scores` 和质量特征推断逻辑，
避免调用外部模型以保持稳定性。
"""

import sys
import unittest
from pathlib import Path

PROJECT_ROOT = Path(__file__).parent
sys.path.insert(0, str(PROJECT_ROOT))
sys.path.insert(0, str(PROJECT_ROOT / "backend"))

from app.services.ai_client import AIClient


HIGH_BAND_ESSAY_1 = """It is true that medicines and other products are routinely tested on animals before they are cleared for human use. While I tend towards the viewpoint that animal testing is morally wrong, I would have to support a limited amount of animal experimentation for the development of medicines.

On the one hand, there are clear ethical arguments against animal experimentation. To use a common example of this practice, laboratory mice may be given an illness so that the effectiveness of a new drug can be measured. Opponents of such research argue that humans have no right to subject animals to this kind of trauma, and that the lives of all creatures should be respected. They believe that the benefits to humans do not justify the suffering caused, and that scientists should use alternative methods of research.

On the other hand, reliable alternatives to animal experimentation may not always be available. Supporters of the use of animals in medical research believe that a certain amount of suffering on the part of mice or rats can be justified if human lives are saved. They argue that opponents of such research might feel differently if a member of their own families needed a medical treatment that had been developed through the use of animal experimentation.

Personally, I agree with the banning of animal testing for non-medical products, but I feel that it may be a necessary evil where new drugs and medical procedures are concerned
In conclusion, it seems to me that it would be wrong to ban testing on animals for vital medical research until equally effective alternatives have been developed."""


HIGH_BAND_ESSAY_2 = """Some people believe that we should not help people in other countries as long as there are problems in our own society. I disagree with this view because I believe that we should try to help as many people as possible.

On the one hand, I accept that it is important to help our neighbours and fellow citizens. In most communities there are people who are impoverished or disadvantaged in some way. It is possible to find homeless people, for example, in even the wealthiest of cities, and for those who are concerned about this problem, there are usually opportunities to volunteer time or give money to support these people. In the UK, people can help in a variety of ways, from donating clothing to serving free food in a soup kitchen. As the problems are on our doorstep, and there are obvious ways to help, I can understand why some people feel that we should prioritise local charity.

At the same time, I believe that we have an obligation to help those who live beyond our national borders. In some countries the problems that people face are much more serious than those in our own communities, and it is often even easier to help. For example, when children are dying from curable diseases in African countries, governments and individuals in richer countries can save lives simply by paying for vaccines that already exist. A small donation to an international charity might have a much greater impact than helping in our local area.

In conclusion, it is true that we cannot help everyone, but in my opinion national boundaries should not stop us from helping those who are in need."""


LOW_BAND_ESSAY = "Animals good. People bad. Test maybe useful. Conclusion unclear."


class GenerousScoringAdjustmentTests(unittest.TestCase):
    """针对慷慨评分校正逻辑的回归测试"""

    def setUp(self):
        # 使用__new__避免在测试中初始化外部依赖
        self.client = AIClient.__new__(AIClient)

    def test_high_band_tr_score_is_upgraded(self):
        """TR维度对高质量范文应被提升至8.5+"""
        raw_result = {
            "score": 7.5,
            "strengths": [
                "完全回应题目要求，观点清晰一致",
                "论证充分并给出具体例证",
                "结构紧凑，逻辑推进自然",
                "结论呼应题干，分析深入"
            ],
            "weaknesses": ["偶有措辞重复，但不影响理解"],
            "detailed_analysis": "整体表现出色，论证充分，几乎没有明显问题，达到高分段标准。",
            "confidence": 0.92,
            "high_band_features": []
        }

        corrected = self.client._correct_underestimated_scores(
            dict(raw_result),
            HIGH_BAND_ESSAY_1,
            "TR",
            "task2"
        )

        self.assertGreaterEqual(corrected["score"], 8.5)
        self.assertTrue(corrected.get("score_correction_applied", False))
        self.assertEqual(corrected.get("band_level"), f"Band {corrected['score']}")

    def test_high_band_cc_score_is_upgraded(self):
        """CC维度对高质量范文应被提升至8.5+"""
        raw_result = {
            "score": 7.0,
            "strengths": [
                "段落结构清晰，每段中心句明确",
                "衔接手段多样且自然",
                "逻辑推进顺畅，读者理解毫不费力",
                "段落之间过渡自然，信息流畅"
            ],
            "weaknesses": [],
            "detailed_analysis": "文章结构严谨、衔接自然，几乎没有明显问题，展现出连贯性的高分段特征。",
            "confidence": 0.9,
            "high_band_features": []
        }

        corrected = self.client._correct_underestimated_scores(
            dict(raw_result),
            HIGH_BAND_ESSAY_2,
            "CC",
            "task2"
        )

        self.assertGreaterEqual(corrected["score"], 8.5)
        self.assertTrue(corrected.get("score_correction_applied", False))

    def test_low_quality_essay_is_not_over_corrected(self):
        """明显低质量的作文不应被错误提分"""
        raw_result = {
            "score": 6.0,
            "strengths": ["基本回应了题目"],
            "weaknesses": ["论证浅显，缺乏具体支持"],
            "detailed_analysis": "存在明显的论证不足和连贯问题，需要大幅改进。",
            "confidence": 0.55,
            "high_band_features": []
        }

        corrected = self.client._correct_underestimated_scores(
            dict(raw_result),
            LOW_BAND_ESSAY,
            "TR",
            "task2"
        )

        self.assertEqual(corrected["score"], 6.0)
        self.assertFalse(corrected.get("score_correction_applied", False))


if __name__ == "__main__":
    unittest.main()
