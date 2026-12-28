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

[extracted_data.csv](extracted_data.csv) contains nine articles from May 26–27, 2026. I cleaned the original May export by removing two external promotions and correcting the dates for the Gitea and AI Chatbot articles. The sample preserves the original date format. New runs use the date text displayed on the homepage.

| Field | Example (preview shortened) |
| --- | --- |
| Title | Grandoreiro Malware and BTMOB RAT Campaigns Target Windows and Android Users |
| Link | [Read the article](https://thehackernews.com/2026/05/grandoreiro-malware-and-btmob-rat.html) |
| Date | 27-May-26 |
| Description | Latin America and Europe become the target of two banking trojan campaigns… |

## How it works

The script downloads one homepage with Requests and parses it with lxml. It reads each story separately so an undated promotion cannot shift the dates of later articles. It skips external links and entries missing a title, link, or date. A missing preview leaves the description blank.

## Limitations

The site may reject automated requests (HTTP 403). Changes to the HTML can also affect extraction. If the download fails or no eligible stories are found, the script leaves the existing CSV untouched.

## Author

Minas Alzubaidi
