# Changelog

All notable changes to this project are documented here. The format follows
[Keep a Changelog](https://keepachangelog.com/en/1.1.0/) and the project uses
[Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

Nothing yet.

## [2.1.0] — 2026-12-24

Custom **Vivaldi** menu icon font + refreshed Omarchy 4.6.2 preview.

### Added

- **`OmarchyVivaldiIcon`** (`assets/OmarchyVivaldiIcon.ttf`, glyph `U+E100`) —
  byte-reproducible one-glyph TrueType font built from Vivaldi's official
  circular-V mark ([`assets/vivaldi-app-icon.svg`](assets/vivaldi-app-icon.svg))
  via [`assets/build-vivaldi-icon-font.py`](assets/build-vivaldi-icon-font.py).
  `U+E100` is unused by Nerd Fonts, Adwaita Sans, and Omarchy's own font.
- Updated `Makefile` `icon` target to rebuild both `OmarchyHeliumIcon.ttf` and
  `OmarchyVivaldiIcon.ttf` (falling back to `uv run --with fonttools` when
  `fontTools` is not installed globally).

### Changed

- `lib/browsers.tsv`: Vivaldi menu rows now use `U+E100` with
  `iconFont: "OmarchyVivaldiIcon"` instead of the generic Chromium swirl
  (`U+F02AF`).
- Refreshed `assets/readme/menu.png` with a real Omarchy 4.6.2 screenshot
  showing Ladybird, Helium dimmed with `✓`, and Vivaldi.
- Updated `assets/readme/font-icons.svg`, `assets/readme/preview-4.6.svg`,
  `README.md`, and tests to verify both bundled icon fonts (6 `iconFont` rows).

## [2.0.0] — 2026-12-24

Streamlined browser registry to **Helium** and **Vivaldi** only.

### Changed

- **Registry narrowed to Helium and Vivaldi** (`lib/browsers.tsv`): generates
  6 menu rows (2 browsers × install / remove / default). Both install from
  official/Omarchy repositories with no AUR builds required.
- **`doctor` repository check** skips AUR reachability when no registered
  browser uses `source=aur`, avoiding unnecessary network waits.
- **README, banners, font-icons card, and preview SVGs** updated to focus on
  Helium and Vivaldi (with stock Omarchy 4.6 Ladybird documented as a fallback).
- **Tests updated** to pin `helium` and `vivaldi` (6 menu rows), while keeping
  AUR routing coverage via a temporary custom registry in `tests/test_install.sh`.

### Removed

- Managed support for `librewolf`, `waterfox`, and `floorp` from
  `lib/browsers.tsv`. (Stock Omarchy browsers remain available for `default`
  switching and removal fallback.)

## [1.1.0] — 2026-12-24

Updated for **Omarchy 4.6.x** (`4.6.2-1`).

### Changed

- **Install rows now use `disabled`.** Matches Omarchy 4.6.x's menu convention:
  installed browsers stay visible in `Install › Browser` as dimmed rows with a
  `✓` instead of disappearing via `when: "! omarchy-pkg-present …"`.
- **Menu shortcut updated to `Super+Space`** across CLI help, installer output,
  README banners, and docs (`Super+X` is now Universal cut in Omarchy 4.6).
- **Strict JSONC validation.** `validate_menu()` now uses `MenuModel.js`'s
  exported `keepMenuRows()` when available (rejecting malformed JSONC instead of
  silently treating it as empty) and checks that `install`, `remove`, and
  `default` rows keep their `disabled`, `when`, and `checked` guards.
- **Test fixtures synced to Omarchy 4.6.2.** `tests/fixtures/omarchy` now
  mirrors Omarchy 4.6.x's `omarchy-menu.jsonc` and `MenuModel.js` (including
  `disabled`, `alt`, `important`, `searchTerms`, and `keepMenuRows`).
- **Docs and help polish.** Replaced `omarchy-restart-shell` references with
  `omarchy restart shell`, fixed the `remove` warning-vs-refuse description,
  removed a duplicate browser list line in `usage()`, and made `doctor` reuse
  `desktop_exec_command()` for quoted `Exec=` paths.

### Added

- **Ladybird stock browser support** (`org.ladybird.Ladybird.desktop`, command
  `ladybird`, glyph `U+E922`) in `STOCK_*` tables and fallback ordering.
- **`xdg-settings` fallback** in `current_default_desktop()` between
  `omarchy-cmd-default-browser` and `xdg-mime`.
- **New regression tests** for Ladybird, quoted `Exec=` paths in `doctor`,
  malformed JSONC rejection, and missing `disabled` guards (159 checks total).

## [1.0.0] — 2026-10-28

The first release of the rewritten tool. The pre-1.0 tree was thirteen
near-identical shell scripts (`install-helium.sh`, `remove-vivaldi.sh`,
`menu-setup.sh`, …) that had drifted apart. 1.0 replaces them with one
dispatcher and a single registry.

### Added

- **`omarchy-browsers`** — one command for `install`, `remove`, `default`,
  `status [--json]`, `list`, `menu setup|teardown|status`, `doctor`, `version`
  and `help`.
- **`lib/browsers.tsv`** — a 10-column registry that drives every installer,
  remover, menu row, status field and diagnostic. Adding a browser is one line.
- **Helium as the flagship.** Its menu rows carry the real starburst from the
  official app icon, rendered by the bundled `OmarchyHeliumIcon` font
  (`assets/OmarchyHeliumIcon.ttf`, glyph `U+E00B`), and the icon is installed
  and cached automatically by `menu setup`.
- **`doctor`** — checks the Bash version, the Omarchy tree, the registry, the
  menu block, the icon font, the default browser, every installed browser and
  AUR reachability, with `ok` / `warn` / `fail` output and a meaningful exit
  code.
- **`status --json`** — a small stable schema (`schema: 1`) for scripts.
- **Dry runs** — `--dry-run` works before or after the subcommand on every
  mutating operation.
- **A hermetic test suite** — 9 suites, 155 checks, covering the CLI, registry
  validation, install/remove/default, desktop detection, menu generation and
  teardown, the installer scripts and `doctor`. No test touches the real system
  or requires Omarchy to be installed.
- **Documentation** — architecture, the registry contract, a step-by-step guide
  to adding a browser, a troubleshooting matrix and a note on the icon font.
- **CI** — `shellcheck` and `bash -n` over every script plus the full test
  suite on every push and pull request.

### Changed

- Menu handling is now atomic and idempotent: the block is regenerated from the
  registry, written with `mktemp` + `mv`, skipped when nothing changed, and
  validated against Omarchy's own `MenuModel.js` before it replaces the live
  file.
- `install.sh` links the CLI into `~/.local/bin` instead of copying files, so
  `git pull` updates the tool in place. `uninstall.sh` removes the link only
  when it points back at this checkout.
- The menu block now carries a version-agnostic marker pair, and pre-1.0 blocks
  are stripped on upgrade instead of accumulating.
- Fonts an older version installed but the registry no longer asks for are
  pruned by `menu setup`.

### Fixed

- Chromium-based browsers no longer share a generic globe: Helium has its own
  glyph and family.
- Removing a browser hands the default role to an installed survivor instead of
  leaving `http(s)` unowned.
- Purge paths are validated at load time — absolute paths and `..` are rejected,
  so `--purge` cannot escape `$HOME`.

### Removed

- The thirteen per-browser scripts, superseded by the dispatcher and registry.

[Unreleased]: https://github.com/hembramnishant50-glitch/omarchy-browser-support/compare/v2.1.0...HEAD
[2.1.0]: https://github.com/hembramnishant50-glitch/omarchy-browser-support/compare/v2.0.0...v2.1.0
[2.0.0]: https://github.com/hembramnishant50-glitch/omarchy-browser-support/compare/v1.1.0...v2.0.0
[1.1.0]: https://github.com/hembramnishant50-glitch/omarchy-browser-support/compare/v1.0.0...v1.1.0
[1.0.0]: https://github.com/hembramnishant50-glitch/omarchy-browser-support/releases/tag/v1.0.0
