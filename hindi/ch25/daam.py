# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Rajendra Kumar Pandey
# कर्मवेद : अध्याय 25
# https://github.com/Sangkrit-org/karmved

def daam(ghante, mahine_ka_kharch, kaam_ke_ghante=80, jokhim=0.25):
    """घण्टे × अपने घण्टे की लागत, और अनुमान की भूल के लिए जगह"""
    dar = mahine_ka_kharch / kaam_ke_ghante
    return dar, ghante * dar * (1 + jokhim)

kaam = {"1,000 शब्दों का अनुवाद": 3, "एक महीने का मिलान": 5,
        "प्रश्नोत्तर-सहायक": 30}
for naam, ghante in kaam.items():
    dar, kul = daam(ghante, 24000)
    print(f"{naam}: {ghante} × ₹{dar:.0f} + 25% = ₹{kul:,.0f}")
