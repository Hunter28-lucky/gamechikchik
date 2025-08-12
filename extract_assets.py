import os
import re
import requests
from urllib.parse import urljoin

# === CONFIG ===
HTML_FILE = "game.html"  # path to the HTML you uploaded
BASE_URL = "https://chicken-road.inout.games"  # main site for relative paths
OUTPUT_DIR = "downloaded_assets"
DOWNLOAD = True  # set to False if you only want to list files

# Read the HTML
with open(HTML_FILE, "r", encoding="utf-8", errors="ignore") as f:
    html = f.read()

# Replace relative URLs with absolute URLs
fixed_html = re.sub(
    r'(["\'])(/static/[^"\']+)(["\'])',
    lambda m: f'{m.group(1)}{urljoin(BASE_URL, m.group(2))}{m.group(3)}',
    html
)

# Save fixed HTML
fixed_html_path = "game_fixed.html"
with open(fixed_html_path, "w", encoding="utf-8") as f:
    f.write(fixed_html)
print(f"[+] Saved fixed HTML with absolute URLs -> {fixed_html_path}")

# Find all .js, .css, .map URLs
pattern = re.compile(r'https?://[^\s"\']+\.(?:js|css|map)', re.IGNORECASE)
assets = sorted(set(pattern.findall(fixed_html)))

print(f"[+] Found {len(assets)} asset URLs:")
for url in assets:
    print(url)

# Download the assets
if DOWNLOAD:
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    for url in assets:
        fname = os.path.join(OUTPUT_DIR, os.path.basename(url.split("?")[0]))
        print(f"[↓] Downloading {url} -> {fname}")
        try:
            r = requests.get(url, timeout=20)
            r.raise_for_status()
            with open(fname, "wb") as f:
                f.write(r.content)
        except Exception as e:
            print(f"[!] Failed to download {url}: {e}")

print("[✔] Done.")
