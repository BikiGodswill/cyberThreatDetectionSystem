import re

REGEX_RULES = {
    "FAILED_LOGIN": re.compile(r"Failed password for .* from (\d+\.\d+\.\d+\.\d+)"),
    "SQL_INJECTION": re.compile(r"(UNION SELECT|OR 1=1|DROP TABLE)", re.IGNORECASE),
    "XSS_ATTACK": re.compile(r"(<script>|alert\()", re.IGNORECASE),
    "PORT_SCAN": re.compile(r"nmap scan from (\d+\.\d+\.\d+\.\d+)")
}
