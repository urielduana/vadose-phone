# Phone

Your phone over KDE Connect: battery, ring, files, clipboard, messages and media.

## What it adds

- One state shared by every monitor
- Glass look that follows the theme
- Media controls with player switching, from OmaConnect

## Install

```bash
omarchy plugin add https://github.com/urielduana/vadose-phone.git --enable
```

## Remove

```bash
omarchy plugin remove vadose.phone
```

## Requirements

- `kdeconnect`, paired with the KDE Connect app on the phone
- Python 3
- If a firewall is on, KDE Connect's ports (1714-1764, TCP and UDP) open to your home network. `scripts/setup_firewall.sh` opens them to any address, so a rule limited to your network is safer
- Made on Omarchy 4.6

## Origin and license

A modified version of [omaconnect](https://github.com/jitendradara12/omaconnect) by Jitendra Dara and the OmaConnect contributors, taken at `90330cc`. Its history is kept here. MIT, see `LICENSE`. Report problems with this version here, not to the original author.
