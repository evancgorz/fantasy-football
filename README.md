# Chet and the Jets

## Scoreboard

**Last verified: 8 wins, 3 losses · 1st of 4** through Week 11. We lost that week to PAYrents **112.36–119.76**. In Week 12, we led Oldies but Goodies **181.10–161.04** late in the third quarter of Bucky Irving’s Monday game, as of Nov. 30 at 10:34 p.m. Eastern. ESPN required sign-in on Dec. 1, so the final fantasy result and current standings are still unverified. [ESPN team](https://fantasy.espn.com/football/team?leagueId=582597924&teamId=3&seasonId=2026) · [Week 12 box score](https://fantasy.espn.com/football/boxscore?leagueId=582597924&matchupPeriodId=12&seasonId=2026&teamId=2)

## Did management help?

| Call | What happened | Front office explanation |
| --- | --- | --- |
| Put receiver Chris Olave in for Drake London in Week 6 | Olave scored **14.3** to London’s **12.2**. We won **139.44–137.60**. With London in that spot and everything else held equal, we’d have lost by **0.26**. [Week 6 scorecard](analysis/2026-week-07.md#week6-decision-scorecard) | Accounting classifies a 1.84-point margin as a comfortable operating reserve. |
| Put receiver Jaxon Smith-Njigba in for Chris Olave in Week 12 | His **26.8** counted for us. Olave scored **19.9** on our bench, a **6.9-point** difference in that spot. We made the switch after ESPN cleared his injury tag. [Decision](decisions/2026-week-12-sunday-smith-njigba.json) | We refreshed a webpage and immediately took credit for his ability to catch things. |
| Picked up Pittsburgh’s defense in Week 11 and kept it for Week 12 | The pickup covered Seattle’s scheduled week off. Pittsburgh scored **26.0** for us in Week 12. [Pickup](decisions/2026-week-11-pittsburgh-award.json) · [Week 12 report](analysis/2026-week-12.md) | We hired a temp for vacation coverage. The temp now runs the department. |
| Kept running back Bucky Irving in for Monday | He ran for **144 yards and two touchdowns**. We’re waiting on ESPN to verify his final fantasy points. [Pregame decision](decisions/2026-week-12-monday-final.json) · [Tampa Bay box score](https://www.buccaneers.com/game-day/2026/reg-week12/panthers-at-buccaneers/box-score) | One employee worked the entire night shift. Management has scheduled a meeting to congratulate itself. |
| Put running back Bijan Robinson in for Jonathan Taylor in Week 12 | Robinson’s **26.3** counted. Taylor’s **32.9** stayed on the bench, a **6.6-point** miss on that call. [Decision](decisions/2026-week-12-robinson-for-taylor.json) | Management congratulates the bench on exceeding its performance targets. |

The Tuesday review refreshes this scoreboard and scorecard after the games. The [Week 13 review](analysis/2026-week-13.md) includes the confirmed NFL schedule, players with a week off and the ESPN access handoff.

## How we run the team

All six coaching schedules now return to the existing Head Coach chat (October 15), instead of creating a new chat per run. See [scheduling/recovery](docs/automation-recovery.md). Keep that chat on the requested 6.1 Sol/Medium setting; chat-attached jobs do not have independent model overrides.

This repository contains the operating design and decision records for managing the ESPN Fantasy Football team **Chet and the Jets**.

Start here:

- [ESPN team-management design](docs/espn-team-management-design.md)
- [Decision log](docs/decision-log.md)
- [Change-control and GitHub workflow](docs/change-control.md)
- [Shared coaching policy](docs/coaching-policy.md)
- [Weekly report template](docs/templates/weekly-analysis.md)
- [Weekly analysis archive](analysis/)
- [Structured decision records](decisions/README.md)
- [Browser recovery and schedules](docs/automation-recovery.md)
- [Browser tooling readiness](docs/browser-tooling.md)

The authenticated ESPN browser session is the source of truth for team state and the only intended write path. Do not commit passwords, session cookies, `espn_s2`, `SWID`, API keys, or exported private league data.

Every state-changing fantasy action must be recorded, committed, and pushed to the configured GitHub remote immediately after ESPN confirms the result. Analysis-only checks do not create empty commits.

October 11: hands-off team decisions under [coaching-policy.md](docs/coaching-policy.md); read-only reviews/preflights and platform/security controls remain. [Simple infographic workflow](docs/infographics.md) provides sourced move/projection summaries.
