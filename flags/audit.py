"""Audit log of flag evaluations for debugging rollouts."""

import time
from collections import deque


class EvaluationLog:
    def __init__(self, max_entries: int = 1000):
        self._entries: deque = deque(maxlen=max_entries)

    def record(self, flag_key: str, context: dict, result: bool) -> None:
        self._entries.append({
            "ts": time.time(),
            "flag": flag_key,
            "user_id": context.get("user_id"),
            "result": result,
        })

    def recent(self, flag_key: str | None = None, limit: int = 50) -> list[dict]:
        rows = [e for e in self._entries if flag_key is None or e["flag"] == flag_key]
        return rows[-limit:]

    def enable_rate(self, flag_key: str) -> float:
        rows = [e for e in self._entries if e["flag"] == flag_key]
        if not rows:
            return 0.0
        return sum(1 for e in rows if e["result"]) / len(rows)
