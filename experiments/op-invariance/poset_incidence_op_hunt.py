"""Designed weak-OP hunt: incidence algebras of small posets (new habitat).

Scope rationale (campaign 2026-07-12, relaunch of the OP/weak-OP terminal
target): every filed census is monomial / special biserial / Nakayama /
rad-square-zero / Brauer / tilted-D4 flavored.  Poset incidence algebras kP
are maximally commutative bound quiver algebras (all parallel paths equal)
and appear in no filed sweep.  A^op(kP) = k(P^op), so only non-self-dual
posets are informative; only one of each dual pair is run.  Posets whose
Hasse diagram is a forest give hereditary algebras (covered by the
hereditary weak-OP theorem), so only posets with a genuine parallel-path
pair are kept.  Rep-infinite cases are filtered by the engine's AR-knitting
cap and reported as capped, not as evidence.

Field: GF(2) (terminal scope permits a finite field).  Backend: QPA
AR-knitting via lib/python/subcat/nonsb_op_test.py, as in the other sweeps.

Usage (repo root):
    uv run python experiments/op-invariance/poset_incidence_op_hunt.py \
        --min-n 4 --max-n 6 \
        --out data/op-invariance/poset_incidence_op_hunt_v1.json
"""
from __future__ import annotations

import argparse
import json
import sys
from datetime import datetime
from itertools import combinations, permutations
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from nonsb_op_sweep import run_case  # noqa: E402

REPO_ROOT = Path(__file__).resolve().parents[2]


def transitive_relations(n: int):
    """All strict orders on 0..n-1 with i<j numerically when related.

    Every poset admits a linear extension, so each isomorphism class appears.
    Encoded as frozenset of pairs (i, j) meaning i < j in P.
    """
    pairs = [(i, j) for i in range(n) for j in range(i + 1, n)]
    out = []
    for bits in range(1 << len(pairs)):
        rel = {pairs[k] for k in range(len(pairs)) if bits >> k & 1}
        ok = True
        for (a, b) in rel:
            for (c, d) in rel:
                if b == c and (a, d) not in rel:
                    ok = False
                    break
            if not ok:
                break
        if ok:
            out.append(frozenset(rel))
    return out


def canonical(n: int, rel: frozenset) -> tuple:
    """Canonical form of a strict order under relabeling."""
    best = None
    for perm in permutations(range(n)):
        img = tuple(sorted((perm[a], perm[b]) for (a, b) in rel))
        if best is None or img < best:
            best = img
    return best


def dual(rel: frozenset) -> frozenset:
    return frozenset((b, a) for (a, b) in rel)


def covers(n: int, rel: frozenset) -> list[tuple[int, int]]:
    return [
        (a, b)
        for (a, b) in rel
        if not any((a, c) in rel and (c, b) in rel for c in range(n))
    ]


def connected(n: int, cov: list[tuple[int, int]]) -> bool:
    if n == 1:
        return True
    adj = {i: set() for i in range(n)}
    for a, b in cov:
        adj[a].add(b)
        adj[b].add(a)
    seen = {0}
    stack = [0]
    while stack:
        v = stack.pop()
        for w in adj[v]:
            if w not in seen:
                seen.add(w)
                stack.append(w)
    return len(seen) == n


def hasse_paths(n: int, cov: list[tuple[int, int]], src: int, tgt: int):
    """All directed cover-paths src -> tgt, as arrow index lists."""
    out_arrows = {i: [] for i in range(n)}
    for k, (a, b) in enumerate(cov):
        out_arrows[a].append((k, b))
    paths = []

    def walk(v, acc):
        if v == tgt:
            paths.append(list(acc))
            return
        for k, w in out_arrows[v]:
            acc.append(k)
            walk(w, acc)
            acc.pop()

    walk(src, [])
    return paths


def poset_cfg(n: int, rel: frozenset) -> tuple[dict, int]:
    """Bound-quiver config for the incidence algebra kP; returns (cfg, npairs)."""
    cov = covers(n, rel)
    vertices = [f"v{i}" for i in range(n)]
    arrows = [(f"a{k}", f"v{a}", f"v{b}") for k, (a, b) in enumerate(cov)]
    bi = []
    npairs = 0
    for a, b in rel:
        paths = hasse_paths(n, cov, a, b)
        if len(paths) > 1:
            npairs += len(paths) - 1
            base = [f"a{k}" for k in paths[0]]
            for other in paths[1:]:
                bi.append(([f"a{k}" for k in other], list(base)))
    cfg = {"vertices": vertices, "arrows": arrows, "mono": [], "bi": bi}
    return cfg, npairs


def width(n: int, rel: frozenset) -> int:
    """Largest antichain (brute force; n <= 7)."""
    best = 1
    for r in range(2, n + 1):
        for sub in combinations(range(n), r):
            if all((a, b) not in rel and (b, a) not in rel
                   for a, b in combinations(sub, 2)):
                best = max(best, r)
                break
    return best


def generate_cases(min_n: int, max_n: int, max_width: int | None = None):
    cases = []
    for n in range(min_n, max_n + 1):
        seen = set()
        for rel in transitive_relations(n):
            can = canonical(n, rel)
            if can in seen:
                continue
            can_dual = canonical(n, dual(rel))
            seen.add(can)
            if can_dual == can:
                continue  # self-dual: OP holds trivially (A iso A^op)
            if can_dual in seen:
                continue  # dual partner already scheduled
            cov = covers(n, rel)
            if not connected(n, cov):
                continue
            cfg, npairs = poset_cfg(n, rel)
            if npairs == 0:
                continue  # hereditary tree algebra: covered
            if max_width is not None and width(n, rel) > max_width:
                continue  # heuristic rep-finiteness prefilter (scope caveat!)
            name = f"poset_n{n}_" + "_".join(f"{a}{b}" for (a, b) in sorted(rel))
            cases.append((name, cfg, sorted(rel)))
    return cases


def summarize(json_path: Path, md_path: Path) -> None:
    from itertools import permutations as _perms

    payload = json.loads(json_path.read_text())
    rows = payload["rows"]
    done = [r for r in rows if r["status"] == "done"]
    capped = [r for r in rows if r["status"] != "done" and "CAP" in r.get("error", "")]
    timed_out = [r for r in rows if r["status"] != "done" and "CAP" not in r.get("error", "")]
    mism = [r for r in done if not (r["op_ok"] and r["dual_ok"])]
    lines = [
        "# Poset incidence weak/graded OP hunt",
        "",
        f"Date: {payload['created_at']}",
        "",
        "Script: `experiments/op-invariance/poset_incidence_op_hunt.py`; exact",
        "command in the JSON scope field. Backend: QPA AR-knitting over GF(2)",
        "via `lib/python/subcat/nonsb_op_test.py` + the Rust profiler.",
        f"Data: `{json_path.as_posix().split('/')[-1]}` (paired).",
        "",
        f"Scope: {payload['scope']}. Convention: right modules; A^op(kP) = k(P^op),",
        "so self-dual posets are excluded (OP trivial) and one poset per dual",
        "pair is run. Posets with forest Hasse diagrams are excluded (hereditary,",
        "covered by the weak-OP hereditary theorem). Cases whose AR knitting hits",
        "the 60-module cap are reported as capped (likely representation-infinite,",
        "NOT certified) and carry no evidence weight.",
        "",
        f"- cases run: {len(rows)}",
        f"- completed (rep-finite, exact triple profile check): {len(done)}",
        f"- knitting-cap skips (likely representation-infinite, NOT certified): {len(capped)}",
        f"- GAP timeouts (undecided — possibly rep-finite but heavy): {len(timed_out)}"
        + (" [" + ", ".join(r["case"] for r in timed_out) + "]" if timed_out else ""),
        f"- graded OP mismatches: {len(mism)}",
        "",
        "| case | n_indec | states/side | op_ok | dual_ok | Aut(P) |",
        "|---|---|---|---|---|---|",
    ]
    for r in done:
        rel = {tuple(p) for p in r["poset_relations"]}
        n_elems = len(r["vertices"])
        auts = sum(
            1
            for perm in _perms(range(n_elems))
            if {(perm[a], perm[b]) for (a, b) in rel} == rel
        )
        lines.append(
            f"| {r['case']} | {r['n_indec']} | {r['profile_sum']} | "
            f"{r['op_ok']} | {r['dual_ok']} | {auts} |"
        )
    lines += [
        "",
        "Completed cases with |Aut(P)| > 1 are candidates for a future",
        "folded/Galois-form probe (GF(4)/GF(2) descent on the incidence algebra).",
    ]
    md_path.parent.mkdir(parents=True, exist_ok=True)
    md_path.write_text("\n".join(lines) + "\n")
    print("WROTE", md_path)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--min-n", type=int, default=4)
    parser.add_argument("--max-n", type=int, default=6)
    parser.add_argument("--max-width", type=int, default=None,
                        help="heuristic rep-finiteness prefilter; skipped posets are OUT OF SCOPE, not evidence")
    parser.add_argument("--timeout", type=int, default=580)
    parser.add_argument("--out", default=None)
    parser.add_argument("--summarize-only", default=None,
                        help="path to an existing hunt JSON; writes the paired results markdown and exits")
    parser.add_argument("--resume", action="store_true",
                        help="skip cases already present in the output JSON")
    args = parser.parse_args()

    if args.summarize_only:
        src = Path(args.summarize_only)
        md = REPO_ROOT / "results" / "op-invariance" / (src.stem + ".md")
        summarize(src, md)
        return

    cases = generate_cases(args.min_n, args.max_n, args.max_width)
    print(f"{len(cases)} non-self-dual connected non-hereditary poset cases", flush=True)

    out = Path(args.out) if args.out else REPO_ROOT / "data" / "op-invariance" / (
        "poset_incidence_op_hunt_" + datetime.now().strftime("%Y-%m-%d-%H%M%S") + ".json"
    )
    out.parent.mkdir(parents=True, exist_ok=True)

    rows = []
    if args.resume and out.exists():
        rows = json.loads(out.read_text())["rows"]
        seen = {r["case"] for r in rows}
        cases = [(name, cfg, rel) for (name, cfg, rel) in cases if name not in seen]
        print(f"resume: {len(rows)} recorded, {len(cases)} remaining", flush=True)

    for name, cfg, rel in cases:
        row = run_case(name, cfg, args.timeout)
        row["poset_relations"] = [list(p) for p in rel]
        rows.append(row)
        print(
            name,
            row["status"],
            "n_indec=" + str(row.get("n_indec")),
            "op=" + str(row.get("op_ok")),
            "dual=" + str(row.get("dual_ok")),
            flush=True,
        )
        payload = {
            "created_at": datetime.now().isoformat(timespec="seconds"),
            "field": "GF(2)",
            "backend": "QPA AR-knitting via lib/python/subcat/nonsb_op_test.py",
            "scope": (
                f"connected non-self-dual poset incidence algebras, "
                f"{args.min_n} <= |P| <= {args.max_n}, one per dual pair, non-hereditary only"
                + (f", width <= {args.max_width} prefilter (wider posets out of scope)"
                   if args.max_width is not None else "")
            ),
            "rows": rows,
        }
        out.write_text(json.dumps(payload, indent=1))
    print("WROTE", out, flush=True)

    bad = [r for r in rows if r.get("status") == "done" and not (r["op_ok"] and r["dual_ok"])]
    print("MISMATCHES:", len(bad), flush=True)
    for r in bad:
        print("  COUNTEREXAMPLE CANDIDATE:", r["case"], flush=True)


if __name__ == "__main__":
    main()
