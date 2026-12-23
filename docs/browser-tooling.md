# ARCHIVED — Codex browser tooling readiness and recovery

This file preserves platform-specific recovery history from the former Codex/ChatGPT setup. Do not treat its plugin names, thread IDs, or versioned paths as current. Use [the agent-neutral browser contract](browser-tooling-current.md) and the current agent's documented browser adapter.

## Recover local browser access for the Head Coach chat

Use this sequence when supported in-app tab creation fails because the browser service is unavailable, including when the tool says `Local browser access is unavailable for this chat`. If the browser is reachable but the ESPN tab is missing, use normal tab creation first.

1. Check the desktop app's window inventory through Computer Use. If the installed ChatGPT app has no visible window, open it using its returned app ID and verify that its window appears.
2. Use `mcp__codex_app__navigate_to_codex_page` with `threadId: "01a09c17-7e9a-7380-9748-bda15f3dcf51"` to show the existing Head Coach chat. Check for `navigated: true`.
3. Retry the supported in-app browser connection from that chat. If local access is still unavailable, run `mcp__cua_repl.js_reset` once. This clears the Computer Use JavaScript bindings and leaves browser data intact.
4. Make this the first call in the fresh Computer Use session. Read its returned documentation and initial page state.

   ```javascript
   let espn = await cua.createBrowserTab(
     "iab",
     "https://fantasy.espn.com/football/team?leagueId=582597924&teamId=3&seasonId=2026",
     { visible: true },
   );
   ```

5. Verify that ESPN shows the signed-in Chet and the Jets clubhouse, the requested league, team and season, and the current week's roster and management controls. Preserve the verified team tab with the browser's documented tab-marking method. Refresh game deadlines and pending transactions before continuing the coaching run.
6. If ESPN visibly requests sign-in, preserve the sign-in tab and follow the manual handoff procedure. If browser initialization still fails after the reset, record the exact tool failure and any affected deadline. A queued browser panel only opens when the chat is shown. Confirm access from readable ESPN content before reporting recovery.

This sequence restored authenticated Week 12 access on November 25 after a graceful app restart attempt timed out. Future scheduled runs still need to verify access independently. [Verified recovery record](../decisions/2026-week-12-browser-restored.json).

## November 1 access recovery

Sunday08AMEST supported unified Computer Use successfully read authenticated team3/2026/Week8 and saved/reloaded three legal lineup changes. No permission/security changes or credential access. October30 permission failure below is historical, not a current blocker. Future runs still verify access independently; this does not establish late-trigger cause or repair scheduling. Current in-app tab1 preserved for next check.

## October30 runtime and permission incident

Browser/unifiedComputerUseinstalledmetadata now26.1027.30824(enabled). Read-onlycheckverified currentcache browser-client.mjspresent at C:/Users/Evan Gorczynski/.codex/plugins/cache/openai-bundled/browser/26.1027.30824/scripts/browser-client.mjs; do not assume the historical26.1002path below remains current. SkillsfoldercontainednoSKILL.md. getTab/directtabs.get reportedbrowser.userunavailable; documentedfreshiabteamtabcreationbrieflyrestoredauthenticatedESPNread. LaterCUAwaswithdrawnduringhealthinspection;NodeREPLreturnedandtrustedsetupfailedwith **Local browser use is disabled in Work settings**. Thisispermission/toolavailabilityfailure,notanESPNloginfailure. Stoponthisrestriction;donotswitchcontrolmethods/browsersorshelltobypassit,changepermissionssilently,orrequestcredentials. OwnerneedsbrowseruseenabledinWorksettingsfornextlivecheck. Freshsetuphasnotbeensuccessfullyverifiedonthisversion;recheckinstalledmetadata/runtime/toolavailabilityafteraccessrestoration. Existingtab1leftuntouched;newtab2handoffmarkunconfirmedafterwithdrawal.

Use the installed desktop browser integration, not shell browser control, raw CDP, credential exports, or a replacement third-party browser. Keep the existing in-app preference and site security/approval checks. A visible or queued panel is not evidence of a readable browser session.

## Choose the available supported tool

1. Inspect the current tool inventory on each run. Prefer unified Computer Use (`mcp__cua_repl.js`) when exposed. Follow its first-call entry-point instructions exactly, read the returned documentation, select the in-app browser, and inspect or create a team tab even if the tab list is empty.
2. If that particular tool is absent, inspect whether the installed Browser plugin exposes its supported Node REPL (`mcp__node_repl__js`). Missing one namespace does not establish that every browser tool is missing.
3. In the Browser Node REPL, reuse an already initialized `agent` and selected `browser`. Do not reset/import another runtime just because a tab is missing or a page times out. If initialization has not succeeded, initialize the installed Browser runtime once as described below. Read the selected browser's complete documentation before navigation or inspection.
4. If neither tool exists, or trusted setup fails, stop browser actions and report a tooling failure with the affected kickoff/deadline. Do not ask for an ESPN password or declare login-required unless an actual readable ESPN page displays it. Opening a panel cannot repair absent controls.

## Installed Browser runtime setup

October 8 inspection confirmed `browser@openai-bundled` and `unified-computer-use@openai-bundled` installed/enabled at version 26.1002.52244. The Browser plugin's bundled skills directory was empty in the two old Sunday chats; its supported Node tool was present but `agent`/`cua` were not initialized. The public ChatGPT plugin-permissions connector did not resolve these local bundled identities correctly; its `not_installed` answer is not authoritative for local Codex installation. Use local plugin metadata and actual tool availability.

Before setup, verify the installed version/path using `codex plugin list --marketplace openai-bundled --json` and a read-only file-existence check. These diagnostics do not control a browser. Do not download runtime code, modify the plugin cache, or assume this versioned path remains valid after an app update.

For the currently verified Windows installation, in the Browser plugin's Node REPL only:

```javascript
var { setupBrowserRuntime } = await import(
  'file:///C:/Users/Evan%20Gorczynski/.codex/plugins/cache/openai-bundled/browser/26.1002.52244/scripts/browser-client.mjs'
);
var agent = await setupBrowserRuntime();
var browser = await agent.browsers.get('iab');
nodeRepl.write(await browser.documentation());
```

Use this only when no successful runtime initialization exists. If installation changes, obtain the current installed path from metadata rather than trying guessed versions. Use the file URL for Windows module imports. Do not inspect implementation internals or call private service/RPC methods. Setup uses the Browser plugin's trusted browser service and existing policy enforcement.

After reading returned documentation, use only its listed APIs to obtain/create the ESPN team tab, navigate if necessary, read live team/league/season/week and individual locks, and preserve the tab with the supported method. Stop on any denied action rather than finding another route around it. A normal timeout may be investigated with a fresh supported inventory/page inspection and one bounded retry; do not repeatedly reload sign-in forms.

## Evidence and failure classification

Record tool surface, setup result, observation time, live identity/week, inspected locks, preserved tab, and missing evidence. Separate `tools-unavailable`, `runtime-uninitialized`, `browser-unavailable`, `login-required`, and `usage-limit`. Tool-call completion alone is not proof that setup or live inspection succeeded. A usage failure is not an ESPN authentication failure; do not change model, redeem resets, buy credits, or repeatedly relaunch tests without authority.

The October 8 recovery retest initially ended on account usage errors after setup calls. The subsequent supported-runtime follow-up succeeded in BOTH Sunday chats at approximately 6:53 AM EDT: each read authenticated league 582597924/team 3/season 2026/Week 5, individual locks and roster, and preserved its own tab. No ESPN mutation occurred. All six saved prompts now require this readiness procedure, while retaining their existing model, schedules and authority. Future scheduled runs must independently verify access; manual tests do not prove unattended dispatch or restart persistence.

## November 8 owner recovery requirement

On every run, actively obtain the ESPN connection. First bind the supplied current ESPN tab when one is present. If the tab is absent or stale, create a fresh in-app team tab through the supported API even when inventory is empty. If creation says browser unavailable, inspect current browser inventory and use an available supported in-app binding. Consult the selected browser troubleshooting documentation when available before declaring recovery exhausted. Preserve a successful tab using markHandoff each turn.

A missing tab and an unavailable browser service are distinct. Tab creation can recover a missing tab. When the service exposes no browser and supported creation fails, report the exact tool failure and deadline. Never promise that a browser service will always be available. No credential extraction, raw control workaround or security bypass.

November 8 owner-triggered retry bound existing in-app tab 1 successfully and read authenticated team 3 / season 2026 / Week 9. London card showed Healthy. Early Robinson/London kickoff remained Sunday 9:30 a.m. Eastern. This verifies interactive recovery only. Unattended persistence still needs independent verification.

## November 25 owner-requested runtime diagnosis

Read-only installed metadata verified browser, unified-computer-use, chrome and computer-use enabled at version 26.1120.50957, and the matching browser-client.mjs exists. With no initialized Node browser bindings, one supported setupBrowserRuntime call returned: **Local browser access is unavailable for this chat**. This refines the earlier iab-unavailable diagnosis: installed plugins are present, but this chat cannot initialize local browser access. It is not a verified ESPN login failure. Do not repeatedly reinstall, recreate tabs, switch control mechanisms, change security settings or create a replacement chat to evade this restriction. Restore supported local browser availability in the existing chat, then rerun the documented setup and verify ESPN. No repair or login state has been verified.
