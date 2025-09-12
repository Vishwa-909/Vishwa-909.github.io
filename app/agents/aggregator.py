
from typing import List, Dict

class AggregatorAgent:
    def fuse(self, results: List[Dict]) -> Dict:
        if not results:
            return {"verdict": "Unclear", "confidence": 0.5}
        avg = sum(r["score"] for r in results) / len(results)
        verdict = "Likely True" if avg >= 0.7 else "Unclear" if avg >= 0.55 else "Likely False"
        return {"verdict": verdict, "confidence": round(avg, 2)}
