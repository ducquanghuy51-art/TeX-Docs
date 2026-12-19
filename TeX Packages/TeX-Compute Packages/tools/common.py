"""Shared helpers for the QA tools of the *Compute packages."""
import argparse
import runpy
from pathlib import Path


def parser(description: str) -> argparse.ArgumentParser:
    ap = argparse.ArgumentParser(description=description, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--package", type=Path, required=True, help="package root, e.g. FuncCompute")
    return ap


def config(root: Path) -> dict:
    """Settings of one package, read from <Pkg>/qa/config.py."""
    return runpy.run_path(str(root / "qa" / "config.py"))
