# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Rajendra Kumar Pandey
# Karmaveda: Chapter 2: the automatic summary at night
# https://github.com/Sangkrit-org/karmved

"""A weekly summary of the good conducts that runs by itself every Sunday night (Karmaveda, Chapter 2)

It is just like daily_summary.py of Buddhiveda; it uses only a read-only tool,
so it can run without asking. First add the lines of karmi_add.py to assistant.py.
Result: assistant_data/work/weekly_YYYY-MM-DD.md
"""
from datetime import date

import ollama

from assistant import MODEL, WORK, conduct_summary

day = date.today()
summary = conduct_summary(7)

prompt = f"""Today is {day.isoformat()}. Below are the percentages of my four good conducts in the last seven days.
Write a short summary in three parts:
1. Which good conduct was kept best, and which was the weakest
2. One small, concrete task for tomorrow for the weakest good conduct
3. One line of encouragement
Use only the information given below.

{summary}"""

r = ollama.chat(model=MODEL, messages=[{"role": "user", "content": prompt}], think=False)
file = WORK / f"weekly_{day.isoformat()}.md"
file.write_text(f"# Weekly summary of the good conducts, {day.isoformat()}\n\n{r.message.content}\n", encoding="utf-8")
print("summary written:", file)
