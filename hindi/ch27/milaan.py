# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Rajendra Kumar Pandey
# कर्मवेद : अध्याय 27
# https://github.com/Sangkrit-org/karmved

from datetime import date

bahi = [(date(2026, 12, 14), 450, "रमेश"), (date(2026, 12, 14), 1200, "सुरेश"),
        (date(2026, 12, 15), 300, "गीता"), (date(2026, 12, 15), 300, "मोहन")]
bank = [(date(2026, 12, 14), 450), (date(2026, 12, 15), 1200),
        (date(2026, 12, 15), 300), (date(2026, 12, 16), 90)]

def milaan(bahi, bank, din=1):
    """एक ही राशि, और एक दिन के भीतर : तभी जोड़ी मानो"""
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
print("बही में है, बैंक में नहीं :", khule)
print("बैंक में है, बही में नहीं :", [(str(t), r) for t, r in bacha])
