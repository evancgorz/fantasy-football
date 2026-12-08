# Chet and the Jets

## Scoreboard

**Verified December 8: 9 wins, 4 losses · 1st of 4.** Anna’s Bananas beat us **131.54–118.60** in Week 13. We face PAYrents in Week 14 at **0.00–0.00 actual**, with ESPN projections of **131.0–107.8**. A win clinches first place. All four teams qualified for the playoffs. [Week 13 result](https://fantasy.espn.com/football/boxscore?leagueId=582597924&matchupPeriodId=13&scoringPeriodId=13&seasonId=2026&teamId=1&view=scoringperiod) · [Week 14 matchup](https://fantasy.espn.com/football/boxscore?leagueId=582597924&matchupPeriodId=14&scoringPeriodId=14&seasonId=2026&teamId=3&view=scoringperiod) · [Standings](https://fantasy.espn.com/football/league/standings?leagueId=582597924)

## Did management help?

| Call | What happened | Front office explanation |
| --- | --- | --- |
| Started running back Tony Pollard over D’Andre Swift in Week 13 | Pollard’s **11.70** counted. Swift scored **3.50** on the bench, an **8.20-point** gain from that call. [Decision](decisions/2026-week-13-thursday-pollard-over-swift.json) | The department requests that all future losses be calculated before it clocks in. |
| Replaced kicker Will Reichard with Cam Little | Little scored **3.00**. Reichard scored **13.00**. That ten-point difference still leaves us 2.94 short with everything else held equal. [Review](analysis/2026-week-14.md#week-13-decision-scorecard) | The front office tested whether ten points could be kept in a desk drawer. |
| Started quarterback Jayden Daniels in Week 13 | Daniels scored **0.40** before an in-game ankle injury. Jordan Love scored **23.76** on our bench. The difference would have flipped the result. Daniels had cleared the pregame list. [Review](analysis/2026-week-14.md#week-13-decision-scorecard) | The office has filed hindsight under “available Tuesday.” |
| Started receiver Chris Olave over Drake London in Week 6 | Olave’s **14.3** beat London’s **12.2**. That **2.1-point** difference mattered in a **1.84-point** win. [Week 6 scorecard](analysis/2026-week-07.md#week6-decision-scorecard) | Accounting classifies a 1.84-point margin as a comfortable operating reserve. |

The [Week 14 review](analysis/2026-week-14.md) covers the tight-end vacancy, waiver deadline, bench and playoff lineup windows.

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
