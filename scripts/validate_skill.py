#!/usr/bin/env python3
from pathlib import Path
import json
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "skills" / "business-acquisition-due-diligence"
errors = []

required = [
    SKILL / "SKILL.md",
    SKILL / "LICENSE.txt",
    SKILL / "agents" / "openai.yaml",
]
for p in required:
    if not p.exists():
        errors.append(f"Missing required file: {p.relative_to(ROOT)}")

skill_md = SKILL / "SKILL.md"
if skill_md.exists():
    text = skill_md.read_text(encoding="utf-8")
    match = re.match(r"^---\n(.*?)\n---\n", text, re.S)
    if not match:
        errors.append("SKILL.md is missing YAML frontmatter")
    else:
        fm = match.group(1)
        name_match = re.search(r"^name:\s*(.+)$", fm, re.M)
        desc_match = re.search(r"^description:\s*(.+)$", fm, re.M)
        if not name_match:
            errors.append("SKILL.md frontmatter is missing name")
        elif name_match.group(1).strip() != SKILL.name:
            errors.append("Skill folder and frontmatter name do not match")
        if not desc_match or len(desc_match.group(1).strip()) < 40:
            errors.append("SKILL.md description is missing or too short")
        keys = [m.group(1) for m in re.finditer(r"^([A-Za-z0-9_-]+):", fm, re.M)]
        extra = sorted(set(keys) - {"name", "description"})
        if extra:
            errors.append(f"Unsupported SKILL.md frontmatter keys: {extra}")

    lines = text.splitlines()
    if len(lines) > 500:
        errors.append(f"SKILL.md has {len(lines)} lines; keep it at or below 500")

    for link in re.findall(r"\]\((references/[^)]+)\)", text):
        target = SKILL / link
        if not target.exists():
            errors.append(f"Broken SKILL.md reference: {link}")

marketplace = ROOT / ".claude-plugin" / "marketplace.json"
try:
    data = json.loads(marketplace.read_text(encoding="utf-8"))
    if data.get("name") != "datum-ai-skills":
        errors.append("Unexpected Claude marketplace name")
    paths = []
    for plugin in data.get("plugins", []):
        paths.extend(plugin.get("skills", []))
    if "./skills/business-acquisition-due-diligence" not in paths:
        errors.append("Claude marketplace does not reference the skill")
except Exception as exc:
    errors.append(f"Invalid Claude marketplace JSON: {exc}")

openai_yaml = SKILL / "agents" / "openai.yaml"
if openai_yaml.exists():
    oy = openai_yaml.read_text(encoding="utf-8")
    for key in ["display_name:", "short_description:", "default_prompt:"]:
        if key not in oy:
            errors.append(f"agents/openai.yaml missing {key}")
    if "$business-acquisition-due-diligence" not in oy:
        errors.append("OpenAI default_prompt must mention $business-acquisition-due-diligence")

if errors:
    print("Validation failed:")
    for error in errors:
        print(f"- {error}")
    sys.exit(1)

print("Validation passed.")
print(f"Skill: {SKILL.relative_to(ROOT)}")
print(f"SKILL.md lines: {len(skill_md.read_text(encoding='utf-8').splitlines())}")
