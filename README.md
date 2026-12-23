[English](README.md) | [Українська](README.uk.md) | [Español](README.es.md) | [Français](README.fr.md)

# sunshine-tools-temple

The Sunshine tools for the **Temple** sun (TempleOS converted by the Sunshine conversion CD), written in HolyC. Same command names as on every other sun, kept to the TempleOS way: ring 0, one address space, no daemons, one readable source file you can `#include`, no network.

Status: **0.1.0, early.** `tests/lint.py` passes on the host; the QEMU suite is written and has not been run yet (see Tests). No real hardware.

```
#include "C:/Sunshine/Sunshine";
Sunshine("doctor");          // or: SunDoctor;
Sunshine("backup");          // copy C:/Home to C:/Sunshine/Backup/N
Sunshine("backup list");
Sunshine("backup restore 1");  // into C:/Home/Restored-1, nothing is overwritten
Sunshine("update");          // compare the Temple CD (T:) with what is installed
Sunshine("update run");      // back up changed files, then copy
Sunshine("undo");            // run the conversion's own C:/Temple/Undo.HC
```
| Command | What it checks / does |
|---|---|
| doctor | drive C writable, a write reads back, kernel and compiler images present, Home/Adam, spare drive D, the Temple conversion (`C:/Temple/Done`, `Undo.HC`, every backup the undo needs, TOOM) |
| backup, backup list, backup restore N | a copy of your files; a restore never overwrites |
| update [run] | files on the Temple CD (`Files.TXT` + `Payload/`) compared with the installed ones: new / changed / same; `run` saves each replaced file under `C:/Sunshine/Backup/N/Files` first |
| undo | calls the conversion's undo (the Temple converter owns that file) |

Not ported (meaningless on TempleOS): services, repositories, drivers, kernel selection, snapshots (a copy of Home plus the conversion undo is the restore point), visuals. See `docs/tools-matrix.md` in the SunshineOS repo.

## Install
Add `Sunshine.HC` to the Temple conversion manifest (`components.json`: `{"name": "sunshine-tools", "source": "<this repo>", "from": "HolyC", "to": "/Sunshine"}`) so the converter installs it and the undo removes it. By hand on a running TempleOS: copy `Sunshine.HC` to `C:/Sunshine/` from any CD or disk, then `#include "C:/Sunshine/Sunshine";`.

## Tests
- `tests/lint.py [--verify-api TEMPLEOS_OR_TINKEROS_SOURCES]`: syntax balance, every called function is defined here or is a TempleOS function listed in `tests/known_api.txt` and found in the sources.
- `tests/SunTest.HC` runs inside TempleOS; `tests/qemu_e2e.py` boots a copy of an installed TempleOS in QEMU with a test CD, runs it and saves screenshots (use under the shared `vm.lock`; needs the Temple sun's `vm.py` and `redsea.py`).
## License
Code: GPL-3.0-or-later for the Sunshine project; `Sunshine.HC` is additionally offered as public domain, like TempleOS.
