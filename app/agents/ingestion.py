
from typing import List, Dict

class IngestionAgent:
    def fetch_inputs(self, user_text: str) -> List[Dict]:
        return [{
            "source": "user_input",
            "text": user_text.strip(),
            "metadata": {"ingested_from": "ui", "lang": "en"}
        }]
