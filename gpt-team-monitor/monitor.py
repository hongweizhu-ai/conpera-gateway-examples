"""Read-only Team/Business quota classification, adapted from Conpera TeamMonitor."""

import argparse
import json
import math
import time
from collections import Counter
from datetime import datetime
from pathlib import Path


def is_business_plan(value):
    plan = str(value or "").strip().lower().replace("-", "_").replace(" ", "_")
    return bool(plan) and ("business" in plan or plan == "team" or plan.startswith("team_"))


def future(value, now):
    if type(value) in (int, float):
        return value > now
    if isinstance(value, str) and value.strip():
        try:
            instant = datetime.fromisoformat(value.replace("Z", "+00:00"))
            return instant.tzinfo is not None and instant.timestamp() > now
        except (ValueError, OverflowError):
            return False
    return False


def window_limited(window):
    if not isinstance(window, dict):
        return False
    percent = window.get("used_percent")
    return type(percent) in (int, float) and math.isfinite(percent) and percent >= 100


def quota_limited(rate):
    return (rate.get("limit_reached") is True or rate.get("allowed") is False
            or any(window_limited(rate.get(key)) for key in ("primary_window", "secondary_window")))


def classify(account, now):
    runtime_limited = (account.get("runtime_limited") is True
                       or future(account.get("rate_limit_reset_at"), now))
    quota = account.get("quota")
    if not isinstance(quota, dict):
        return "limited" if runtime_limited else "error"
    primary = quota.get("rate_limit")
    if not isinstance(primary, dict):
        return "limited" if runtime_limited else "error"
    extra = quota.get("additional_rate_limits") or []
    rates = [item["rate_limit"] for item in extra
             if isinstance(item, dict) and isinstance(item.get("rate_limit"), dict)]
    if runtime_limited or any(quota_limited(rate) for rate in [primary, *rates]):
        return "limited"
    if account.get("status") == "inactive" or account.get("schedulable") is False:
        return "closed"
    return "healthy"


def summarize(accounts, now):
    counts = Counter({"healthy": 0, "limited": 0, "closed": 0, "error": 0})
    for account in accounts:
        if is_business_plan(account.get("plan_type")):
            counts[classify(account, now)] += 1
    return dict(counts)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("snapshot", type=Path)
    args = parser.parse_args()
    snapshot = json.loads(args.snapshot.read_text(encoding="utf-8"))
    now = snapshot["as_of"] if "as_of" in snapshot else time.time()
    print(json.dumps(summarize(snapshot["accounts"], now), indent=2))


if __name__ == "__main__":
    main()
