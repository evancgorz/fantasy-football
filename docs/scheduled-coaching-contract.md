# Agent-neutral scheduled coaching contract

Updated December 24, 2026. The six scheduled duties are portable task contracts, not instructions tied to a particular chat application. Hermes runs them as eleven Standard Weekly entries—one entry per run window—so the UI does not label multi-time cron expressions as Custom. Their schedule, permission scope, task-file path, and current Hermes job binding are recorded in `automation-manifest.json`. Five owner-authorized one-time Week 16 holiday checks supplement these recurring entries.

## Current deployment

- The current executor is Hermes Cron. Each of the eleven entries starts a fresh session, uses the repository as its working directory (so `AGENTS.md` is loaded), and delivers its result to the Hermes Inbox. No prior chat history is available or authoritative.
- The job prompts load the relevant task file and reread the current report and unresolved decision records. Do not rely on a prior run's memory or repeat an old action.
- All eleven entries use `America/New_York` wall time and skip missed occurrences (`catch_up=false`) so an offline run does not perform stale lineup or waiver work after its deadline.
- The jobs are unpinned. They follow Hermes' configured `cron.model`, or the main agent model at fire time when no cron model is set. No per-job model or reasoning-effort override is configured. Do not change profile model settings without the owner's direction.
- A different agent may use the same task files only after checking that no other scheduler is already running them, binding its own repository path, and confirming that it has an approved browser, Git access, and an appropriate delivery route. Do not deploy a second copy merely because another agent is available.
- Hermes jobs need the scheduler/gateway to be running. A configured job is not proof that a future run will dispatch or that ESPN browser access will be available.

## Weekly schedule

| Standard Weekly entry | Eastern schedule | Permission |
| --- | --- | --- |
| Weekly review | Tuesday 9:00 AM | ESPN read-only |
| Waiver execution — Tuesday | Tuesday 7:00 PM | Acquisition/IR/trade actions; no lineup swaps |
| Waiver execution — Wednesday | Wednesday 7:00 PM | Award/outcome verification; only timely, legal actions; no lineup swaps |
| Thursday preflight | Thursday 5:00 PM | ESPN read-only |
| Thursday final lineup | Thursday 7:00 PM | Action-capable |
| Sunday early-lock check | Sunday 8:00 AM | Action-capable |
| Sunday noon inactive check | Sunday noon | Action-capable |
| Sunday afternoon check | Sunday 3:00 PM | Action-capable |
| Sunday night check | Sunday 7:00 PM | Action-capable |
| Monday preflight | Monday 5:00 PM | ESPN read-only |
| Monday final lineup | Monday 7:00 PM | Action-capable |

The authoritative weekly schedules and Hermes job IDs are in `automation-manifest.json`. Each entry has one weekly time and a task-specific scope. The schedule is a cadence, not a guarantee of kickoff coverage. At every run, inspect actual game times and individual player locks. Flag any rostered player's lock that comes before the next check. International, Saturday, holiday, rescheduled, and unusually early games may require an owner-authorized one-off check; do not silently change recurring jobs.

## Required run sequence

1. Read `AGENTS.md`, `docs/coaching-policy.md`, `docs/change-control.md`, `docs/browser-tooling-current.md`, `docs/infographics.md`, the assigned file under `docs/automation-tasks/`, the current season/week report in `analysis/`, and unresolved records in `decisions/`.
2. Verify current ESPN identity, league, team, season, week, rules, lineup slots, individual locks, roster, injuries, pending moves, and relevant market alternatives from a live authenticated page. Historical reports and pending recommendations are handoffs, not current evidence or authorization.
3. Apply only the assigned task's permission scope. The owner delegated routine team-management decisions; do not request routine strategic approval. Respect read-only windows, platform confirmations, legal eligibility, verified fantasy budgets, and the prohibition on real-money spending, account/league changes, or security weakening.
4. After each ESPN mutation, reread ESPN and verify the exact transaction and resulting roster. Then write the human decision log, structured record, and report link; run `git diff --check`; stage only intended files; commit and push before another ESPN mutation. Never report an unverified result as complete.
5. Commit and push repository-only reports, recommendations, and curated visual inputs too. Do not make empty commits. Keep credentials, cookies, tokens, and raw private exports out of the repository.
6. If the browser is unavailable, preserve an available sign-in handoff when supported, record the precise failure and affected deadline, and notify the owner. Do not switch to an unsupported control path, bypass a permission, or request credentials.
7. For a verified unchanged check with no deadline, access blocker, or owner action outstanding, return only `[SILENT]`. Never silence a material change, completed action, failure, injury alert, deadline, or required owner handoff.

## Runtime verification

- Run `python scripts/test_automation_contract.py` to validate the portable manifest and task files.
- Read back the actual Hermes definitions with the supported `cronjob_manage` list operation. Confirm all eleven names, job IDs, standard-weekly schedule displays, timezone, workdir/delivery assumptions, and enabled status against the manifest. The local contract test does not query the scheduler and cannot prove that future dispatch or browser access will work.
- When porting to another agent, update the manifest with that scheduler's runtime IDs and adapter details; retain the same task scopes and permissions.

## Current-season coverage warning

For Week 16, owner-authorized one-time action-capable checks run Friday December 25 at noon, 3:30 PM and 7:15 PM, and Saturday December 26 at 3:30 PM and 7 PM Eastern. The entries, task file and runtime IDs are in the manifest's `one_offs` section; the eleven weekly entries remain unchanged. Each exception targets the game one hour later and must recheck live locks and coverage. ESPN access and future dispatch are not guaranteed; a blocked run must report the affected deadline. Historical reports dated before these exceptions may describe the earlier uncovered schedule.