from pathlib import Path
from PIL import Image
import imagehash

BRANDS_DIR = Path(__file__).resolve().parents[2] / "assets" / "brands"

def phash_score(img_path, ref_path):
    try:
        h1 = imagehash.phash(Image.open(img_path))
        h2 = imagehash.phash(Image.open(ref_path))
        return 1 - (h1 - h2)/64.0
    except Exception:
        return 0.0

def extract(screenshot_path: str):
    if not screenshot_path:
        return {"ui_sim_top": 0.0, "ui_sim_brand": ""}
    best_score, best_brand = 0.0, ""
    if BRANDS_DIR.exists():
        for brand_dir in BRANDS_DIR.iterdir():
            ref = brand_dir / "screenshot.png"
            if ref.exists():
                score = phash_score(screenshot_path, ref)
                if score > best_score:
                    best_score, best_brand = score, brand_dir.name
    return {"ui_sim_top": float(round(best_score, 3)), "ui_sim_brand": best_brand}
