#!/usr/bin/env python3
"""Render a carousel page to images and a PDF, with a Chromium-family browser run headless.

  python3 scripts/carousel.py PATH/slides.html [--out DIR] [--size 1080x1350] [--no-pdf] [--no-png]

Writes slide-01.png, slide-02.png, ... (for Instagram) and carousel.pdf (for LinkedIn) beside the
page, or into --out. The page is skills/content-factory/assets/carousel.html, filled in: one
<section class="slide ..."> per slide. Needs Chrome, Edge, Brave or Chromium on this machine; set
CHROME to the browser's path if it isn't found. Nothing is uploaded and nothing else is installed.
"""
import os
import pathlib
import re
import shutil
import subprocess
import sys
import tempfile

MAC = "/Applications/{0}.app/Contents/MacOS/{0}"
CANDIDATES = [
    MAC.format("Google Chrome"), MAC.format("Chromium"), MAC.format("Microsoft Edge"), MAC.format("Brave Browser"),
    "google-chrome", "google-chrome-stable", "chromium", "chromium-browser", "microsoft-edge", "brave-browser",
    r"C:\Program Files\Google\Chrome\Application\chrome.exe",
    r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe",
    r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
    r"C:\Program Files\Microsoft\Edge\Application\msedge.exe",
]


def find_browser():
    env = os.environ.get("CHROME")
    for c in ([env] if env else []) + CANDIDATES:
        if os.path.isfile(c):
            return c
        found = shutil.which(c)
        if found:
            return found
    return None


def run(browser, profile, args, url):
    cmd = [browser, "--headless=new", "--disable-gpu", "--no-first-run", "--no-default-browser-check",
           "--hide-scrollbars", f"--user-data-dir={profile}", "--virtual-time-budget=4000"] + args + [url]
    try:
        return subprocess.run(cmd, capture_output=True, text=True, timeout=90)
    except subprocess.TimeoutExpired:
        return None


def main():
    args = sys.argv[1:]
    if not args or args[0] in ("-h", "--help"):
        print(__doc__.strip())
        return 0
    page = pathlib.Path(args[0]).resolve()
    if not page.is_file():
        print(f"No such page: {page}")
        return 1
    out = pathlib.Path(args[args.index("--out") + 1]).resolve() if "--out" in args else page.parent
    size = args[args.index("--size") + 1] if "--size" in args else "1080x1350"
    m = re.fullmatch(r"(\d+)x(\d+)", size)
    if not m:
        print("--size takes WIDTHxHEIGHT, for example 1080x1350")
        return 1
    width, height = m.groups()

    html = page.read_text(encoding="utf-8", errors="replace")
    html = re.sub(r"<!--.*?-->", "", html, flags=re.S)
    count = len(re.findall(r"<section\b[^>]*\bclass\s*=\s*[\"'][^\"']*\bslide\b", html))
    if count == 0:
        print('No slides found: each slide is a <section class="slide ...">.')
        return 1

    browser = find_browser()
    if not browser:
        print("No Chrome, Edge, Brave or Chromium found on this machine.\n"
              f"Open {page} in any browser and print to PDF (the page size is already set),\n"
              "or set CHROME to the browser's path and run this again.")
        return 2

    out.mkdir(parents=True, exist_ok=True)
    made, failed = [], []
    with tempfile.TemporaryDirectory() as profile:
        if "--no-png" not in args:
            for n in range(1, count + 1):
                target = out / f"slide-{n:02d}.png"
                if target.exists():
                    target.unlink()
                run(browser, profile, [f"--screenshot={target}", f"--window-size={width},{height}",
                                       "--force-device-scale-factor=1"], f"{page.as_uri()}?slide={n}")
                (made if target.is_file() and target.stat().st_size > 0 else failed).append(target.name)
        if "--no-pdf" not in args:
            target = out / "carousel.pdf"
            if target.exists():
                target.unlink()
            run(browser, profile, [f"--print-to-pdf={target}", "--no-pdf-header-footer"], page.as_uri())
            (made if target.is_file() and target.stat().st_size > 0 else failed).append(target.name)

    print(f"{count} slides at {width}x{height} -> {out}")
    if made:
        print("Wrote: " + ", ".join(made))
    if failed:
        print("Not written: " + ", ".join(failed) + f"\nOpen {page} in a browser and print to PDF instead.")
        return 3
    return 0


if __name__ == "__main__":
    sys.exit(main())
