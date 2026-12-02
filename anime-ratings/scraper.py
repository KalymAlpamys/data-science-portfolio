"""Collect the anime list from World-Art.ru and save it to data/world_art_anime_raw.csv.

The site shows 25 titles per page; the page is chosen with the `limit_1` parameter.
The pages are encoded in windows-1251. Running the script takes about 7–8 minutes
because of the pause between requests. The notebook does not run this script:
it uses the saved CSV, so the analysis can be repeated even if the site changes.

Usage:
    python scraper.py
"""
import re
import time
from pathlib import Path

import pandas as pd
import requests
from bs4 import BeautifulSoup

BASE_URL = "http://www.world-art.ru/animation/list.php?limit_1={offset}"
HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
                  "(KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
}
OUTPUT_FILE = Path("data/world_art_anime_raw.csv")


def extract_field(pattern, text):
    """Return the first regex group found in the text, or None."""
    match = re.search(pattern, text, re.IGNORECASE)
    return match.group(1).strip() if match else None


def parse_page(html):
    """Return a list of dictionaries, one per anime title on the page."""
    soup = BeautifulSoup(html, "html.parser")
    titles = []

    for row in soup.find_all("tr"):
        review_td = row.find("td", class_="review")
        if not review_td:
            continue
        title_tag = review_td.find("a", class_="h3")
        if not title_tag:
            continue

        full_text = review_td.get_text("\n", strip=True)
        row_text = row.get_text("|", strip=True)

        rating = extract_field(r"(\d+\.\d+)\|средний балл", row_text)          # "average score"
        episodes = extract_field(r"(\d+)\s*эп", full_text) or "1"                 # "episodes"
        duration = extract_field(r"(\d+)\s*мин", full_text)                       # "minutes"

        description = None
        if "Синопсис:" in full_text:                                              # "Synopsis:"
            description = full_text.split("Синопсис:")[-1].replace("есть описание", "").strip()

        # Column names are kept in Russian, as on the site; the notebook translates them
        titles.append({
            "Название": title_tag.get_text(strip=True),
            "Рейтинг": rating,
            "Кол-во серий": episodes,
            "Длительность (мин)": duration,
            "Жанры": extract_field(r"Жанры:\s*(.*)", full_text),
            "Дата релиза": extract_field(r"Первый релиз:\s*(\d{2}\.\d{2}\.\d{4})", full_text),
            "Тип оригинала": extract_field(r"В основе лежит\s*(.*)", full_text),
            "Авторы": extract_field(r"В ролях:\s*(.*)", full_text),
            "Описание": description,
            "Ссылка": "http://www.world-art.ru/animation/" + title_tag["href"],
        })
    return titles


def main():
    all_titles = []
    for offset in range(0, 7000, 25):
        url = BASE_URL.format(offset=offset)
        try:
            response = requests.get(url, headers=HEADERS, timeout=10)
            response.encoding = "windows-1251"
            page_titles = parse_page(response.text)
            all_titles.extend(page_titles)
            print(f"{url}: {len(page_titles)} titles, {len(all_titles)} in total")
        except requests.RequestException as error:
            print(f"Skipped {url}: {error}")
        time.sleep(1.5)  # pause so that the site is not overloaded

    OUTPUT_FILE.parent.mkdir(exist_ok=True)
    pd.DataFrame(all_titles).to_csv(OUTPUT_FILE, index=False, encoding="utf-8-sig")
    print(f"Saved {len(all_titles)} rows to {OUTPUT_FILE}")


if __name__ == "__main__":
    main()
