"""動きの検査（MotionAudit）。物理量のトラッカーを毎フレーム記録し、宣言した向きと逆に動いたら失敗とする。"""
from dataclasses import dataclass, field
from manim import ValueTracker


@dataclass
class TrackLog:
    name: str
    direction: str            # "inc"（非減少） | "dec"（非増加） | "any"
    tol: float = 1e-9
    samples: list = field(default_factory=list)   # (t, value)

    def violations(self):
        out = []
        for (t0, v0), (t1, v1) in zip(self.samples, self.samples[1:]):
            if self.direction == "inc" and v1 < v0 - self.tol:
                out.append({"name": self.name, "t": t1, "from": v0, "to": v1, "kind": "reversed (should increase)"})
            if self.direction == "dec" and v1 > v0 + self.tol:
                out.append({"name": self.name, "t": t1, "from": v0, "to": v1, "kind": "reversed (should decrease)"})
        return out


class Audit:
    def __init__(self):
        self.logs: dict[str, tuple[TrackLog, object]] = {}

    def register(self, name: str, tracker: ValueTracker, direction: str = "inc", tol: float = 1e-9):
        self.logs[name] = (TrackLog(name, direction, tol), tracker)

    def sample(self, t: float):
        for log, tr in self.logs.values():
            log.samples.append((t, float(tr.get_value())))

    def violations(self):
        v = []
        for log, _ in self.logs.values():
            v += log.violations()
        return v

    def dump(self):
        return {name: {"direction": log.direction, "n": len(log.samples),
                       "first": log.samples[0] if log.samples else None,
                       "last": log.samples[-1] if log.samples else None}
                for name, (log, _) in self.logs.items()}
