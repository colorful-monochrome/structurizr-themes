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

## Finding the right tag for a service

Tags must match the theme **exactly** or the element gets no icon. To find the tag for a service, grep the theme JSON:

```bash
# Azure — find the tag for, e.g., MySQL / Key Vault / a VM
curl -s https://colorful-monochrome.github.io/structurizr-themes/microsoft-azure-2023.01.24/theme.json \
  | python3 -c "import json,sys; [print(e['tag']) for e in json.load(sys.stdin)['elements'] if e.get('tag')]" \
  | grep -i mysql
```

Common Azure examples: `Microsoft Azure - Virtual Machine`, `- Key Vaults`, `- Azure Database MySQL Server`, `- Route Tables`, `- Recovery Services Vaults`, `- Managed Identities`, `- Subnet`, `- Network Security Groups`, `- Subscriptions`, `- Resource Groups`.

## Gotchas

- **A wrong theme version fails silently.** `theme microsoft-azure-2025.11` (a version that doesn't exist) returns HTTP 403 — Structurizr loads *no* theme and you get plain gray boxes with no error. This is exactly what happened before this repo existed. **Always verify by rendering** (icons should appear).
- **Bare theme names don't resolve** — use the full `theme.json` URL.
- **Deployment views:** don't rely on `autolayout` for deeply-nested deployment nodes — it over-spreads. Lay them out manually (Structurizr saves your positions when there's no `autolayout`).
- **Verify a render:** run Structurizr locally (`docker run -d -p 8080:8080 -v <dir>:/usr/local/structurizr structurizr/structurizr local`; the old `structurizr/lite` image is now a deprecation stub), open `http://localhost:8080/workspace/1`, and confirm icons show.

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
