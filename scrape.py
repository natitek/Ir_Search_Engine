
import requests
import json
import time
import re
import xml.etree.ElementTree as ET

from bs4 import BeautifulSoup
from urllib.parse import urlparse
from urllib.robotparser import RobotFileParser

# Configuration
SITEMAP_URL = (
    "https://www.thereporterethiopia.com/post-sitemap1.xml"
)

BASE_DOMAIN = "www.thereporterethiopia.com"
OUTPUT_FILE = "reporter_articles.json"
DELAY = 2

HEADERS = {
    "User-Agent": "StudentResearchIndexer/1.0"
}

session = requests.Session()
session.headers.update(HEADERS)

articles = []


def clean(text):
    if not text:
        return ""

    return re.sub(r"\s+", " ", text).strip()


def get_sitemap_urls():
    """Extract article URLs from sitemap XML."""

    print("Downloading sitemap...")

    response = session.get(SITEMAP_URL, timeout=30)
    response.raise_for_status()

    root = ET.fromstring(response.content)

    urls = []

    for element in root.iter():
        if element.tag.endswith("loc") and element.text:
            url = element.text.strip()

            if urlparse(url).netloc == BASE_DOMAIN:
                urls.append(url)

    urls = list(dict.fromkeys(urls))

    print(f"Found {len(urls)} URLs.")

    return urls


def extract_metadata(soup, url):
    """Extract article metadata, not the full copyrighted body."""

    title = ""

    # Open Graph title
    tag = soup.find("meta", property="og:title")

    if tag:
        title = tag.get("content", "")

    # Fallback
    if not title and soup.title:
        title = soup.title.get_text()

    # Publication date
    date = ""

    for selector in [
        {"property": "article:published_time"},
        {"name": "date"},
        {"itemprop": "datePublished"}
    ]:
        tag = soup.find("meta", attrs=selector)

        if tag:
            date = tag.get("content", "")
            break

    # Description / excerpt
    description = ""

    tag = soup.find(
        "meta",
        property="og:description"
    )

    if not tag:
        tag = soup.find(
            "meta",
            attrs={"name": "description"}
        )

    if tag:
        description = tag.get("content", "")

    # Category metadata
    categories = []

    for tag in soup.find_all(
        "meta",
        attrs={"property": "article:section"}
    ):
        if tag.get("content"):
            categories.append(tag["content"])

    # Author metadata
    author = ""

    tag = soup.find(
        "meta",
        attrs={"name": "author"}
    )

    if tag:
        author = tag.get("content", "")

    return {
        "id": len(articles) + 1,
        "title": clean(title),
        "date": date,
        "author": clean(author),
        "category": categories,
        "url": url,
        "excerpt": clean(description)
    }



def scrape_article(url, robots):
    if not robots.can_fetch(HEADERS["User-Agent"], url):
        print("Skipped by robots.txt:", url)
        return None

    try:
        response = session.get(url, timeout=30)
        response.raise_for_status()

        soup = BeautifulSoup(response.text, "html.parser")

        # Extract title
        title_tag = soup.find("meta", property="og:title")
        title = (
            title_tag.get("content", "")
            if title_tag else ""
        )

        if not title and soup.title:
            title = soup.title.get_text(strip=True)

        # Find main article content
        selectors = [
            "article .entry-content",
            "article .post-content",
            "article .article-content",
            ".single-content",
            ".post-content",
            "article",
            "main"
        ]

        content_element = None

        for selector in selectors:
            candidate = soup.select_one(selector)

            if candidate:
                text = clean(candidate.get_text(" ", strip=True))

                # Avoid selecting tiny navigation elements
                if len(text) > 200:
                    content_element = candidate
                    break

        if not content_element:
            print("Article content not found:", url)
            return None

        # Remove unrelated elements within the article container
        for element in content_element.select(
            "script, style, nav, footer, aside, "
            ".related-posts, .advertisement, .social-share"
        ):
            element.decompose()

        content = clean(
            content_element.get_text(" ", strip=True)
        )

        # Extract date
        date_tag = soup.find(
            "meta",
            property="article:published_time"
        )

        date = (
            date_tag.get("content", "")
            if date_tag else ""
        )

        # Extract author
        author_tag = soup.find(
            "meta",
            attrs={"name": "author"}
        )

        author = (
            author_tag.get("content", "")
            if author_tag else ""
        )

        return {
            "id": len(articles) + 1,
            "title": clean(title),
            "date": date,
            "author": clean(author),
            "url": url,
            "content": content
        }

    except requests.RequestException as error:
        print("Failed:", error)
        return None



def save_articles():
    with open(
        OUTPUT_FILE,
        "w",
        encoding="utf-8"
    ) as file:

        json.dump(
            articles,
            file,
            ensure_ascii=False,
            indent=4
        )

    print(f"\nSaved {len(articles)} articles.")


def main():
    robots = RobotFileParser()
    robots.set_url(
        "https://www.thereporterethiopia.com/robots.txt"
    )
    robots.read()

    urls = get_sitemap_urls()

    for number, url in enumerate(urls, 1):

        print(
            f"\n[{number}/{len(urls)}] Visiting: {url}"
        )

        article = scrape_article(url, robots)

        if article:
            articles.append(article)

            print("Title:", article["title"])

        # Save progress after every article
        save_articles()

        time.sleep(DELAY)

    print("\nCollection finished!")
    print("Total:", len(articles))


if __name__ == "__main__":
    main()
