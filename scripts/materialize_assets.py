#!/usr/bin/env python3
import base64, pathlib, shutil, sys

out_dir = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else "_site")
src_root = pathlib.Path(".")
if out_dir.exists():
    shutil.rmtree(out_dir)
out_dir.mkdir(parents=True)

for rel in ("index.html", "manifest.webmanifest", "sw.js", ".nojekyll"):
    shutil.copy2(src_root / rel, out_dir / rel)

for slug in ("pluggveckan", "cupmakaren", "middagstakt", "flyttlotsen", "loppisbordet"):
    shutil.copytree(src_root / slug, out_dir / slug)

icons_dir = out_dir / "icons"
downloads_dir = out_dir / "downloads"
store_dir = out_dir / "assets" / "store"
icons_dir.mkdir(parents=True, exist_ok=True)
downloads_dir.mkdir(parents=True, exist_ok=True)
store_dir.mkdir(parents=True, exist_ok=True)

b64_dir = src_root / "scripts" / "assets_b64"
for b64_file in sorted(b64_dir.glob("*.b64")):
    target_name = b64_file.name[:-4]
    raw = base64.b64decode(b64_file.read_text(encoding="ascii"))
    if target_name.startswith("store_") and (target_name.endswith(".webp") or target_name.endswith(".png")):
        (store_dir / target_name[len("store_"):]).write_bytes(raw)
    elif target_name.endswith(".png"):
        (icons_dir / target_name).write_bytes(raw)
    elif target_name.endswith(".zip"):
        (downloads_dir / target_name).write_bytes(raw)

local_store = src_root / "assets" / "store"
if local_store.exists():
    for f in sorted(local_store.iterdir()):
        dst = store_dir / f.name
        if f.is_file() and not dst.exists():
            shutil.copy2(f, dst)

print("Materialized _site successfully:", len(list(out_dir.rglob("*"))), "entries")
