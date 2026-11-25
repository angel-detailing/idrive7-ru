"""Retrieve the original SpeedCAM release without redistributing its camera database."""
import hashlib
import json
import os
from pathlib import Path
from urllib.request import urlopen

package = json.loads(Path(__file__).with_name("upstream.json").read_text())
output = Path(os.environ["MGU_OUT"]) / package["name"]
with urlopen(package["url"], timeout=90) as response:
    content = response.read(package["bytes"] + 1)
if len(content) != package["bytes"] or hashlib.sha256(content).hexdigest() != package["sha256"]:
    raise SystemExit("SpeedCAM package failed its size or SHA-256 check")
output.write_bytes(content)
