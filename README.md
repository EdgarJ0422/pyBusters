# pyBusters

A small command-line tool in Python that finds hidden pages on a website by trying a list of common names, such as `admin`, `login` and `backup`.

**For authorized testing only.** Use it on systems you own or have written permission to test.

## Setup

```bash
python3 -m venv venv
venv/bin/pip install -r requirements.txt
```

## Usage

```bash
venv/bin/python pybuster.py http://127.0.0.1:8765 -d 2
```

| Option | What it does | Default |
|---|---|---|
| `-w`, `--wordlist` | File of names to try, one per line | `wordlist.txt` (56 names) |
| `-d`, `--depth` | How many levels of folders to search | `1` |

## How it works

- Sends requests from 10 threads at once.
- With `--depth 2` or more, searches inside each page it found, one level at a time.
- Gives up on a request after 5 seconds without a response, prints the error and keeps going.

## Limits

- Only reports pages that answer with status 200, so it skips pages that exist but are blocked (403).
- A site that answers 200 for every address will show every name as found.