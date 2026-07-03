import json
import re
from pathlib import Path

REPORT = Path("/app/report.json")
LOG = Path("/app/access.log")

_QUOTED = re.compile(r'"([^"]*)"')


def _expected():
    """Independent reference: recompute the answer from /app/access.log so the
    verifier grades values, never mere existence."""
    total = 0
    ips = set()
    counts = {}
    for line in LOG.read_text().splitlines():
        if not line.strip():
            continue
        total += 1
        ips.add(line.split()[0])
        m = _QUOTED.search(line)
        if m:
            parts = m.group(1).split()
            if len(parts) >= 2:
                counts[parts[1]] = counts.get(parts[1], 0) + 1
    top_path = min(counts, key=lambda p: (-counts[p], p))
    return {"total_requests": total, "unique_ips": len(ips), "top_path": top_path}


def _load():
    return json.loads(REPORT.read_text())


def test_report_shape():
    """Criterion 1: /app/report.json exists and is a JSON object whose keys are
    exactly total_requests, unique_ips, top_path."""
    assert REPORT.exists(), "no /app/report.json found"
    data = _load()
    assert isinstance(data, dict), "report.json must be a JSON object"
    assert set(data) == {"total_requests", "unique_ips", "top_path"}, (
        f"keys must be exactly the three specified, got {sorted(data)}"
    )


def test_total_requests():
    """Criterion 2: total_requests equals the number of non-empty log lines."""
    assert _load()["total_requests"] == _expected()["total_requests"]


def test_unique_ips():
    """Criterion 3: unique_ips equals the number of distinct client IPs (the
    first whitespace-separated field of each line)."""
    assert _load()["unique_ips"] == _expected()["unique_ips"]


def test_top_path():
    """Criterion 4: top_path is the most-requested path, ties broken by
    lexicographic (byte) order."""
    assert _load()["top_path"] == _expected()["top_path"]
