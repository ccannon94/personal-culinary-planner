#!/usr/bin/env python3
"""Read-only checks for expected project foundation and Markdown local links."""
from pathlib import Path
import re
import sys
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parents[1]
required = [
    "AGENTS.md", "README.md", ".gitignore",
    "skills/meal-planning/SKILL.md",
    *[f"skills/meal-planning/references/{name}.md" for name in (
        "menu-development", "recipe-standards", "scheduling-standards",
        "quality-control", "pdf-standards", "knowledge-management")],
    *[f"knowledge/{name}.md" for name in (
        "INDEX", "culinary-profile", "family-preferences", "kitchen-inventory",
        "pantry-staples", "grocery-preferences", "cooking-preferences",
        "lessons-learned", "open-questions")],
    "journal/INDEX.md", "recipes/INDEX.md", "meal-plans/INDEX.md",
    *[f"templates/{name}" for name in (
        "recipe.md", "meal-plan.md", "shopping-list.md", "cook-plan.md",
        "meal-metadata.yaml", "journal-entry.md")],
    "references/smokehouse-guide-review.md",
]
errors = []
for rel in required:
    path = ROOT / rel
    if not path.is_file() or not path.stat().st_size:
        errors.append(f"Missing or empty: {rel}")

link_count = 0
for base in ["knowledge", "skills", "templates", "journal", "recipes", "meal-plans", "references", "."]:
    directory = ROOT / base
    files = directory.glob("*.md") if base == "." else directory.rglob("*.md")
    for path in files:
        for target in re.findall(r"\]\(([^)]+)\)", path.read_text(encoding="utf-8")):
            if re.match(r"^[a-zA-Z][\w+.-]*:", target) or target.startswith("#"):
                continue
            link_count += 1
            location = unquote(target.split("#", 1)[0])
            if not (path.parent / location).exists():
                errors.append(f"Broken link in {path.relative_to(ROOT)}: {target}")

skill = ROOT / "skills/meal-planning/SKILL.md"
if skill.is_file():
    content = skill.read_text(encoding="utf-8")
    match = re.match(r"^---\n(.*?)\n---\n", content, re.DOTALL)
    if not match or not re.search(r"^name: meal-planning$", match.group(1), re.M):
        errors.append("Skill frontmatter missing expected name")
    if not match or not re.search(r"^description: \S.+$", match.group(1), re.M):
        errors.append("Skill frontmatter missing description")

if errors:
    for error in errors:
        print(error, file=sys.stderr)
    sys.exit(1)
print(f"PASS: {len(required)} required foundation files, {link_count} local links, skill metadata")
reference = ROOT / "references/Budget_Smokehouse_Feast_Complete.pdf"
if not reference.is_file():
    print("NOTICE: Original reference PDF is not present locally; see references/smokehouse-guide-review.md.")
else:
    print("Original reference filename present (byte identity not checked).")
