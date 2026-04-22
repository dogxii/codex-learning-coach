#!/usr/bin/env python3
"""
Dependency-free sanity checks for local Codex skills.
"""

from __future__ import annotations

import re
import sys
from pathlib import Path


MAX_NAME_LENGTH = 64
MAX_DESCRIPTION_LENGTH = 1024


def parse_frontmatter(skill_md: Path) -> tuple[dict[str, str], str]:
    content = skill_md.read_text(encoding="utf-8")
    match = re.match(r"^---\n(.*?)\n---\n?(.*)$", content, re.DOTALL)
    if not match:
        raise ValueError("No valid YAML-style frontmatter block found at top of SKILL.md")

    raw_frontmatter = match.group(1)
    body = match.group(2)
    data: dict[str, str] = {}

    for raw_line in raw_frontmatter.splitlines():
        line = raw_line.strip()
        if not line or line.startswith("#"):
            continue
        if ":" not in line:
            raise ValueError(f"Invalid frontmatter line: {raw_line!r}")
        key, value = line.split(":", 1)
        data[key.strip()] = value.strip().strip("\"'")

    return data, body


def find_markdown_links(text: str) -> list[str]:
    return re.findall(r"\[[^\]]+\]\(([^)]+)\)", text)


def validate_frontmatter(data: dict[str, str], errors: list[str]) -> None:
    allowed = {"name", "description"}

    extra = sorted(set(data) - allowed)
    if extra:
        errors.append(f"Unexpected frontmatter keys: {', '.join(extra)}")

    name = data.get("name", "")
    if not name:
        errors.append("Missing frontmatter key: name")
    elif not re.fullmatch(r"[a-z0-9-]+", name):
        errors.append("Frontmatter name must be hyphen-case")
    elif len(name) > MAX_NAME_LENGTH:
        errors.append(f"Frontmatter name exceeds {MAX_NAME_LENGTH} characters")

    description = data.get("description", "")
    if not description:
        errors.append("Missing frontmatter key: description")
    elif len(description) > MAX_DESCRIPTION_LENGTH:
        errors.append(f"Frontmatter description exceeds {MAX_DESCRIPTION_LENGTH} characters")
    elif "<" in description or ">" in description:
        errors.append("Frontmatter description cannot contain angle brackets")


def validate_references(skill_dir: Path, text: str, errors: list[str]) -> None:
    for target in find_markdown_links(text):
        if "://" in target or target.startswith("/"):
            continue
        rel_path = target.split("#", 1)[0]
        if not rel_path:
            continue
        path = (skill_dir / rel_path).resolve()
        if not path.exists():
            errors.append(f"Missing linked file: {target}")


def validate_openai_yaml(skill_dir: Path, errors: list[str]) -> None:
    path = skill_dir / "agents" / "openai.yaml"
    if not path.exists():
        return

    content = path.read_text(encoding="utf-8")
    required_lines = [
        "interface:",
        "display_name:",
        "short_description:",
        "default_prompt:",
    ]
    for needle in required_lines:
        if needle not in content:
            errors.append(f"agents/openai.yaml missing required field: {needle.rstrip(':')}")


def validate_skill(skill_dir: Path) -> list[str]:
    errors: list[str] = []

    skill_md = skill_dir / "SKILL.md"
    if not skill_md.exists():
        return ["SKILL.md not found"]

    try:
        frontmatter, body = parse_frontmatter(skill_md)
    except ValueError as exc:
        return [str(exc)]

    validate_frontmatter(frontmatter, errors)
    validate_references(skill_dir, skill_md.read_text(encoding="utf-8"), errors)
    validate_openai_yaml(skill_dir, errors)

    if not body.strip():
        errors.append("SKILL.md body is empty")

    return errors


def main() -> int:
    if len(sys.argv) != 2:
        print("Usage: validate_skill_basic.py <skill_dir>")
        return 1

    skill_dir = Path(sys.argv[1]).resolve()
    errors = validate_skill(skill_dir)
    if errors:
        print("Skill validation failed:")
        for err in errors:
            print(f"- {err}")
        return 1

    print("Skill validation passed")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
