from typing import Optional

from pydantic import BaseModel


class TelemetryRequest(BaseModel):
    glucose_value: float
    glucose_unit: str = "mmol/L"
    timestamp: str