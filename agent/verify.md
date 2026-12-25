# Check a guide selection

From the reviewed checkout, use Python 3.11 or later. Run these commands individually.

```sh
python3 scripts/build.py --check
python3 -m unittest discover
python3 guide.py read types --version 5.0.0
python3 guide.py read types --version 999.0.0
```

The first two commands check reproducibility and behavior. The third returns the 5.0.0 contract. The final command deliberately requests an undocumented version. It must exit unsuccessfully with a reason and emit no contract. Do not submit an empty response as a valid selection.

Check the [reader API](api.md) against a project containing two different versions. A nested dependency and a top-level dependency may point at different guides. The CLI should show both in `discover` and refuse to choose one in `brief`. Record the exact command, exit status, selected ID and the installed file that confirms your decision.
