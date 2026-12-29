# Chet and the Jets

## Scoreboard

**Verified December 29, 9:06 a.m. Eastern:** 10 wins, 4 losses · No. 1 regular-season seed. The championship against PAYrents spans Weeks 16–17. Week 16 is settled: PAYrents scored **158.84 actual points** and Chet and the Jets scored **146.60**, a 12.24-point Week 16 deficit. Week 17 remains open in ESPN, which shows **0.0–0.0 actual** and currently projects **140.6 for Chet and the Jets and 144.4 for PAYrents**; those are forecasts, not points already earned. [Week 16 box score](https://fantasy.espn.com/football/boxscore?leagueId=582597924&matchupPeriodId=16&seasonId=2026&teamId=4) · [Week 17 review](analysis/2026-week-17.md) · [Standings](https://fantasy.espn.com/football/league/standings?leagueId=582597924)

**Deadline alert:** ESPN shows Week 17 upcoming but does not display player opponents or lock times. The official NFL Week 17 schedule page currently labels its games final. The mismatch means the next exact kickoff deadline has not been verified; action-capable checks must reconcile it before any move.

## Did management help?

A player earns fantasy points for our team only when placed in a scoring lineup; a bench player’s game score does not count for us. Week 16 is one half of the two-week championship, not the final result.

| Call | What actually scored | Front-office explanation |
| --- | --- | --- |
| Started running back Ashton Jeanty instead of Jonathan Taylor | Jeanty scored **25.7**; Taylor scored **13.5**. Jeanty’s **12.2-point** edge nearly matched the Week 16 deficit, but did not erase it. [Decision](decisions/2026-week-16-saturday-1530-jeanty-for-taylor.json) | Management has submitted the 0.04-point remainder to accounting, which is expected to form a committee. |
| Put running back Sean Tucker in for inactive Bijan Robinson | Tucker scored **21.9**; Robinson scored **0.0**. [Decision](decisions/2026-week-16-sunday-0800-tucker-for-bijan.json) | The emergency plan correctly noticed the word “out.” A plaque is being considered. |
| Kept running back Tony Pollard in the flexible slot instead of receiver Chris Olave | Pollard scored **20.5**; Olave scored **16.9**. [Decision](decisions/2026-week-16-sunday-1200-retain.json) | The front office will claim this was a highly sophisticated 3.6-point filing system. |
| Kept receiver Jaxon Smith-Njigba in the lineup | He scored **27.2**; Olave scored **16.9**. [Decision](decisions/2026-week-16-friday-1915-jsn-retain.json) | Management has issued itself a certificate for not touching the strongest receiver call. |
| Kept receiver Justin Jefferson in the lineup | He scored **11.9**; Olave scored **16.9**. There was no health/inactive warning at decision time; this five-point hindsight gap alone does not show a process error. [Decision](decisions/2026-week-16-saturday-1900-jefferson-retain.json) | The committee will not be allowed to review this one using a time machine. |
| Started Houston’s team defense instead of Pittsburgh’s | Both scored **10.0**. [Decision](decisions/2026-week-16-thursday-texans-start.json) | The front office achieved exact equality and has classified it as a strategic tie. |

[Week 16 actual-score briefing](analysis/infographics/2026-week-17-week16-results.png) · [Week 17 forecast briefing](analysis/infographics/2026-week-17-week17-projection.png)

The [Week 17 weekly review](analysis/2026-week-17.md) covers the current roster, waiver market, previous-week scorecard, and unresolved schedule conflict. The title is still undecided.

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
