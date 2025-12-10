# download_blog_md.py
import requests
from bs4 import BeautifulSoup
import os
import re
import json
from datetime import datetime

OUTPUT_DIR = "retool_blog"

def html_to_markdown(element):
    """Convert HTML element to markdown."""
    md_parts = []

    for child in element.children:
        if isinstance(child, str):
            text = child.strip()
            if text:
                md_parts.append(text)
            continue

        if not hasattr(child, 'name'):
            continue

        tag = child.name

        if tag in ['h1', 'h2', 'h3', 'h4', 'h5', 'h6']:
            level = int(tag[1])
            text = child.get_text(strip=True)
            md_parts.append(f"\n{'#' * level} {text}\n")

        elif tag == 'p':
            text = convert_inline(child)
            if text:
                md_parts.append(f"\n{text}\n")

        elif tag == 'a':
            href = child.get('href', '')
            text = child.get_text(strip=True)
            md_parts.append(f"[{text}]({href})")

        elif tag in ['ul', 'ol']:
            md_parts.append("\n")
            for i, li in enumerate(child.find_all('li', recursive=False)):
                prefix = "- " if tag == 'ul' else f"{i+1}. "
                text = convert_inline(li)
                md_parts.append(f"{prefix}{text}\n")

        elif tag == 'pre' or tag == 'code':
            code = child.get_text()
            if tag == 'pre' or '\n' in code:
                md_parts.append(f"\n```\n{code}\n```\n")
            else:
                md_parts.append(f"`{code}`")

        elif tag == 'blockquote':
            text = child.get_text(strip=True)
            md_parts.append(f"\n> {text}\n")

        elif tag == 'img':
            src = child.get('src', '')
            alt = child.get('alt', '')
            md_parts.append(f"![{alt}]({src})")

        elif tag == 'div':
            # Recursively process div contents
            inner = html_to_markdown(child)
            if inner:
                md_parts.append(inner)

        elif tag in ['strong', 'b']:
            text = child.get_text(strip=True)
            md_parts.append(f"**{text}**")

        elif tag in ['em', 'i']:
            text = child.get_text(strip=True)
            md_parts.append(f"*{text}*")

        else:
            # For other tags, just get their text content
            text = convert_inline(child)
            if text:
                md_parts.append(text)

    return ''.join(md_parts)


def convert_inline(element):
    """Convert inline elements within a paragraph."""
    parts = []
    for child in element.children:
        if isinstance(child, str):
            parts.append(child)
        elif hasattr(child, 'name'):
            if child.name == 'a':
                href = child.get('href', '')
                text = child.get_text()
                parts.append(f"[{text}]({href})")
            elif child.name in ['strong', 'b']:
                text = child.get_text()
                parts.append(f"**{text}**")
            elif child.name in ['em', 'i']:
                text = child.get_text()
                parts.append(f"*{text}*")
            elif child.name == 'code':
                text = child.get_text()
                parts.append(f"`{text}`")
            elif child.name == 'br':
                parts.append("\n")
            else:
                parts.append(child.get_text())
    return ''.join(parts)


def scrape_blog_post(url):
    """Scrape a blog post and convert to markdown."""
    resp = requests.get(url)
    if resp.status_code != 200:
        return None

    soup = BeautifulSoup(resp.text, "html.parser")

    # Get the title
    title_tag = soup.find('h1')
    title = title_tag.get_text(strip=True) if title_tag else "Untitled"

    # Find the post body container
    post_body = soup.find('div', class_='post-body')

    if not post_body:
        # Try alternative selectors
        post_body = soup.find('article')
        if not post_body:
            post_body = soup.find('main')

    if not post_body:
        return f"# {title}\n\n*Could not extract content*"

    # Find all content divs within the post body
    content_divs = post_body.find_all('div', class_=lambda x: x and 'grid-post-center' in x)

    md_content = [f"# {title}\n"]

    if content_divs:
        for div in content_divs:
            converted = html_to_markdown(div)
            if converted.strip():
                md_content.append(converted)
    else:
        # Fallback: convert the whole post body
        converted = html_to_markdown(post_body)
        md_content.append(converted)

    return '\n'.join(md_content)


def format_date(date_str):
    """Convert YYYY-MM-DD to a readable format."""
    date_obj = datetime.strptime(date_str, "%Y-%m-%d")
    return date_obj.strftime("%B %d, %Y")


if __name__ == "__main__":
    with open("blog_urls.json") as f:
        posts = json.load(f)

    for slug, info in posts.items():
        url = info["url"]
        date = info["date"]
        year, month, day = date.split("-")

        # Create date-based directory: retool_blog/YYYY/MM/
        dir_path = os.path.join(OUTPUT_DIR, year, month)
        if not os.path.exists(dir_path):
            os.makedirs(dir_path)

        print(f"Scraping: {slug} ({date})")
        try:
            content = scrape_blog_post(url)
            if content:
                # Add publication date at the top
                readable_date = format_date(date)
                date_header = f"*This blog post was published on {readable_date}.*\n\n"
                content = date_header + content

                filepath = os.path.join(dir_path, f"{slug}.md")
                with open(filepath, "w", encoding="utf-8") as f:
                    f.write(content)
                print(f"  Saved: {filepath}")
            else:
                print(f"  Failed to extract content")
        except Exception as e:
            print(f"  Error: {e}")