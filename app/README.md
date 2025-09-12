
# Misinformation Firewall — Multi‑Agent Fact Verification (MumbaiHacks)

A Streamlit demo app that verifies claims using a multi‑agent pipeline and optionally checks media provenance using **VastavAI**.

## Features
- Data Ingestion → Claim Parsing → Verification (source credibility, cross‑reference, Wikipedia anchor, LLM coherence) → Aggregation
- Verdict + confidence + signals + citations
- Optional VastavAI deepfake check for media URLs

## Quickstart (Local)
```bash
python -m venv .venv && source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
streamlit run app.py
```

## Deploy (Streamlit Community Cloud)
1. Push this folder to a public GitHub repo.
2. Go to https://share.streamlit.io/ and deploy the repo.
3. Set environment variables if needed (e.g., VASTAVAI_API_KEY).

## Configure VastavAI
- Open the app sidebar, tick **Enable VastavAI**, and paste your API key.
- Update `services/vastavai.py` with the official VastavAI endpoint/fields.
