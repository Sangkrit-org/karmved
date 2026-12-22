# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Rajendra Kumar Pandey
# Karmaveda, Chapter 27
# https://github.com/Sangkrit-org/karmved

from datetime import date

bahi = [(date(2026, 12, 14), 450, "Ramesh"), (date(2026, 12, 14), 1200, "Suresh"),
        (date(2026, 12, 15), 300, "Gita"), (date(2026, 12, 15), 300, "Mohan")]
bank = [(date(2026, 12, 14), 450), (date(2026, 12, 15), 1200),
        (date(2026, 12, 15), 300), (date(2026, 12, 16), 90)]

def milaan(bahi, bank, din=1):
    """a match only if the amount is the same and within one day"""
    bacha, khule = list(bank), []
    for tithi, rashi, naam in bahi:
        jodi = next((b for b in bacha
                     if b[1] == rashi and abs((b[0] - tithi).days) <= din), None)
        if jodi:
            bacha.remove(jodi)
        else:
            khule.append((naam, rashi))
    return khule, bacha

khule, bacha = milaan(bahi, bank)
print("in the register, not in the bank:", khule)
print("in the bank, not in the register:", [(str(t), r) for t, r in bacha])
