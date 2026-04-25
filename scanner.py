import json
from rules import (
    check_public_access,
    check_encryption,
    check_logging,
    check_name,
    check_resource_type
)

checks = [
    check_public_access,
    check_encryption,
    check_logging,
    check_name,
    check_resource_type
]

def scan_config(file_path):
    with open(file_path, "r") as f:
        configs = json.load(f)

    findings = []

    # If single object → convert to list
    if isinstance(configs, dict):
        configs = [configs]

    for config in configs:
        if not isinstance(config, dict):
            continue

        for check in checks:
            result = check(config)
            if result:
                result["resource"] = config.get("name", "unknown")
                findings.append(result)

    return findings


def calculate_score(findings):
    score = 100

    for f in findings:
        if f["severity"] == "HIGH":
            score -= 20
        elif f["severity"] == "MEDIUM":
            score -= 10
        elif f["severity"] == "LOW":
            score -= 5

    return max(score, 0)