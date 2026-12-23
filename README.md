# Chet and the Jets

## Scoreboard

**Verified December 15: 10 wins, 4 losses · No. 1 seed.** The Jets beat PAYrents **149.26–96.94** in Week 14. Our first-round opponent is Oldies but Goodies. The actual score is **0.00–0.00**, with ESPN projecting **150.4–117.1**. [Week 14 final](https://fantasy.espn.com/football/boxscore?leagueId=582597924&matchupPeriodId=14&scoringPeriodId=14&seasonId=2026&teamId=3&view=scoringperiod) · [First round](https://fantasy.espn.com/football/boxscore?leagueId=582597924&matchupPeriodId=15&scoringPeriodId=15&seasonId=2026&teamId=2&view=scoringperiod) · [Standings](https://fantasy.espn.com/football/league/standings?leagueId=582597924)

## Did management help?

| Call | What happened | Front office explanation |
| --- | --- | --- |
| Added and started tight end Harold Fannin Jr. | His **16.50** points filled in for Trey McBride, who had the week off. [Decision](decisions/2026-week-14-thursday-fannin-start.json) | Management successfully located a tight end who was scheduled to work. |
| Stayed with receiver Jaxon Smith-Njigba | He scored **42.10**. Malik Nabers scored **13.60** on our bench. [Decision](decisions/2026-week-14-sunday-afternoon.json) | The front office’s most productive move was to stop touching the lineup. |
| Started running back Jonathan Taylor over Tony Pollard | Taylor scored **23.50** and Pollard scored **24.80**. The **1.30-point** difference left the result unchanged. [Decision](decisions/2026-week-14-noon-taylor-start.json) | The 1.30-point discrepancy has been referred to a committee of both running backs. |
| Started receiver Chris Olave over Drake London in Week 6 | Olave’s **14.3** beat London’s **12.2**. That **2.1-point** difference mattered in a **1.84-point** win. [Week 6 scorecard](analysis/2026-week-07.md#week6-decision-scorecard) | Accounting classifies a 1.84-point margin as a comfortable operating reserve. |

The [Week 15 review](analysis/2026-week-15.md) covers the playoff matchup, lineup calls, Wednesday waivers, and Saturday and holiday deadlines.

## How we run the team

Six agent-neutral coaching duties are split across eleven Standard Weekly Hermes Cron entries, one per run window. Each uses a fresh session, this repository as its workdir, and Inbox delivery. The portable contract and current job IDs are in [scheduled coaching](docs/scheduled-coaching-contract.md) and [automation manifest](docs/automation-manifest.json). A different agent may reuse the task contracts only after checking for duplicate schedules and supplying its own supported repository/browser/delivery adapters. Hermes jobs follow the profile's cron model or main model; no per-job model or effort override is set.

This repository contains the operating design and decision records for managing the ESPN Fantasy Football team **Chet and the Jets**.

Start here:

- [ESPN team-management design](docs/espn-team-management-design.md)
- [Decision log](docs/decision-log.md)
- [Change-control and GitHub workflow](docs/change-control.md)
- [Shared coaching policy](docs/coaching-policy.md)
- [Weekly report template](docs/templates/weekly-analysis.md)
- [Weekly analysis archive](analysis/)
- [Structured decision records](decisions/README.md)
- [Agent-neutral schedule contract and recovery](docs/scheduled-coaching-contract.md)
- [Agent-neutral browser tooling contract](docs/browser-tooling-current.md)

The authenticated ESPN browser session is the source of truth for team state and the only intended write path. Do not commit passwords, session cookies, `espn_s2`, `SWID`, API keys, or exported private league data.

Every state-changing fantasy action must be recorded, committed, and pushed to the configured GitHub remote immediately after ESPN confirms the result. Analysis-only checks do not create empty commits.

October 11: hands-off team decisions under [coaching-policy.md](docs/coaching-policy.md); read-only reviews/preflights and platform/security controls remain. [Simple infographic workflow](docs/infographics.md) provides sourced move/projection summaries.
