from app.models.llm import llm
from app.schemas.incident_schema import IncidentAnalysis
from app.tools.terraform_tools import analyze_terraform_error


def run_incident_analysis(log_text: str):

    terraform_hint = analyze_terraform_error(log_text)

    structured_llm = llm.with_structured_output(
        IncidentAnalysis
    )

    prompt = f"""
    You are a senior cloud SRE AI assistant.

    Analyze the incident logs.

    Terraform Hint:
    {terraform_hint}

    Incident Logs:
    {log_text}

    Provide:
    - severity
    - summary
    - probable root cause
    - recommended actions
    - escalation requirement
    """

    response = structured_llm.invoke(prompt)

    return response