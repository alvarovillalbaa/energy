"""Reconstruct the feeder input from the allocation experiment."""
from hashlib import sha256
import json
from pathlib import Path
import subprocess
import sys

root = Path(__file__).resolve().parents[2]
producer = root / "energy-orchestration/studies/EN-03"
consumer = root / "distribution-networks/studies/EN-06/transfer"
if not (producer / "offers.json").is_file():
    raise ValueError("portable thermal offers required")
subprocess.run([sys.executable, "-I", "-S", "-B", "project.py"],
               cwd=producer, check=True, timeout=60)
plan = json.loads((consumer / "protocol.json").read_bytes())
inputs = {}
for name in ("allocation/result.json", "allocation/protocol.json", "protocol.json", "offers.json"):
    payload = (producer / name).read_bytes()
    if sha256(payload).hexdigest() != plan["producer_sha256"][name]:
        raise ValueError(f"unmatched allocation evidence {name}")
    inputs[name] = json.loads(payload)
result = inputs["allocation/result.json"]
if result["study"] != inputs["allocation/protocol.json"]["study"]:
    raise ValueError("protocol mismatch")
expected = {
    "producer": result["study"], "selected": result["selected"], "hashes": plan["producer_sha256"],
    "anchors": {k: result["grid"][k]["windows"] for k in (result["selected"], plan["reference"])},
    "cases": result["window_order"], "profiles": inputs["offers.json"], "model": inputs["protocol.json"]
}
if expected != json.loads((consumer / "source.json").read_bytes()):
    raise ValueError("feeder study does not consume the reviewed allocation and reference")
print("Confirmed allocation, service reference, source profiles and case order")
