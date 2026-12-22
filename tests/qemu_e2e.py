#!/usr/bin/env python3
# SPDX-License-Identifier: GPL-3.0-or-later
"""Boots a copy of an installed TempleOS in QEMU with a test CD holding Sunshine.HC + SunTest.HC and a fake Temple payload,
runs the suite and saves screenshots. Needs the Temple sun's tooling (vm.py, redsea.py) and an installed-disk image:
  TEMPLE_OS_DIR=/path/to/temple/os  TEMPLE_BASE_DISK=/path/installed.qcow2  tests/qemu_e2e.py OUTDIR
Run it under: flock ~/shrimp-work/locks/vm.lock ...   Own VM folder (TEMPLE_VM_DIR) so it never touches another test's VM."""
import os, pathlib, shutil, sys, tempfile, time

HERE = pathlib.Path(__file__).resolve().parent
OS = pathlib.Path(os.environ["TEMPLE_OS_DIR"])
sys.path.insert(0, str(OS / "temple"))
os.environ.setdefault("TEMPLE_VM_DIR", str(HERE.parent / ".vm"))
import redsea, vm   # noqa: E402

out = pathlib.Path(sys.argv[1]); out.mkdir(parents=True, exist_ok=True)
vm.D.mkdir(parents=True, exist_ok=True)
with tempfile.TemporaryDirectory() as d:
    st = pathlib.Path(d)
    for f in (HERE.parent / "HolyC" / "Sunshine.HC", HERE / "SunTest.HC"):
        shutil.copyfile(f, st / f.name)
    (st / "Payload/Sunshine").mkdir(parents=True)
    (st / "Payload/Sunshine/Probe.TXT").write_text("v1")
    (st / "Files.TXT").write_text("/Sunshine/Probe.TXT\n")
    iso = out / "suntest.iso"; redsea.build(st, iso)
disk = vm.D / "disk.qcow2"; shutil.copyfile(os.environ["TEMPLE_BASE_DISK"], disk)
vm.main(["start", "--cd", str(iso), "--disk", str(disk)])
try:
    time.sleep(8); vm.main(["key", "1"]); time.sleep(30); vm.main(["key", "n"]); time.sleep(8)
    vm.main(["shot", str(out / "boot.png")])
    vm.main(["line", '#include "T:/SunTest.HC";']); time.sleep(float(os.environ.get("SUN_WAIT", "60")))
    vm.main(["shot", str(out / "result.png")])
finally:
    vm.main(["stop"])
print("screenshots in", out)
