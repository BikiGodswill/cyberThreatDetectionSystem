from parser.log_parser import parse_logs
from detection.ip_flagger import flag_suspicious_ips
from web.html_report import generate_html_report

LOG_FILE = "logs/sample.log"
OUTPUT_FILE = "output/report.html"

def main():
    detections = parse_logs(LOG_FILE)
    suspicious_ips = flag_suspicious_ips(detections)
    generate_html_report(detections, suspicious_ips, OUTPUT_FILE)

    print("Threat detection completed.")
    print(f"Report generated: {OUTPUT_FILE}")

if __name__ == "__main__":
    main()
