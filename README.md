# flagdrift

A CLI snapshot is kept only when documented flags still have the same effect.

`ship` is the new rule. It writes `kept.txt` only when that rule passes. The copied tool `clicontract` is unchanged.

No API key. Python 3.11 or newer and the standard library.

## Run

```bash
python test_flagdrift.py
```
