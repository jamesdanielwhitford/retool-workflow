# download_md.py
import requests
import os

MD_BASE = "https://docs.retool.com/markdown/"
OUTPUT_BASE = "retool"

with open("paths.txt") as f:
    paths = [line.strip() for line in f.readlines()]

for path in paths:
    # Remove base URL
    suffix = path.replace("https://docs.retool.com/", "")
    # Skip empty suffix
    if not suffix:
        continue
    md_url = MD_BASE + suffix + ".md"
    try:
        resp = requests.get(md_url)
        if resp.status_code == 200:
            # Create directory structure: retool/<path>.md
            filepath = os.path.join(OUTPUT_BASE, suffix + ".md")
            dirpath = os.path.dirname(filepath)
            if dirpath and not os.path.exists(dirpath):
                os.makedirs(dirpath)
            with open(filepath, "w", encoding="utf-8") as f:
                f.write(resp.text)
            print(f"Saved {filepath}")
        else:
            print(f"Failed to fetch {md_url}: {resp.status_code}")
    except Exception as e:
        print(f"Error fetching {md_url}: {e}")
