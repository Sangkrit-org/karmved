# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Rajendra Kumar Pandey
# Karmaveda: Chapter 2: Karmi: The Assistant of the Karma Sequence
# https://github.com/Sangkrit-org/karmved

# Karmaveda, Chapter 2: add these lines to assistant.py from Buddhiveda,
# after PERSONAS = {...} and before def main().
from datetime import timedelta

KARMA_FILE = DATA / "karma.csv"
CONDUCTS = ["Nirmalan", "Niramish", "Kootbhed", "Loksamvad"]
VALUES = {"yes": 1.0, "half": 0.5, "no": 0.0}

def record_conducts(nirmalan: str, niramish: str, kootbhed: str, loksamvad: str) -> str:
    """Records today's four good conducts. Every value is yes, half or no.

    Args:
      nirmalan: did you do the cleaning today? yes, half or no
      niramish: did you eat meat-free food from the home kitchen today? yes, half or no
      kootbhed: did you find the key to a problem, or write a program, today?
      loksamvad: did you write something for the public good today?
    """
    values = [nirmalan, niramish, kootbhed, loksamvad]
    if any(v not in VALUES for v in values):
        return "Every value must be yes, half or no."
    _append(KARMA_FILE, ["date"] + CONDUCTS, [date.today().isoformat()] + values)
    return "Recorded: " + ", ".join(f"{c} {v}" for c, v in zip(CONDUCTS, values))

def conduct_summary(days: int = 7) -> str:
    """Tells how far each good conduct was kept in the last few days, in per cent.

    Args:
      days: how many days to look at, such as 7
    """
    since = (date.today() - timedelta(days=int(days) - 1)).isoformat()
    rows = [r for r in _read(KARMA_FILE) if r["date"] >= since]
    if not rows:
        return f"Nothing is recorded in the last {days} days."
    result = [f"{c}: {100 * sum(VALUES[r[c]] for r in rows) / len(rows):.0f}%" for c in CONDUCTS]
    return f"Days recorded: {len(rows)}\n" + "\n".join(result)

TOOLS["record_conducts"] = record_conducts
TOOLS["conduct_summary"] = conduct_summary
NO_ASK.add("conduct_summary")

PERSONAS["karmi"] = {
    "name": "Karmi",
    "job": ("You are the assistant of my karma sequence. At night ask me about the four good conducts and record them, "
            "tell me the summary of the week, and for the weakest conduct suggest one small task for tomorrow. "
            "Never fill in a value by guesswork; ask."),
    "tools": ["today", "record_conducts", "conduct_summary", "add_task", "write_file"],
}
