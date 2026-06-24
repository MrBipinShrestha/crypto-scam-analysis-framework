#!/usr/bin/env python3
"""
Scam Timeline Visualizer
Generates an HTML timeline from evidence log CSV.
Usage: python timeline.py --input evidence_log.csv --output timeline.html
"""

import csv
import argparse
from datetime import datetime

HTML_TEMPLATE = """<!DOCTYPE html>
<html>
<head>
<title>Scam Timeline</title>
<style>
body {{ font-family: Arial, sans-serif; max-width: 800px; margin: 40px auto; }}
.event {{ border-left: 3px solid #e74c3c; padding: 10px 20px; margin: 10px 0; }}
.date {{ color: #666; font-size: 0.9em; }}
.high {{ border-color: #e74c3c; }}
.medium {{ border-color: #f39c12; }}
.low {{ border-color: #27ae60; }}
</style>
</head>
<body>
<h1>Scam Timeline Analysis</h1>
{events}
</body>
</html>"""

def build_timeline(input_file, output_file):
    events_html = ""
    try:
        with open(input_file, newline='') as f:
            reader = csv.DictReader(f)
            for row in reader:
                impact = row.get('impact', 'low').lower()
                events_html += f"""
<div class="event {impact}">
  <div class="date">{row.get('date', '')}</div>
  <strong>{row.get('event', '')}</strong>
  <p>Category: {row.get('category', '')}</p>
</div>"""
    except FileNotFoundError:
        print(f"Input file {input_file} not found. Using sample data.")
        events_html = "<div class='event high'><div class='date'>Sample</div><strong>Sample Event</strong></div>"

    html = HTML_TEMPLATE.format(events=events_html)
    with open(output_file, 'w') as f:
        f.write(html)
    print(f"Timeline saved to {output_file}")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Scam Timeline Visualizer")
    parser.add_argument("--input", default="evidence_log.csv")
    parser.add_argument("--output", default="timeline.html")
    args = parser.parse_args()
    build_timeline(args.input, args.output)
