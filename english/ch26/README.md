# Chapter 26: Translation, Writing and the Human Check

*Karmaveda: Know Your Karma, Do Your Karma*

| File | What it does |
|---|---|
| `number_check.py` | Comparing the numbers of an original and its translation, Devanagari digits included |

## To run it

```bash
python number_check.py
```

Only Python 3 is needed; there is nothing else to install.

## Result

```text
in the original, not in the translation: ['3500']
in the translation, not in the original: ['5300']
```

Put your own texts in `mool` (original) and `anuvad` (translation). Limit: it does not catch numbers written in words, or a change between lakhs and millions.

The code in this folder is under the **MIT** licence. The Hindi version is in [hindi/ch26](../../hindi/ch26).
