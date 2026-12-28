#!/usr/bin/env python3
"""Validate the repository's basic AI skill structure and local Markdown links."""

from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "SKILL.md"
README = ROOT / "README.md"
EXPECTED_NAME = ROOT.name


def fail(message: str) -> None:
    print(f"ERROR: {message}")
    raise SystemExit(1)


def read(path: Path) -> str:
    if not path.is_file():
        fail(f"Missing required file: {path.relative_to(ROOT)}")
    return path.read_text(encoding="utf-8")


skill = read(SKILL)
readme = read(README)

if not skill.startswith("---\n"):
    fail("SKILL.md must start with YAML frontmatter.")
parts = skill.split("---", 2)
if len(parts) < 3:
    fail("SKILL.md frontmatter is not closed.")
frontmatter = parts[1]
name_match = re.search(r"(?m)^name:\s*([^\s#]+)\s*$", frontmatter)
description_match = re.search(r"(?m)^description:\s*(.*?)\s*$", frontmatter)
if not name_match:
    fail("Frontmatter must contain a name.")
if name_match.group(1) != EXPECTED_NAME:
    fail(f"Skill name must match repository name: {EXPECTED_NAME}")
if not description_match or not description_match.group(1).strip():
    fail("Frontmatter must contain a non-empty description.")
if len(description_match.group(1).strip()) > 1024:
    fail("Frontmatter description must be 1024 characters or fewer.")
if not re.search(r"(?m)^#\s+.+", readme):
    fail("README.md must contain a top-level Markdown heading.")

# Ignore external URLs, anchors, and mailto links; verify local Markdown targets.
for target in re.findall(r"!?\[[^\]]*\]\(([^)]+)\)", readme):
    target = target.strip().split()[0].strip("<>")
    if not target or re.match(r"^(?:[a-z][a-z0-9+.-]*:|//)", target, re.I):
        continue
    local = target.split("#", 1)[0].split("?", 1)[0]
    if not local:
        continue
    resolved = (ROOT / local).resolve()
    if ROOT.resolve() not in resolved.parents and resolved != ROOT.resolve():
        fail(f"Link escapes repository: {target}")
    if not resolved.exists():
        fail(f"Broken local README link: {target}")

print("LegalMind AI validation passed.")
