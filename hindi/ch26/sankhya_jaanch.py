# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Rajendra Kumar Pandey
# कर्मवेद : अध्याय 26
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
print("मूल में है, अनुवाद में नहीं :", list((m - a).elements()))
print("अनुवाद में है, मूल में नहीं :", list((a - m).elements()))
