def analyze_terraform_error(log_text: str) -> str:

    log_text = log_text.lower()

    if "permission denied" in log_text:
        return "Likely an IAM permission issue with identity involved"
    if "quota exceeded" in log_text:
        return "Cloud quota exceeded.Please check with workspace administrator"
    if "already exists" in log_text:
        return "Resource confict detected, already exists in state"
    
    return "Non standard issue required furthur troubleshooting"