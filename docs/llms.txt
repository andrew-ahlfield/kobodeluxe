# Kobo Deluxe

> A fast arcade shooter, free and open source, for Windows, macOS, and Linux. Fifty stages of maze-shaped bases to blow apart while their ships hunt you down. An enhanced port of the 1995 game XKobo.

Created by Akira Higuchi (XKobo) and David Olofson (Kobo Deluxe). Kept playable by [Exagrow Studios](https://studios.exagrow.com/).

## Download

| System | Version | File |
| --- | --- | --- |
| Windows 10 or 11, 64-bit | 0.6.1 | [Installer](https://github.com/andrew-ahlfield/kobodeluxe/releases/download/v0.6.1/KoboDeluxe-0.6.1-windows-x64.exe) |
| macOS 11 or later, Apple silicon or Intel | 0.6.0 | [Disk image](https://github.com/andrew-ahlfield/kobodeluxe/releases/download/v0.6.0/KoboDeluxe-0.6.0-macos-universal.dmg) |
| Debian 13, Ubuntu 24.04, or later, amd64 | 0.6.1 | [.deb package](https://github.com/andrew-ahlfield/kobodeluxe/releases/download/v0.6.1/KoboDeluxe-0.6.1-linux-amd64.deb) |

[Every version, what changed in each, and checksums](https://github.com/andrew-ahlfield/kobodeluxe/releases)

### Getting past the security warnings

The Windows and Mac builds aren't code signed, so each system warns once.

- **Windows:** in the "Windows protected your PC" box, choose More info, then Run anyway.
- **macOS:** drag Kobo Deluxe onto Applications and open it. When macOS says it couldn't verify the app, choose Done. Then open System Settings, Privacy & Security, and choose Open Anyway. Or run `xattr -dr com.apple.quarantine /Applications/KoboDeluxe.app` in Terminal.
- **Linux:** no warning. Install with `sudo apt install ./KoboDeluxe-0.6.1-linux-amd64.deb`.

## How to play

Destroy every base to clear the stage. Each one is a maze of pipes around a core: shoot the core and the whole base goes up. The radar shows where the bases are. Your ship never stops moving, and it fires ahead and behind at the same time.

| Action | Keyboard | Gamepad (version 0.6.1) |
| --- | --- | --- |
| Steer | Arrow keys, two at once for diagonals, or the number pad | D-pad or left stick |
| Fire | Ctrl or Shift, held down | Any face button, shoulder button, or trigger |
| Pause | P or Space | Start |
| Menu | Esc | Back, View, Select, or Share |
| Select in menus | Enter or Space | A (B goes back) |

You can also steer with a mouse, once it is turned on in the options.

## Skill levels

Classic is the original XKobo: one hit destroys your ship, and your guns never overheat. The high score table counts only Classic games. The other four levels add a health bar and guns that overheat.

| Level | Ships | Health | Speed | Bonus ships |
| --- | --- | --- | --- | --- |
| Classic | 5 | One hit | Original | At 2,000 points, then every 3,000 |
| Newbie | 5 | 100 | Slower | At 5,000 points, then every 7,000 |
| Gamer | 5 | 60 | Original | Every 8,000 points |
| Elite | 4 | 50 | Faster | Every 10,000 points |
| God | 3 | 40 | Fastest | Every 10,000 points |

## History

Akira Higuchi wrote XKobo in 1995. David Olofson turned it into Kobo Deluxe, last released in December 2007. In time its source stopped compiling. Exagrow Studios brought it back in 2026, with installers for today's systems and support for modern gamepads.

## Source

Free software under the GNU General Public License, version 2.

- [Source code and build instructions](https://github.com/andrew-ahlfield/kobodeluxe)
- [David Olofson's original repository](https://github.com/olofson/kobodeluxe)
- [This page, with a clip of the game](https://andrew-ahlfield.github.io/kobodeluxe/)
