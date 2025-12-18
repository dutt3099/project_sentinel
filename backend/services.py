import json
import random

with open("artifacts/anomaly_thresholds.json") as f:
    TH = json.load(f)

def analyze_asset(asset_name: str):
    score = random.uniform(0.1, 0.9)

    if score > TH["critical"]:
        status = "CRITICAL"
    elif score > TH["warning"]:
        status = "WARNING"
    else:
        status = "NORMAL"

    health = max(0.0, 100 - score * 100)

    return {
        "asset_name": asset_name,
        "health_score": round(health, 1),
        "status": status,
        "anomaly_score": round(score, 3)
    }
