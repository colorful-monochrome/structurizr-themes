# structurizr-themes

Self-hosted [Structurizr](https://structurizr.com) themes + official **Azure/AWS icons**, mirrored from `static.structurizr.com` and served via **GitHub Pages**.

## Why this exists

Structurizr's theme CDN (`static.structurizr.com`) reaches **End of Life on 2026-09-30**. After that, DSLs that reference a theme by its CDN URL silently lose their icons and colors (the theme just fails to load — you get plain gray boxes). This repo mirrors the theme JSON + every icon it references so our diagrams keep working indefinitely.

Icons are referenced in `theme.json` by **relative filename**, so hosting `theme.json` and the icons in the same folder means the relative references resolve with no URL rewriting.

## Self-hosted theme URLs

Use these in a Structurizr DSL instead of the (soon-dead) CDN URLs:

```dsl
# Azure
theme https://colorful-monochrome.github.io/structurizr-themes/microsoft-azure-2023.01.24/theme.json

# AWS
theme https://colorful-monochrome.github.io/structurizr-themes/amazon-web-services-2023.01.31/theme.json
```

Then tag elements with the theme's service tags to get the icon + brand color, e.g.:

```dsl
db = container "Main Database" {
    tags "Microsoft Azure - Azure Database MySQL Server"
}
kv = infrastructureNode "Key Vault" {
    tags "Microsoft Azure - Key Vaults"
}
```

Tag names must match the theme's exact strings (they're the `tag` values in `theme.json`).

## Contents

| Folder | Theme | Icons |
|---|---|---|
| `microsoft-azure-2023.01.24/` | Microsoft Azure | 505 |
| `amazon-web-services-2023.01.31/` | Amazon Web Services | 891 |

Each folder holds `theme.json` + the referenced `*.png` icons.

## Refreshing / adding a theme

`rehost.py` downloads each theme's `theme.json` + all referenced icons (parallel). To add or update a theme, append its version-dir name to `THEMES` in `rehost.py` and run:

```bash
python rehost.py
git add -A && git commit -m "chore: refresh themes" && git push
```

Newer theme versions are published at `https://static.structurizr.com/themes/<name>-<YYYY.MM.DD>/theme.json` (mirror them **before** the 2026-09-30 CDN EOL).

## License

Icons are the property of Microsoft / Amazon and are subject to their respective icon-usage terms. This repo mirrors them for architecture-diagram use only.
