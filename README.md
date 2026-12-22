# Skill Detector 🎯

[![Buy Me a Coffee](https://cdn.buymeacoffee.com/buttons/v2/default-yellow.png)](https://buymeacoffee.com/goofoo)

**Your AI skill factory.**

Skill Detector watches your OpenClaw workflows, spots repeating patterns, and auto-drafts complete skills for you. It also audits your existing skills, finds gaps, and recommends improvements.

---

## ✨ Features

### 🔍 Pattern Detection
- Analyzes your conversation history
- Identifies repetitive tasks and workflows
- Detects common request patterns
- Tracks usage frequency

### 📝 Auto-Drafting
- Generates complete skill code
- Creates SKILL.md documentation
- Builds tool definitions
- Provides installation instructions

### 🔎 Skill Auditing
- Analyzes existing skills
- Finds missing functionality
- Identifies skill conflicts
- Suggests improvements

### 💡 Smart Recommendations
- Suggests new skills based on usage
- Recommends skill updates
- Proposes skill combinations
- Identifies skill gaps

---

## 🚀 Installation

This skill is already installed at:
```
~/.openclaw/workspace/skills/skill-detector/
```

To use it with OpenClaw, make sure it's loaded by restarting the gateway:
```bash
openclaw gateway restart
```

---

## 📖 Usage

### Analyze Patterns
```
Analyze my usage patterns
Check my conversation history for patterns
What patterns have you detected?
```

### Generate Skill Drafts
```
Generate a skill for home automation
Create a skill draft based on my github workflow
Build a skill for weather checking
```

### Audit Skills
```
Audit my existing skills
Check my skills for issues
What skills need improvement?
```

### Get Recommendations
```
What skills should I create?
Recommend new skills for me
What skills am I missing?
```

### Show Report
```
Show me the skill detector report
Generate a comprehensive report
What's my skill usage report?
```

---

## 🎯 How It Works

1. **Pattern Analysis** - Scans conversation history for repetitive tasks
2. **Intent Recognition** - Identifies what you're trying to accomplish
3. **Skill Generation** - Creates complete, working skill code
4. **Gap Analysis** - Compares existing skills to your needs
5. **Continuous Learning** - Improves recommendations over time

---

## 📊 Example Output

```
📊 Analysis Complete

Patterns Detected (last 7 days):
  • home-automation: 23 occurrences (5 examples)
  • git-operation: 15 occurrences (3 examples)
  • file-creation: 12 occurrences (4 examples)

💡 Recommendations:
  • Create "ha-automation-manager" skill (confidence: 95%)
  • Update "github-tools" skill with PR templates (confidence: 87%)
  • Build "smart-organizer" skill for files (confidence: 82%)

📝 Ready Drafts:
  • ha-automation-manager
  • github-pr-manager

🔎 Skill Audit:
  • "weather" skill: Missing severe weather alerts
  • "github" skill: Could add issue templates
```

---

## 🔧 Pattern Detection

The skill detects common patterns like:

| Pattern | Detected From | Example |
|---------|---------------|---------|
| `weather-check` | "check weather", "get temperature" | "What's the weather?" |
| `home-automation` | "turn on lights", "switch off" | "Turn on kitchen lights" |
| `file-creation` | "create file", "make folder" | "Create a new folder" |
| `file-search` | "search file", "find document" | "Find my resume" |
| `git-operation` | "git commit", "github push" | "Push to GitHub" |
| `installation` | "install app", "setup tool" | "Install Docker" |
| `backup-task` | "backup data", "export config" | "Backup my files" |
| `system-restart` | "restart service", "reboot system" | "Restart OpenClaw" |
| `update-task` | "update skill", "upgrade tool" | "Update all skills" |
| `list-inventory` | "list skills", "show apps" | "What skills do I have?" |

---

## 🛠️ Technical Details

### Files
- `detector.py` - Main analysis engine (403 lines)
- `SKILL.md` - Skill manifest
- `tools.yaml` - OpenClaw tool definitions
- `_meta.json` - Metadata

### Data Storage
Patterns and drafts are stored in:
```
~/.openclaw/workspace/detected_patterns.json
```

### No External Dependencies
Uses only Python standard library:
- `json` - Data storage
- `re` - Pattern matching
- `os`/`pathlib` - File operations
- `collections` - Data structures

---

## 📝 Generated Skill Structure

When Skill Detector creates a draft, it generates:

```
skill-name/
├── SKILL.md              # Documentation
├── skill_name.py         # Main script
└── tools.yaml            # Tool definitions
```

The generated code includes:
- Function stubs based on your usage
- Documentation with your actual examples
- Keyword extraction from your conversations
- TODO comments for customization

---

## 🎓 Tips for Best Results

1. **Use consistently** - The more you use OpenClaw, the better patterns it detects
2. **Be specific** - Clear requests help identify patterns
3. **Review drafts** - Generated skills are starting points, customize as needed
4. **Run regularly** - Run `analyze` weekly to catch new patterns
5. **Check gaps** - The audit finds skills you're missing

---

## 🔒 Privacy

Skill Detector only analyzes:
- Your OpenClaw conversation history (memory files)
- Your installed skills (local files)

It does NOT:
- Send data to external servers
- Access files outside OpenClaw workspace
- Store conversation content (only pattern metadata)

---

## 🐛 Troubleshooting

### "No patterns detected"
- Use OpenClaw more regularly
- Try analyzing more days: `--days 30`
- Be consistent in how you phrase requests

### "Draft confidence is low"
- Use the pattern more frequently
- Be consistent in your wording
- Wait for more examples to accumulate

### "Skill audit shows no gaps"
- You may have all needed skills!
- Try requesting new types of tasks
- Check back after adding new skills

---

## 🚀 Future Enhancements

- [ ] Machine learning for better pattern recognition
- [ ] Integration with ClawHub for skill suggestions
- [ ] Automatic skill installation for high-confidence drafts
- [ ] Skill usage analytics dashboard
- [ ] Pattern sharing between users (anonymized)

---

## 📄 License

MIT License - Free to use, modify, and distribute.

---

## 🙏 Credits

Created by Kyle Baker for the OpenClaw community.

Inspired by the need to automate the automation. 🎯

---

**Start building your skills automatically! 🚀**
