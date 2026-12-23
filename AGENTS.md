# Fantasy coaching instructions

Read docs/coaching-policy.md, docs/scheduled-coaching-contract.md, docs/browser-tooling-current.md, and docs/change-control.md before fantasy work. ESPN is authoritative; old reports are not current roster or injury evidence.

Scheduled runs must read the current season/week report in analysis/ and unresolved records in decisions/ before acting. Waiver recommendations must be written there, not left only in a task's private memory. Honor the run-specific permissions: weekly review and Thursday/Monday 5 PM preflights are ESPN read-only.

Every Tuesday weekly review refreshes the scoreboard, decision scorecard, and latest report link in README.md. Include verified results, decision impact, and deadpan front-office satire under the [README update policy](docs/coaching-policy.md#readme-update). Include the README in the weekly review commit and push.

Use sourced analysis, legal individual locks, replacement value, and explicit uncertainty. Do not invent usage statistics, historical scoring distributions, or win probabilities. Scheduled jobs use the executor's supported model and effort settings; never pin or change them without explicit owner direction.

December 23, 2026: six portable coaching duties are implemented as eleven Standard Weekly Hermes Cron entries, one entry per run window. Each run starts in a fresh session, reads this repository through its configured workdir, and delivers to the Hermes Inbox; it does not inherit another chat's history. Preserve run-specific permissions and reread repo records instead of replaying historical messages. The versioned schedule manifest is the portable contract; runtime state must be verified in the active scheduler. Another agent may use these task contracts only after checking that no duplicate scheduler is active and binding its own repository path, browser, and delivery adapter.

After every ESPN mutation: verify, write the human decision log and structured record, then commit the intended files on `main` and push to `origin/main` before another mutation. Every completed repository change—code, documentation, reports, configuration, tests, and schedule manifests—must likewise be committed to `main` and pushed to `origin/main`; do not leave finished work only local. Run relevant tests and `git diff --check`, stage only intended files, and verify the pushed remote state. Do not create empty commits unless the owner explicitly requests one. Never commit credentials, cookies, tokens, or raw private exports. Preserve unrelated edits; do not force-push or reset. Do not edit app automation definitions during routine coaching runs.

October 11 owner delegation: hands-off team management. In action-capable runs autonomously make evidence-backed start/sit (including close calls), waiver, add/drop, IR and trade submission/acceptance decisions. No routine strategic owner approval. Optimize evidence-adjusted expected points and championship prospects, not displayed projection alone. Consequential drops/priority or FAAB sacrifices require stronger due diligence. Respect verified fantasy budgets, league rules, read-only windows and platform-required confirmations; no real-money spending, account/league changes or security weakening.

Read docs/infographics.md. Use an available approved renderer for a simple sourced visual after each verified move and meaningful matchup/weekly update. Archive curated input and PNG in analysis/infographics/, link from reports, and embed in final responses when the agent surface supports it. Visual failure must not delay locks, verification or Git archiving; preserve the sourced text and report the limitation.

October 20 owner presentation preference: overview slides/infographics should be aggressively silly, deadpan sports satire: absurd explanations with a small factual anchor, making the front office look incompetent while the underlying coaching remains rigorous. Follow docs/infographics.md. Keep actual numbers, projections, transaction status, deadlines and serious alerts literal; never use jokes as operational instructions or weaken analysis.

Owner knows nothing about football: make owner-facing updates understandable without football knowledge. Explain who each player is, what we are doing and why it helps in plain language before/within the joke. Spell out unfamiliar terms; no unexplained football abbreviations. Humor must work without knowing the sport. See the beginner-accessibility rules in docs/infographics.md.

November 8 owner clarification: actively bind or create a supported ESPN browser tab on every run. Empty inventory alone is insufficient to stop. Follow docs/browser-tooling-current.md and the current agent's documented recovery steps; preserve successful tabs when the adapter supports handoff. Distinguish a missing tab from an unavailable browser service.

If the current agent's supported browser service is unavailable, use its documented recovery procedure before declaring the run blocked. Never substitute shell, raw browser protocols, credential extraction, or a security bypass.

The owner authorized the move to Hermes Cron on December 23, 2026. Routine coaching runs must not create, edit, pause, or remove schedules; schedule changes require explicit owner direction. Do not create parallel Codex/app schedules while the Hermes jobs are active.
