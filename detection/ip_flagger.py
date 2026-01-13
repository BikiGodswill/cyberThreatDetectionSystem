def flag_suspicious_ips(detections, threshold=3):
    ip_count = {}

    for item in detections:
        ip = item["ip"]
        ip_count[ip] = ip_count.get(ip, 0) + 1

    suspicious_ips = {
        ip: count for ip, count in ip_count.items() if count >= threshold
    }

    return suspicious_ips
