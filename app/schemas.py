from pydantic import BaseModel
from typing import Dict,Any

class LogRequest(BaseModel):
    input_data: dict[str, Any]
    output_data: dict[str, Any]
    score: float

