import os
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
import requests

app = FastAPI(title="Mapora Backend", version="1.0")

# CORS：先全開，之後再縮
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # 可改成你的前端網址
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

GOOGLE_KEY = os.getenv("GOOGLE_MAPS_API_KEY", "")

@app.get("/ping")
def ping():
    return {
        "ok": True,
        "google_key_loaded": bool(GOOGLE_KEY),
        "llm_enabled": os.getenv("OV_LLM_DISABLE", "1") == "0"
    }

@app.get("/search")
def search(q: str, lat: float, lng: float, radius: int = 1500):
    if not GOOGLE_KEY:
        raise HTTPException(status_code=500, detail="Missing GOOGLE_MAPS_API_KEY")

    url = "https://maps.googleapis.com/maps/api/place/nearbysearch/json"
    params = dict(
        key=GOOGLE_KEY,
        location=f"{lat},{lng}",
        radius=radius,
        keyword=q,
    )
    r = requests.get(url, params=params, timeout=20)
    data = r.json()
    results_raw = data.get("results", [])

    # 精簡回傳
    results = [{
        "name": x.get("name"),
        "rating": x.get("rating"),
        "user_ratings_total": x.get("user_ratings_total"),
        "place_id": x.get("place_id"),
        "vicinity": x.get("vicinity"),
        "types": x.get("types"),
        "location": x.get("geometry", {}).get("location", {}),
        "price_level": x.get("price_level"),
    } for x in results_raw]

    return {
        "ok": True,
        "status": data.get("status"),
        "count": len(results),
        "results": results
    }
