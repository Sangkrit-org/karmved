# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Rajendra Kumar Pandey
# Karmaveda, Chapter 25
# https://github.com/Sangkrit-org/karmved

def daam(ghante, mahine_ka_kharch, kaam_ke_ghante=80, jokhim=0.25):
    """hours × the cost of your hour, plus room for a wrong estimate"""
    dar = mahine_ka_kharch / kaam_ke_ghante
    return dar, ghante * dar * (1 + jokhim)

kaam = {"translation of 1,000 words": 3, "one month of reconciliation": 5,
        "question-and-answer assistant": 30}
for naam, ghante in kaam.items():
    dar, kul = daam(ghante, 24000)
    print(f"{naam}: {ghante} × ₹{dar:.0f} + 25% = ₹{kul:,.0f}")
