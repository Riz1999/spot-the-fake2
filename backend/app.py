from fastapi import FastAPI
from pydantic import BaseModel, HttpUrl
from backend.collector.fetch import render_page
from backend.features import url_meta, nlp_text, vision_ui
from backend.models.inference import infer_all
from backend.utils.explain import make_explanation

app = FastAPI(title="Spot the Fake (LLM)")

class AnalyzeRequest(BaseModel):
    url: HttpUrl

@app.get("/health")
def health():
    return {"ok": True}

@app.post("/analyze_url")
async def analyze_url(req: AnalyzeRequest):
    page = await render_page(str(req.url))
    feats = {}
    feats.update(url_meta.extract(str(req.url), page))
    feats.update(nlp_text.extract(page.get("visible_text","")))
    feats.update(vision_ui.extract(page.get("screenshot_path","")))
    pred = infer_all(feats, page)
    why = make_explanation(pred, feats, page)
    return {"url": str(req.url), **pred, "evidence": why}
