SUSPICIOUS_PHRASES = [
  "verify your account", "urgent action", "password reset", "account suspended",
  "confirm immediately", "limited time", "update billing", "login to continue",
  "validate your information", "security alert"
]

def extract(text: str):
    text_l = (text or "").lower()
    hits = [p for p in SUSPICIOUS_PHRASES if p in text_l]
    return {"nlp_hit_count": len(hits), "nlp_hits": "|".join(hits)[:300]}
