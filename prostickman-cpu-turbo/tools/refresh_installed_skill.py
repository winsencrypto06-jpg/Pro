"""Validate the private skill in place. Never rewrite the pinned kit."""
import subprocess
import sys
from pathlib import Path

if __name__ == "__main__":
    entry = Path(__file__).resolve().parents[1] / "prostickman.py"
    sys.exit(subprocess.call([sys.executable, "-B", str(entry), "verify"]))
