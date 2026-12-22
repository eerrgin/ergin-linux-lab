#!/usr/bin/env python3
"""Create a small, read-only Linux environment report without personal identifiers."""
from __future__ import annotations

import argparse
import json
import platform
import shutil
from pathlib import Path
from typing import Any


def parse_os_release_text(text: str) -> dict[str, str]:
    """Parse the simple KEY=VALUE fields used by /etc/os-release."""
    values: dict[str, str] = {}
    for raw_line in text.splitlines():
        line = raw_line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key, value = line.split("=", 1)
        value = value.strip()
        if len(value) >= 2 and value[0] == value[-1] and value[0] in {"'", '"'}:
            value = value[1:-1]
        values[key.strip()] = value
    return values


def read_os_release(path: Path = Path("/etc/os-release")) -> dict[str, str]:
    try:
        return parse_os_release_text(path.read_text(encoding="utf-8"))
    except OSError:
        return {}


def build_report(target: Path = Path("/")) -> dict[str, Any]:
    """Collect non-secret platform and capacity details for target."""
    usage = shutil.disk_usage(target)
    release = read_os_release()
    return {
        "distribution": release.get("PRETTY_NAME", release.get("NAME", "unknown")),
        "kernel": platform.release(),
        "architecture": platform.machine(),
        "python": platform.python_version(),
        "cpu_logical_count": __import__("os").cpu_count(),
        "filesystem_path": str(target),
        "filesystem_bytes": {
            "total": usage.total,
            "used": usage.used,
            "free": usage.free,
        },
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--path", type=Path, default=Path("/"), help="filesystem path to inspect")
    parser.add_argument("--json", action="store_true", help="print machine-readable JSON")
    args = parser.parse_args()

    if not args.path.exists():
        parser.error(f"path does not exist: {args.path}")
    try:
        report = build_report(args.path)
    except OSError as exc:
        parser.exit(1, f"cannot inspect {args.path}: {exc}\n")

    if args.json:
        print(json.dumps(report, indent=2, sort_keys=True))
    else:
        print(f"Distribution : {report['distribution']}")
        print(f"Kernel       : {report['kernel']}")
        print(f"Architecture : {report['architecture']}")
        print(f"Logical CPUs : {report['cpu_logical_count']}")
        print(f"Filesystem   : {report['filesystem_path']}")
        print(f"Disk total   : {report['filesystem_bytes']['total']} bytes")
        print(f"Disk used    : {report['filesystem_bytes']['used']} bytes")
        print(f"Disk free    : {report['filesystem_bytes']['free']} bytes")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
