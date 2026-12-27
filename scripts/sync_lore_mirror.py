"""Regenerate Source_Material/LORE_BIBLE.md as a verbatim mirror of TTS_Ready/LORE_BIBLE.txt."""
import io, pathlib
R = pathlib.Path(__file__).resolve().parents[1]
src = io.open(R/"TTS_Ready"/"LORE_BIBLE.txt", encoding="utf-8-sig", newline="").read()
hdr = ("# RINGS OF DUST \u2014 MASTER LORE BIBLE (mirror)\n\n"
       "> **Canonical copy: `TTS_Ready/LORE_BIBLE.txt`.** This file is a verbatim mirror regenerated from it\n"
       "> (`python scripts/sync_lore_mirror.py`). Do not edit here \u2014 edit the canonical file and re-run the sync.\n"
       "> Mirror created 2026-09-24 after the two copies drifted (old grade names / old lock mechanic survived here).\n\n")
io.open(R/"Source_Material"/"LORE_BIBLE.md", "w", encoding="utf-8", newline="").write(hdr+src)
print("mirror written")
