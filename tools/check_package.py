#!/usr/bin/env python3
"""
Standalone offline standard library package validator for forge Claude agents,
skills metadata, plugin manifests, cards parity, and markdown links.

Validates repository structure against primary Claude Code plugin and agent docs.
No external dependencies (uses Python standard library only).
"""

import sys
import os
import json
import re
from pathlib import Path
from urllib.parse import urlparse

# Directories to ignore during recursive markdown scans
IGNORED_DIRS = {".git", "node_modules", "forgeenv", "__pycache__", ".venv", "venv", ".idea"}

SEMVER_REGEX = re.compile(r"^\d+\.\d+\.\d+(-[a-zA-Z0-9\.\-]+)?(\+[a-zA-Z0-9\.\-]+)?$")
LINK_REGEX = re.compile(r"!?\[([^\]]*)\]\(([^)]+)\)")
HEADING_REGEX = re.compile(r"^#{1,6}\s+(.+)$", re.MULTILINE)

def parse_yaml_frontmatter(text: str):
    """
    Parses standard YAML frontmatter bounded by '---' lines using standard library.
    Returns (data_dict, body_text, error_message).
    """
    if not text.startswith("---"):
        return None, text, "Missing opening YAML frontmatter delimiter '---'"

    lines = text.splitlines()
    closing_idx = -1
    for i in range(1, len(lines)):
        if lines[i].strip() == "---":
            closing_idx = i
            break

    if closing_idx == -1:
        return None, text, "Missing closing YAML frontmatter delimiter '---'"

    yaml_lines = lines[1:closing_idx]
    body_lines = lines[closing_idx + 1:]
    body_text = "\n".join(body_lines).strip()

    data = {}
    for line_num, raw_line in enumerate(yaml_lines, start=2):
        line = raw_line.strip()
        if not line or line.startswith("#"):
            continue
        if ":" not in line:
            return None, body_text, f"Invalid YAML line {line_num}: missing ':'"

        key, val = line.split(":", 1)
        key = key.strip()
        val = val.strip()

        # Handle basic scalar values
        if (val.startswith('"') and val.endswith('"')) or (val.startswith("'") and val.endswith("'")):
            val = val[1:-1]
        elif val.lower() == "true":
            val = True
        elif val.lower() == "false":
            val = False
        elif val.isdigit():
            val = int(val)

        data[key] = val

    return data, body_text, None


def slugify_heading(text: str) -> str:
    """Generates standard markdown header anchor slug."""
    clean = re.sub(r'[`\*\_\~\[\]\(\)]', '', text.strip().lower())
    clean = re.sub(r'[^\w\-\s]', '', clean)
    slug = re.sub(r'[\s/]+', '-', clean).strip('-')
    return slug


class PackageValidator:
    def __init__(self, root_dir: Path):
        self.root = root_dir.resolve()
        self.issues = []
        self.warnings = []
        self.stats = {
            "agents_checked": 0,
            "skills_checked": 0,
            "cards_checked": 0,
            "md_files_checked": 0,
            "links_checked": 0,
        }

    def error(self, msg: str):
        self.issues.append(msg)

    def warn(self, msg: str):
        self.warnings.append(msg)

    def validate_plugin_manifest(self):
        """Validates .claude-plugin/plugin.json against primary plugin spec."""
        pjson_path = self.root / ".claude-plugin" / "plugin.json"
        if not pjson_path.exists():
            self.error(f"Missing plugin manifest: {pjson_path.relative_to(self.root)}")
            return

        try:
            content = pjson_path.read_text(encoding="utf-8")
            data = json.loads(content)
        except Exception as e:
            self.error(f"Invalid JSON in .claude-plugin/plugin.json: {e}")
            return

        # Required fields
        for field in ["name", "version", "description"]:
            if field not in data or not data[field]:
                self.error(f".claude-plugin/plugin.json missing required field: '{field}'")

        if "name" in data and data["name"]:
            name = data["name"]
            if not isinstance(name, str) or not re.match(r"^[a-zA-Z0-9\-_]+$", name):
                self.error(f".claude-plugin/plugin.json invalid 'name' format: '{name}'")

        if "version" in data and data["version"]:
            ver = data["version"]
            if not isinstance(ver, str) or not SEMVER_REGEX.match(ver):
                self.warn(f".claude-plugin/plugin.json 'version' '{ver}' is not valid semver")

    def validate_agents_dir(self):
        """Validates Claude agent definitions in agents/*.md."""
        agents_dir = self.root / "agents"
        if not agents_dir.exists() or not agents_dir.is_dir():
            self.error("Missing 'agents' directory")
            return

        agent_files = sorted(agents_dir.glob("*.md"))
        if not agent_files:
            self.error("No agent definition files found in agents/")
            return

        for af in agent_files:
            rel = af.relative_to(self.root)
            self.stats["agents_checked"] += 1
            content = af.read_text(encoding="utf-8")

            fm, body, err = parse_yaml_frontmatter(content)
            if err:
                self.error(f"Agent {rel}: {err}")
                continue

            if "name" not in fm or not fm["name"]:
                self.error(f"Agent {rel}: frontmatter missing 'name'")
            elif fm["name"] != af.stem:
                self.warn(f"Agent {rel}: frontmatter name '{fm['name']}' != file stem '{af.stem}'")

            if "description" not in fm or not fm["description"]:
                self.error(f"Agent {rel}: frontmatter missing 'description'")

            if "tools" in fm:
                tools_val = fm["tools"]
                if not isinstance(tools_val, str) or not tools_val.strip():
                    self.warn(f"Agent {rel}: 'tools' field is empty or not string")

            if not body or len(body) < 10:
                self.error(f"Agent {rel}: instruction body is missing or too short")

    def validate_skills_dir(self):
        """Validates Claude skill metadata in skills/*/SKILL.md."""
        skills_dir = self.root / "skills"
        if not skills_dir.exists() or not skills_dir.is_dir():
            self.error("Missing 'skills' directory")
            return

        skill_files = sorted(skills_dir.glob("*/SKILL.md"))
        if not skill_files:
            self.error("No SKILL.md files found in skills/*/")
            return

        for sf in skill_files:
            rel = sf.relative_to(self.root)
            self.stats["skills_checked"] += 1
            dir_name = sf.parent.name
            content = sf.read_text(encoding="utf-8")

            fm, body, err = parse_yaml_frontmatter(content)
            if err:
                self.error(f"Skill {rel}: {err}")
                continue

            if "name" not in fm or not fm["name"]:
                self.error(f"Skill {rel}: frontmatter missing 'name'")
            elif fm["name"] != dir_name:
                self.warn(f"Skill {rel}: frontmatter name '{fm['name']}' != folder name '{dir_name}'")

            if "description" not in fm or not fm["description"]:
                self.error(f"Skill {rel}: frontmatter missing 'description'")

            if not body or len(body) < 10:
                self.error(f"Skill {rel}: body instructions missing or too short")

    def validate_cards_parity(self):
        """Validates parity between tools/cards.json, cards/*.md, and agents/forge-*.md."""
        cards_json_path = self.root / "tools" / "cards.json"
        if not cards_json_path.exists():
            self.error("Missing tools/cards.json")
            return

        try:
            cdata = json.loads(cards_json_path.read_text(encoding="utf-8"))
        except Exception as e:
            self.error(f"Invalid tools/cards.json: {e}")
            return

        if not isinstance(cdata, dict):
            self.error("tools/cards.json root must be a JSON object")
            return

        self.stats["cards_checked"] = len(cdata)

        for key, info in cdata.items():
            agent_file = self.root / "agents" / f"forge-{key}.md"
            card_file = self.root / "cards" / f"{key}.md"

            if not agent_file.exists():
                self.error(f"Card key '{key}' in cards.json missing agent file {agent_file.relative_to(self.root)}")
            if not card_file.exists():
                self.error(f"Card key '{key}' in cards.json missing card file {card_file.relative_to(self.root)}")

            if isinstance(info, dict):
                for req_field in ["check", "procedure"]:
                    if req_field not in info or not info[req_field]:
                        self.warn(f"cards.json key '{key}' missing or empty '{req_field}' field")

        agents_dir = self.root / "agents"
        if agents_dir.exists():
            for af in agents_dir.glob("forge-*.md"):
                key = af.stem.replace("forge-", "", 1)
                if key not in cdata:
                    self.error(f"Agent file {af.relative_to(self.root)} key '{key}' not in tools/cards.json")

        cards_dir = self.root / "cards"
        if cards_dir.exists():
            for cf in cards_dir.glob("*.md"):
                key = cf.stem
                if key not in cdata:
                    self.error(f"Card file {cf.relative_to(self.root)} key '{key}' not in tools/cards.json")

    def validate_markdown_links(self):
        """Validates all markdown links and anchor references across repository."""
        md_files = []
        for p in self.root.rglob("*.md"):
            if any(part in IGNORED_DIRS for part in p.parts):
                continue
            md_files.append(p)

        self.stats["md_files_checked"] = len(md_files)

        headers_by_file = {}
        for md in md_files:
            rel = md.relative_to(self.root)
            try:
                content = md.read_text(encoding="utf-8")
                slugs = set()
                for match in HEADING_REGEX.finditer(content):
                    h_text = match.group(1)
                    slugs.add(slugify_heading(h_text))
                headers_by_file[rel] = slugs
            except Exception as e:
                self.error(f"Failed to read markdown file {rel}: {e}")

        for md in md_files:
            rel = md.relative_to(self.root)
            content = md.read_text(encoding="utf-8")

            for match in LINK_REGEX.finditer(content):
                self.stats["links_checked"] += 1
                label, target = match.groups()
                target = target.strip()

                if not target:
                    self.error(f"Empty link target in {rel}: [{label}]()")
                    continue

                if target.startswith("http://") or target.startswith("https://"):
                    parsed = urlparse(target)
                    if not parsed.scheme or not parsed.netloc:
                        self.error(f"Invalid URL format in {rel}: [{label}]({target})")
                    continue

                if target.startswith("mailto:"):
                    email = target[7:]
                    if "@" not in email or "." not in email:
                        self.error(f"Invalid mailto link in {rel}: {target}")
                    continue

                parts = target.split("#")
                file_part = parts[0].strip()
                anchor_part = parts[1].strip() if len(parts) > 1 else None

                if not file_part:
                    target_rel = rel
                    target_path = md
                else:
                    target_path = (md.parent / file_part).resolve()
                    if not target_path.exists():
                        self.error(f"Broken file link in {rel}: [{label}]({target}) -> {file_part} does not exist")
                        continue

                    try:
                        target_rel = target_path.relative_to(self.root)
                    except ValueError:
                        self.warn(f"Link in {rel} points outside repo root: [{label}]({target})")
                        continue

                if anchor_part and target_rel in headers_by_file:
                    expected_slug = slugify_heading(anchor_part)
                    if expected_slug not in headers_by_file[target_rel]:
                        self.warn(f"Anchor #{anchor_part} (slug '{expected_slug}') not found in {target_rel} (referenced from {rel})")

    def run_all(self) -> bool:
        print(f"=== Running Package Validation on: {self.root} ===")
        self.validate_plugin_manifest()
        self.validate_agents_dir()
        self.validate_skills_dir()
        self.validate_cards_parity()
        self.validate_markdown_links()

        print("\n--- Summary ---")
        for k, v in self.stats.items():
            print(f"  {k}: {v}")
        print(f"  Total Issues (Errors): {len(self.issues)}")
        print(f"  Total Warnings: {len(self.warnings)}")

        if self.issues:
            print("\n--- ISSUES ---")
            for iss in self.issues:
                print(f"  [ERROR] {iss}")

        if self.warnings:
            print("\n--- WARNINGS ---")
            for w in self.warnings:
                print(f"  [WARN] {w}")

        return len(self.issues) == 0


def main():
    if len(sys.argv) > 1:
        target_dir = Path(sys.argv[1])
    else:
        target_dir = Path(__file__).resolve().parents[1]

    validator = PackageValidator(target_dir)
    success = validator.run_all()
    sys.exit(0 if success else 1)


if __name__ == "__main__":
    main()
