from backend.config import LLM_JUDGE_ENABLED, LLM_BAND_LOW, LLM_BAND_HIGH, LLM_MAX_TEXT_LEN
from backend.models.llm_judge import judge_with_llm

# Stub fusion logic; replace with trained models and proper probabilities.
def infer_all(feats: dict, page: dict = None):
    tabular = 0.5
    nlp = min(1.0, 0.2 * feats.get("nlp_hit_count", 0))
    vision = feats.get("ui_sim_top", 0.0) * 0.3
    meta_boost = 0.1 if feats.get("tld_risky", 0) else 0.0
    final = 0.45*tabular + 0.30*nlp + 0.20*vision + meta_boost*0.05

    llm_info = None
    if LLM_JUDGE_ENABLED and LLM_BAND_LOW <= final <= LLM_BAND_HIGH and page is not None:
        llm_info = judge_with_llm(page.get("visible_text","")[:LLM_MAX_TEXT_LEN], feats)
        bump_map = {"benign": -0.05, "suspicious": 0.05, "phishing": 0.12, "scam": 0.12}
        bump = bump_map.get(llm_info.get("risk_vote","benign"), 0.0) * float(llm_info.get("confidence", 0.7))
        final = min(max(final + bump, 0.0), 1.0)

    label = "phishing" if final >= 0.70 else ("suspicious" if final >= 0.60 else "benign")
    out = {"label": label, "score": round(float(final), 2), "per_mod": {"tab": tabular, "nlp": nlp, "vision": vision}}
    if llm_info:
        out["llm"] = llm_info
    return out
