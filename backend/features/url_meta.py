import tldextract
from collections import Counter

SUSPICIOUS_TLDS = {"zip","kim","xyz","rest","top","work"}

def entropy(s: str):
    if not s:
        return 0.0
    cnt = Counter(s); import math
    return -sum((c/len(s))*math.log2(c/len(s)) for c in cnt.values())

def extract(url: str, page: dict):
    parts = tldextract.extract(url)
    domain = f"{parts.domain}.{parts.suffix}" if parts.suffix else parts.domain
    subd = parts.subdomain or ""
    return {
        "url_len": len(url),
        "url_entropy": entropy(url),
        "has_at": int("@" in url),
        "subdomain_depth": subd.count(".") + (1 if subd else 0),
        "tld_risky": int(parts.suffix in SUSPICIOUS_TLDS),
        "domain_core": domain
    }
