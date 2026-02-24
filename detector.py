#!/usr/bin/env python3
"""
Skill Detector - AI Skill Factory

Analyzes OpenClaw usage patterns and auto-generates skills.
"""

import os
import sys
import json
import re
import hashlib
from pathlib import Path
from datetime import datetime, timedelta
from collections import Counter, defaultdict
from typing import Dict, List, Optional, Tuple


class SkillDetector:
    """Main Skill Detector class"""
    
    def __init__(self):
        self.workspace = os.path.expanduser("~/.openclaw/workspace")
        self.skills_dir = os.path.join(self.workspace, "skills")
        self.memory_dir = os.path.join(self.workspace, "memory")
        self.patterns_file = os.path.join(self.workspace, "detected_patterns.json")
        self.patterns = self.load_patterns()
        
    def load_patterns(self) -> Dict:
        """Load previously detected patterns"""
        if os.path.exists(self.patterns_file):
            try:
                with open(self.patterns_file, 'r') as f:
                    return json.load(f)
            except:
                pass
        return {"patterns": {}, "suggestions": [], "drafts": {}}
    
    def save_patterns(self):
        """Save detected patterns"""
        os.makedirs(os.path.dirname(self.patterns_file), exist_ok=True)
        with open(self.patterns_file, 'w') as f:
            json.dump(self.patterns, f, indent=2)
    
    def analyze_conversations(self, days: int = 7) -> Dict:
        """Analyze conversation history for patterns"""
        print(f"🔍 Analyzing conversations from last {days} days...")
        
        patterns = defaultdict(lambda: {"count": 0, "examples": [], "keywords": Counter()})
        
        # Scan memory files
        if os.path.exists(self.memory_dir):
            for filename in os.listdir(self.memory_dir):
                if filename.endswith('.md'):
                    filepath = os.path.join(self.memory_dir, filename)
                    try:
                        with open(filepath, 'r') as f:
                            content = f.read()
                            self._extract_patterns(content, patterns)
                    except:
                        pass
        
        # Convert to regular dict
        result = dict(patterns)
        
        # Update patterns storage
        self.patterns["patterns"] = result
        self.patterns["last_analyzed"] = datetime.now().isoformat()
        self.save_patterns()
        
        return result
    
    def _extract_patterns(self, content: str, patterns: Dict):
        """Extract patterns from conversation content"""
        # Common task patterns
        task_patterns = [
            (r'(check|get|show).*(weather|temp)', 'weather-check'),
            (r'(turn|switch).*(on|off).*(light|fan|switch)', 'home-automation'),
            (r'(create|make|new).*(file|folder|directory)', 'file-creation'),
            (r'(search|find|lookup).*(file|doc|document)', 'file-search'),
            (r'(git|github).*(commit|push|pull|clone)', 'git-operation'),
            (r'(install|setup|configure).*(app|tool|skill)', 'installation'),
            (r'(backup|save|export).*(data|file|config)', 'backup-task'),
            (r'(restart|reboot|reload).*(service|app|system)', 'system-restart'),
            (r'(update|upgrade).*(skill|app|tool)', 'update-task'),
            (r'(list|show|get).*(skill|tool|app)', 'list-inventory'),
        ]
        
        for pattern, task_type in task_patterns:
            matches = re.finditer(pattern, content, re.IGNORECASE)
            for match in matches:
                patterns[task_type]["count"] += 1
                # Extract surrounding context
                start = max(0, match.start() - 50)
                end = min(len(content), match.end() + 50)
                context = content[start:end].strip()
                if len(patterns[task_type]["examples"]) < 5:
                    patterns[task_type]["examples"].append(context)
                
                # Extract keywords
                words = re.findall(r'\b\w+\b', context.lower())
                for word in words:
                    if len(word) > 3 and word not in ['this', 'that', 'with', 'from', 'have', 'will']:
                        patterns[task_type]["keywords"][word] += 1
    
    def audit_skills(self) -> Dict:
        """Audit existing skills for gaps and improvements"""
        print("🔎 Auditing existing skills...")
        
        audit = {
            "total_skills": 0,
            "skills": {},
            "gaps": [],
            "recommendations": []
        }
        
        if not os.path.exists(self.skills_dir):
            return audit
        
        for skill_name in os.listdir(self.skills_dir):
            skill_path = os.path.join(self.skills_dir, skill_name)
            if os.path.isdir(skill_path):
                audit["total_skills"] += 1
                skill_info = self._analyze_skill(skill_name, skill_path)
                audit["skills"][skill_name] = skill_info
        
        # Find gaps based on detected patterns
        if self.patterns.get("patterns"):
            top_patterns = sorted(
                self.patterns["patterns"].items(),
                key=lambda x: x[1]["count"],
                reverse=True
            )[:5]
            
            for pattern_name, pattern_data in top_patterns:
                if pattern_data["count"] > 5:  # Threshold
                    # Check if we have a skill for this
                    has_skill = any(
                        pattern_name.replace('-', '') in skill.replace('-', '')
                        for skill in audit["skills"].keys()
                    )
                    if not has_skill:
                        audit["gaps"].append({
                            "pattern": pattern_name,
                            "frequency": pattern_data["count"],
                            "recommendation": f"Consider creating a '{pattern_name}' skill"
                        })
        
        return audit
    
    def _analyze_skill(self, name: str, path: str) -> Dict:
        """Analyze a single skill"""
        info = {
            "has_readme": False,
            "has_scripts": False,
            "has_tools": False,
            "file_count": 0,
            "tool_count": 0,
            "issues": [],
            "suggestions": []
        }
        
        # Check for files
        for root, dirs, files in os.walk(path):
            for file in files:
                info["file_count"] += 1
                if file.lower() in ['readme.md', 'skill.md']:
                    info["has_readme"] = True
                if file.endswith('.py') or file.endswith('.sh'):
                    info["has_scripts"] = True
                if file.endswith('.json') and 'tool' in file.lower():
                    info["has_tools"] = True
                    info["tool_count"] += 1
        
        # Identify issues
        if not info["has_readme"]:
            info["issues"].append("Missing README documentation")
        if not info["has_scripts"] and not info["has_tools"]:
            info["issues"].append("No executable scripts or tools found")
        if info["tool_count"] == 0:
            info["suggestions"].append("Consider adding tool definitions")
        
        return info
    
    def generate_skill_draft(self, pattern_name: str) -> Optional[Dict]:
        """Generate a skill draft based on detected pattern"""
        print(f"📝 Generating skill draft for: {pattern_name}")
        
        pattern_data = self.patterns.get("patterns", {}).get(pattern_name)
        if not pattern_data:
            print(f"  No pattern data found for {pattern_name}")
            return None
        
        # Generate skill name
        skill_name = pattern_name.replace('_', '-')
        
        # Get top keywords
        top_keywords = pattern_data.get("keywords", {})
        top_words = [word for word, count in 
                     sorted(top_keywords.items(), key=lambda x: x[1], reverse=True)[:5]]
        
        # Create skill draft
        draft = {
            "name": skill_name,
            "version": "1.0.0",
            "description": f"Auto-generated skill for {pattern_name.replace('-', ' ')}",
            "keywords": top_words,
            "confidence": min(100, pattern_data["count"] * 5),  # Simple confidence score
            "generated_at": datetime.now().isoformat(),
            "files": {}
        }
        
        # Generate SKILL.md
        draft["files"]["SKILL.md"] = self._generate_skill_md(skill_name, pattern_data, top_words)
        
        # Generate Python script
        draft["files"][f"{skill_name.replace('-', '_')}.py"] = self._generate_python_script(skill_name, pattern_data)
        
        # Store draft
        self.patterns["drafts"][skill_name] = draft
        self.save_patterns()
        
        return draft
    
    def _generate_skill_md(self, name: str, pattern_data: Dict, keywords: List) -> str:
        """Generate SKILL.md content"""
        examples = pattern_data.get("examples", [])
        example_text = "\n".join([f"- {ex[:80]}..." for ex in examples[:3]])
        
        return f"""---
name: {name}
version: 1.0.0
description: Auto-generated skill for {name.replace('-', ' ')}. Detected from usage patterns.
author: Skill Detector
---

# {name.replace('-', ' ').title()}

Auto-generated skill based on detected usage patterns.

## Purpose

This skill was automatically generated by Skill Detector based on your frequent usage patterns.

## Usage

Examples of how this skill is typically used:
{example_text}

## Keywords

{', '.join(keywords)}

## Tools

- `execute_{name.replace('-', '_')}` - Main tool for this skill

## Note

This is an auto-generated skill. Please review and customize as needed.
"""
    
    def _generate_python_script(self, name: str, pattern_data: Dict) -> str:
        """Generate Python script content"""
        examples = pattern_data.get("examples", [])
        
        # Generate function based on examples
        function_body = "    # TODO: Implement based on usage patterns\n"
        function_body += "    # Examples from your usage:\n"
        for ex in examples[:3]:
            function_body += f"    # - {ex[:60]}...\n"
        function_body += "    pass"
        
        return f"""#!/usr/bin/env python3
\"\"\"
Auto-generated skill: {name}
Generated by Skill Detector
\"\"\"

import os
import sys

def execute_{name.replace('-', '_')}():
    \"\"\"
    Execute {name.replace('-', ' ')} operation
    \"\"\"
{function_body}

if __name__ == "__main__":
    result = execute_{name.replace('-', '_')}()
    print(result)
"""
    
    def get_recommendations(self) -> List[Dict]:
        """Get skill recommendations based on analysis"""
        recommendations = []
        
        # Get top patterns without skills
        if self.patterns.get("patterns"):
            for pattern_name, pattern_data in self.patterns["patterns"].items():
                if pattern_data["count"] > 3:  # Threshold
                    # Check if draft exists
                    draft_exists = pattern_name in self.patterns.get("drafts", {})
                    
                    recommendations.append({
                        "pattern": pattern_name,
                        "frequency": pattern_data["count"],
                        "confidence": min(100, pattern_data["count"] * 5),
                        "draft_exists": draft_exists,
                        "action": "review_draft" if draft_exists else "generate_draft"
                    })
        
        # Sort by frequency
        recommendations.sort(key=lambda x: x["frequency"], reverse=True)
        
        return recommendations[:10]  # Top 10
    
    def print_report(self):
        """Print comprehensive report"""
        print("\n" + "="*60)
        print("📊 SKILL DETECTOR REPORT")
        print("="*60)
        
        # Patterns section
        if self.patterns.get("patterns"):
            print("\n🔍 DETECTED PATTERNS:")
            sorted_patterns = sorted(
                self.patterns["patterns"].items(),
                key=lambda x: x[1]["count"],
                reverse=True
            )[:10]
            
            for pattern_name, pattern_data in sorted_patterns:
                count = pattern_data["count"]
                examples = len(pattern_data.get("examples", []))
                print(f"  • {pattern_name}: {count} occurrences ({examples} examples)")
        
        # Recommendations
        recommendations = self.get_recommendations()
        if recommendations:
            print("\n💡 RECOMMENDATIONS:")
            for rec in recommendations[:5]:
                status = "✓ Draft ready" if rec["draft_exists"] else "○ Generate draft"
                print(f"  • {rec['pattern']} (confidence: {rec['confidence']}%)")
                print(f"    {status}")
        
        # Drafts
        if self.patterns.get("drafts"):
            print("\n📝 READY DRAFTS:")
            for draft_name in self.patterns["drafts"].keys():
                print(f"  • {draft_name}")
        
        print("\n" + "="*60)


def main():
    """Main entry point"""
    import argparse
    
    parser = argparse.ArgumentParser(description="Skill Detector - Your AI skill factory")
    parser.add_argument("command", choices=["analyze", "draft", "audit", "recommend", "report"],
                       help="Command to run")
    parser.add_argument("--days", type=int, default=7, help="Days of history to analyze")
    parser.add_argument("--pattern", help="Pattern name for draft generation")
    
    args = parser.parse_args()
    
    detector = SkillDetector()
    
    if args.command == "analyze":
        detector.analyze_conversations(args.days)
        print("✓ Analysis complete")
    
    elif args.command == "draft":
        if not args.pattern:
            print("Error: --pattern required for draft command")
            sys.exit(1)
        draft = detector.generate_skill_draft(args.pattern)
        if draft:
            print(f"✓ Draft generated: {draft['name']}")
            print(f"  Confidence: {draft['confidence']}%")
        else:
            print("✗ Failed to generate draft")
    
    elif args.command == "audit":
        audit = detector.audit_skills()
        print(f"✓ Audited {audit['total_skills']} skills")
        if audit["gaps"]:
            print(f"  Found {len(audit['gaps'])} gaps")
    
    elif args.command == "recommend":
        recommendations = detector.get_recommendations()
        print(f"✓ Found {len(recommendations)} recommendations")
        for rec in recommendations[:5]:
            print(f"  • {rec['pattern']} ({rec['frequency']} occurrences)")
    
    elif args.command == "report":
        detector.analyze_conversations(args.days)
        detector.print_report()


if __name__ == "__main__":
    main()
