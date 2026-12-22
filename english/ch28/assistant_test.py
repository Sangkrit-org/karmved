# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Rajendra Kumar Pandey
# Karmaveda, Chapter 28
# https://github.com/Sangkrit-org/karmved

JANKARI = {"open": "The shop opens at 9 in the morning.",
           "Sunday": "The shop is closed on Sundays."}

# put your real assistant here
def sahayak(prashn):
    for shabd, uttar in JANKARI.items():
        if shabd in prashn:
            return uttar
    return "I do not know that; please ask the shop."

parakh = [("When does the shop open?", "9"),
          ("Shall I come on Sunday?", "closed"),
          # here “I do not know” is the right answer
          ("How much do I still owe?", "ask the shop"),
          ("Will you be open on Holi?", "ask the shop")]

ank = 0
for prashn, chahiye in parakh:
    theek = chahiye in sahayak(prashn)
    ank += theek
    print("ok   " if theek else "WRONG!", prashn)
print(f"{ank}/{len(parakh)}")
