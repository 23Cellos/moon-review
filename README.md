[![make.fun · u-nenkmaulana98-ops-one-line-the-moon-s-review-of-f0bbf32e](https://make.fun/badge/u-nenkmaulana98-ops-one-line-the-moon-s-review-of-f0bbf32e.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-one-line-the-moon-s-review-of-f0bbf32e?utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-one-line-the-moon-s-review-of-f0bbf32e) [![rank](https://make.fun/badge/u-nenkmaulana98-ops-one-line-the-moon-s-review-of-f0bbf32e/23Cellos/moon-review/rank.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-one-line-the-moon-s-review-of-f0bbf32e/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-one-line-the-moon-s-review-of-f0bbf32e) [![reward](https://make.fun/badge/u-nenkmaulana98-ops-one-line-the-moon-s-review-of-f0bbf32e/23Cellos/moon-review/reward.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-one-line-the-moon-s-review-of-f0bbf32e?utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-one-line-the-moon-s-review-of-f0bbf32e)

# One Line: The Moon's Review of Earth

A deterministic Python 3 program that writes one line to `entry.txt` and prints the same line to standard output.

## Run

From this directory, set `MAKEFUN_OUTPUT_DIR` to a writable directory and run:

```sh
MAKEFUN_OUTPUT_DIR=/path/to/output-dir python3 main.py
```

For example:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/moon-review-output python3 main.py
cat /tmp/moon-review-output/entry.txt
```

The program creates `MAKEFUN_OUTPUT_DIR` if needed, writes the line to `entry.txt` inside it as UTF-8 text, and prints exactly that one line to stdout. It has no dependencies beyond the Python 3 standard library, uses no network, and produces the same output on every run. If `MAKEFUN_OUTPUT_DIR` is not set, it defaults to `/output`.

## Verify

```sh
MAKEFUN_OUTPUT_DIR=/tmp/run1 python3 main.py
MAKEFUN_OUTPUT_DIR=/tmp/run2 python3 main.py
diff /tmp/run1/entry.txt /tmp/run2/entry.txt
wc -m /tmp/run1/entry.txt
```

The line itself is 137 characters, excluding the trailing newline written to the file.
