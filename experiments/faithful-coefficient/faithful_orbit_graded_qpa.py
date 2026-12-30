"""Orbit-graded faithful identity: tau-orbit content of both faithful strata.

For each algebra: enumerate the FULL faithful strata [K_Q, ind] in L_Q and
[K_S, ind] in L_S natively on ONE module list (Q by trace closure, S by
joint-kernel reject closure), compute for every faithful closed set C its
tau-orbit content vector gamma(C) = (|C meet O|)_O over the tau-orbits O of
ind A, and compare the two multisets of content vectors:

  level 0:   gamma(K_Q) = gamma(K_S)?          (orbit-graded Ringel)
  per rank:  {gamma(C) : |C| = s}_Q = ..._S?   (first breaking rank if any)
  full:      {gamma(C)}_Q = {gamma(C)}_S?      (orbit-graded faithful identity)
  profile:   coefficient lists (plain faithful identity F_Q = F_S per algebra)

Conventions: right modules over GF(2); quotient closure = quotients of direct
sums via trace spans (canonical test); S-side dually via rejects; a closed set
is faithful iff it contains the corresponding core (faithful normal form,
ledger row 1). Orbits and both strata live on the same QPA module list, so no
cross-list identification enters. Cross-checks asserted: |K_Q| = |K_S|
(Ringel); the size-(m+1) stratum count equals the independently computed
kill-free outsider count on both sides (consistency with the level-1
certificates).

Run (repo root):
    bash tools/uv-run python experiments/faithful-coefficient/faithful_orbit_graded_qpa.py \
        --cases ... --out-json data/faithful-coefficient/faithful_orbit_graded.json \
        --out-md results/faithful-coefficient/faithful_orbit_graded.md
Merge partial runs: --merge <json...> with --out-json/--out-md.
"""
from __future__ import annotations

import argparse
import json
import sys
import time
from collections import Counter, defaultdict
from datetime import datetime
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from subcat.faithful_oracle import FL1_CASES, oracle_program, parse_oracle, tau_orbits
from subcat.nonsb_op_test import add_to_packed_basis, iter_bits, pack_row, packed_basis
from subcat.qpa_pipeline_lib import run_gap_program

REPO_ROOT = Path(__file__).resolve().parents[2]


def rank_packed(rows) -> int:
    return len(packed_basis(list(rows)))


class StratumMachine:
    def __init__(self, parsed: dict):
        self.o = parsed
        self.n = len(parsed["dimensions"])
        self.dims = parsed["dimensions"]
        self.packed = {
            key: [pack_row(r) for r in rows]
            for key, rows in parsed["images"].items()
        }
        # Q-side: trace spans per (source, target)
        self.q_by_source: dict[int, list[tuple[int, list[int]]]] = defaultdict(list)
        for (source, target), rows in self.packed.items():
            if rows:
                self.q_by_source[source].append((target, rows))
        # S-side: per target y, per source-of-maps z: packed stacked block rows
        # (one row per basis vector of y) with a fixed per-(y,z) column offset.
        self.s_blocks: dict[int, list[tuple[int, list[int]]]] = {}
        for y in range(self.n):
            dim_y = self.dims[y]
            blocks = []
            offset = 0
            for z in range(self.n):
                data = self.packed.get((y, z), [])
                if not data:
                    continue
                if len(data) % dim_y:
                    raise AssertionError("IMG row count not divisible by dim")
                hom_count = len(data) // dim_y
                rows = [0] * dim_y
                for h in range(hom_count):
                    for r in range(dim_y):
                        rows[r] |= data[h * dim_y + r] << (
                            offset + h * self.dims[z]
                        )
                blocks.append((z, rows))
                offset += hom_count * self.dims[z]
            self.s_blocks[y] = blocks

    def q_close(self, seed: int) -> int:
        closed = seed
        bases: list[list[int]] = [[] for _ in range(self.n)]

        def add_source(source: int) -> None:
            for target, rows in self.q_by_source.get(source, []):
                if len(bases[target]) == self.dims[target]:
                    continue
                for row in rows:
                    add_to_packed_basis(bases[target], row)
                    if len(bases[target]) == self.dims[target]:
                        break

        for source in iter_bits(seed):
            add_source(source)
        changed = True
        while changed:
            changed = False
            for target in range(self.n):
                bit = 1 << target
                if not closed & bit and len(bases[target]) == self.dims[target]:
                    closed |= bit
                    add_source(target)
                    changed = True
        return closed

    def s_close(self, seed: int) -> int:
        closed = seed
        changed = True
        while changed:
            changed = False
            for y in range(self.n):
                bit = 1 << y
                if closed & bit:
                    continue
                rows = [0] * self.dims[y]
                for z, block in self.s_blocks[y]:
                    if closed & (1 << z):
                        for r in range(self.dims[y]):
                            rows[r] |= block[r]
                if rank_packed(rows) == self.dims[y]:
                    closed |= bit
                    changed = True
        return closed

    def stratum(self, close, core_mask: int) -> list[int]:
        found = {core_mask}
        frontier = [core_mask]
        while frontier:
            current = frontier.pop()
            for x in range(self.n):
                bit = 1 << x
                if current & bit:
                    continue
                nxt = close(current | bit)
                if nxt not in found:
                    found.add(nxt)
                    frontier.append(nxt)
        return sorted(found)

    def q_kill_free_count(self, core_mask: int) -> int:
        inj = self.o["injectives"]
        outsiders = [y for y in range(self.n) if not core_mask & (1 << y)]
        tr_core = {}
        for y in outsiders:
            rows = []
            for i in inj:
                rows.extend(self.packed.get((i, y), []))
            tr_core[y] = packed_basis(rows)
        count = 0
        for x in outsiders:
            kills = False
            for y in outsiders:
                if y == x:
                    continue
                rows = list(tr_core[y]) + self.packed.get((x, y), [])
                if rank_packed(rows) == self.dims[y]:
                    kills = True
                    break
            if not kills:
                count += 1
        return count

    def s_kill_free_count(self, core_mask: int) -> int:
        proj = set(self.o["projectives"])
        outsiders = [y for y in range(self.n) if not core_mask & (1 << y)]

        def joint_rank(y: int, extra: int | None) -> int:
            rows = [0] * self.dims[y]
            for z, block in self.s_blocks[y]:
                if z in proj or z == extra:
                    for r in range(self.dims[y]):
                        rows[r] |= block[r]
            return rank_packed(rows)

        count = 0
        for x in outsiders:
            kills = False
            for y in outsiders:
                if y == x:
                    continue
                if joint_rank(y, x) == self.dims[y]:
                    kills = True
                    break
            if not kills:
                count += 1
        return count


def run_case(name: str, config: dict, timeout: int) -> dict:
    t0 = time.perf_counter()
    status, output = run_gap_program(oracle_program(config), timeout)
    parsed = parse_oracle(output)
    machine = StratumMachine(parsed)
    n = machine.n
    orbits = tau_orbits(parsed)
    orbit_of = {}
    for k, orbit in enumerate(orbits):
        for z in orbit:
            orbit_of[z] = k

    inj_mask = sum(1 << i for i in parsed["injectives"])
    proj_mask = sum(1 << p for p in parsed["projectives"])
    core_q = machine.q_close(inj_mask)
    core_s = machine.s_close(proj_mask)
    if core_q.bit_count() != core_s.bit_count():
        raise AssertionError(f"{name}: Ringel core sizes differ")
    m = core_q.bit_count()

    stratum_q = machine.stratum(machine.q_close, core_q)
    stratum_s = machine.stratum(machine.s_close, core_s)

    def gamma(mask: int) -> tuple[int, ...]:
        content = [0] * len(orbits)
        for z in iter_bits(mask):
            content[orbit_of[z]] += 1
        return tuple(content)

    def grade(stratum: list[int]) -> Counter:
        return Counter(gamma(mask) for mask in stratum)

    graded_q, graded_s = grade(stratum_q), grade(stratum_s)
    profile_q = Counter(mask.bit_count() for mask in stratum_q)
    profile_s = Counter(mask.bit_count() for mask in stratum_s)

    # cross-check level-1 coefficients against the direct kill-free counts
    f1_q = machine.q_kill_free_count(core_q)
    f1_s = machine.s_kill_free_count(core_s)
    if profile_q.get(m + 1, 0) != f1_q or profile_s.get(m + 1, 0) != f1_s:
        raise AssertionError(f"{name}: stratum level-1 != trace-test level-1")

    per_rank = {}
    max_size = max(max(profile_q, default=0), max(profile_s, default=0))
    for s in range(m, max_size + 1):
        mq = Counter(g for g, c in graded_q.items() for _ in range(c) if sum(g) == s)
        ms = Counter(g for g, c in graded_s.items() for _ in range(c) if sum(g) == s)
        per_rank[s] = mq == ms
    breaking = sorted(s for s, ok in per_rank.items() if not ok)

    result = {
        "case": name,
        "module_count": n,
        "core_size": m,
        "orbits": [[z + 1 for z in orbit] for orbit in orbits],
        "core_q_gamma": list(gamma(core_q)),
        "core_s_gamma": list(gamma(core_s)),
        "level0_orbit_match": gamma(core_q) == gamma(core_s),
        "stratum_sizes": [len(stratum_q), len(stratum_s)],
        "profile_q": [profile_q.get(s, 0) for s in range(n + 1)],
        "profile_s": [profile_s.get(s, 0) for s in range(n + 1)],
        "profile_match": profile_q == profile_s,
        "f1": [f1_q, f1_s],
        "full_orbit_match": graded_q == graded_s,
        "per_rank_match": {str(s): ok for s, ok in per_rank.items()},
        "breaking_ranks": breaking,
        "graded_q": sorted(
            [list(g), c] for g, c in graded_q.items()
        ),
        "graded_s": sorted(
            [list(g), c] for g, c in graded_s.items()
        ),
        "seconds": round(time.perf_counter() - t0, 2),
    }
    return result


def render_md(payload: dict) -> str:
    lines = [
        "# Orbit-graded faithful identity: tau-orbit content of both faithful strata",
        "",
        "Script: `experiments/faithful-coefficient/faithful_orbit_graded_qpa.py`",
        f"Date: {payload['created_at']}",
        "Field: GF(2). Right modules; Q-side trace closure, S-side reject closure,",
        "both strata and the tau-orbits on ONE module list per algebra (no cross-",
        "list identification). gamma(C) = per-orbit element counts of a faithful",
        "closed set C. Scope: exactly the listed algebras.",
        f"Command: `{payload['command']}`",
        "",
        "| case | n | m | strata Q/S | F_Q=F_S | level0 gamma | full gamma | breaking ranks |",
        "|---|---|---|---|---|---|---|---|",
    ]
    for r in payload["rows"]:
        lines.append(
            f"| {r['case']} | {r['module_count']} | {r['core_size']} "
            f"| {r['stratum_sizes'][0]}/{r['stratum_sizes'][1]} "
            f"| {'yes' if r['profile_match'] else '*** NO ***'} "
            f"| {'yes' if r['level0_orbit_match'] else '*** NO ***'} "
            f"| {'yes' if r['full_orbit_match'] else '*** NO ***'} "
            f"| {r['breaking_ranks'] if r['breaking_ranks'] else '-'} |"
        )
    lines += [
        "",
        "level0 gamma = orbit content of the minimal faithful cores agrees;",
        "full gamma = multisets of orbit-content vectors of the two strata agree",
        "(the orbit-graded faithful identity). Full per-vector data in the JSON.",
        "",
    ]
    return "\n".join(lines)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--cases", nargs="*", choices=sorted(FL1_CASES), default=None)
    parser.add_argument("--timeout", type=int, default=580)
    parser.add_argument("--out-json", type=Path, required=True)
    parser.add_argument("--out-md", type=Path, default=None)
    parser.add_argument("--merge", nargs="*", type=Path, default=None)
    args = parser.parse_args()

    if args.merge:
        rows, commands = [], []
        for path in args.merge:
            part = json.loads(path.read_text(encoding="utf-8"))
            rows.extend(part["rows"])
            commands.append(part["command"])
        order = list(FL1_CASES)
        rows.sort(key=lambda r: order.index(r["case"]))
        command = " && ".join(commands)
    else:
        names = args.cases if args.cases else list(FL1_CASES)
        command = "bash tools/uv-run python " + " ".join(sys.argv)
        rows = []
        for name in names:
            row = run_case(name, FL1_CASES[name], args.timeout)
            rows.append(row)
            print(
                name,
                f"n={row['module_count']} m={row['core_size']}",
                f"strata={row['stratum_sizes'][0]}/{row['stratum_sizes'][1]}",
                f"profile={'ok' if row['profile_match'] else 'FAIL'}",
                f"level0={'ok' if row['level0_orbit_match'] else 'FAIL'}",
                f"full={'ok' if row['full_orbit_match'] else 'FAIL'}",
                f"break={row['breaking_ranks']}",
                f"{row['seconds']}s",
                flush=True,
            )

    payload = {
        "created_at": datetime.now().astimezone().isoformat(timespec="seconds"),
        "field": "GF(2)",
        "statement": (
            "Tau-orbit content multisets of the faithful strata on both sides "
            "of each algebra, all ranks."
        ),
        "command": command,
        "summary": {
            "cases": len(rows),
            "level0_failures": sum(not r["level0_orbit_match"] for r in rows),
            "full_failures": sum(not r["full_orbit_match"] for r in rows),
            "profile_failures": sum(not r["profile_match"] for r in rows),
        },
        "rows": rows,
    }
    args.out_json.parent.mkdir(parents=True, exist_ok=True)
    args.out_json.write_text(json.dumps(payload, indent=2), encoding="utf-8")
    print(f"WROTE {args.out_json}")
    if args.out_md:
        args.out_md.parent.mkdir(parents=True, exist_ok=True)
        args.out_md.write_text(render_md(payload), encoding="utf-8")
        print(f"WROTE {args.out_md}")


if __name__ == "__main__":
    main()
