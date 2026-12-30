# Personal Culinary Planner

A living family cookbook and personalized meal-planning system. The aim is to make delicious, economical food using the kitchen you already own, with plans that fit your family's tastes and schedule.

## Ask for what you need

- Plan an impressive dinner for six adults under $30.
- Give me five easy weeknight dinners using Aldi ingredients.
- Create a high-protein breakfast meal-prep plan.
- Develop a smoked chicken recipe for my Searwood.
- Plan a multicourse dinner with everything ready at 6 PM.
- Generate a printable cooking guide and Gantt chart.
- Record feedback from tonight's dinner.
- Improve the meatloaf recipe based on my feedback.
- Suggest meals using what I already have.

## Where everything lives

| Folder | Purpose |
|---|---|
| [knowledge](knowledge/INDEX.md) | Current preferences, equipment, pantry habits and lessons |
| [recipes](recipes/INDEX.md) | Reusable standalone recipes |
| [meal-plans](meal-plans/INDEX.md) | Dated, self-contained meal plans; finalized PDFs under each plan's `exports/` |
| [journal](journal/INDEX.md) | What actually happened when a meal was cooked |
| [templates](templates/) | Starting points for new recipes, plans and feedback |
| [references](references/smokehouse-guide-review.md) | Original reference cooking guide and methodological review |
| [skills/meal-planning](skills/meal-planning/SKILL.md) | Culinary planning workflow and standards |

Report feedback in plain language: what you cooked, what the family liked, substitutions, timing, portions, leftovers and anything to improve. No need to fill out a form unless useful.

The AI updates concise knowledge from confirmed answers and actual experience, not guesses. Markdown is the source of truth; PDFs are generated from it. Git keeps the history of meaningful changes. If you revise a recipe, previous cooked meal plans retain their original instructions.

No export generator is installed yet. For a printable guide, ask for a PDF and the agent will prepare and validate it from its Markdown sources using the available tooling. Introduce reproducible scripts as recurring needs emerge.

## Maintenance

Start with [AGENTS.md](AGENTS.md). The skill is explicitly loaded from this repository; it isn't globally installed. Run `python3 scripts/validate-structure.py` to check initial file structure and local links. Git commits and automatic skill discovery depend on workspace permissions; neither is assumed.
