# ECC skills and agents (vendored copy)

Source: https://github.com/affaan-m/ECC (MIT, see `ECC-LICENSE`), version 2.2.3, commit `4adeee6`.

## How it is installed
The ECC plugin cannot leave out single skills, so instead of enabling `ecc@ecc` as a plugin,
the skills and agents are copied into this project:

- `.claude/skills/` : 324 ECC skills (next to the 7 `pl-*` skills)
- `.claude/agents/` : 71 ECC agents (next to the 4 `pl-*` agents)

The `ecc@ecc` plugin entry was removed from `.claude/settings.json`, so nothing is loaded twice
and the skipped skills do not come back. ECC commands, rules and hooks are not installed.

## Skipped because they overlap with the pl-* skills
| ECC item | Type | Overlaps with | Why |
|---|---|---|---|
| `i18n-sync` | skill | `pl-bm` | Translates JSON content files; Content_BM.json must go through pl-bm |
| `nutrient-document-processing` | skill | `pl-evidence` | PDF text extraction/OCR (paid external API); report PDFs go through PageMap |
| `article-writing` | skill | `pl-render`, `pl-lint` | Writes newsletter issues in its own voice |
| `content-engine` | skill | `pl-render`, `pl-lint` | Builds newsletter/LinkedIn content outside the house rules |
| `marketing-agent` | agent | `pl-lint` | Copy writing and content review with its own rules |

Close but kept (different job): `recursive-decision-ledger` (experiment log, not the report Ledger),
`brand-voice`, `crosspost`, `deep-research`, `regex-vs-llm-structured-text`.
If any of these start firing during a Productivity Lens run, delete its folder.

## Hooks: not enabled
ECC ships 28 hooks that run on every tool call, every prompt, session start and every stop.
They are left off on purpose. Main concerns:
- `gateguard-fact-force` blocks the first Edit/Write/Bash until a fact check, which would interrupt pl-* runs.
- `observe`, `governance-capture`, `cost-tracker`, `evaluate-session` log every tool call and session to disk.
- `stop:format-typecheck` runs formatters/type checks at the end of every turn (up to 5 minutes).
- `context-gate` and `hookify-runtime` run on every prompt you send.
If you want a single hook later, add only that one to `.claude/settings.json` after reading its script.

## Notes
- A few skills (`tdd-workflow`, `dmux-workflows`, `autonomous-loops`, `ui-canvas`, `skill-host-compat`,
  `config-health`, `configure-ecc`, `continuous-learning-v2`, `deepseek-harness-setup`, `plan-canvas`)
  have optional helper steps that need a full ECC checkout. They say so and stop safely if it is missing.
- To update: copy the newer `skills/` and `agents/` from ECC again, leaving out the items above.
