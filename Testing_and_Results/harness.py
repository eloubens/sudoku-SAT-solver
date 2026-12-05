#!/usr/bin/env python3
"""
Test harness: runs  sud2sat -> minisat -> sat2sud  on many puzzles, for both
the minimal (sud2sat/sat2sud) and extended (sud2sat1/sat2sud1) encodings,
and prints average / worst-case minisat statistics.

Usage:
  python3 harness.py euler path/to/p096_sudoku.txt path/to/20941189
  python3 harness.py top95  path/to/top95.txt       path/to/20941189

Needs `minisat` on your PATH (or set MINISAT=/path/to/minisat).
Writes one CSV per encoding: results_<mode>_<minimal|extended>.csv
"""
import csv
import os
import re
import statistics
import subprocess
import sys
import tempfile
import time

MINISAT = os.environ.get("MINISAT", "minisat")

# minisat stat lines we care about (name as printed by minisat)
STAT_KEYS = ["restarts", "conflicts", "decisions", "propagations",
             "conflict literals", "Memory used", "CPU time"]


# ---------- loading puzzles ----------

def load_euler(path):
    """projecteuler p096: 'Grid 01' header, then 9 lines of 9 digits."""
    puzzles, rows = [], []
    for line in open(path):
        line = line.strip()
        if line.startswith("Grid"):
            if rows:
                puzzles.append("".join(rows))
            rows = []
        elif line:
            rows.append(line)
    if rows:
        puzzles.append("".join(rows))
    return [p for p in puzzles if len(p) == 81]


def load_top95(path):
    """top95: one 81-character puzzle per line ('.' = empty)."""
    puzzles = []
    for line in open(path):
        parts = line.split()
        if parts and len(parts[0]) == 81:
            puzzles.append(parts[0])
    return puzzles


# ---------- running things ----------

def run(cmd, stdin_text=None):
    # no check=True: minisat exits with 10 (SAT) / 20 (UNSAT), not 0
    return subprocess.run(cmd, input=stdin_text, capture_output=True, text=True)


def parse_stats(text):
    """Turn minisat's 'name : number' lines into a dict of floats."""
    stats = {}
    for line in text.splitlines():
        m = re.match(r"^\s*([A-Za-z][A-Za-z ]*?)\s*:\s*([\d.]+)", line)
        if m and m.group(1) in STAT_KEYS:
            stats[m.group(1)] = float(m.group(2))
    return stats


def is_valid_solution(text, puzzle):
    """Check the 9x9 grid is a valid sudoku AND matches the given digits."""
    rows = [r.replace(" ", "") for r in text.splitlines() if r.strip()]
    if len(rows) != 9 or any(len(r) != 9 for r in rows):
        return False
    try:
        g = [[int(c) for c in r] for r in rows]
    except ValueError:
        return False
    full = set(range(1, 10))
    for i in range(9):
        if set(g[i]) != full or {g[r][i] for r in range(9)} != full:
            return False
    for br in range(0, 9, 3):
        for bc in range(0, 9, 3):
            if {g[br + i][bc + j] for i in range(3) for j in range(3)} != full:
                return False
    for k, ch in enumerate(puzzle):
        if ch in "123456789" and g[k // 9][k % 9] != int(ch):
            return False
    return True


def solve_one(puzzle, bindir, suffix, tmp):
    row = {}

    t0 = time.perf_counter()
    enc = run([os.path.join(bindir, "sud2sat" + suffix)], puzzle)
    row["encode time (s)"] = time.perf_counter() - t0
    cnf = enc.stdout
    header = next((l for l in cnf.splitlines() if l.startswith("p cnf")), None)
    row["clauses"] = int(header.split()[3]) if header else 0

    cnf_path = os.path.join(tmp, "puzzle.cnf")
    out_path = os.path.join(tmp, "assign.txt")
    with open(cnf_path, "w") as f:
        f.write(cnf)
    if os.path.exists(out_path):
        os.remove(out_path)
    ms = run([MINISAT, cnf_path, out_path])
    row.update(parse_stats(ms.stdout))

    assign = open(out_path).read() if os.path.exists(out_path) else ""
    dec = run([os.path.join(bindir, "sat2sud" + suffix)], assign)
    row["ok"] = is_valid_solution(dec.stdout, puzzle)
    return row


# ---------- reporting ----------

def summarize(rows, label):
    ok = sum(r["ok"] for r in rows)
    print(f"\n=== {label}: {len(rows)} puzzles, {ok} solved+valid, "
          f"{len(rows) - ok} failed ===")
    print(f"{'statistic':<20}{'average':>14}{'worst (max)':>14}")
    for key in ["clauses", "encode time (s)"] + STAT_KEYS:
        vals = [r[key] for r in rows if key in r]
        if vals:
            print(f"{key:<20}{statistics.mean(vals):>14.4g}{max(vals):>14.4g}")


def save_csv(rows, path):
    keys = ["ok", "clauses", "encode time (s)"] + STAT_KEYS
    with open(path, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=keys, extrasaction="ignore")
        w.writeheader()
        w.writerows(rows)


def main():
    if len(sys.argv) != 4 or sys.argv[1] not in ("euler", "top95"):
        sys.exit(__doc__)
    mode, puzzle_file, bindir = sys.argv[1], sys.argv[2], os.path.abspath(sys.argv[3])
    puzzles = load_euler(puzzle_file) if mode == "euler" else load_top95(puzzle_file)
    print(f"loaded {len(puzzles)} puzzles from {puzzle_file}")

    for suffix, name in (("", "minimal"), ("1", "extended")):
        rows = []
        with tempfile.TemporaryDirectory() as tmp:
            for i, p in enumerate(puzzles, 1):
                rows.append(solve_one(p, bindir, suffix, tmp))
                if i % 10 == 0:
                    print(f"  {name}: {i}/{len(puzzles)}", file=sys.stderr)
        summarize(rows, f"{mode} / {name} encoding")
        save_csv(rows, f"results_{mode}_{name}.csv")


if __name__ == "__main__":
    main()