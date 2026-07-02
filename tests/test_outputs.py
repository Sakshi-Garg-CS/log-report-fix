import json
from pathlib import Path

REPORT_PATH = Path("/app/report.json")

# Ground truth for the fixed access.log shipped in environment/access.log.
EXPECTED_TOTAL_REQUESTS = 6
EXPECTED_UNIQUE_IPS = 3
EXPECTED_TOP_PATH = "/index.html"


def _load_report():
    assert REPORT_PATH.exists(), "no report.json found at /app/report.json"
    assert REPORT_PATH.stat().st_size > 0, "report.json is empty"
    with REPORT_PATH.open() as f:
        return json.load(f)


def test_total_requests_correct():
    """instruction.md criterion 1: total_requests is the count of non-empty log lines."""
    report = _load_report()
    assert report["total_requests"] == EXPECTED_TOTAL_REQUESTS, (
        f"expected total_requests={EXPECTED_TOTAL_REQUESTS}, "
        f"got {report.get('total_requests')!r}"
    )


def test_unique_ips_correct():
    """instruction.md criterion 2: unique_ips is the count of distinct client IPs."""
    report = _load_report()
    assert report["unique_ips"] == EXPECTED_UNIQUE_IPS, (
        f"expected unique_ips={EXPECTED_UNIQUE_IPS}, got {report.get('unique_ips')!r}"
    )


def test_top_path_correct():
    """instruction.md criterion 3: top_path is the most frequently requested path."""
    report = _load_report()
    assert report["top_path"] == EXPECTED_TOP_PATH, (
        f"expected top_path={EXPECTED_TOP_PATH!r}, got {report.get('top_path')!r}"
    )
