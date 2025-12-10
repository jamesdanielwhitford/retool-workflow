# get_blog_urls.py
import requests
from bs4 import BeautifulSoup

BASE_URL = "https://retool.com/blog/collection/build-and-learn"
OUTPUT_FILE = "blog_urls.txt"

all_urls = []

for page in range(1, 21):
    if page == 1:
        url = BASE_URL
    else:
        url = f"{BASE_URL}?page={page}#p-top"

    print(f"Fetching page {page}: {url}")
    try:
        resp = requests.get(url)
        if resp.status_code != 200:
            print(f"  Failed: {resp.status_code}")
            continue

        soup = BeautifulSoup(resp.text, "html.parser")
        # Find all blog post links on the page
        links = soup.find_all("a", href=True)
        for link in links:
            href = link["href"]
            # Blog post links start with /blog/ but not /blog/collection
            if href.startswith("/blog/") and "/collection/" not in href:
                full_url = "https://retool.com" + href
                if full_url not in all_urls:
                    all_urls.append(full_url)
                    print(f"  Found: {href}")
    except Exception as e:
        print(f"  Error: {e}")

# Save all URLs to file
with open(OUTPUT_FILE, "w") as f:
    for url in all_urls:
        f.write(url + "\n")

print(f"\nSaved {len(all_urls)} blog URLs to {OUTPUT_FILE}")
