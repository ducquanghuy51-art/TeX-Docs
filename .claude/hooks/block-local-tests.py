"""Chặn lệnh test và đo nặng chạy trên máy này; chúng phải chạy trên GitHub Actions.

Được phép: `l3build save` (sinh .tlg), `check.py fast`, `check.py --generate`, git, curl.
Bị chặn: `l3build check`, `l3build doc`, `oracle.py`, `check.py full|perf`, `bench.py`.
Mã thoát 2 làm công cụ bị từ chối, thông báo ở stderr hiện cho Claude.
"""
import json
import re
import sys

START = r"(?:^|[;&|(]|\bdo\b|\bthen\b)\s*(?:timeout\s+\d+\s+)?"
PATTERNS = [
    START + r"l3build\s+(?:-\S+\s+(?:\S+\s+)?)*(?:check|doc)\b",
    START + r"(?:python3?\s+)\S*oracle\.py\b",
    START + r"(?:python3?\s+)\S*check\.py\s+(?:full|perf)\b",
    START + r"(?:python3?\s+)\S*bench\.py\b",
]
RULE = ("BLOCKED: tests and heavy measurements do not run on this PC. Commit, push and let "
        "GitHub Actions run them (workflow tc-library.yml). Locally only check.py fast and "
        "l3build save (to write a .tlg) are allowed.")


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
