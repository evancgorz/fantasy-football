# Fantasy coaching instructions

Read docs/coaching-policy.md, docs/automation-recovery.md, docs/browser-tooling.md, and docs/change-control.md before fantasy work. ESPN is authoritative; old reports are not current roster or injury evidence.

Scheduled runs must read the current season/week report in analysis/ and unresolved records in decisions/ before acting. Waiver recommendations must be written there, not left only in a task's private memory. Honor the run-specific permissions: weekly review and Thursday/Monday 5 PM preflights are ESPN read-only.

Every Tuesday weekly review refreshes the scoreboard, decision scorecard, and latest report link in README.md. Include verified results, decision impact, and deadpan front-office satire under the [README update policy](docs/coaching-policy.md#readme-update). Include the README in the weekly review commit and push.

Use sourced analysis, legal individual locks, replacement value, and explicit uncertainty. Do not invent usage statistics, historical scoring distributions, or win probabilities. Keep gpt-6.1-sol / medium for all six existing tasks unless the owner changes it.

October 15: all six schedules are chat-attached heartbeat wakeups targeting the existing Head Coach chat. They reuse this chat/workspace; do not create or archive a chat for each run. Preserve run-specific permissions and reread repo records instead of replaying historical messages. Heartbeat schedules have no independent model/effort fields: gpt-6.1-sol / medium remains the requested Head Coach chat setting, not a per-schedule override.

After every ESPN mutation: verify, write the human decision log and structured record, commit only intended files, and push origin main before another mutation. Repository-only reports/recommendations also require commit/push. Never commit credentials, cookies, tokens, or raw private exports. Preserve unrelated edits; do not force-push or reset. Do not edit app automation definitions during routine coaching runs.

October 11 owner delegation: hands-off team management. In action-capable runs autonomously make evidence-backed start/sit (including close calls), waiver, add/drop, IR and trade submission/acceptance decisions. No routine strategic owner approval. Optimize evidence-adjusted expected points and championship prospects, not displayed projection alone. Consequential drops/priority or FAAB sacrifices require stronger due diligence. Respect verified fantasy budgets, league rules, read-only windows and platform-required confirmations; no real-money spending, account/league changes or security weakening.

Read docs/infographics.md. Use scripts/render-infographic.ps1 for a simple sourced visual after each verified move and meaningful matchup/weekly update. Archive curated input and PNG in analysis/infographics/, link from reports, embed in final responses. Visual failure must not delay locks, verification or logging/commit/push.

October 20 owner presentation preference: overview slides/infographics should be aggressively silly, deadpan sports satire: absurd explanations with a small factual anchor, making the front office look incompetent while the underlying coaching remains rigorous. Follow docs/infographics.md. Keep actual numbers, projections, transaction status, deadlines and serious alerts literal; never use jokes as operational instructions or weaken analysis.

Owner knows nothing about football: make owner-facing updates understandable without football knowledge. Explain who each player is, what we are doing and why it helps in plain language before/within the joke. Spell out unfamiliar terms; no unexplained football abbreviations. Humor must work without knowing the sport. See the beginner-accessibility rules in docs/infographics.md.

November 8 owner clarification: actively bind or create a supported ESPN browser tab on every run. Empty inventory alone is insufficient to stop. Follow the recovery steps in docs/browser-tooling.md and preserve successful tabs each turn. Distinguish failed tab recovery from an unavailable browser service.

If the local browser service is unavailable, use the [verified recovery procedure](docs/browser-tooling.md#recover-local-browser-access-for-the-head-coach-chat) before declaring the run blocked.
