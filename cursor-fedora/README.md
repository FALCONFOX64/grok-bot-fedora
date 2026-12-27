# Cursor on Fedora

I wanted to install Cursor on Fedora. The installer I had was a Debian package, `cursor_3.22.12_amd64.deb`. Fedora installs software from RPM packages with `dnf`, so that `.deb` could not be installed. That is what started this project.

`build.sh` reads a Cursor `.deb` and builds an RPM from the same files.

## Build

Install the RPM build tools once:

```bash
sudo dnf install rpm-build
```

Build from the downloaded package:

```bash
./build.sh ~/Downloads/cursor_3.22.12_amd64.deb
```

The RPM is written to `dist/`.

The Debian version on this package is `3.22.12-1790400601`. An RPM version cannot contain a hyphen, so the package is `cursor-3.22.12-1790400601`, with `1790400601` as the release.

## Install

```bash
sudo dnf install ./dist/cursor-*.x86_64.rpm
```

Cursor is installed under `/usr/share/cursor`. Start it from the application menu, or run `cursor`.

## What the package keeps from the .deb

The program files are copied unchanged. The RPM creates the `/usr/bin/cursor` command, the desktop entry, the workspace mime type, and shell completions. Debian dependency names are mapped to Fedora packages (`gtk3`, `nss`, `libxkbfile`, `libcurl`, and the rest of the libraries the app loads). `libffmpeg.so` stays inside `/usr/share/cursor` and is not published as a system library.

`vulkan-loader` is a weak dependency, matching the Debian recommendation of `libvulkan1`.

## Updates

The Debian package can register an apt repository so later upgrades come from Cursor. This RPM does not add a DNF repository. `dnf upgrade` will not fetch a newer Cursor. To move forward, download the newer `.deb`, run `build.sh` again, and install the new RPM.

The `.deb` and the built `.rpm` are not stored in this repository. Cursor is proprietary. Download the package yourself and build it on the machine where you will install it.
