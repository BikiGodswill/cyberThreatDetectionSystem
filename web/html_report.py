def generate_html_report(detections, suspicious_ips, output_file):
    html = """
    <html>
    <head>
        <title>Threat Detection Report</title>
        <style>
            body { font-family: Arial; }
            table { border-collapse: collapse; width: 100%; }
            th, td { border: 1px solid black; padding: 8px; }
            th { background-color: #f44336; color: white; }
        </style>
    </head>
    <body>
        <h1>Threat Detection Report</h1>

        <h2>Detected Threats</h2>
        <table>
            <tr>
                <th>Threat Type</th>
                <th>IP Address</th>
                <th>Log Entry</th>
            </tr>
    """

    for d in detections:
        html += f"""
        <tr>
            <td>{d['threat']}</td>
            <td>{d['ip']}</td>
            <td>{d['log']}</td>
        </tr>
        """

    html += """
        </table>

        <h2>Suspicious IPs</h2>
        <ul>
    """

    for ip, count in suspicious_ips.items():
        html += f"<li>{ip} — {count} threats</li>"

    html += """
        </ul>
    </body>
    </html>
    """

    with open(output_file, "w") as file:
        file.write(html)
