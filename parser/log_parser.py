from rules.regex_rules import REGEX_RULES

def parse_logs(log_file):
    detections = []

    with open(log_file, "r") as file:
        for line in file:
            for threat, pattern in REGEX_RULES.items():
                match = pattern.search(line)
                if match:
                    ip = match.group(1) if match.groups() else "UNKNOWN"
                    detections.append({
                        "threat": threat,
                        "ip": ip,
                        "log": line.strip()
                    })
    return detections
