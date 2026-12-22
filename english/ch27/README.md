# Chapter 27: Accounts, Matching and Protection

*Karmaveda: Know Your Karma, Do Your Karma*

| File | What it does |
|---|---|
| `matching.py` | Matching a register with a bank or UPI statement |

## To run it

```bash
python matching.py
```

Only Python 3 is needed; there is nothing else to install.

## Result

```text
in the register, not in the bank: [('Mohan', 300)]
in the bank, not in the register: [('2026-12-16', 90)]
```

The names and amounts are invented. If two customers have the same amount, the program may name the wrong one; the result is a question, not a verdict.

The code in this folder is under the **MIT** licence. The Hindi version is in [hindi/ch27](../../hindi/ch27).
