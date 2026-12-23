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
- Dependencies are in `requirements.txt` (only `requests`; pip pulls in the rest). Set up with
  `python3 -m venv venv`, then `venv/bin/pip install -r requirements.txt`.

Run commands with the venv's interpreter, e.g.:

```bash
venv/bin/python pybuster.py <url>
```

There is no build step, test suite, or linter configured in this repo.

## Usage

```bash
venv/bin/python pybuster.py <url> [-w WORDLIST] [-d DEPTH]
```

- `url`: target base URL (required, including `http://` or `https://`). A trailing slash is trimmed.
- `-w/--wordlist`: path to newline-delimited wordlist (default: `wordlist.txt`, 56 common
  paths like `admin`, `login`, `dashboard`).
- `-d/--depth`: how many levels to search (default: `1`, meaning no recursion).

## Architecture notes

`pybuster.py` is one small script (about 55 lines):

- `check_url(url)` is the per-request worker. It returns the URL on HTTP 200 and `None` otherwise.
  Requests time out after 5 seconds; any `requests.RequestException` prints an `[error]` line and
  the scan continues.
- `main()` searches one level at a time (breadth-first). Each round builds every `<base>/<word>`
  URL with `append_wordlist`, runs them through one shared pool of 10 threads, and uses the URLs
  that were found as the bases for the next round.
- Keep the `list(...)` around `pool.map(...)`. Exceptions raised in a thread only surface when the
  results are read; without it, an early version sent no requests and exited 0 with no output.

Known limits:

- Only HTTP 200 counts as found, so pages that exist but are blocked (403) are not reported.
- A site that answers 200 for every path makes every word look found, and `--depth` then
  multiplies the requests at each level.

## Testing by hand

Test only against a local server:

```bash
mkdir -p ~/pbtest/admin/login
python3 -m http.server 8765 --bind 127.0.0.1 --directory ~/pbtest
venv/bin/python pybuster.py http://127.0.0.1:8765 -d 2
```

Expected: `/admin` and `/admin/login`. The server keeps running, so use a second terminal for the
last command.
