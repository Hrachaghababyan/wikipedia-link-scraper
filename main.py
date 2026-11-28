import csv
from bs4 import BeautifulSoup
import requests

url = "https://en.wikipedia.org/wiki/Linux"
headers = {
    "User-Agent": "MyLearningScraper/1.0  (https://example.local; student project)"
}

try:
    response = requests.get(url, headers=headers, timeout=10)
    response.raise_for_status()
except requests.RequestException as error:
    print("cancayin sxal:", error)
    raise SystemExit(1)

soup = BeautifulSoup(response.text, "html.parser")
links = []

for tag in soup.find_all("a"):
    text = tag.get_text(" ", strip=True)
    href = tag.get("href")
    if href and href.startswith("/wiki/") and ":" not in href:
        full_url = f"https://en.wikipedia.org{href}"
        links.append({"text": text or "aranc texti", "href": full_url})

with open("links.csv", "w", newline="", encoding="utf-8") as file:
    writer = csv.DictWriter(file, fieldnames=["text", "href"])
    writer.writeheader()
    writer.writerows(links)

print(f"pahpanvec {len(links)} hxum links.csv faylum")

