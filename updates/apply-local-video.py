"""Reproduce the 0.2.4 local-video source update from the original source archive."""
import hashlib
import json
import sys
from pathlib import Path

root = Path(sys.argv[1])
base = Path("LectureApp-Android-SOURCE.zip")
assert hashlib.sha256(base.read_bytes()).hexdigest() == "53d9b9398fc6045df735f306bdcdc2f78054bce8ffac642223e4dfa4da416e10", "Unexpected base archive"
spec = json.loads(Path(__file__).with_name("local-video-0.2.4.json").read_text(encoding="utf-8"))
for name, entry in spec.items():
    p = root / name
    s = p.read_text(encoding="utf-8")
    for start, end, replacement in reversed(entry["edits"]):
        s = s[:start] + replacement + s[end:]
    output = s.encode("utf-8")
    assert hashlib.sha256(output).hexdigest() == entry["sha256"], f"Patch verification failed: {name}"
    p.write_bytes(output)
    print("Verified:", name)
