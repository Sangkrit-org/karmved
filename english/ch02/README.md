# Chapter 2: Karmi: The Assistant of the Karma Sequence

*Karmaveda: Know Your Karma, Do Your Karma*

Karmi is a new persona for the `assistant.py` of Buddhiveda (Chapter 14). Every night it records the four good conducts (Nirmalan, Niramish, Kootbhed, Loksamvad), and it tells the summary of the week in per cent.

| File | What it does |
|---|---|
| `karmi_add.py` | Add these lines to `assistant.py`, after `PERSONAS = {...}` and before `def main()` |
| `weekly_summary.py` | The summary of the week that runs by itself every Sunday night (uses only a read-only tool) |

## To run it

```bash
git clone https://github.com/Sangkrit-org/buddhived.git
cd buddhived/english/ch14
# add the lines of karmi_add.py to assistant.py, then:
python assistant.py karmi
```

For the weekly summary, keep `weekly_summary.py` in the same folder and run `python weekly_summary.py`.

The code in this folder is under the **MIT** licence. The Hindi version is in [hindi/ch02](../../hindi/ch02).
