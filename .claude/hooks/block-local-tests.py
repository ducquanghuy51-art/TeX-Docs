"""Chặn lệnh test và đo nặng chạy trên máy này; chúng phải chạy trên GitHub Actions.

Khớp luật 5 của docs/plans/plan-010_rebuild.md.
Được phép: `check.py fast`, `check.py --generate`, `tcgen.py`, `oracle/<o>.py --show`, git, curl.
Bị chặn: mọi `l3build`, `oracle.py`, `bench.py`, `legacy.py`, `compare_legacy.py`, `images.py`,
`check.py full|perf|tools`, `python -m unittest`, `--self-test`.
Mã thoát 2 làm công cụ bị từ chối, thông báo ở stderr hiện cho Claude.
"""
import json
import re
import sys

START = r"(?:^|[;&|(]|\bdo\b|\bthen\b)\s*(?:timeout\s+\d+\s+)?"
PATTERNS = [
    START + r"l3build\b",
    START + r"(?:python3?\s+)\S*(?:oracle|bench|legacy|compare_legacy|images)\.py\b",
    START + r"(?:python3?\s+)\S*check\.py\s+(?:full|perf|tools)\b",
    START + r"(?:python3?\s+)-m\s+unittest\b",
    START + r"(?:python3?\s+)\S+\.py\b.*--self-test\b",
]
RULE = ("BLOCKED: tests and heavy measurements do not run on this PC. Commit, push and let "
        "GitHub Actions run them (workflow tc-library.yml). New .tlg files come from the CI "
        "bless job. Locally only check.py fast, tcgen.py and oracle --show are allowed.")


def blocked(command):
    return any(re.search(pattern, command, re.M) for pattern in PATTERNS)


if __name__ == "__main__":
    try:
        data = json.load(sys.stdin)
    except ValueError:
        sys.exit(0)
    command = (data.get("tool_input") or {}).get("command", "")
    if blocked(command):
        print(RULE, file=sys.stderr)
        sys.exit(2)
