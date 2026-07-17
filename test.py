from playwright.sync_api import sync_playwright
from bs4 import BeautifulSoup
from urllib.parse import urljoin
import os
import re

OUTPUT_FOLDER = "Clean_Content"
os.makedirs(OUTPUT_FOLDER, exist_ok=True)

with sync_playwright() as p:

    browser = p.chromium.launch(headless=False)
    page = browser.new_page()

    base_url = "https://projectlop.lovable.app"

    page.goto(base_url)
    page.wait_for_load_state("networkidle")

    homepage = BeautifulSoup(page.content(), "html.parser")

    links = set()

    # Collect all internal links
    for tag in homepage.find_all("a", href=True):
        full_url = urljoin(base_url, tag["href"])

        if full_url.startswith(base_url):
            links.add(full_url)

    print(f"Found {len(links)} pages\n")

    for link in sorted(links):

        page.goto(link)
        page.wait_for_load_state("networkidle")

        html = page.content()

        soup = BeautifulSoup(html, "html.parser")

        # Remove unwanted tags
        for tag in soup(["script", "style", "nav", "header", "footer"]):
            tag.decompose()

        # Try extracting only the main content
        main = soup.find("main")

        if main:
            text = main.get_text(separator="\n", strip=True)
        else:
            text = soup.get_text(separator="\n", strip=True)

        # Remove empty lines
        lines = [line.strip() for line in text.splitlines()]
        lines = [line for line in lines if line]

        text = "\n".join(lines)

        # Create filename
        title = page.title().strip()
        filename = re.sub(r'[\\/*?:"<>|]', "", title)

        filepath = os.path.join(OUTPUT_FOLDER, filename + ".txt")

        with open(filepath, "w", encoding="utf-8") as f:
            f.write(text)

        print(f"Saved: {filename}.txt")

    browser.close()

print("\nDone!")