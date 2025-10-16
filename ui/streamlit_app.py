import requests, streamlit as st

st.set_page_config(page_title="Spot the Fake (LLM)", layout="centered")
st.title("Spot the Fake — Demo (LLM hybrid)")

url = st.text_input("Enter a URL to scan", placeholder="https://example.com/login")
if st.button("Scan") and url:
    try:
        r = requests.post("http://localhost:8000/analyze_url", json={"url": url}, timeout=30)
        out = r.json()
        st.metric("Risk score", out.get("score"))
        st.write("**Label:**", out.get("label"))
        st.subheader("Evidence")
        for e in out.get("evidence", []):
            st.write(f"- **{e.get('type')}**: {e.get('reason')} — {e.get('detail','')}")
        if out.get("llm"):
            st.subheader("LLM Judge (debug)")
            st.json(out.get("llm"))
        st.subheader("Raw output")
        st.json(out)
    except Exception as e:
        st.error(str(e))
