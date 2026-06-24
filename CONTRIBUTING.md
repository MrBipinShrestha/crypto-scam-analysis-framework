# Contributing to Crypto Scam Analysis Framework

Thank you for helping expand this resource! We welcome case studies, detection tools, prevention strategies, and research.

## 📋 Guidelines

### Before You Start
- Read the [README.md](README.md)
- Check existing case studies to avoid duplicates
- Review the repository structure
- Ensure content is ethical and doesn't glorify fraud

### Types of Contributions

#### 1. **Case Studies** (Most Needed!)
Real-world scam analyses help defenders recognize patterns.

**What We Need:**
- Scam type (withdrawal-fee, fake mentor, pump-and-dump, etc.)
- Timeline of events
- Attack techniques used (with psychological framework)
- Evidence & findings
- Lessons learned & prevention insights
- Recovery actions taken

**How to Submit:**
1. Copy `case-studies/template/case_template.md`
2. Fill in all sections with your case
3. Include `timeline.json` (structured timeline)
4. Add `attack_flow_diagram.txt` (text ASCII diagram of attack chain)
5. Submit PR to `case-studies/` folder

**Example Structure:**
```
case-studies/
├── 002-[scam-name]/
│   ├── case_summary.md
│   ├── timeline.json
│   ├── attack_flow_diagram.txt
│   ├── evidence_inventory.md
│   └── lessons_learned.md
```

#### 2. **Detection Scripts** (Python 3.8+)
Tools for analyzing scam indicators, timelines, and evidence.

**What We Need:**
- Red flag detection algorithms
- Evidence parser/organizer
- Platform legitimacy checkers
- OSINT automation
- Blockchain transaction analysis

**How to Submit:**
1. Add script to `detection/scripts/`
2. Include docstring with usage
3. Add `requirements.txt` dependencies
4. Include example usage in script comments
5. Submit PR

**Script Template:**
```python
"""
Script Name: [brief_description]
Usage: python script_name.py --input file.json --output report.txt
Author: [Your Name]
License: MIT
"""

import argparse
import json

def main(args):
    """Main function"""
    pass

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="...")
    parser.add_argument("--input", required=True, help="...")
    parser.add_argument("--output", required=True, help="...")
    args = parser.parse_args()
    main(args)
```

#### 3. **Frameworks & Guides**
Cognitive bias maps, attack pattern documentation, prevention strategies.

**What We Need:**
- Detailed framework markdown files
- Checklists & verification sheets
- Policy templates
- Training materials
- Research summaries

**How to Submit:**
1. Add to appropriate subfolder (`frameworks/`, `prevention/`, `recovery/`)
2. Use clear markdown formatting with examples
3. Include citations/references
4. Submit PR

#### 4. **Research & Data**
Statistics, literature, trend analysis, victim demographics.

**What We Need:**
- Scam trend data
- Academic papers/articles
- Victim impact studies
- Global scam statistics
- Emerging attack patterns

**How to Submit:**
1. Add to `research/` folder
2. Include data source/bibliography
3. Add metadata (date, source, relevance)
4. Submit PR

#### 5. **Tools & Interactive Resources**
Dashboards, visualizers, chatbots, automated analyzers.

**What We Need:**
- Timeline visualizers
- Evidence tracking tools
- Platform checkers
- Training simulations
- Victim support bots

**How to Submit:**
1. Create subfolder in `tools/`
2. Include README with setup instructions
3. Add example outputs
4. Submit PR

---

## ✅ Submission Checklist

Before submitting a PR, ensure:

- [ ] Content is ethically sound (defense/education focused)
- [ ] No real names of victims (use anonymized names)
- [ ] Proper file naming (lowercase, hyphens, descriptive)
- [ ] README.md updated (if adding new folder/tool)
- [ ] Code includes docstrings & comments
- [ ] References/sources cited
- [ ] Compliant with MIT license
- [ ] PR description explains what was added & why

---

## 🔍 Code Quality Standards

### Python Scripts
```python
# Must have:
- Docstring at top
- Argument parsing
- Error handling
- Comments for complex logic
- requirements.txt for dependencies

# Style:
- PEP 8 compliant
- Descriptive variable names
- Type hints (optional but appreciated)
```

### Markdown Files
```markdown
# Must have:
- Clear headings hierarchy
- Introduction/summary
- Detailed sections with examples
- Key takeaways/prevention tips
- Citations/references

# Style:
- Consistent formatting
- Code blocks with syntax highlighting
- Bullet points for lists
- Links to related resources
```

---

## 🚀 PR Process

1. **Fork** the repository
2. **Create a branch:** `git checkout -b add/my-contribution`
3. **Make changes** following guidelines above
4. **Test** your code/content
5. **Commit** with descriptive messages:
   ```
   git commit -m "Add case study: [Scam Type]"
   git commit -m "Add detection script: [script_name]"
   ```
6. **Push** to your fork
7. **Submit PR** with:
   - Clear description of what was added
   - Why it's valuable
   - Any relevant links/references

---

## 📝 Case Study Template

Copy this structure for new case studies:

```markdown
# Case Study: [Scam Name/Type]

## Executive Summary
[2-3 sentence overview of the scam and impact]

## Problem Statement
[What fraud occurred and who was victimized]

## Attack Timeline
[Detailed progression from initial contact to loss]

## Analysis of Methods
### [Attack Technique 1]
[Explanation with psychological framework]

### [Attack Technique 2]
[Explanation with psychological framework]

## Evidence Inventory
- Messages/communications
- Screenshots of platforms
- Transaction records
- Fake profiles/accounts

## Red Flags & Warning Signs
- [Red flag 1]
- [Red flag 2]
[List what should have been caught]

## Due Diligence Failures
- [What victim didn't verify]
- [What could have prevented it]

## Recovery Actions
- Immediate (0-72 hours)
- Medium-term (weeks-months)
- Long-term (ongoing)

## Lessons Learned
[Key takeaways for defenders and victims]

## Prevention Strategy
[How to detect/prevent similar scams]

## References
[Citations and sources]
```

---

## 📊 Timeline JSON Format

```json
{
  "case_id": "001",
  "case_name": "Crypto Mentor",
  "attacker_alias": "Victor",
  "victim_alias": "James",
  "scam_type": "Withdrawal-Fee Scam",
  "total_loss": 4000,
  "duration_days": 45,
  "events": [
    {
      "date": "2024-01-15",
      "day": 0,
      "event": "Victim joins crypto group on social media",
      "type": "initial_contact",
      "actor": "victim"
    },
    {
      "date": "2024-01-20",
      "day": 5,
      "event": "Attacker offers private mentorship via DM",
      "type": "relationship_building",
      "technique": ["authority_framing", "social_proof"],
      "actor": "attacker"
    },
    {
      "date": "2024-02-01",
      "day": 17,
      "event": "Victim deposits $1,000",
      "type": "financial_commitment",
      "actor": "victim"
    },
    {
      "date": "2024-03-01",
      "day": 45,
      "event": "Attacker demands $3,000 release fee; disappears",
      "type": "loss",
      "actor": "attacker"
    }
  ]
}
```

---

## 🎯 High-Priority Needs

We're actively seeking:

1. **Case Studies:** Pig-butchering, pump-and-dump, exit scams
2. **Detection Scripts:** Blockchain analyzers, platform validators
3. **Training Materials:** Interactive modules, simulations
4. **Research Data:** Scam trends, victim demographics
5. **Victim Resources:** Support guides, recovery templates

---

## ❓ Questions?

- Check existing issues/PRs
- Open a new issue for discussion
- Email: [your-email]
- Reference relevant sections of README

---

## 🙏 Thank You!

By contributing, you're helping defenders, educators, and victims understand and prevent cryptocurrency fraud. Every case study, script, and prevention guide makes the digital world safer.

**Together, we make fraud harder and defense easier.**

---

*Last Updated: June 2024*
