# Cryptocurrency Scam Analysis Framework

**A data-driven, evidence-based framework for analyzing cryptocurrency investment fraud, identifying attack patterns, and implementing multi-layered recovery & prevention strategies.**

![License](https://img.shields.io/badge/license-MIT-blue.svg)
![Python](https://img.shields.io/badge/python-3.8%2B-brightgreen.svg)
![Status](https://img.shields.io/badge/status-Active-brightgreen.svg)

---

## 🎯 Overview

This framework combines **psychological analysis**, **technical investigation**, and **recovery protocols** to help defenders, educators, and victims understand cryptocurrency investment scams. It's designed for:

- **SOC Analysts & Incident Responders** — Identify fraud indicators and social engineering patterns
- **Educators** — Teach fraud psychology and defense strategies
- **Fraud Investigators** — Analyze scam infrastructure and victim patterns
- **Victims & Advocates** — Access recovery playbooks and resource guides

### Key Features

✅ **Case Study Database** — Real-world scam breakdowns with MITRE-style attack flows  
✅ **Cognitive Bias Mapping** — Link victim psychology to attacker tactics  
✅ **Detection Toolkit** — Python scripts for analyzing scam indicators  
✅ **Recovery Playbook** — Multi-phase recovery strategy (immediate → long-term)  
✅ **Prevention Framework** — Technical & user-practice controls  
✅ **Interactive Timeline Generator** — Visualize scam progression  
✅ **Educational Resources** — Slides, checklists, and training materials  

---

## 📁 Repository Structure

```
crypto-scam-analysis-framework/
│
├── README.md (this file)
├── LICENSE
├── CONTRIBUTING.md
│
├── case-studies/
│   ├── README.md
│   ├── 001-crypto-mentor/
│   │   ├── case_summary.md
│   │   ├── attack_flow_diagram.txt
│   │   ├── timeline.json
│   │   ├── evidence_inventory.md
│   │   └── lessons_learned.md
│   └── template/
│       └── case_template.md
│
├── frameworks/
│   ├── README.md
│   ├── cognitive-biases/
│   │   ├── bias_map.json
│   │   ├── authority-bias.md
│   │   ├── sunk-cost-fallacy.md
│   │   ├── social-proof.md
│   │   └── FOMO-urgency.md
│   ├── attack-patterns/
│   │   ├── pig-butchering.md
│   │   ├── withdrawal-fee-scams.md
│   │   ├── fake-trading-platforms.md
│   │   └── mentor-romance-schemes.md
│   └── MITRE-style/
│       └── scam_tactics_matrix.md
│
├── detection/
│   ├── README.md
│   ├── scripts/
│   │   ├── scam_indicator_analyzer.py
│   │   ├── timeline_builder.py
│   │   ├── evidence_processor.py
│   │   └── requirements.txt
│   ├── checklist/
│   │   ├── red-flags-checklist.md
│   │   ├── platform-legitimacy-check.md
│   │   └── mentor-verification-sheet.pdf
│   └── templates/
│       └── scam_analysis_template.json
│
├── recovery/
│   ├── README.md
│   ├── immediate-actions-24h.md
│   ├── medium-term-recovery.md
│   ├── long-term-measures.md
│   ├── resource-guide.md
│   └── psychological-support.md
│
├── prevention/
│   ├── README.md
│   ├── technical-controls.md
│   ├── user-practices.md
│   ├── organizational-training/
│   │   ├── awareness-module.md
│   │   ├── financial-literacy.md
│   │   └── slides.pptx
│   └── policy-templates/
│       ├── investment-approval-policy.md
│       └── incident-response-plan.md
│
├── research/
│   ├── README.md
│   ├── literature/
│   │   └── crypto-scam-research.bib
│   ├── statistics/
│   │   ├── 2023-2024-scam-trends.md
│   │   └── victim-demographics.csv
│   └── papers/
│       └── cognitive-exploitation-in-crypto.md
│
├── tools/
│   ├── README.md
│   ├── timeline-visualizer/
│   │   ├── timeline.py
│   │   ├── sample_output.html
│   │   └── README.md
│   ├── evidence-tracker/
│   │   ├── tracker.py
│   │   └── template.json
│   └── victim-support-chatbot/
│       ├── bot.py
│       └── knowledge_base.json
│
├── docs/
│   ├── FAQ.md
│   ├── glossary.md
│   ├── quick-start.md
│   └── contributing-case-studies.md
│
└── examples/
    ├── scam_timeline.json
    ├── evidence_inventory.json
    └── recovery_plan.json
```

---

## 🚀 Quick Start

### 1. Analyze a Scam (5 minutes)
```bash
# Clone and install
git clone https://github.com/yourusername/crypto-scam-analysis-framework.git
cd crypto-scam-analysis-framework
pip install -r detection/scripts/requirements.txt

# Run scam indicator analyzer
python detection/scripts/scam_indicator_analyzer.py --input your_case.json
```

### 2. Review a Case Study
Navigate to `case-studies/001-crypto-mentor/` for a complete breakdown of "The Crypto Mentor" investment fraud including:
- Full timeline
- Attack techniques (authority bias, social proof, sunk-cost)
- Recovery actions
- Prevention strategies

### 3. Access Prevention Checklist
Use `detection/checklist/red-flags-checklist.md` before investing:
- Platform legitimacy verification
- Mentor credential verification
- Warning sign identification

---

## 📊 Case Study: "The Crypto Mentor"

**Summary:** University student James was defrauded of $4,000+ by an attacker posing as a cryptocurrency mentor, using social engineering, fake trading dashboards, and withdrawal fee scams.

**Key Insight:** The scam succeeded not through technical hacking, but by exploiting cognitive biases (authority bias, sunk-cost fallacy, social proof).

**Files:**
- `case-studies/001-crypto-mentor/case_summary.md` — Full narrative
- `case-studies/001-crypto-mentor/timeline.json` — Interactive timeline
- `case-studies/001-crypto-mentor/attack_flow_diagram.txt` — Attack chain

---

## 🛠️ Tools Included

### Scam Indicator Analyzer
Identifies red flags in suspected fraud cases:
```bash
python detection/scripts/scam_indicator_analyzer.py \
  --input suspect_platform.json \
  --output analysis_report.json
```

### Timeline Builder
Constructs chronological scam progression:
```bash
python detection/scripts/timeline_builder.py \
  --evidence evidence_log.csv \
  --output timeline.html
```

### Evidence Processor
Organizes and prioritizes evidence:
```bash
python detection/scripts/evidence_processor.py \
  --files messages.txt screenshots/ transactions.csv \
  --format organized_evidence.json
```

---

## 📚 Key Frameworks

### 1. Cognitive Bias Framework
Maps how scammers exploit psychology:
- **Authority Bias** — Victims trust perceived experts
- **Sunk-Cost Fallacy** — "I've invested this much, I can't lose it"
- **Social Proof** — "Others are making money, so it's real"
- **FOMO/Urgency** — "Limited time offer, act now"

See: `frameworks/cognitive-biases/`

### 2. Attack Pattern Framework
Identifies common scam structures:
- **Pig-Butchering** — Long grooming before money request
- **Withdrawal-Fee Scams** — Release funds locked behind fees
- **Fake Trading Platforms** — Convincing but fake dashboards
- **Mentor/Romance Schemes** — Trust-based relationship fraud

See: `frameworks/attack-patterns/`

### 3. MITRE-Style Scam Tactics Matrix
Crypto fraud mapped to adversary techniques for easier detection.

See: `frameworks/MITRE-style/scam_tactics_matrix.md`

---

## 🔍 Recovery & Prevention

### Immediate Actions (0-72 hours)
- ✅ Preserve evidence (messages, screenshots, transaction IDs)
- ✅ Report to authorities (ACCC, FBI IC3, local law enforcement)
- ✅ Contact banks for chargeback options
- ✅ Document emotional impact

See: `recovery/immediate-actions-24h.md`

### Medium-Term (Weeks-Months)
- 💰 Debt counseling
- 🔐 Identity protection services
- 👮 Police cooperation

See: `recovery/medium-term-recovery.md`

### Long-Term Prevention
- 📚 Financial literacy education
- 🧠 Psychological support
- 🛡️ Regulated exchange policies
- ⏳ Cooling-off periods for decisions

See: `recovery/long-term-measures.md`

---

## 📖 Research & Statistics

- **2020-2023 Trend:** Crypto fraud increased **400%+** globally
- **Average Loss:** USD $10,000+ per victim
- **Primary Targets:** Young adults (18-35), financially inexperienced
- **Red Flag:** Any request for upfront release fees

See: `research/statistics/` for detailed data

---

## 🎓 For Educators

### Training Materials
- Awareness modules: `prevention/organizational-training/awareness-module.md`
- PowerPoint slides: `prevention/organizational-training/slides.pptx`
- Interactive exercises: `prevention/organizational-training/financial-literacy.md`

### Assessment Tools
- Red-flags checklist: `detection/checklist/red-flags-checklist.md`
- Platform legitimacy verification: `detection/checklist/platform-legitimacy-check.md`

---

## 🤝 Contributing

We welcome case studies, detection scripts, and prevention strategies. See `CONTRIBUTING.md` for guidelines.

### How to Submit a Case Study
1. Use `case-studies/template/case_template.md`
2. Include timeline, attack methods, and lessons learned
3. Submit PR to `case-studies/` folder

---

## ⚖️ License & Ethics

**MIT License** — Use freely for education, research, and defense.

### Important Notes
- This framework is for **defense and education only**
- Scam techniques are documented to **prevent** fraud
- All case studies use anonymized names
- Content complies with cybersecurity ethics standards

---

## 📞 Support & Resources

- **Victims:** See `recovery/resource-guide.md` for support hotlines and services
- **Investigators:** See `docs/FAQ.md` for investigation best practices
- **Educators:** See `docs/quick-start.md` for curriculum integration

---

## 🔗 Links

- **ACCC Scamwatch:** https://www.scamwatch.gov.au
- **FBI IC3:** https://www.ic3.gov
- **Australian Cyber Security Centre:** https://www.cyber.gov.au
- **Cointelegraph Fraud Resources:** https://www.cointelegraph.com

---

## 📈 Roadmap

- [ ] Interactive case study dashboard
- [ ] Real-time scam indicator database
- [ ] Automated platform legitimacy checker
- [ ] Victim support chatbot (in progress)
- [ ] OSINT tools for attacker identification
- [ ] Blockchain transaction analyzer

---

**Last Updated:** June 2024  
**Maintained by:** Bipin Shrestha  
**GitHub:** [Your Profile]  
**Questions?** Open an issue or contact via email.

---

*Remember: If it sounds too good to be true, it probably is. When in doubt, seek independent financial advice.*
