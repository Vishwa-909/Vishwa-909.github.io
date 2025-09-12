
import streamlit as st
from agents.ingestion import IngestionAgent
from agents.claim_parser import ClaimParsingAgent
from agents.verification import VerificationAgent
from agents.aggregator import AggregatorAgent
from services.vastavai import VastavAIMediaChecker

st.set_page_config(page_title="Misinformation Firewall", layout="wide")

st.title("🛡️ Misinformation Firewall — Multi‑Agent Fact Verification")
st.caption("Real-time claim verification with explainability, provenance & optional deepfake checks (VastavAI).")

with st.sidebar:
    st.header("Settings")
    top_k = st.slider("Max cross-references (top_k)", 1, 10, 3)
    use_vastav = st.checkbox("Enable VastavAI deepfake checks (for media URLs)", value=False)
    vastav_api_key = st.text_input("VastavAI API Key", type="password") if use_vastav else None
    st.markdown("---")
    st.write("⚙️ This is a demo. Replace stubs with real APIs (Wikipedia, news, LLMs) for full power.")

tab1, tab2 = st.tabs(["🔎 Verify a claim", "🖼️ Check media provenance"])

with tab1:
    st.subheader("Text Claim")
    claim_text = st.text_area("Enter a headline or claim to verify", height=120, placeholder="e.g., 'The RBI reduced repo rate by 50 bps today.'")
    if st.button("Run Verification", type="primary", use_container_width=True):
        if not claim_text.strip():
            st.warning("Please enter a claim first.")
        else:
            ingest = IngestionAgent()
            parser = ClaimParsingAgent()
            verify = VerificationAgent(top_k=top_k)
            fuse = AggregatorAgent()

            raw_items = ingest.fetch_inputs(claim_text)
            parsed_claims = parser.extract_claims(raw_items)

            results = []
            for c in parsed_claims:
                verdict = verify.verify_claim(c)
                results.append(verdict)

            final = fuse.fuse(results)

            st.success(f"Final Verdict: **{final['verdict']}**  |  Confidence: **{final['confidence']:.2f}**")
            st.markdown("### Evidence & Reasoning")
            for i, r in enumerate(results, 1):
                with st.expander(f"Claim Segment {i}: {r['claim']}"):
                    st.write(f"**Verdict:** {r['verdict']}  |  **Score:** {r['score']:.2f}")
                    st.write("**Signals:**")
                    st.json(r['signals'])
                    if r.get("citations"):
                        st.write("**Citations:**")
                        for cit in r["citations"]:
                            st.write(f"- {cit}")
            st.caption("Note: This demo uses local heuristics & stubs. Integrate real sources for production.")

with tab2:
    st.subheader("Media URL (image/video)")
    media_url = st.text_input("Paste an image/video URL (e.g., from Twitter/X or news)")
    if st.button("Analyze Media", use_container_width=True):
        if not media_url.strip():
            st.warning("Please provide a media URL.")
        else:
            if not use_vastav or not vastav_api_key:
                st.error("Enable VastavAI in the sidebar and provide an API key to run this check.")
            else:
                checker = VastavAIMediaChecker(api_key=vastav_api_key)
                report = checker.check_media(media_url)
                if report.get("error"):
                    st.error(report["error"])
                else:
                    st.write("### VastavAI Verdict")
                    st.json(report)
                    if report.get("risk_level", "").lower() in ["high", "medium"]:
                        st.warning("⚠️ Media shows signs of manipulation. Use caution and seek corroboration.")
                    else:
                        st.success("✅ No strong indicators of manipulation detected by VastavAI.")
