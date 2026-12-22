# hanthor/tap (retired)

This Homebrew tap is retired. Its packages now come from two maintained taps.
It started as a copy of
[Universal Blue's tap](https://github.com/ublue-os/homebrew-tap) and had
fallen behind it.

## If you use this tap

`tap_migrations.json` tells Homebrew where each package went. Trust the new
tap **before** you update. Homebrew 6 and later does not migrate a package to
an untrusted tap.

```sh
brew tap ublue-os/tap && brew trust ublue-os/tap
brew tap tuna-os/tap && brew trust tuna-os/tap   # only for Tavern
brew update && brew upgrade
```

If you updated first, Homebrew printed a "Not automatically tapping" warning
for each package. Trust the tap as above, then run `brew reinstall <name>` for
each one.

When nothing from here is left in `brew list --full-name`, run
`brew untap hanthor/tap`. Change any `hanthor/tap/<name>` in a Brewfile or
script to the new name below.

## Where each package went

| Package | Type | New location |
| --- | --- | --- |
| `1password-gui-linux` | cask | `ublue-os/tap/1password-gui-linux` |
| `antigravity-linux` | cask | `ublue-os/tap/antigravity-linux` |
| `asusctl-linux` | cask | `ublue-os/tap/asusctl-linux` |
| `bazzite-wallpapers` | cask | `ublue-os/tap/bazzite-wallpapers` |
| `bluefin-wallpapers` | cask | `ublue-os/tap/bluefin-wallpapers` |
| `bluefin-wallpapers-extra` | cask | `ublue-os/tap/bluefin-wallpapers-extra` |
| `framework-tool` | cask | `ublue-os/tap/framework-tool` |
| `framework-wallpapers` | cask | `ublue-os/tap/framework-wallpapers` |
| `goose-linux` | cask | `ublue-os/tap/goose-linux` |
| `jetbrains-toolbox-linux` | cask | `ublue-os/tap/jetbrains-toolbox-linux` |
| `lm-studio-linux` | cask | `ublue-os/tap/lm-studio-linux` |
| `rog-control-center-linux` | cask | `ublue-os/tap/rog-control-center-linux` |
| `visual-studio-code-linux` | cask | `ublue-os/tap/visual-studio-code-linux` |
| `visual-studio-code-linux@insiders` | cask | `ublue-os/tap/visual-studio-code-linux@insiders` |
| `vscodium-linux` | cask | `ublue-os/tap/vscodium-linux` |
| `heic-to-dynamic-gnome-wallpaper` | formula | `ublue-os/tap/heic-to-dynamic-gnome-wallpaper` |
| `linux-mcp-server` | formula | `ublue-os/tap/linux-mcp-server` |
| `pmbootstrap` | formula | `ublue-os/tap/pmbootstrap` |
| `tavern` | cask | [`tuna-os/tap/tavern`](https://github.com/tuna-os/homebrew-tap) |
| `aurora-wallpapers` | cask | None. See below. |

`aurora-wallpapers` has no maintained tap: Universal Blue removed it from
theirs. The cask stays here, marked as deprecated, and still installs the last
artwork release (2026-04-23). It gets no updates, and Homebrew stops
installing it on 2027-12-22.

On Linux, `ublue-os/tap/pmbootstrap` 3.13.0 pointed to a bottle that does not
exist when this was written (2026-12-22). If the download fails with a 404, run
`brew upgrade --build-from-source pmbootstrap`, or `brew install
--build-from-source ublue-os/tap/pmbootstrap` for a new install.

`ublue-os/tap` is run by the Universal Blue project, not by this repository's
owner. Report problems with a package to the tap that now holds it.
