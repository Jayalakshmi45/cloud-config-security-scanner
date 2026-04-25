def check_public_access(config):
    if isinstance(config, dict) and config.get("public") is True:
        return {"issue": "Public access enabled", "severity": "HIGH"}

def check_encryption(config):
    if isinstance(config, dict) and config.get("encryption") is False:
        return {"issue": "Encryption disabled", "severity": "MEDIUM"}

def check_logging(config):
    if isinstance(config, dict) and config.get("logging") is False:
        return {"issue": "Logging not enabled", "severity": "LOW"}

def check_name(config):
    if isinstance(config, dict) and not config.get("name"):
        return {"issue": "Resource name missing", "severity": "LOW"}

def check_resource_type(config):
    if isinstance(config, dict) and config.get("resource") not in ["storage_bucket", "database"]:
        return {"issue": "Unknown resource type", "severity": "MEDIUM"}