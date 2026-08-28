"""Feature flag evaluation with percentage rollouts and attribute rules."""

import hashlib
import json
from dataclasses import dataclass, field
from typing import Any


@dataclass
class Rule:
    attribute: str
    op: str
    value: Any

    def matches(self, context: dict[str, Any]) -> bool:
        actual = context.get(self.attribute)
        if actual is None:
            return False
        if self.op == "eq":
            return actual == self.value
        if self.op == "in":
            return actual in self.value
        if self.op == "gt":
            return actual > self.value
        if self.op == "prefix":
            return str(actual).startswith(str(self.value))
        raise ValueError(f"unknown operator {self.op!r}")


@dataclass
class Flag:
    key: str
    enabled: bool = False
    rollout_percent: float = 100.0
    rules: list[Rule] = field(default_factory=list)


def _bucket(flag_key: str, unit_id: str) -> float:
    digest = hashlib.sha256(f"{flag_key}:{unit_id}".encode()).hexdigest()
    return int(digest[:8], 16) / 0xFFFFFFFF * 100


class Evaluator:
    def __init__(self, flags: dict[str, Flag] | None = None):
        self._flags = flags or {}

    def load(self, path: str) -> None:
        with open(path) as f:
            raw = json.load(f)
        for key, spec in raw.items():
            rules = [Rule(**r) for r in spec.pop("rules", [])]
            self._flags[key] = Flag(key=key, rules=rules, **spec)

    def is_enabled(self, key: str, context: dict[str, Any]) -> bool:
        flag = self._flags.get(key)
        if flag is None or not flag.enabled:
            return False
        for rule in flag.rules:
            if not rule.matches(context):
                return False
        unit = str(context.get("user_id", ""))
        return _bucket(key, unit) < flag.rollout_percent
