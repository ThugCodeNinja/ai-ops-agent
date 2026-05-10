from fastapi import FastAPI
from fastapi.responses import StreamingResponse
from pydantic import BaseModel

import json

from app.workflows.incident_workflow import (
    stream_workflow
)

app = FastAPI()


class IncidentRequest(BaseModel):

    logs: str


@app.post("/stream")

def stream_incident(req: IncidentRequest):

    def generate():

        for event in stream_workflow(
            req.logs
        ):

            yield (
                json.dumps(event)
                + "\n"
            )

    return StreamingResponse(
        generate(),
        media_type="text/event-stream"
    )