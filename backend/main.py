from fastapi import FastAPI
from services import analyze_asset
from schemas import AssetResponse

app = FastAPI(title="Project Sentinel API")

@app.get("/asset/{asset_name}", response_model=AssetResponse)
def get_asset(asset_name: str):
    return analyze_asset(asset_name)
