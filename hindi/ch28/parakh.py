# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Rajendra Kumar Pandey
# कर्मवेद : अध्याय 28
# https://github.com/Sangkrit-org/karmved

JANKARI = {"बजे": "दुकान सुबह 9 बजे खुलती है।",
           "रविवार": "रविवार को दुकान बन्द रहती है।"}

# यहाँ अपना असली सहायक लगाओ
def sahayak(prashn):
    for shabd, uttar in JANKARI.items():
        if shabd in prashn:
            return uttar
    return "यह मुझे नहीं पता; दुकान से पूछें।"

parakh = [("दुकान कितने बजे खुलती है?", "9"),
          ("क्या रविवार को आऊँ?", "बन्द"),
          # यहाँ “नहीं पता” ही सही उत्तर है
          ("मेरा कितना उधार बाकी है?", "दुकान से पूछें"),
          ("क्या होली के दिन 11 बजे आऊँ?", "दुकान से पूछें")]

ank = 0
for prashn, chahiye in parakh:
    theek = chahiye in sahayak(prashn)
    ank += theek
    print("ठीक " if theek else "भूल!", prashn)
print(f"{ank}/{len(parakh)}")
