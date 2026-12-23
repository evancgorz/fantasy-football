import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
MANIFEST = ROOT / "docs" / "automation-manifest.json"
EXPECTED = {
    "fantasy-weekly-review": "0 9 * * 2",
    "fantasy-waiver-execution": "0 19 * * 2,3",
    "thursday-lineup-check": "0 17,19 * * 4",
    "sunday-early-lineup-check": "0 8,12 * * 0",
    "sunday-late-game-lineup-check": "0 15,19 * * 0",
    "monday-night-lineup-check": "0 17,19 * * 1",
}


def main() -> None:
    manifest = json.loads(MANIFEST.read_text(encoding="utf-8"))
    tasks = manifest.get("tasks", [])
    if len(tasks) != 6:
        raise SystemExit(f"Expected 6 task definitions, found {len(tasks)}")
    if manifest.get("timezone") != "America/New_York":
        raise SystemExit("Manifest timezone must be America/New_York")
    if manifest.get("executor", {}).get("catch_up") is not False:
        raise SystemExit("Missed runs must be skipped (catch_up=false)")

    by_id = {task.get("id"): task for task in tasks}
    if len(by_id) != len(tasks) or set(by_id) != set(EXPECTED):
        raise SystemExit("Task IDs are missing, duplicated, or unexpected")

    runtime_ids = []
    for task_id, schedule in EXPECTED.items():
        task = by_id[task_id]
        if task.get("schedule") != schedule:
            raise SystemExit(f"{task_id}: schedule mismatch")
        if task.get("timezone") != manifest["timezone"]:
            raise SystemExit(f"{task_id}: timezone mismatch")
        if task.get("status") != "active":
            raise SystemExit(f"{task_id}: runtime status is not active")
        runtime_id = task.get("runtime_job_id")
        if not isinstance(runtime_id, str) or not runtime_id:
            raise SystemExit(f"{task_id}: missing runtime job ID")
        runtime_ids.append(runtime_id)

        task_file = ROOT / task.get("task_file", "")
        if not task_file.is_file():
            raise SystemExit(f"{task_id}: missing task file {task_file}")
        text = task_file.read_text(encoding="utf-8").lower()
        if "permission:" not in text:
            raise SystemExit(f"{task_id}: missing permission declaration")
        if "codex" in text or "chatgpt" in text:
            raise SystemExit(f"{task_id}: task file is not agent-neutral")

    if len(set(runtime_ids)) != 6:
        raise SystemExit("Runtime job IDs must be unique")
    if "unpinned" not in manifest["executor"].get("model_policy", "").lower():
        raise SystemExit("Model policy must accurately state unpinned behavior")
    print("PASS: six active schedules, unique runtime IDs, expected cadence, and agent-neutral task files.")
    print("Runtime dispatch/browser availability still requires separate scheduler readback and a live run.")


if __name__ == "__main__":
    main()