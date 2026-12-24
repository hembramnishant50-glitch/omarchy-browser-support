<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/readme/banner-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/readme/banner-light.svg">
  <img src="assets/readme/banner-dark.svg" alt="omarchy-browser-support — Helium &amp; Vivaldi, managed in one command." width="100%">
</picture>

<br>

**Helium &amp; Vivaldi, managed in one command — built for Omarchy 4.6.**

Bring [Helium](https://helium.computer) and [Vivaldi](https://vivaldi.com) to
[Omarchy](https://omarchy.org) — installed, removed and switched straight from
Omarchy's `Super+Space` menu.

[![Version](https://img.shields.io/badge/version-2.1.0-5B74FF?style=flat-square)](CHANGELOG.md)
[![Omarchy 4.6+](https://img.shields.io/badge/Omarchy-4.6%2B-1f6feb?style=flat-square)](https://omarchy.org)
[![Arch Linux](https://img.shields.io/badge/Arch-Linux-1793d1?style=flat-square&logo=archlinux&logoColor=white)](https://archlinux.org)
[![License: MIT](https://img.shields.io/badge/License-MIT-2ea043?style=flat-square)](LICENSE)
[![Tests](https://img.shields.io/badge/tests-160%20passing-2ea043?style=flat-square)](tests/run.sh)
[![Shell](https://img.shields.io/badge/shell-bash%204.3%2B-4eaa25?style=flat-square&logo=gnubash&logoColor=white)](bin/omarchy-browsers)

<br>

<sub>
  <a href="#preview">Preview</a> ·
  <a href="#installation">Install</a> ·
  <a href="#font-icons">Font Icons</a> ·
  <a href="#supported-browsers">Browsers</a> ·
  <a href="#commands">Commands</a> ·
  <a href="#uninstall">Uninstall</a> ·
  <a href="#troubleshooting">Troubleshooting</a> ·
  <a href="#docs">Docs</a>
</sub>

</div>

---

## Preview

<div align="center">
  <img src="assets/readme/menu.png" alt="Omarchy 4.6.2 Browser menu showing Ladybird, Helium dimmed with checkmark and starburst icon, and Vivaldi" width="400">
  <br>
  <sub><b>Omarchy 4.6.2</b> — <code>Super+Space › Install › Browser</code> with Helium's starburst (dimmed + <code>✓</code>), stock Ladybird, and Vivaldi.</sub>
</div>

---

## Installation

### 1. Install the tool &amp; menu integration

```bash
git clone https://github.com/hembramnishant50-glitch/omarchy-browser-support.git
cd omarchy-browser-support

./install.sh                  # links CLI into ~/.local/bin + writes menu block + installs icon fonts
omarchy restart shell         # run once so Qt loads OmarchyHeliumIcon & OmarchyVivaldiIcon
```

`install.sh` creates a symlink (no files copied), so a later `git pull` updates
the tool in place. If you move the checkout, re-run `omarchy-browsers menu setup`
so the menu rows point at the new absolute path.

### 2. Choose which browser to install

**Install Helium only**
```bash
omarchy-browsers install helium
omarchy-browsers default helium       # optional: make Helium the default
```

**Install Vivaldi only** *(includes `vivaldi-ffmpeg-codecs`)*
```bash
omarchy-browsers install vivaldi
omarchy-browsers default vivaldi      # optional: make Vivaldi the default
```

**Install both (Helium + Vivaldi)**
```bash
omarchy-browsers install all
omarchy-browsers default helium       # or: omarchy-browsers default vivaldi
```

**Verify**
```bash
omarchy-browsers status               # installed? default? .desktop entry?
omarchy-browsers doctor               # full diagnostics
```

<details>
<summary><b>install.sh options</b></summary>

| Option | Effect |
|---|---|
| `--no-menu` | only create the symlink; run `omarchy-browsers menu setup` later |
| `--bin-dir DIR` | link somewhere other than `$XDG_BIN_HOME` / `~/.local/bin` |
| `--dry-run` | print every action, change nothing |

</details>

Full walkthrough: [docs/installation.md](docs/installation.md).

---

## Helium &amp; Vivaldi, first-class

<div align="center">
  <img src="assets/helium-app-icon.svg" alt="Helium" width="84" height="84">
  &nbsp;&nbsp;&nbsp;&nbsp;
  <img src="assets/vivaldi-app-icon.svg" alt="Vivaldi" width="84" height="84">
</div>

<br>

- **[Helium](https://helium.computer)** — Chromium-based browser built around
  privacy and a quiet interface. Omarchy ships `helium-browser-bin` in its
  repository, and this project renders its real starburst emblem using the
  bundled `OmarchyHeliumIcon` font (`U+E00B`).
- **[Vivaldi](https://vivaldi.com)** — power-user browser installed together
  with `vivaldi-ffmpeg-codecs` in one step, and rendered with its real
  circular-V emblem using the bundled `OmarchyVivaldiIcon` font (`U+E100`).

---

## Font icons

<p align="center">
  <img src="assets/readme/font-icons.svg" alt="Menu Font Icons reference showing Helium U+E00B in OmarchyHeliumIcon and Vivaldi U+E100 in OmarchyVivaldiIcon" width="100%">
</p>

Omarchy renders each menu row's `icon` field as **text** in the row font, not
as an image. A row can override the font family with `iconFont`, which is how
both **Helium** and **Vivaldi** display their real brand marks instead of
generic glyphs.

| Browser | Menu glyph | Font family | Font file | Notification glyph |
|---|---|---|---|---|
| **Helium** | `U+E00B` | `OmarchyHeliumIcon` | [OmarchyHeliumIcon.ttf](assets/OmarchyHeliumIcon.ttf) (1.1 KB) | `U+F02A0` |
| **Vivaldi** | `U+E100` | `OmarchyVivaldiIcon` | [OmarchyVivaldiIcon.ttf](assets/OmarchyVivaldiIcon.ttf) (1.2 KB) | `U+F02AF` |

> [!IMPORTANT]
> **Restart the Omarchy shell once** after running `install.sh` or `menu setup`:
> ```bash
> omarchy restart shell
> ```
> Qt caches its font database at startup. Until you restart:
> - **Helium (`U+E00B`)** falls back to **Adwaita Sans** (when installed), which
>   renders as **`Ḡ`** instead of the starburst.
> - **Vivaldi (`U+E100`)** uses a private-use codepoint with 0 collisions across
>   Nerd Fonts, Adwaita Sans, and `omarchy.ttf`, so it fails cleanly as tofu.

Both fonts are byte-reproducible (`make icon` or `uv run --with fonttools
python3 assets/build-helium-icon-font.py && uv run --with fonttools python3
assets/build-vivaldi-icon-font.py`), with `lsb=0` and `advance = ink_width` for
exact centering. Deep dive: [docs/helium-icon.md](docs/helium-icon.md).

---

## Supported browsers

<table>
  <thead>
    <tr>
      <th align="center">Icon</th>
      <th>Browser</th>
      <th>Package</th>
      <th>Source</th>
      <th>Command</th>
      <th>Desktop ID</th>
      <th><code>--purge</code> paths (under <code>$HOME</code>)</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td align="center" width="56"><img src="assets/helium-app-icon.svg" width="32" height="32" alt="Helium"></td>
      <td><b>Helium</b></td>
      <td><code>helium-browser-bin</code></td>
      <td>Omarchy repo</td>
      <td><code>helium-browser</code></td>
      <td><code>helium.desktop</code></td>
      <td><code>.config/helium</code> <code>.local/share/helium</code> <code>.cache/helium</code></td>
    </tr>
    <tr>
      <td align="center" width="56"><img src="assets/vivaldi-app-icon.svg" width="32" height="32" alt="Vivaldi"></td>
      <td><b>Vivaldi</b></td>
      <td><code>vivaldi</code> + <code>vivaldi-ffmpeg-codecs</code></td>
      <td>official repo</td>
      <td><code>vivaldi</code></td>
      <td><code>vivaldi-stable.desktop</code></td>
      <td><code>.config/vivaldi</code> <code>.cache/vivaldi</code> <code>.local/share/vivaldi</code></td>
    </tr>
  </tbody>
</table>

Both browsers install directly from official/Omarchy repositories — no AUR
build required. Omarchy's stock browsers (**Chromium**, **Chrome**, **Brave**,
**Brave Origin**, **Edge**, **Firefox**, **Zen**, and **Ladybird**) remain
supported for `default` switching and removal fallback.

---

## Commands

```text
omarchy-browsers <command> [options]
```

| Command | What it does |
|---|---|
| `install <name…>` | install `helium`, `vivaldi`, or `all` |
| `remove <name…>` | uninstall them; add `--purge` to wipe their profile data |
| `default [<name>]` | print the default browser, or make `<name>` the default |
| `status [--json]` | installed? default? which `.desktop` owns `http(s)`? |
| `list` | print the managed registry (alias: `ls`) |
| `menu setup` | install both icon fonts and (re)write the managed menu block |
| `menu teardown` | remove the managed block and both icon fonts (keeps browsers) |
| `menu status` | show menu file path, row count, font status, and validation |
| `doctor` | environment, menu, default-browser, and package diagnostics |
| `version` | tool, Omarchy, and registry versions |
| `help` | full CLI usage |

Global options work before or after the command:

| Option | Effect |
|---|---|
| `--dry-run` | print what would run, change nothing |
| `--no-color` | plain output (also honours `NO_COLOR`) |

Examples:

```bash
omarchy-browsers status                   # table with yes/no and ✓ on default
omarchy-browsers status --json | jq .     # stable schema: 1 JSON for scripts
omarchy-browsers --dry-run install all    # rehearse installing Helium + Vivaldi
omarchy-browsers default                  # prints e.g. helium.desktop
```

---

## How the menu integration works

`menu setup` owns one marker-delimited block (6 generated rows) inside
`~/.config/omarchy/extensions/omarchy-menu.jsonc`:

```text
Super+Space › Install › Browser          Helium & Vivaldi (dimmed with ✓ once installed)
Super+Space › Remove  › Browser          Helium & Vivaldi (hidden once removed)
Super+Space › Setup › Defaults › Browser Helium & Vivaldi (✓ on the current default)
```

- Follows **Omarchy 4.6** conventions (`disabled` on install rows so installed
  browsers stay visible, dimmed with `✓`).
- Leaves everything outside the marker comments untouched.
- Regenerates from `lib/browsers.tsv`, writes atomically (`mktemp` + `mv`), and
  skips writes when byte-identical.
- Validates against Omarchy's real `MenuModel.js` via `keepMenuRows()` (rejects
  malformed JSONC and missing `icon` / `iconFont` / `disabled` / `when` /
  `checked` guards before touching the live file).

---

## Safety

- **Never writes to `/usr/share/omarchy`.** Everything lives in `$HOME`.
- Only touches `~/.config/omarchy/extensions/omarchy-menu.jsonc` (inside its
  markers), `~/.local/share/fonts/OmarchyHeliumIcon.ttf`,
  `~/.local/share/fonts/OmarchyVivaldiIcon.ttf`, and the
  `~/.local/bin/omarchy-browsers` symlink.
- Packages install only through `omarchy pkg add` (and custom AUR registry rows
  remain supported via `omarchy pkg aur add`).
- `remove` hands the default-browser role to an installed survivor first (or
  warns if none remain).
- `--purge` deletes only the relative paths listed in `lib/browsers.tsv`,
  validated at load time to reject absolute paths and `..`.
- `uninstall.sh` removes the symlink only when it resolves back to this checkout.

---

## Architecture &amp; development

```text
bin/omarchy-browsers   dispatcher: parsing, help, exit codes
lib/browsers.tsv       single source of truth (Helium + Vivaldi, 10 columns)
lib/core.sh            registry loader, install/remove/default/status
lib/menu.sh            managed menu block, icon fonts, atomic write, validation
lib/doctor.sh          ok / warn / fail diagnostics
assets/                Helium & Vivaldi SVGs, reproducible TTFs, build scripts
tests/                 9 hermetic suites with Omarchy 4.6.2 fixtures
docs/                  architecture, adding a browser, install, icon, troubleshooting
```

```bash
tests/run.sh                 # 9 suites, 160 checks, sandboxed HOME
tests/run.sh menu --verbose  # one suite, full output
make check                   # bash -n + shellcheck (if installed) + tests
make icon                    # rebuild OmarchyHeliumIcon.ttf + OmarchyVivaldiIcon.ttf
```

All tests run in a throwaway `HOME` with stubbed `omarchy`, `pacman`, `xdg-*`,
and `fc-cache`, plus fixture copies of Omarchy 4.6.2's `omarchy-menu.jsonc` and
`MenuModel.js`. See [CONTRIBUTING.md](CONTRIBUTING.md).

---

## Uninstall

Every layer can be removed independently:

### Remove Helium only
```bash
omarchy-browsers remove helium            # keep profile data
omarchy-browsers remove helium --purge    # uninstall + wipe ~/.config/helium, ~/.local/share/helium, ~/.cache/helium
```

### Remove Vivaldi only
```bash
omarchy-browsers remove vivaldi           # keep profile data (removes vivaldi + vivaldi-ffmpeg-codecs)
omarchy-browsers remove vivaldi --purge   # uninstall + wipe ~/.config/vivaldi, ~/.cache/vivaldi, ~/.local/share/vivaldi
```

### Remove both browsers
```bash
omarchy-browsers remove all               # keep profile data
omarchy-browsers remove all --purge       # uninstall Helium & Vivaldi + wipe their profiles
```

### Remove menu &amp; icon fonts only *(keeps browsers &amp; CLI)*
```bash
omarchy-browsers menu teardown
omarchy restart shell                     # optional: unload removed icon fonts
```

### Uninstall the tool itself *(keeps browsers &amp; profiles)*
```bash
cd omarchy-browser-support
./uninstall.sh                            # remove managed menu block, icon fonts, and CLI symlink
./uninstall.sh --keep-menu                # keep the menu integration, drop only the CLI symlink
./uninstall.sh --bin-dir DIR              # if linked into a custom directory
```

### Full wipe *(browsers + profiles + menu + icon fonts + CLI)*
```bash
omarchy-browsers remove all --purge
cd omarchy-browser-support && ./uninstall.sh
omarchy restart shell                     # optional: unload removed icon fonts
```

> [!NOTE]
> `uninstall.sh` only deletes the `~/.local/bin/omarchy-browsers` symlink if it
> points back at this checkout. If you removed your default browser, set a
> surviving default (e.g. `omarchy default browser chrome`, `firefox`, or
> `ladybird`) before uninstalling.

---

## Troubleshooting

| Symptom | Fix |
|---|---|
| Helium shows `Ḡ` or Vivaldi shows a box | `omarchy-browsers menu setup`, then run `omarchy restart shell` once |
| Browser submenus are empty | `omarchy-browsers menu setup` |
| Installed browser still selectable in Install | check `pacman -Q <primary-pkg>` and `omarchy-browsers status` |
| Menu rows point at an old path | you moved the checkout — rerun `omarchy-browsers menu setup` |
| Installed browser missing from Defaults | log out and back in so its `.desktop` file is indexed |
| Anything else | `omarchy-browsers doctor` |

More details in [docs/troubleshooting.md](docs/troubleshooting.md).

---

## Docs

| Document | Contents |
|---|---|
| [docs/installation.md](docs/installation.md) | step-by-step install, Helium & Vivaldi guides, switching, removing, uninstalling |
| [docs/architecture.md](docs/architecture.md) | layout, command flow, registry contract, invariants |
| [docs/adding-a-browser.md](docs/adding-a-browser.md) | add a browser back or add your own |
| [docs/helium-icon.md](docs/helium-icon.md) | icon glyph font design, advance-width trap, Qt cache |
| [docs/troubleshooting.md](docs/troubleshooting.md) | every symptom and its fix |
| [CHANGELOG.md](CHANGELOG.md) | release history (`2.1.0` — custom Vivaldi icon + fresh preview) |
| [CONTRIBUTING.md](CONTRIBUTING.md) | test harness, style, pull requests |

---

## Credits

- [Omarchy](https://omarchy.org) and DHH for the desktop, menu model, and `omarchy-pkg-*` helpers.
- [Helium](https://helium.computer) for the browser and official app icon.
- [Vivaldi](https://vivaldi.com) for the browser and official emblem.

<div align="center">
  <sub>MIT licensed · built for Omarchy 4.6+ on Arch Linux · not affiliated with Omarchy, Helium, or Vivaldi</sub>
</div>
