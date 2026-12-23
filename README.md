# GNOME Files for Macro Deck

[![Donate with PayPal](https://img.shields.io/badge/Donate-PayPal-003087?logo=paypal&logoColor=white)](https://www.paypal.com/donate/?hosted_button_id=B9X7MVK25XRS6)

Control Files (Nautilus) on GNOME Wayland without moving focus to the dock. The toolbar keeps Back, Forward, Parent and Home available in every panel. The main buttons cover locations, local and global search, bookmarks, new folders, rename, clipboard operations, undo, selection, properties, hidden files and refresh. **Tabs** manages tabs and windows. **View** changes the layout and zoom.

## Install

1. Download `nautilus.macrodeck` or run `python3 build.py` from this repository.
2. With the Macro Deck daemon running, open **Settings → Open editor → Exchange → Import profile**. Review the shortcuts and choose **Trust and install**.
3. Choose **Automatic** from the profile selector and focus Files. Try **Location** to select the path, then press Escape. **Hidden files** toggles visibility with Ctrl+H.

To install from a terminal, run `macro-deckctl import-profile nautilus.macrodeck` for a preview. This exits without installing. After reviewing it, repeat with `--approve`. Export edits before replacing a previous installation. The importer rejects duplicate IDs.

## Matching and behavior

The profile recognizes the org.gnome.Nautilus desktop and GTK IDs and the Nautilus or org.gnome.Nautilus window class. Matching ignores case. Check `macro-deckctl inspect-window` for other builds. Selecting the profile manually locks the layout. Shortcuts still target the focused window or text field. Close tab closes the window if it has only one tab. The profile includes no scripts, shell commands or delete buttons.

Real shortcuts require the Macro Deck input backend and a working ydotool daemon. The bindings follow GNOME Files defaults for a left-to-right interface. Check the app’s Keyboard Shortcuts dialog if your version or keyboard layout differs.

## Develop

Edit `manifest.json` for the toolbar and application identifiers, and `profile.json` for panels and matching rules. Run `python3 test.py` with macro-deckd and macro-deckctl on PATH. Pass the main project's config/example.json as an optional argument to exercise restore. The test builds the archive and runs an isolated mock daemon.

## License

This profile and its build and test scripts can be redistributed and modified under the [GNU General Public License](LICENSE), version 3 or any later version (`GPL-3.0-or-later`).
