from pydantic import BaseModel

class AssetResponse(BaseModel):
    asset_name: str
    health_score: float
    status: str
    anomaly_score: float
