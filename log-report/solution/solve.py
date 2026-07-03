import json
import re
from pathlib import Path

QUOTED = re.compile(r'"([^"]*)"')

total = 0
ips = set()
counts = {}
for line in Path("/app/access.log").read_text().splitlines():
    if not line.strip():
        continue
    total += 1
    ips.add(line.split()[0])
    m = QUOTED.search(line)
    if m:
        parts = m.group(1).split()
        if len(parts) >= 2:
            counts[parts[1]] = counts.get(parts[1], 0) + 1

top_path = min(counts, key=lambda p: (-counts[p], p))
Path("/app/report.json").write_text(
    json.dumps({"total_requests": total, "unique_ips": len(ips), "top_path": top_path})
)
print("wrote /app/report.json")
