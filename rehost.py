#!/usr/bin/env python3
"""Mirror Structurizr themes + official Azure/AWS icons for self-hosting.

Structurizr's theme CDN (static.structurizr.com) reaches End of Life on
2026-09-30, after which `theme <cdn-url>` references stop resolving and diagrams
lose their icons + colors. This downloads each theme.json plus every icon it
references (icons are relative filenames) into a per-version folder, preserving
the same relative structure — so served from GitHub Pages the theme.json's
relative icon refs resolve with no URL rewriting.

Self-hosted theme URLs become:
  https://colorful-monochrome.github.io/structurizr-themes/<version>/theme.json

Usage: python rehost.py            # refresh all themes listed below
Add a new theme by appending its version dir name to THEMES.
"""
import concurrent.futures
import json
import pathlib
import urllib.request

BASE = "https://static.structurizr.com/themes"
THEMES = [
    "microsoft-azure-2023.01.24",
    "amazon-web-services-2023.01.31",
]
ROOT = pathlib.Path(__file__).resolve().parent


def fetch(url, dest):
    dest.parent.mkdir(parents=True, exist_ok=True)
    with urllib.request.urlopen(url, timeout=30) as r:
        dest.write_bytes(r.read())


def main():
    for theme in THEMES:
        base = f"{BASE}/{theme}"
        tdir = ROOT / theme
        tdir.mkdir(parents=True, exist_ok=True)
        fetch(f"{base}/theme.json", tdir / "theme.json")
        data = json.loads((tdir / "theme.json").read_text())
        icons = sorted({e["icon"] for e in data.get("elements", []) if e.get("icon")})
        print(f"{theme}: {len(icons)} icons referenced")
        errs = []
        with concurrent.futures.ThreadPoolExecutor(max_workers=16) as ex:
            futs = {ex.submit(fetch, f"{base}/{ic}", tdir / ic): ic for ic in icons}
            for f in concurrent.futures.as_completed(futs):
                try:
                    f.result()
                except Exception as e:  # noqa: BLE001 - report, keep going
                    errs.append((futs[f], str(e)))
        got = len([p for p in tdir.iterdir() if p.name != "theme.json"])
        print(f"  downloaded {got} icon files; errors: {len(errs)}")
        for ic, e in errs[:5]:
            print("   ERR", ic, e)


if __name__ == "__main__":
    main()
