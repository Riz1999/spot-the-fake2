import asyncio
import streamlit as st

# Import pipeline pieces directly (no FastAPI needed)
from backend.collector.fetch import render_page
from backend.features import url_meta, nlp_text, vision_ui
from backend.models.inference import infer_all
from backend.utils.explain import make_explanation

st.set_page_config(page_title="Spot the Fake — Local Streamlit", layout="centered")
st.title("Spot the Fake — Local Streamlit (no API)")

with st.expander("How it works", expanded=False):
    st.markdown(
        "- This app runs everything **locally** inside Streamlit.\n"
        "- It uses Playwright to render the page, then extracts URL/NLP/Vision features, fuses them,\n"
        "  optionally calls the LLM judge for borderline cases, and shows evidence.\n"
        "- You can tweak thresholds in `backend/config.py`."
    )

url = st.text_input("Enter a URL to scan", placeholder="https://example.com/login")
run_btn = st.button("Scan")

async def analyze(url: str):
    page = await render_page(url)
    feats = {}
    feats.update(url_meta.extract(url, page))
    feats.update(nlp_text.extract(page.get("visible_text","")))
    feats.update(vision_ui.extract(page.get("screenshot_path","")))
    pred = infer_all(feats, page)
    why  = make_explanation(pred, feats, page)
    return {"url": url, **pred, "evidence": why}

if run_btn and url:
    with st.spinner("Rendering & analyzing…"):
        try:
            out = asyncio.run(analyze(url))
        except RuntimeError:
            # If already in a running event loop (some Streamlit envs), create a new loop
            loop = asyncio.new_event_loop()
            out = loop.run_until_complete(analyze(url))
            loop.close()
        except Exception as e:
            st.error(f"Analysis failed: {e}")
            st.stop()

    st.success("Done")
    st.metric("Risk score", out.get("score"))
    st.write("**Label:**", out.get("label"))
    if out.get("llm"):
        st.caption(f"LLM Judge → {out['llm'].get('risk_vote')} (conf {out['llm'].get('confidence')})")

    st.subheader("Evidence")
    for e in out.get("evidence", []):
        st.write(f"- **{e.get('type')}**: {e.get('reason')} — {e.get('detail','')}")

    with st.expander("Raw output", expanded=False):
        st.json(out)

st.divider()
st.caption("Tip: Install Playwright with `python -m playwright install chromium` before running.")
