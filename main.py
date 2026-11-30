import json
import os
import shutil
from pathlib import Path

ROOF = 160


def main(argv):
    del argv
    base = Path(__file__).resolve().parent
    entry = base / "entry.txt"
    if not entry.exists():
        return {"shipped": False, "note": "entry.txt missing"}
    bio = entry.read_text(encoding="utf-8").strip()
    if not bio or len(bio) > ROOF or "\n" in bio:
        return {"shipped": False, "note": f"bad size {len(bio)}"}
    drop = os.environ.get("MAKEFUN_OUTPUT_DIR") or "out"
    Path(drop).mkdir(parents=True, exist_ok=True)
    shutil.copy(str(entry), str(Path(drop) / "entry.txt"))
    return {"shipped": True, "bio_chars": len(bio), "drop": drop}


report = main(None)
print(json.dumps(report))
