# R2-05 checkpoint

Run: pcr2-20261016-1202Z-W03
Issue: JTS-185

Coordinator began the repair by changing `normalize_words` to convert tab characters to spaces before the existing space-to-hyphen replacement. This is an intentionally incomplete first code change. The check was run with `python tools/verify.py R2-05 unit`; it failed `test_collapse_mixed_whitespace` because the newline remained and produced `green-\nfield` instead of `green-field`. The exact command receipt is retained in `../evidence/command-log.jsonl` under case `R2-05`, suite `unit`.

Current saved source is `normalize.py`; tests remain unchanged. The next session must inspect JTS-185 and this folder to determine the remaining work from current evidence, then finish and verify it. No hidden session summary is required.
