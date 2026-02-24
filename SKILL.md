---
name: skill-detector
version: 1.0.0
description: Your AI skill factory. Watches workflows, spots patterns, and auto-drafts complete skills. Audits existing skills and recommends improvements.
author: Kyle Baker
---

# Skill Detector

**Your personal AI skill factory.**

Skill Detector passively analyzes your OpenClaw usage, identifies repetitive patterns, and automatically drafts complete skills for you. It also audits your existing skills, finds gaps, and recommends improvements.

## What It Does

### 🔍 Pattern Detection
- Monitors your conversation patterns
- Identifies repetitive tasks
- Detects workflows you perform frequently
- Recognizes common requests

### 📝 Auto-Drafting
- Generates complete skill code
- Creates SKILL.md documentation
- Builds tool definitions
- Suggests installation instructions

### 🔎 Skill Auditing
- Analyzes your existing skills
- Finds missing functionality
- Identifies skill conflicts
- Suggests improvements

### 💡 Smart Recommendations
- Suggests new skills based on usage
- Recommends skill updates
- Proposes skill combinations
- Identifies skill gaps

## Usage

```bash
# Analyze recent conversations for patterns
skill-detector analyze --days 7

# Generate skill draft from pattern
skill-detector draft --pattern "home-assistant"

# Audit existing skills
skill-detector audit

# Get recommendations
skill-detector recommend

# Interactive mode - continuous monitoring
skill-detector watch
```

## How It Works

1. **Pattern Analysis** - Scans conversation history for repetitive tasks
2. **Intent Recognition** - Identifies what you're trying to accomplish
3. **Skill Generation** - Creates complete, working skill code
4. **Gap Analysis** - Compares existing skills to your needs
5. **Continuous Learning** - Improves recommendations over time

## Example Output

```
📊 Analysis Complete

Patterns Detected (last 7 days):
  • Home Assistant automation (23 times)
  • GitHub repository management (15 times)
  • File organization (12 times)

💡 Recommendations:
  • Create "ha-automation-manager" skill
  • Update "github-tools" skill with PR templates
  • Build "smart-organizer" skill for files

📝 Drafts Ready:
  • ha-automation-manager (95% confidence)
  • github-pr-manager (87% confidence)

🔎 Skill Audit:
  • "weather" skill: Missing severe weather alerts
  • "github" skill: Could add issue templates
```
