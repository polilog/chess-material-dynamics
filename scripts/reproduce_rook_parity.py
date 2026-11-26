#!/usr/bin/env python3
"""Regenerate the rook-only tables and verify their bounded-mate certificate."""

import argparse
import os
from pathlib import Path
import shutil
import subprocess

from reproduce_queen_boundary import HEADERS, replace_unique_line


ROOT = Path(__file__).resolve().parents[1]


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--work", type=Path, default=ROOT / "work" / "rook_parity")
    parser.add_argument("--cxx", default=os.environ.get("CXX", "c++"))
    args = parser.parse_args()
    work = args.work.resolve()
    work.mkdir(parents=True, exist_ok=True)

    solve = (ROOT / "src" / "four" / "solve.cpp").read_text()
    solve = solve.replace("#include <bits/stdc++.h>", HEADERS, 1)
    setup = next(line for line in solve.splitlines() if line.startswith("void setup(){"))
    prefix, sep, _ = setup.partition("add(0,0,0);")
    if not sep:
        raise ValueError("The table setup function changed")
    solve = replace_unique_line(
        solve, "void setup(){", prefix + "add(0,0,0);add(R,0,0);add(R,R,0);}"
    )
    solve = replace_unique_line(
        solve, "int main(){",
        "int main(){init();setup();for(int id=0;id<(int)ts.size();++id)solve(id);return 0;}",
    )
    (work / "solve.cpp").write_text(solve)

    strict = (ROOT / "src" / "four" / "strict.cpp").read_text()
    strict = replace_unique_line(
        strict, "void dist_main(){",
        "void dist_main(){init();setup();load();ds.resize(ts.size());"
        "for(int id=0;id<(int)ts.size();++id)calc(id);}",
    )
    (work / "strict.cpp").write_text(strict)
    shutil.copyfile(ROOT / "src" / "verify" / "check_rook_parity.cpp",
                    work / "check_rook_parity.cpp")

    for binary in ("solve", "strict", "check_rook_parity"):
        subprocess.run(
            [args.cxx, "-O3", "-std=c++17", "-pthread", f"{binary}.cpp", "-o", binary],
            cwd=work, check=True,
        )
        subprocess.run([str(work / binary)], cwd=work, check=True)


if __name__ == "__main__":
    main()
