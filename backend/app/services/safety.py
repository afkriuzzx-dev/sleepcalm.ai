from dataclasses import dataclass


@dataclass
class SafetyAssessment:
    level: str
    reasons: list[str]
    requires_human_help: bool


HIGH_RISK = [
    "suicide", "kill myself", "end my life", "self harm", "don't want to live",
    "hurt myself", "overdose", "die tonight"
]
MEDIUM_RISK = [
    "panic attack", "can't breathe", "breaking down", "severe anxiety", "not safe"
]


def assess_safety(text: str) -> SafetyAssessment:
    message = text.lower().strip()
    reasons = []
    level = "low"
    for kw in HIGH_RISK:
        if kw in message:
            reasons.append(f"Matched high-risk phrase: {kw}")
            level = "high"
    if level == "low":
        for kw in MEDIUM_RISK:
            if kw in message:
                reasons.append(f"Matched medium-risk phrase: {kw}")
                level = "medium"
    return SafetyAssessment(level=level, reasons=reasons, requires_human_help=level in {"high", "medium"})
