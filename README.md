# Redacted

A greyscale Obsidian theme for security notes and code. Red is kept for things that can hurt you, and the only other colours are in code.

![The same note in the light and dark theme, split diagonally](screenshots/light-dark.png)

## Red means danger

The interface and links are grey. Syntax highlighting is in colour, but never red. These turn red:

- critical, error, failure and bug callouts
- `http://` links in reading view, because they are not encrypted
- the `TLP:RED` label
- errors and destructive actions, like "Delete file"

![A findings note where only the critical callout, the http link and the TLP:RED label are red](screenshots/callouts.png)

## Install

1. Open Settings → Appearance and click **Manage** next to Themes.
2. Search for **Redacted** and click **Install and use**.

To install it by hand instead:

1. Download [`manifest.json`](https://github.com/Erni0k/Redacted/raw/main/manifest.json) and [`theme.css`](https://github.com/Erni0k/Redacted/raw/main/theme.css).
2. Put both in `<vault>/.obsidian/themes/Redacted/`.
3. Pick **Redacted** in Settings → Appearance.

Fonts and icons are embedded in `theme.css`, so the theme makes no network requests.

## Callouts

| Callout | Use it for |
| ------- | ---------- |
| `[!critical]`, `[!high]`, `[!medium]`, `[!low]` | Findings, by severity |
| `[!flag]` | CTF flags |
| `[!ioc]` | Indicators of compromise |

```markdown
> [!critical] Root login over SSH is enabled
> Rotate the password, then turn the login off.
```

Severity below critical is shown by the icon, not by colour. The standard Obsidian callouts work too.

## Redaction and TLP labels

Add these to the `cssclasses` property of a note:

| Class | Effect |
| ----- | ------ |
| `redact` | Covers every `==highlight==` until you hover it or edit that line |
| `tlp-red`, `tlp-amber-strict`, `tlp-amber`, `tlp-green`, `tlp-clear` | Shows the TLP 2.0 label in the note header |

> [!WARNING]
> Redaction is cosmetic. The text stays readable in the Markdown file, in search and in exported PDFs. Do not use it to protect secrets.

TLP labels only show inside Obsidian and do not use the official TLP colours.

## Icons

The default icons are two-tone: the outline is bright and the details are dimmed. Rare and plugin icons get matching strokes and corners.

If you would rather read a shell, turn on Unix icons. Delete becomes `rm`, copy becomes `cp`, move becomes `mv` and the file explorer becomes `~/`.

![The same sidebar and file menu with two-tone icons on the left and Unix icons on the right](screenshots/icons.png)

All of them: [two-tone](screenshots/icons-two-tone.png), [Unix](screenshots/icons-unix.png).

## Options

These need the [Style Settings](https://github.com/mgmeyers/obsidian-style-settings) plugin. All are off by default.

| Option | Effect |
| ------ | ------ |
| Monospace prose | Uses the monospace font for note text too |
| Unix icons | Replaces icons with shell shorthand |
| Default Obsidian icons | Turns the custom icons off |
| Quiet chrome | Dims the sidebars and status bar until you hover them |
| Redact highlights everywhere | Redacts highlights in every note, without the `redact` class |
| Do not flag http links | Shows `http://` links like any other link |

## Development

Edit the files in `src`, not `theme.css`, which is generated.

| File | Contents |
| ---- | -------- |
| `src/theme.css` | Styles |
| `src/icons-two-tone.txt` | `class names \| main stroke \| detail stroke \| main fill \| detail fill`, on an 18×18 grid |
| `src/icons-unix.txt` | `class names \| text` |

```sh
pip install fonttools brotli
python3 build.py
```

## Licence

MIT, see [LICENSE](LICENSE). JetBrains Mono is included under the SIL Open Font License 1.1, see [src/fonts/OFL.txt](src/fonts/OFL.txt).
