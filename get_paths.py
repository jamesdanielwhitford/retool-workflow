# get_subpaths_limited.py
import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin, urlparse, urlunparse
from collections import deque
import re

# Top-level pages
TOP_LEVEL_PAGES = [
    "https://docs.retool.com/apps",
    "https://docs.retool.com/mobile",
    "https://docs.retool.com/forms",
    "https://docs.retool.com/queries",
    "https://docs.retool.com/data-sources",
    "https://docs.retool.com/source-control",
    "https://docs.retool.com/org-users",
    "https://docs.retool.com/permissions",
    "https://docs.retool.com/sso",
    "https://docs.retool.com/self-hosted",
    "https://docs.retool.com/self-hosted/retool-managed"
]

BASE_URL = "https://docs.retool.com/"
OUTPUT_FILE = "paths.txt"

# Regex to detect /3.xxx/ versioned prefix
VERSIONED_PREFIX_RE = re.compile(r"^/3\.\d{1,3}/")

# Extensions to exclude (assets)
EXCLUDE_EXTENSIONS = [".zip", ".png", ".jpg", ".jpeg", ".svg"]

# Paths to exclude
EXCLUDE_PATH_CONTAINS = ["changelog"]

def normalize(url):
    """Normalize URL: remove versioned prefix, trailing slash, fragments, query strings."""
    parsed = urlparse(url)
    path = parsed.path

    # Skip asset files
    if any(path.lower().endswith(ext) for ext in EXCLUDE_EXTENSIONS):
        return None

    # Skip version prefix if present
    path = VERSIONED_PREFIX_RE.sub("/", path)
    path = path.rstrip("/")

    return urlunparse((parsed.scheme, parsed.netloc, path, "", "", ""))

def is_valid(url):
    """Check URL is internal and under one of the top-level pages."""
    if not url.startswith(BASE_URL):
        return False
    if any(skip in url for skip in EXCLUDE_PATH_CONTAINS):
        return False
    if not any(url.startswith(top) for top in TOP_LEVEL_PAGES):
        return False
    return True

def crawl_top_levels(top_level_pages, output_file=OUTPUT_FILE):
    visited = set()
    to_visit = deque(top_level_pages)

    with open(output_file, "w", encoding="utf-8") as f_out:
        while to_visit:
            url = to_visit.popleft()
            norm_url = normalize(url)
            if not norm_url:
                continue
            if norm_url in visited:
                continue
            if not is_valid(norm_url):
                continue

            visited.add(norm_url)
            print(f"Fetching: {norm_url}")
            f_out.write(norm_url + "\n")
            f_out.flush()

            try:
                resp = requests.get(url, timeout=10)
                if resp.status_code != 200:
                    continue
            except Exception as e:
                print(f"Error fetching {url}: {e}")
                continue

            soup = BeautifulSoup(resp.text, "html.parser")
            for a in soup.find_all("a", href=True):
                href = a["href"]

                # Only internal links
                if href.startswith("/"):
                    full_url = urljoin(BASE_URL, href)
                elif urlparse(href).netloc == urlparse(BASE_URL).netloc:
                    full_url = href
                else:
                    continue

                norm_full_url = normalize(full_url)
                if not norm_full_url:
                    continue

                if norm_full_url not in visited and norm_full_url not in to_visit:
                    to_visit.append(norm_full_url)

if __name__ == "__main__":
    crawl_top_levels(TOP_LEVEL_PAGES)
    print(f"Crawl finished. Paths written to {OUTPUT_FILE}")
