from typing import TypedDict
import time

from app.agents.incident_agent import (
    run_incident_analysis
)


class IncidentState(TypedDict):

    logs: str
    analysis: dict


def stream_workflow(logs: str):

    yield {
        "event": "START",
        "message": "Incident analysis started"
    }

    time.sleep(1)

    yield {
        "event": "TERRAFORM_ANALYSIS",
        "message": "Checking Terraform errors"
    }

    time.sleep(1)

    yield {
        "event": "LLM_ANALYSIS",
        "message": "Running local LLM analysis"
    }

    result = run_incident_analysis(logs)

    time.sleep(1)

    yield {
        "event": "GENERATING_RESPONSE",
        "message": "Generating structured output"
    }

    time.sleep(1)

    yield {
        "event": "FINAL_RESULT",
        "data": result.dict()
    }

    yield {
        "event": "END",
        "message": "Workflow completed"
    }