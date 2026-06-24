#!/usr/bin/env python3
"""
Cryptocurrency Scam Indicator Analyzer

Analyzes a case file and identifies red flags, psychological tactics, and scam indicators
commonly found in cryptocurrency investment fraud.

Usage:
    python scam_indicator_analyzer.py --input case_data.json --output report.txt
    
Author: Bipin Shrestha
License: MIT
"""

import json
import argparse
from datetime import datetime
from collections import defaultdict

class ScamIndicatorAnalyzer:
    """Analyzes cryptocurrency scam indicators from case data."""
    
    # Red flags and their severity levels
    RED_FLAGS = {
        "withdrawal_fee": {
            "severity": "CRITICAL",
            "description": "Requests for fees to unlock your own money",
            "relevance_score": 0.95
        },
        "unrealistic_returns": {
            "severity": "CRITICAL",
            "description": "Returns exceeding 50% annually (typical market: 8-12%)",
            "relevance_score": 0.90
        },
        "private_communication_only": {
            "severity": "HIGH",
            "description": "All communication in private channels; no public presence",
            "relevance_score": 0.85
        },
        "no_regulatory_license": {
            "severity": "CRITICAL",
            "description": "No ASIC, FCA, or other regulatory registration",
            "relevance_score": 0.95
        },
        "fake_testimonials": {
            "severity": "HIGH",
            "description": "Unverifiable success stories or screenshots",
            "relevance_score": 0.80
        },
        "urgency_pressure": {
            "severity": "MEDIUM",
            "description": "Time pressure ('Limited spots', '48-hour deadline')",
            "relevance_score": 0.70
        },
        "unverifiable_mentor": {
            "severity": "HIGH",
            "description": "Mentor has no public trading history or credentials",
            "relevance_score": 0.85
        },
        "locked_funds": {
            "severity": "HIGH",
            "description": "Funds inaccessible without additional payment",
            "relevance_score": 0.85
        },
        "incremental_deposits": {
            "severity": "MEDIUM",
            "description": "Repeated requests for additional deposits",
            "relevance_score": 0.75
        },
        "professional_ui_only": {
            "severity": "MEDIUM",
            "description": "Polished interface without regulatory backing",
            "relevance_score": 0.65
        }
    }

    # Cognitive biases commonly exploited
    COGNITIVE_BIASES = {
        "authority_bias": {
            "description": "Victim trusts perceived expert",
            "indicator_keywords": ["mentor", "expert", "professional", "advisor", "guarantee"]
        },
        "sunk_cost_fallacy": {
            "description": "Victim invests more to recover losses",
            "indicator_keywords": ["already invested", "recover", "lock in gains", "fee to withdraw"]
        },
        "social_proof": {
            "description": "Victim trusts actions of others",
            "indicator_keywords": ["students making", "others earning", "join now", "growing group"]
        },
        "fomo": {
            "description": "Fear of missing out on profits",
            "indicator_keywords": ["limited spots", "hurry", "now only", "act fast", "deadline"]
        },
        "confirmation_bias": {
            "description": "Victim seeks evidence confirming beliefs",
            "indicator_keywords": ["proof", "screenshot", "dashboard", "evidence"]
        }
    }

    def __init__(self):
        self.analysis_results = {}
        self.severity_scores = {"CRITICAL": 4, "HIGH": 3, "MEDIUM": 2, "LOW": 1}

    def analyze_case(self, case_data):
        """
        Analyze a case for scam indicators.
        
        Args:
            case_data (dict): Case data in JSON format
            
        Returns:
            dict: Analysis results with identified indicators
        """
        self.analysis_results = {
            "case_id": case_data.get("case_metadata", {}).get("case_id", "Unknown"),
            "analysis_timestamp": datetime.now().isoformat(),
            "red_flags_detected": [],
            "cognitive_biases_detected": [],
            "risk_score": 0,
            "scam_probability": 0,
            "recommendations": []
        }

        # Analyze timeline events
        events = case_data.get("timeline_events", [])
        self._analyze_events(events)

        # Analyze case metadata
        metadata = case_data.get("case_metadata", {})
        self._analyze_metadata(metadata)

        # Analyze financial patterns
        self._analyze_financial_summary(case_data.get("financial_summary", {}))

        # Calculate overall risk score
        self._calculate_risk_score()

        # Generate recommendations
        self._generate_recommendations()

        return self.analysis_results

    def _analyze_events(self, events):
        """Analyze individual events for red flags and biases."""
        print("[*] Analyzing timeline events...")
        
        red_flag_count = defaultdict(int)
        
        for event in events:
            event_type = event.get("event_type", "")
            event_desc = event.get("event_description", "").lower()
            techniques = event.get("techniques", [])
            
            # Check for known red flags
            for technique in techniques:
                technique_lower = technique.lower().replace(" ", "_").replace("-", "_")
                if technique_lower in self.RED_FLAGS:
                    red_flag_count[technique_lower] += 1
                    
                    if event.get("importance") == "critical":
                        self.analysis_results["red_flags_detected"].append({
                            "flag": technique,
                            "severity": self.RED_FLAGS[technique_lower]["severity"],
                            "event_day": event.get("day", 0),
                            "description": self.RED_FLAGS[technique_lower]["description"]
                        })
            
            # Check for psychological biases
            for bias_type, bias_info in self.COGNITIVE_BIASES.items():
                for keyword in bias_info["indicator_keywords"]:
                    if keyword.lower() in event_desc:
                        if bias_type not in [b["bias_type"] for b in self.analysis_results["cognitive_biases_detected"]]:
                            self.analysis_results["cognitive_biases_detected"].append({
                                "bias_type": bias_type,
                                "description": bias_info["description"],
                                "event_day": event.get("day", 0)
                            })

    def _analyze_metadata(self, metadata):
        """Analyze case metadata for patterns."""
        print("[*] Analyzing case metadata...")
        
        duration = metadata.get("duration_days", 0)
        loss = metadata.get("total_financial_loss", 0)
        
        # Identify pattern: short duration with large losses suggests acceleration
        if duration < 60 and loss > 1000:
            self.analysis_results["recommendations"].append(
                "Short duration + large loss indicates high-pressure acceleration tactics"
            )

    def _analyze_financial_summary(self, financial_summary):
        """Analyze financial patterns."""
        print("[*] Analyzing financial patterns...")
        
        initial = financial_summary.get("initial_deposit", 0)
        fee = financial_summary.get("fee_payment", 0)
        fake_balance = financial_summary.get("fake_account_balance", 0)
        
        # Calculate return percentage
        if initial > 0:
            fake_return_pct = ((fake_balance - initial) / initial) * 100
            
            if fake_return_pct > 100:
                self.analysis_results["red_flags_detected"].append({
                    "flag": "Unrealistic Returns",
                    "severity": "CRITICAL",
                    "return_percentage": fake_return_pct,
                    "description": f"{fake_return_pct:.0f}% return (normal market: 8-12% annually)"
                })
        
        # Check for escalating withdrawal fee
        if fee > 0 and initial > 0:
            fee_ratio = fee / initial
            if fee_ratio > 2:
                self.analysis_results["red_flags_detected"].append({
                    "flag": "Escalating Fee Demand",
                    "severity": "CRITICAL",
                    "fee_multiplier": fee_ratio,
                    "description": f"Fee is {fee_ratio:.1f}x the initial investment"
                })

    def _calculate_risk_score(self):
        """Calculate overall risk/scam probability score (0-100)."""
        print("[*] Calculating risk score...")
        
        score = 0
        max_score = 0
        
        # Weight red flags
        for flag in self.analysis_results["red_flags_detected"]:
            severity = flag["severity"]
            if severity in self.severity_scores:
                score += self.severity_scores[severity] * 10
                max_score += 40
        
        # Weight cognitive biases (each adds 10 points)
        bias_count = len(self.analysis_results["cognitive_biases_detected"])
        score += bias_count * 10
        max_score += 40  # Assuming max 4 biases
        
        # Normalize to 0-100
        if max_score > 0:
            risk_percentage = min(100, (score / max_score) * 100)
        else:
            risk_percentage = 0
        
        self.analysis_results["risk_score"] = risk_percentage
        
        # Determine scam probability
        if risk_percentage >= 90:
            self.analysis_results["scam_probability"] = "VERY HIGH (>90%)"
        elif risk_percentage >= 75:
            self.analysis_results["scam_probability"] = "HIGH (75-90%)"
        elif risk_percentage >= 50:
            self.analysis_results["scam_probability"] = "MODERATE (50-75%)"
        else:
            self.analysis_results["scam_probability"] = "LOW (<50%)"

    def _generate_recommendations(self):
        """Generate prevention/recovery recommendations."""
        print("[*] Generating recommendations...")
        
        if len(self.analysis_results["red_flags_detected"]) > 5:
            self.analysis_results["recommendations"].append(
                "Multiple critical red flags: Recommend immediate reporting to authorities (ACCC, AFP, FBI IC3)"
            )
        
        if any(flag["flag"] == "Withdrawal-Fee Scam" for flag in self.analysis_results["red_flags_detected"]):
            self.analysis_results["recommendations"].append(
                "CRITICAL: Withdrawal-fee demand detected. No legitimate platform charges fees to unlock your money."
            )
        
        if any(bias["bias_type"] == "sunk_cost_fallacy" for bias in self.analysis_results["cognitive_biases_detected"]):
            self.analysis_results["recommendations"].append(
                "Sunk-cost fallacy detected: Implement cooling-off periods (24-48 hours) before financial decisions"
            )
        
        self.analysis_results["recommendations"].append(
            "Verify all platform credentials with ASIC, FCA, SEC, or relevant regulator before investing"
        )
        self.analysis_results["recommendations"].append(
            "Never accept unsolicited investment offers, especially via private communication"
        )

    def generate_report(self, format="text"):
        """
        Generate analysis report in specified format.
        
        Args:
            format (str): 'text' or 'json'
            
        Returns:
            str: Formatted report
        """
        if format == "json":
            return json.dumps(self.analysis_results, indent=2)
        
        # Text format
        report = []
        report.append("=" * 80)
        report.append("CRYPTOCURRENCY SCAM INDICATOR ANALYSIS REPORT")
        report.append("=" * 80)
        report.append(f"Analysis Date: {self.analysis_results['analysis_timestamp']}")
        report.append(f"Case ID: {self.analysis_results['case_id']}")
        report.append("")
        
        # Risk Assessment
        report.append("RISK ASSESSMENT")
        report.append("-" * 80)
        report.append(f"Risk Score: {self.analysis_results['risk_score']:.1f}/100")
        report.append(f"Scam Probability: {self.analysis_results['scam_probability']}")
        report.append("")
        
        # Red Flags Detected
        report.append("RED FLAGS DETECTED")
        report.append("-" * 80)
        if self.analysis_results["red_flags_detected"]:
            for i, flag in enumerate(self.analysis_results["red_flags_detected"], 1):
                report.append(f"{i}. {flag['flag']}")
                report.append(f"   Severity: {flag['severity']}")
                report.append(f"   Description: {flag['description']}")
                if "event_day" in flag:
                    report.append(f"   Detected on Day: {flag['event_day']}")
                report.append("")
        else:
            report.append("No critical red flags detected.")
            report.append("")
        
        # Cognitive Biases
        report.append("COGNITIVE BIASES EXPLOITED")
        report.append("-" * 80)
        if self.analysis_results["cognitive_biases_detected"]:
            for i, bias in enumerate(self.analysis_results["cognitive_biases_detected"], 1):
                report.append(f"{i}. {bias['bias_type'].upper()}")
                report.append(f"   Description: {bias['description']}")
                report.append("")
        else:
            report.append("No cognitive biases detected.")
            report.append("")
        
        # Recommendations
        report.append("RECOMMENDATIONS")
        report.append("-" * 80)
        for i, rec in enumerate(self.analysis_results["recommendations"], 1):
            report.append(f"{i}. {rec}")
        report.append("")
        
        report.append("=" * 80)
        report.append("END OF REPORT")
        report.append("=" * 80)
        
        return "\n".join(report)


def main(args):
    """Main function."""
    try:
        # Load case data
        print(f"[+] Loading case data from {args.input}...")
        with open(args.input, 'r') as f:
            case_data = json.load(f)
        
        # Analyze case
        print("[+] Starting scam indicator analysis...")
        analyzer = ScamIndicatorAnalyzer()
        results = analyzer.analyze_case(case_data)
        
        # Generate report
        output_format = "json" if args.output.endswith(".json") else "text"
        report = analyzer.generate_report(format=output_format)
        
        # Save report
        with open(args.output, 'w') as f:
            f.write(report)
        
        print(f"[+] Analysis complete! Report saved to {args.output}")
        
        # Print summary to console
        print("\n" + "=" * 80)
        print("ANALYSIS SUMMARY")
        print("=" * 80)
        print(f"Risk Score: {results['risk_score']:.1f}/100")
        print(f"Scam Probability: {results['scam_probability']}")
        print(f"Red Flags Detected: {len(results['red_flags_detected'])}")
        print(f"Cognitive Biases: {len(results['cognitive_biases_detected'])}")
        print("=" * 80)
        
    except FileNotFoundError:
        print(f"[!] Error: File '{args.input}' not found.")
        exit(1)
    except json.JSONDecodeError:
        print(f"[!] Error: Invalid JSON format in '{args.input}'.")
        exit(1)
    except Exception as e:
        print(f"[!] Error: {str(e)}")
        exit(1)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(
        description="Analyze cryptocurrency scam indicators from case data"
    )
    parser.add_argument(
        "--input",
        required=True,
        help="Input case data file (JSON format)"
    )
    parser.add_argument(
        "--output",
        required=True,
        help="Output report file (text or JSON)"
    )
    
    args = parser.parse_args()
    main(args)
