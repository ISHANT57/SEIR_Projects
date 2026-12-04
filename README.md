# SEIR Projects

Practice projects for SEIR. Currently one: a command-line web page scraper in Python.

![Python](https://img.shields.io/badge/python-3-blue)

## What it is

A small practice exercise. The task (written at the top of `scraper.py`) is: take a URL on the
command line, fetch the page, and print its title, its body text without HTML tags, and every URL it
links to.

## Contents

| File | What it does |
|---|---|
| [`scraper.py`](scraper.py) | Fetches the URL given as the first argument with `requests` (browser-style `User-Agent` header), parses it with BeautifulSoup and prints the page title, the text of every `<p>` element, and the unique absolute `http://` / `https://` links from `<a href>` tags, followed by a count of links found |

Notes on behaviour, from the code:

- "Body" means paragraph (`<p>`) text only; text in headings, lists or tables outside `<p>` is not printed.
- Relative links (e.g. `/about`) are skipped; only absolute `http(s)` links are listed, de-duplicated, in no fixed order.
- If the request fails (network error or non-2xx status), it prints `Error fetching page: ...` and exits.
- There is no request timeout, and running it without a URL argument raises an `IndexError`.

## Tech

Python 3, [`requests`](https://pypi.org/project/requests/), [`beautifulsoup4`](https://pypi.org/project/beautifulsoup4/) (built-in `html.parser`).

## How to run

```bash
pip install requests beautifulsoup4
python scraper.py https://example.com
```
