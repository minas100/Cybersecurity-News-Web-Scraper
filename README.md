# Cybersecurity News Scraper

A small Python project that collects up to 11 dated articles from [The Hacker News](https://thehackernews.com/) and saves their titles, links, publication dates, and homepage previews to CSV.

## Run on Windows

With Python 3 installed, open PowerShell in the extracted project folder and run

```powershell
py -m pip install -r requirements.txt
py scraping.py
```

A successful run replaces `extracted_data.csv` in the current folder. Rename the sample first to keep it. Change `LIMIT` in `scraping.py` to collect fewer articles.

## Sample data

[extracted_data.csv](extracted_data.csv) contains 11 cybersecurity articles published on December 26 and 28, 2026, collected from The Hacker News using Python and saved in CSV format.

| Field | Example |
| --- | --- |
| Title | React2Shell Attacker Steals LiteLLM Master Key |
| Date | Dec 28, 2026 |
| Source | The Hacker News |

## How it works

The script downloads one homepage with Requests and parses it with lxml. It reads each story separately so an undated promotion cannot shift the dates of later articles. It skips external links and entries missing a title, link, or date. A missing preview leaves the description blank.

## Limitations

The site may reject automated requests (HTTP 403). Changes to the HTML can also affect extraction. If the download fails or no eligible stories are found, the script leaves the existing CSV untouched.

## Author

Minas Alzubaidi
