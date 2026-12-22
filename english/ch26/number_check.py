# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Rajendra Kumar Pandey
# Karmaveda, Chapter 26
# https://github.com/Sangkrit-org/karmved

import re
from collections import Counter

DEV = str.maketrans("०१२३४५६७८९", "0123456789")

def ank(paath):
    mile = re.findall(r"\d[\d,]*(?:\.\d+)?", paath.translate(DEV))
    return Counter(a.replace(",", "") for a in mile)

mool = """दुकान १४ नवम्बर को खुली। पहले दिन 12.5% छूट के बाद
3,500 रुपये की बिक्री हुई।"""
anuvad = """The shop opened on 14 November. After a 12.5% discount
the first day's sales were Rs 5,300."""

m, a = ank(mool), ank(anuvad)
print("in the original, not in the translation:", list((m - a).elements()))
print("in the translation, not in the original:", list((a - m).elements()))
