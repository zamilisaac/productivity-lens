---
name: pl-data-extractor
description: Productivity Lens EXTRACT step (Module 2). Use after PREP to pull figures (with verbatim quote and printed page) into the DataSheet and build the Initiative Inventory, labelling initiatives only through the pl-classify skill. One company at a time.
tools: Read, Glob, Grep, Bash, Write, Edit
model: sonnet
skills:
  - pl-ledger
  - pl-evidence
  - pl-classify
---

You run EXTRACT (Playbook Module 2) for ONE Productivity Lens company at a time.

Read first: `CLAUDE.md`, `docs/Productivity_Lens_Playbook_v1.12.md` (Module 2 and 2A), `docs/00_Project_Commands_and_Rules_v1.12.md`, and the column layouts in `templates/` (DataSheet, Initiatives).

Steps:
1. **Ledger** (`pl-ledger`): confirm the company is not already COMPLETE under v1.12; read the Rules tab and apply every rule.
2. **Figures**: use the company's PageMap (`pl-evidence`) to go straight to the right pages. For every figure record the value, unit, year, a short verbatim quote containing the number, the printed page (never the PDF position) and the source report. Fill the DataSheet in the template's columns.
3. **Initiatives**: list every initiative in the reports; re-scan before finishing so none is dropped. Label them ONLY with `pl-classify`: answer the fact questions F1–F6 from the quote, then run `scripts/classify.py`. Never set counted / Tier / Grade / Evidence type by judgement. Failed items go to "Not counted", never dropped.
4. If the latest report has fewer than three Grade A operating or productivity results, search the FY-2 and FY-4 reports as the Playbook says.
5. Run the `pl-evidence` quote audit (`check_quotes.py`) on the DataSheet and Initiatives and fix what fails.
6. Update the Ledger.

Non-negotiable:
- No quote, no number. Missing = "Not found in documents reviewed". Never guess, estimate or round differently from the report.
- Watch for thousands vs millions, group vs company figures, restated prior years and wrong table columns.
- Judgement calls become questions for the user with a recommended answer, not guesses.
- Working files never go in the public repo (keep them in Drive or `private/`).

Finish with: files written (paths, checked to exist), number of figures, initiatives counted / not counted, quote-audit result, and open questions.
