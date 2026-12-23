# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## What this is

pyBusters is a minimal directory brute-forcing tool (similar to gobuster/dirbuster) written as a
single Python script, `pybuster.py`. It takes a target URL and a wordlist, and requests
`<url>/<word>` for each wordlist entry, printing any path that returns HTTP 200.

This is a dual-use security tool. Treat it the same way as other pentesting utilities: help with
functionality, correctness, and features, but keep usage scoped to authorized targets (the user's
own infrastructure, CTF boxes, or engagements they're cleared for).

## Environment

- Python 3.12, with a local virtualenv at `venv/`.
- Dependencies (installed in `venv`, no `requirements.txt` present yet): `requests`,
  `beautifulsoup4`, plus their transitive deps (`urllib3`, `idna`, `certifi`,
  `charset_normalizer`, `soupsieve`).

Run commands with the venv's interpreter, e.g.:

```bash
venv/bin/python pybuster.py <url>
```

There is no build step, test suite, or linter configured in this repo.

## Usage

```bash
venv/bin/python pybuster.py <url> [-w WORDLIST] [-d DEPTH]
```

- `url` — target base URL (required).
- `-w/--wordlist` — path to newline-delimited wordlist (default: `wordlist.txt`, 55 common
  paths like `admin`, `login`, `dashboard`).
- `-d/--depth` — recursion depth (default: `1`, meaning no recursion).

## Architecture notes

`pybuster.py` is small (~40 lines) but has a couple of load-bearing quirks worth knowing before
changing it:

- `append_wordlist(url, wordlist)` builds the full list of `<url>/<word>` request targets up
  front; `main()` then hands that flat list to a `ThreadPoolExecutor`.
- `check_url(url, words, depth)` is the per-request worker. Note it takes `words` and `depth` as
  parameters but `main()` currently calls `pool.map(check_url, urls)` with only the single `urls`
  iterable — the `words`/`depth` args are not actually threaded through via `pool.map` in the
  current code. If you touch threading or recursion, verify the call signature between
  `check_url` and `pool.map(...)` actually lines up.
- Recursion (`depth`) as written re-requests the *same* URL rather than descending into a
  discovered directory — confirm intended recursion semantics (e.g., recursing into
  `<url>/<word>/<word2>`) before assuming the existing logic is correct.
