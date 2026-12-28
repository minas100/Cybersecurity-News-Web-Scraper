
import csv
from urllib.parse import urljoin, urlparse

import requests
from lxml import html

URL = "https://thehackernews.com/"
LIMIT = 11


def get_text(card, class_name):
    nodes = card.find_class(class_name)
    return " ".join(nodes[0].text_content().split()) if nodes else ""


def extract_articles(page):
    tree = html.fromstring(page)
    data = []

    # Keep each date and description inside its own story.
    for card in tree.find_class("body-post"):
        links = card.xpath('.//a[contains(concat(" ", normalize-space(@class), " "), " story-link ")]/@href')
        title = get_text(card, "home-title")
        date = get_text(card, "h-datetime").lstrip("\ue802").strip()
        if not links or not title or not date:
            continue

        link = urljoin(URL, links[0])
        if urlparse(link).hostname not in ("thehackernews.com", "www.thehackernews.com"):
            continue

        description = get_text(card, "home-desc")
        data.append([title, link, date, description])
        if len(data) >= LIMIT:
            break

    return data


def main():
    try:
        response = requests.get(URL, timeout=15)
        response.raise_for_status()
    except requests.RequestException as error:
        raise SystemExit(f"Could not download the homepage: {error}")

    data = extract_articles(response.content)
    if not data:
        raise SystemExit("No dated articles found. Check the page layout. CSV unchanged.")

    with open("extracted_data.csv", "w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow(["Title", "Link", "Date", "Description"])
        writer.writerows(data)
    print(f"Saved {len(data)} articles to extracted_data.csv")


if __name__ == "__main__":
    main()

