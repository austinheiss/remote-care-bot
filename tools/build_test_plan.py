#!/usr/bin/env python3
"""Compile the editable Test_Plan.tex without regenerating its content."""
from pathlib import Path
import os
import shutil
import subprocess

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "Test_Plan.tex"
BUILD = ROOT / "tmp" / "test-plan-build"


def main():
    BUILD.mkdir(parents=True, exist_ok=True)
    tectonic = os.environ.get("TEST_PLAN_TECTONIC_BIN") or shutil.which("tectonic")
    if tectonic:
        env = os.environ.copy()
        env.setdefault("TECTONIC_CACHE_DIR", str(BUILD / "cache"))
        command = [tectonic, "--keep-logs", "--outdir", str(BUILD)]
        if os.environ.get("TEST_PLAN_TEX_ONLY_CACHED") == "1":
            command.append("--only-cached")
        subprocess.run(command + [str(SOURCE)], cwd=ROOT, env=env, check=True)
    else:
        xelatex = shutil.which("xelatex")
        if not xelatex:
            raise SystemExit("Install Tectonic or XeLaTeX and Times New Roman first.")
        command = [xelatex, "-interaction=nonstopmode", "-halt-on-error",
                   "-output-directory=" + str(BUILD), str(SOURCE)]
        for _ in range(2):
            subprocess.run(command, cwd=ROOT, check=True)
    shutil.copy2(BUILD / "Test_Plan.pdf", ROOT / "Test_Plan.pdf")
    print(ROOT / "Test_Plan.pdf")


if __name__ == "__main__":
    main()
