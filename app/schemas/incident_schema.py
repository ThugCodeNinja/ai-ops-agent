from pydantic import BaseModel
from typing import List

class IncidentAnalysis(BaseModel):
    severity: str
    summary: str
    probabale_rca: str
    recommended_action: List[str]
    escalation_required: bool
