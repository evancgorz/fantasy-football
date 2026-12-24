import json
from datetime import datetime, timedelta
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
MANIFEST = ROOT / "docs" / "automation-manifest.json"
EXPECTED_TRIGGERS = {
    "weekly-review-tuesday": "every tuesday 9am",
    "waiver-tuesday": "every tuesday 7pm",
    "waiver-wednesday": "every wednesday 7pm",
    "thursday-preflight": "every thursday 5pm",
    "thursday-final": "every thursday 7pm",
    "sunday-early-0800": "every sunday 8am",
    "sunday-early-noon": "every sunday noon",
    "sunday-late-1500": "every sunday 3pm",
    "sunday-late-1900": "every sunday 7pm",
    "monday-preflight": "every monday 5pm",
    "monday-final": "every monday 7pm",
}
EXPECTED_LOGICAL_TASKS = {
    "fantasy-weekly-review",
    "fantasy-waiver-execution",
    "thursday-lineup-check",
    "sunday-early-lineup-check",
    "sunday-late-game-lineup-check",
    "monday-night-lineup-check",
}


def main() -> None:
    manifest = json.loads(MANIFEST.read_text(encoding="utf-8"))
    tasks = manifest.get("logical_tasks", [])
    triggers = manifest.get("triggers", [])
    if len(tasks) != 6 or {task.get("id") for task in tasks} != EXPECTED_LOGICAL_TASKS:
        raise SystemExit("Expected the six documented logical task contracts")
    if manifest.get("timezone") != "America/New_York":
        raise SystemExit("Manifest timezone must be America/New_York")
    if manifest.get("executor", {}).get("catch_up") is not False:
        raise SystemExit("Missed runs must be skipped (catch_up=false)")

    task_by_id = {task["id"]: task for task in tasks}
    trigger_by_id = {trigger.get("id"): trigger for trigger in triggers}
    if len(triggers) != 11 or len(trigger_by_id) != len(triggers):
        raise SystemExit("Expected 11 uniquely named weekly trigger entries")
    if set(trigger_by_id) != set(EXPECTED_TRIGGERS):
        raise SystemExit("Trigger IDs are missing or unexpected")

    runtime_ids = []
    for trigger_id, schedule in EXPECTED_TRIGGERS.items():
        trigger = trigger_by_id[trigger_id]
        if trigger.get("schedule") != schedule or not schedule.startswith("every "):
            raise SystemExit(f"{trigger_id}: expected a standard weekly natural-language schedule")
        if trigger.get("status") != "active":
            raise SystemExit(f"{trigger_id}: runtime status is not active")
        logical_id = trigger.get("logical_task_id")
        if logical_id not in task_by_id:
            raise SystemExit(f"{trigger_id}: invalid logical task mapping")
        runtime_id = trigger.get("runtime_job_id")
        if not isinstance(runtime_id, str) or not runtime_id:
            raise SystemExit(f"{trigger_id}: missing runtime job ID")
        runtime_ids.append(runtime_id)

    for task_id, task in task_by_id.items():
        task_file = ROOT / task.get("task_file", "")
        if not task_file.is_file():
            raise SystemExit(f"{task_id}: missing task file {task_file}")
        text = task_file.read_text(encoding="utf-8").lower()
        if "permission:" not in text:
            raise SystemExit(f"{task_id}: missing permission declaration")
        if "codex" in text or "chatgpt" in text:
            raise SystemExit(f"{task_id}: task file is not agent-neutral")

    if len(set(runtime_ids)) != 11:
        raise SystemExit("Runtime job IDs must be unique")
    if "unpinned" not in manifest["executor"].get("model_policy", "").lower():
        raise SystemExit("Model policy must accurately state unpinned behavior")

    holiday = manifest.get("one_offs", {})
    entries = holiday.get("entries", [])
    expected_holiday = {
        "2026-12-25T13:00:00-05:00", "2026-12-25T16:30:00-05:00",
        "2026-12-25T20:15:00-05:00", "2026-12-26T16:30:00-05:00",
        "2026-12-26T20:00:00-05:00",
    }
    if len(entries) != 5 or {e.get("target_kickoff") for e in entries} != expected_holiday:
        raise SystemExit("Expected five distinct Week 16 holiday kickoff checks")
    if holiday.get("timezone") != "America/New_York" or holiday.get("catch_up") is not False:
        raise SystemExit("Holiday checks must use Eastern time and skip missed runs")
    if holiday.get("delivery") != "inbox" or "action-capable" not in holiday.get("permission", ""):
        raise SystemExit("Holiday checks require Inbox delivery and action-capable scope")
    holiday_task = ROOT / holiday.get("task_file", "")
    if not holiday_task.is_file() or "**Permission:** Action-capable" not in holiday_task.read_text(encoding="utf-8"):
        raise SystemExit("Holiday task must exist and declare action-capable permission")
    holiday_ids = [e.get("id") for e in entries]
    holiday_runtime_ids = [e.get("runtime_job_id") for e in entries]
    if len(set(holiday_ids)) != 5 or len(set(holiday_runtime_ids + runtime_ids)) != 16 or not all(holiday_runtime_ids):
        raise SystemExit("Holiday IDs must be present and unique across all jobs")
    for entry in entries:
        start = datetime.fromisoformat(entry["run_at"])
        kickoff = datetime.fromisoformat(entry["target_kickoff"])
        if start.utcoffset() != timedelta(hours=-5) or kickoff.utcoffset() != timedelta(hours=-5):
            raise SystemExit(f"{entry['id']}: expected explicit Eastern standard time")
        if kickoff - start != timedelta(hours=1):
            raise SystemExit(f"{entry['id']}: expected one hour of lead time")
    print("PASS: six logical tasks map to 11 active standard-weekly triggers with unique runtime IDs.")
    print("PASS: five distinct Week 16 one-off checks precede their kickoffs by one hour.")
    print("Runtime dispatch/browser availability still requires scheduler readback and a live run.")


if __name__ == "__main__":
    main()
