from dataclasses import dataclass
from typing import Dict, Any

@dataclass
class LlmVerdict:
    risk_vote: str
    reasons: list
    confidence: float

def sanitize_text(text: str, limit: int = 3000) -> str:
    if not text:
        return ""
    keep = "".join(ch for ch in text if ch == "\n" or 32 <= ord(ch) <= 126)
    return keep[:limit]

def simulate_llm_judgment(text: str, meta: Dict[str, Any]) -> LlmVerdict:
    text_l = (text or "").lower()
    hits = 0
    for p in ["verify your account","urgent","reset password","account suspended","confirm immediately","update billing"]:
        hits += int(p in text_l)
    brand_sim = float(meta.get("ui_sim_top",0.0))
    risky_tld = bool(meta.get("tld_risky",0))
    if brand_sim > 0.85 and hits >= 1:
        return LlmVerdict("phishing", ["High UI similarity + suspicious phrasing"], 0.85)
    if risky_tld and hits >= 1:
        return LlmVerdict("suspicious", ["Risky TLD + suspicious phrasing"], 0.70)
    if hits >= 2:
        return LlmVerdict("suspicious", ["Multiple pressure cues in text"], 0.65)
    return LlmVerdict("benign", ["No strong phishing indicators"], 0.55)

def judge_with_llm(visible_text: str, meta: Dict[str, Any], max_len: int = 3000) -> Dict[str, Any]:
    sanitized = sanitize_text(visible_text or "", limit=max_len)
    verdict = simulate_llm_judgment(sanitized, meta)
    return {"risk_vote": verdict.risk_vote, "reasons": verdict.reasons, "confidence": round(float(verdict.confidence), 2)}
