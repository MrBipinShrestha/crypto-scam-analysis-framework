#!/usr/bin/env python3
"""
Scam Indicator Analyzer
Analyzes a suspected scam case and scores red flags.
Usage: python scam_indicator_analyzer.py --input case.json
"""

import json
import argparse
import sys
from colorama import Fore, Style, init

init(autoreset=True)

RED_FLAGS = {
    "unsolicited_contact": 2,
    "guaranteed_returns": 3,
    "unverified_credentials": 2,
    "urgency_pressure": 2,
    "withdrawal_fee_demanded": 4,
    "platform_unregulated": 3,
    "domain_new": 2,
    "crypto_only_payment": 2,
    "no_video_call": 1,
    "secretive": 2,
}

def analyze(case_data):
    score = 0
    triggered = []
    for flag in case_data.get("red_flags", []):
        if flag in RED_FLAGS:
            score += RED_FLAGS[flag]
            triggered.append(flag)
    return score, triggered

def verdict(score):
    if score >= 10:
        return Fore.RED + "VERY HIGH RISK — Almost certainly a scam"
    elif score >= 6:
        return Fore.YELLOW + "HIGH RISK — Do not proceed"
    elif score >= 3:
        return Fore.YELLOW + "MODERATE RISK — Verify independently"
    else:
        return Fore.GREEN + "LOW RISK — Exercise caution"

def main():
    parser = argparse.ArgumentParser(description="Scam Indicator Analyzer")
    parser.add_argument("--input", required=True, help="Path to case JSON file")
    args = parser.parse_args()

    try:
        with open(args.input) as f:
            case = json.load(f)
    except FileNotFoundError:
        print(f"Error: File {args.input} not found.")
        sys.exit(1)

    score, triggered = analyze(case)

    print(f"\n{'='*50}")
    print(f"SCAM INDICATOR ANALYSIS")
    print(f"Case: {case.get('case_id', 'Unknown')}")
    print(f"{'='*50}")
    print(f"Red flags triggered: {len(triggered)}")
    for flag in triggered:
        print(f"  {Fore.RED}✗ {flag} (+{RED_FLAGS[flag]})")
    print(f"\nTotal risk score: {score}")
    print(f"Verdict: {verdict(score)}")
    print(f"{'='*50}\n")

if __name__ == "__main__":
    main()
