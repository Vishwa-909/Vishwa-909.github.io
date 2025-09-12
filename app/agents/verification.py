
from typing import Dict, List

class VerificationAgent:
    def __init__(self, top_k: int = 3):
        self.top_k = top_k

    def source_credibility(self, claim: str) -> Dict:
        reputable = ["rbi.org.in", "pib.gov.in", "who.int", "un.org", "reuters.com", "bbc.com"]
        hits = [d for d in reputable if d in claim.lower()]
        score = 0.7 + 0.1 * min(len(hits), 3) if hits else 0.5
        return {"name": "source_credibility", "score": score, "hits": hits}

    def cross_reference(self, claim: str) -> Dict:
        has_num = any(ch.isdigit() for ch in claim)
        score = 0.65 if has_num else 0.55
        cites = [f"[stub] corroboration_{i}" for i in range(1, min(self.top_k, 3)+1)]
        return {"name": "cross_reference", "score": score, "citations": cites}

    def wikipedia_anchor(self, claim: str) -> Dict:
        tokens = [t for t in claim.split() if t[:1].isupper() and len(t) > 3]
        score = 0.6 + 0.05*min(len(tokens), 4)
        return {"name": "wikipedia_anchor", "score": score, "entities": tokens}

    def llm_coherence(self, claim: str) -> Dict:
        temporal_terms = ["today", "yesterday", "tomorrow", "this year", "last year"]
        has_temporal = any(t in claim.lower() for t in temporal_terms)
        score = 0.6 if has_temporal else 0.55
        return {"name": "llm_coherence", "score": score, "temporal_flag": has_temporal}

    def verify_claim(self, claim: str) -> Dict:
        signals = {}
        parts: List[Dict] = []
        for fn in [self.source_credibility, self.cross_reference, self.wikipedia_anchor, self.llm_coherence]:
            r = fn(claim)
            parts.append(r)
            signals[r["name"]] = r

        weights = {"source_credibility": 0.25, "cross_reference": 0.35, "wikipedia_anchor": 0.2, "llm_coherence": 0.2}
        score = sum(weights[p["name"]] * p["score"] for p in parts)

        verdict = "Likely True" if score >= 0.7 else "Unclear" if score >= 0.55 else "Likely False"
        citations = []
        for p in parts:
            if "citations" in p:
                citations.extend(p["citations"])
        return {"claim": claim, "score": score, "verdict": verdict, "signals": signals, "citations": citations}
