import json
import re
import sys
from pathlib import Path
from typing import Dict, List, Any

try:
    from pypdf import PdfReader  # modern fork of PyPDF2
except Exception as e:
    # Allow import failure; script can still write seed JSONs.
    PdfReader = None

ROOT = Path(__file__).resolve().parents[2]
DATA_DIR = ROOT / "data"
DERIVED_DIR = DATA_DIR / "derived"

LECTURE_PDF = DATA_DIR / "讲义.pdf"

# --- Seed lexicons: used when PDF not available or extraction fails ---
SEED_PROMPT_LEXICON: Dict[str, List[str]] = {
    "absolute_terms": ["all", "always", "every", "must", "none", "never", "entirely", "completely"],
    "limiters": ["some", "often", "sometimes", "generally", "partly", "tend to", "in most cases"],
    "comparative": ["more", "less", "than", "compared to", "as ... as", "increase", "decrease"],
    "causal": ["because", "since", "therefore", "thus", "so", "as a result", "consequently"],
    "concession": ["although", "though", "even though", "however", "nevertheless", "nonetheless"],
    "condition": ["if", "unless", "provided that", "as long as", "in case"],
    "suggestion": ["should", "ought to", "it is advisable", "recommend", "suggest"],
}

SEED_INSTRUCTION_TYPES: List[Dict[str, Any]] = [
    {
        "type": "agree_disagree",
        "display": "Agree or Disagree",
        "anchors": [
            "to what extent do you agree",
            "do you agree or disagree",
            "what is your opinion",
        ],
        "required_elements": ["clear_position", "supporting_arguments", "counter_argument_optional", "conclusion"],
    },
    {
        "type": "discuss_both",
        "display": "Discuss Both Views",
        "anchors": [
            "discuss both views",
            "discuss both these views",
        ],
        "required_elements": ["view_a_discussion", "view_b_discussion", "personal_opinion"],
    },
    {
        "type": "advantages_disadvantages",
        "display": "Advantages and Disadvantages",
        "anchors": ["advantages and disadvantages", "benefits and drawbacks"],
        "required_elements": ["advantages_analysis", "disadvantages_analysis", "balanced_conclusion"],
    },
    {
        "type": "problem_solution",
        "display": "Problem and Solution",
        "anchors": ["problems and solutions", "causes and solutions", "how to solve"],
        "required_elements": ["problem_identification", "solution_proposal", "implementation_discussion"],
    },
    {
        "type": "two_part_question",
        "display": "Two-part Question",
        "anchors": ["give your reasons and examples", "answer the following questions"],
        "required_elements": ["question1_answer", "question2_answer", "coherent_link"],
    },
]

SEED_CC_LINKING: Dict[str, List[str]] = {
    "addition": ["moreover", "furthermore", "in addition", "besides"],
    "contrast": ["however", "on the other hand", "in contrast", "nevertheless"],
    "cause_effect": ["therefore", "thus", "as a result", "consequently"],
    "example": ["for example", "for instance", "such as", "to illustrate"],
    "sequence": ["first", "second", "finally", "in conclusion", "overall"],
}


def extract_text_from_pdf(pdf_path: Path) -> str:
    if PdfReader is None:
        return ""
    try:
        reader = PdfReader(str(pdf_path))
        texts = []
        for page in reader.pages:
            try:
                t = page.extract_text() or ""
                if t:
                    texts.append(t)
            except Exception:
                continue
        return "\n".join(texts)
    except Exception:
        return ""


def mine_terms_from_text(text: str, seeds: Dict[str, List[str]]) -> Dict[str, List[str]]:
    """Very light mining: keep seeds and add words found near seed categories if bracketed lists are seen.
    We keep it conservative to avoid noisy extraction."""
    if not text:
        return seeds
    lines = [ln.strip() for ln in text.splitlines()]
    enriched = {k: set(v) for k, v in seeds.items()}

    # Heuristic: lines like "绝对词：..." "限制词：..." etc.
    mapping = {
        "absolute": "absolute_terms",
        "绝对": "absolute_terms",
        "限制": "limiters",
        "比较": "comparative",
        "因果": "causal",
        "让步": "concession",
        "条件": "condition",
        "建议": "suggestion",
    }

    for ln in lines:
        for cn, key in mapping.items():
            if cn in ln:
                # capture following punctuation-separated terms
                parts = re.split(r"[：:；;，,]", ln)
                for p in parts[1:]:
                    tok = p.strip().lower()
                    if 1 <= len(tok) <= 40 and re.search(r"[a-z]", tok):
                        enriched[key].add(tok)

    return {k: sorted(list(v)) for k, v in enriched.items()}


def mine_instruction_types(text: str, seed_types: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
    if not text:
        return seed_types
    # We keep seeds; optionally add anchors if matching Chinese headings are present
    extra = []
    if "同意" in text and "不同意" in text:
        extra.append({
            "type": "agree_disagree",
            "display": "Agree or Disagree",
            "anchors": ["在多大程度上同意", "是否同意或不同意"],
            "required_elements": ["clear_position", "supporting_arguments", "conclusion"],
        })
    if "优点" in text and "缺点" in text:
        extra.append({
            "type": "advantages_disadvantages",
            "display": "Advantages and Disadvantages",
            "anchors": ["优点和缺点"],
            "required_elements": ["advantages_analysis", "disadvantages_analysis", "balanced_conclusion"],
        })
    if "问题" in text and "解决" in text:
        extra.append({
            "type": "problem_solution",
            "display": "Problem and Solution",
            "anchors": ["问题与解决", "原因与解决"],
            "required_elements": ["problem_identification", "solution_proposal", "implementation_discussion"],
        })
    # Merge by type
    by_type: Dict[str, Dict[str, Any]] = {it["type"]: it for it in seed_types}
    for it in extra:
        base = by_type.get(it["type"]) or {"type": it["type"], "display": it.get("display"), "anchors": [], "required_elements": it.get("required_elements", [])}
        base["anchors"] = sorted(list(set(base.get("anchors", []) + it.get("anchors", []))))
        base["required_elements"] = base.get("required_elements", []) or it.get("required_elements", [])
        by_type[it["type"]] = base
    return list(by_type.values())


def mine_cc_linking(text: str, seed: Dict[str, List[str]]) -> Dict[str, List[str]]:
    if not text:
        return seed
    enriched = {k: set(v) for k, v in seed.items()}
    lines = [ln.strip().lower() for ln in text.splitlines()]
    # Look for common connectors in lines and add them
    candidates = [
        "moreover", "furthermore", "in addition", "besides", "however", "on the other hand",
        "in contrast", "nevertheless", "therefore", "thus", "as a result", "consequently",
        "for example", "for instance", "such as", "to illustrate", "first", "second", "finally",
        "overall", "in conclusion", "in summary"
    ]
    for ln in lines:
        for c in candidates:
            if c in ln:
                # guess category by presence
                if c in ("moreover", "furthermore", "in addition", "besides"):
                    enriched["addition"].add(c)
                elif c in ("however", "on the other hand", "in contrast", "nevertheless"):
                    enriched["contrast"].add(c)
                elif c in ("therefore", "thus", "as a result", "consequently"):
                    enriched["cause_effect"].add(c)
                elif c in ("for example", "for instance", "such as", "to illustrate"):
                    enriched["example"].add(c)
                else:
                    enriched["sequence"].add(c)
    return {k: sorted(list(v)) for k, v in enriched.items()}


def main(pdf_path: Path = LECTURE_PDF):
    DERIVED_DIR.mkdir(parents=True, exist_ok=True)

    text = extract_text_from_pdf(pdf_path) if pdf_path.exists() else ""

    prompt_lexicon = mine_terms_from_text(text, SEED_PROMPT_LEXICON)
    instruction_types = mine_instruction_types(text, SEED_INSTRUCTION_TYPES)
    cc_linking = mine_cc_linking(text, SEED_CC_LINKING)

    (DERIVED_DIR / "prompt_lexicon.json").write_text(
        json.dumps(prompt_lexicon, ensure_ascii=False, indent=2), encoding="utf-8"
    )
    (DERIVED_DIR / "instruction_types.json").write_text(
        json.dumps({"types": instruction_types}, ensure_ascii=False, indent=2), encoding="utf-8"
    )
    (DERIVED_DIR / "cc_linking_categories.json").write_text(
        json.dumps(cc_linking, ensure_ascii=False, indent=2), encoding="utf-8"
    )

    print("[pdf_cleaner] Generated files:")
    for p in ["prompt_lexicon.json", "instruction_types.json", "cc_linking_categories.json"]:
        f = DERIVED_DIR / p
        print(f" - {f.relative_to(ROOT)} ({f.stat().st_size} bytes)")


if __name__ == "__main__":
    user_arg = Path(sys.argv[1]) if len(sys.argv) > 1 else LECTURE_PDF
    main(user_arg)

