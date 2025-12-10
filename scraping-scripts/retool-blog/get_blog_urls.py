# get_blog_urls.py
import requests
import re
import json

BASE_URL = "https://retool.com/blog/collection/build-and-learn"
OUTPUT_FILE = "blog_urls.json"

all_posts = {}  # slug -> {url, date}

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

        # Extract publishDate and slug pairs from embedded JSON
        pattern = r'publishDate\\":\\"(\d{4}-\d{2}-\d{2})\\".*?slug\\":\\"([^\\]+)\\"'
        matches = re.findall(pattern, resp.text)

        for date, slug in matches:
            if slug not in all_posts:
                all_posts[slug] = {
                    "url": f"https://retool.com/blog/{slug}",
                    "date": date
                }
                print(f"  Found: {slug} ({date})")
    except Exception as e:
        print(f"  Error: {e}")

# Save all URLs with dates to JSON file
with open(OUTPUT_FILE, "w") as f:
    json.dump(all_posts, f, indent=2)

print(f"\nSaved {len(all_posts)} blog posts to {OUTPUT_FILE}")
