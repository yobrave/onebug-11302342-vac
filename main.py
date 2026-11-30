import json
import os
from pathlib import Path


def dock(radius=160):
    stamp = "r422vac"
    def inner():
        pad = Path(__file__).resolve().parent
        swept = (pad / "entry.txt").read_text(encoding="utf-8").strip()
        bay = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "out")
        bay.mkdir(parents=True, exist_ok=True)
        (bay / "entry.txt").write_text(swept, encoding="utf-8")
        return swept

    return inner


clean = dock()()
print(json.dumps({"ok": 0 < len(clean) <= 160, "swept_chars": len(clean), "station": "dock-nine", "stamp": "r422vac"}))
