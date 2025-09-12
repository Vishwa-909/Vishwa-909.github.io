
import re
from typing import List, Dict

class ClaimParsingAgent:
    SEP = re.compile(r'(?<=[.!?])\s+')

    def extract_claims(self, items: List[Dict]) -> List[str]:
        claims = []
        for it in items:
            text = it.get("text", "").strip()
            parts = [p.strip() for p in self.SEP.split(text) if p.strip()]
            for p in parts:
                if len(p.split()) >= 4:
                    claims.append(p)
        return claims or [items[0].get("text", "")]
