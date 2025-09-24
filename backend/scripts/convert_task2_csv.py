import csv
import json
import re
from pathlib import Path
from typing import Dict, Any, List

ROOT = Path(__file__).resolve().parents[2]
DATA_DIR = ROOT / "data" / "2. 高质量范文与样本数据" / "task2"
DERIVED_DIR = ROOT / "data" / "derived"

INSTRUCTION_TYPES_PATH = DERIVED_DIR / "instruction_types.json"

# Band buckets
# You can adjust thresholds if needed.
BAND_BUCKETS = {
    "high": lambda b: b is not None and b >= 7.5,
    "mid": lambda b: b is not None and 6.0 <= b < 7.5,
    "low": lambda b: b is not None and b < 6.0,
}

# Max items per output file (to keep files manageable)
MAX_PER_FILE = 300


def load_instruction_types() -> List[Dict[str, Any]]:
    if INSTRUCTION_TYPES_PATH.exists():
        try:
            d = json.loads(INSTRUCTION_TYPES_PATH.read_text(encoding="utf-8"))
            return d.get("types", []) if isinstance(d, dict) else []
        except Exception:
            return []
    return []


def identify_question_type(prompt: str, instruction_types: List[Dict[str, Any]]) -> str:
    p = (prompt or "").lower()
    try:
        for item in instruction_types or []:
            anchors = (item.get("anchors") or []) if isinstance(item, dict) else []
            for a in anchors:
                if isinstance(a, str) and a.lower() in p:
                    disp = item.get("display") if isinstance(item, dict) else None
                    if isinstance(disp, str) and disp.strip():
                        return disp
                    t = item.get("type") if isinstance(item, dict) else None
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
    # Fallback
    if any(ph in p for ph in ["agree or disagree", "to what extent"]):
        return "Agree or Disagree"
    if "discuss both" in p:
        return "Discuss Both Views"
    if any(ph in p for ph in ["advantages and disadvantages", "benefits and drawbacks"]):
        return "Advantages and Disadvantages"
    if any(ph in p for ph in ["causes", "solutions", "problems"]):
        return "Problem and Solution"
    if "?" in prompt and prompt.count("?") >= 2:
        return "Two-part Question"
    return "Opinion"


def parse_dimension_scores(evaluation_text: str) -> Dict[str, float]:
    text = evaluation_text or ""
    scores = {}
    # Look for lines like: Suggested Band Score (Task Achievement): 7
    patterns = {
        "TR": r"Suggested\s+Band\s+Score\s*\(Task\s+Achievement\)\s*:\s*([0-9]+\.?[0-9]*)",
        "CC": r"Suggested\s+Band\s+Score\s*\(Coherence\s+and\s+Cohesion\)\s*:\s*([0-9]+\.?[0-9]*)",
        "LR": r"Suggested\s+Band\s+Score\s*\(Lexical\s+Resource\)\s*:\s*([0-9]+\.?[0-9]*)",
        "GRA": r"Suggested\s+Band\s+Score\s*\(Grammatical\s+Range\s+and\s+Accuracy\)\s*:\s*([0-9]+\.?[0-9]*)",
        "overall": r"Overall\s+Band\s+Score\s*:\s*([0-9]+\.?[0-9]*)",
    }
    for k, pat in patterns.items():
        m = re.search(pat, text, flags=re.IGNORECASE)
        if m:
            try:
                scores[k] = float(m.group(1))
            except Exception:
                pass
    return scores


def normalize_item(row: Dict[str, str], instruction_types: List[Dict[str, Any]]) -> Dict[str, Any]:
    prompt = row.get("prompt", "")
    essay = row.get("essay", "")
    evaluation = row.get("evaluation", "")
    band_str = row.get("band", "").strip()
    try:
        band = float(band_str) if band_str else None
    except Exception:
        band = None

    dim_scores = parse_dimension_scores(evaluation)

    item = {
        "prompt": {"text": prompt, "type": identify_question_type(prompt, instruction_types)},
        "essay": {"text": essay, "word_count": len(essay.split())},
        "scores": {
            "overall": band if band is not None else dim_scores.get("overall", 0.0),
            "TR": dim_scores.get("TR"),
            "CC": dim_scores.get("CC"),
            "LR": dim_scores.get("LR"),
            "GRA": dim_scores.get("GRA"),
        },
        "detailed_feedback": {"overall_feedback": evaluation},
        "structure_analysis": {},
        "vocabulary_highlights": [],
        "grammar_features": [],
    }
    return item


def process_csv_file(path: Path, instruction_types: List[Dict[str, Any]], buckets: Dict[str, List[Dict[str, Any]]], by_type: Dict[str, List[Dict[str, Any]]]):
    with path.open("r", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            item = normalize_item(row, instruction_types)
            # Add to band bucket
            band = item.get("scores", {}).get("overall")
            for name, pred in BAND_BUCKETS.items():
                if pred(band):
                    if len(buckets[name]) < MAX_PER_FILE:
                        buckets[name].append(item)
                    break
            # Add to type bucket
            etype = item.get("prompt", {}).get("type", "Opinion")
            if len(by_type.setdefault(etype, [])) < MAX_PER_FILE:
                by_type[etype].append(item)


def main():
    instruction_types = load_instruction_types()

    # Collect data
    buckets = {"high": [], "mid": [], "low": []}
    by_type: Dict[str, List[Dict[str, Any]]] = {}

    csv_files = [p for p in DATA_DIR.glob("*.csv") if p.name.endswith(".csv")]
    for p in csv_files:
        process_csv_file(p, instruction_types, buckets, by_type)

    # Write outputs expected by EnhancedDataLoader
    out_dir = DATA_DIR
    (out_dir / "cleaned_task2_high_band.json").write_text(
        json.dumps(buckets["high"], ensure_ascii=False, indent=2), encoding="utf-8"
    )
    (out_dir / "cleaned_task2_mid_band.json").write_text(
        json.dumps(buckets["mid"], ensure_ascii=False, indent=2), encoding="utf-8"
    )
    (out_dir / "cleaned_task2_low_band.json").write_text(
        json.dumps(buckets["low"], ensure_ascii=False, indent=2), encoding="utf-8"
    )

    # Per-type files (map display to filename suffix)
    type_filename = {
        "Agree or Disagree": "agree_disagree",
        "Discuss Both Views": "discuss_both",
        "Advantages and Disadvantages": "advantages_disadvantages",
        "Problem and Solution": "problem_solution",
        "Two-part Question": "two_part_question",
        "Opinion": "opinion",
    }
    for disp, items in by_type.items():
        suffix = type_filename.get(disp, re.sub(r"[^a-z0-9_]+", "_", disp.lower()).strip("_"))
        (out_dir / f"cleaned_task2_{suffix}.json").write_text(
            json.dumps(items, ensure_ascii=False, indent=2), encoding="utf-8"
        )

    print("[convert_task2_csv] Generated:")
    for name in [
        "cleaned_task2_high_band.json",
        "cleaned_task2_mid_band.json",
        "cleaned_task2_low_band.json",
    ]:
        p = out_dir / name
        print(f" - {p.relative_to(ROOT)} ({p.stat().st_size} bytes)")
    for disp in sorted(by_type.keys()):
        suffix = type_filename.get(disp, re.sub(r"[^a-z0-9_]+", "_", disp.lower()).strip("_"))
        p = out_dir / f"cleaned_task2_{suffix}.json"
        print(f" - {p.relative_to(ROOT)} ({p.stat().st_size} bytes)")


if __name__ == "__main__":
    main()

