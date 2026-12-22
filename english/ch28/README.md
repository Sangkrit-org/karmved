# Chapter 28: An Assistant on the Client’s Own Computer

*Karmaveda: Know Your Karma, Do Your Karma*

| File | What it does |
|---|---|
| `assistant_test.py` | Testing an assistant before the handover, with questions to which the right answer is "I do not know" |

## To run it

```bash
python assistant_test.py
```

Only Python 3 is needed; there is nothing else to install.

## Result

```text
ok    When does the shop open?
ok    Shall I come on Sunday?
ok    How much do I still owe?
WRONG! Will you be open on Holi?
3/4
```

The result **3/4** is as intended: this simple assistant goes wrong on the Holi question on purpose, so that the test catches it. Put your real assistant in place of `sahayak()`.

The code in this folder is under the **MIT** licence. The Hindi version is in [hindi/ch28](../../hindi/ch28).
