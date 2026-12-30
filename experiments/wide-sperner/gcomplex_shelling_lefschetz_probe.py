import json
import os
import random
import re
import subprocess
import sys
import urllib.request
from itertools import combinations, combinations_with_replacement
from pathlib import Path

import sympy as sp


BASE = "http://127.0.0.1:8080/api"
CASE = os.environ.get("SHELLING_CASE", "a4")
CID = "codex-shelling-a4" if CASE == "a4" else "codex-shelling-outfork"
ROOT = Path(__file__).resolve().parents[2]
DATA_OUT = ROOT / "data/wide-sperner/gcomplex_shelling_lefschetz_v1.json"
RESULT_OUT = ROOT / "results/wide-sperner/gcomplex_shelling_lefschetz_v1.md"
CONVENTIONS = (
    "Delta(A) is the support-tau-tilting g-complex; facets are ordered by a "
    "linear extension of tors(A); restriction monomials are indexed by the "
    "corresponding wide subcategories and graded by semibrick cardinality. "
    "The face ring is reduced by the displayed l.s.o.p.; order-compatible "
    "means multiplication has zero coefficient unless W is included in W'."
)


if CASE == "all":
    modes = [
        ("a4_natural", {"SHELLING_CASE": "a4"}),
        ("outfork_natural", {"SHELLING_CASE": "outfork"}),
        ("outfork_generic_seed1", {"SHELLING_CASE": "outfork", "LSOP_SEED": "1"}),
    ]
    runs = {}
    for name, update in modes:
        env = os.environ.copy()
        env.update(update)
        if "LSOP_SEED" not in update:
            env.pop("LSOP_SEED", None)
        proc = subprocess.run(
            [sys.executable, str(Path(__file__).resolve())],
            cwd=ROOT,
            env=env,
            text=True,
            capture_output=True,
            check=False,
        )
        if proc.returncode:
            raise RuntimeError(f"{name} failed: {proc.stderr}\n{proc.stdout}")
        runs[name] = {"stdout": proc.stdout, "stderr": proc.stderr}

    a3_matrix = [
        [1, 0, 1, 0, 0, 0],
        [0, 1, 0, 1, 0, 0],
        [0, 0, 1, 0, 1, 0],
        [0, 1, 0, 0, 0, 1],
        [0, 0, 1, 0, 0, 1],
        [0, 0, 0, 0, 1, 1],
    ]
    assert sp.Matrix(a3_matrix).det() == 2
    record = {
        "schema": "gcomplex_shelling_lefschetz_v1",
        "date": "2026-07-11",
        "agent": "codex",
        "conventions": CONVENTIONS,
        "commands": [
            "SHELLING_CASE=all bash tools/uv-run python "
            "experiments/wide-sperner/gcomplex_shelling_lefschetz_probe.py"
        ],
        "a3_exact_certificate": {
            "algebra": "k(1->2->3)",
            "rank1_order": ["1", "2", "3", "a", "b", "ab"],
            "rank2_order": ["{1,3}", "{1,2}", "{2,3}", "{2,ab}", "{3,a}", "{1,b}"],
            "multiplication_rank1_to_rank2": a3_matrix,
            "determinant": 2,
            "ell_cubed_top_coefficient": 6,
        },
        "runs": runs,
    }
    DATA_OUT.parent.mkdir(parents=True, exist_ok=True)
    RESULT_OUT.parent.mkdir(parents=True, exist_ok=True)
    DATA_OUT.write_text(json.dumps(record, indent=2, sort_keys=True) + "\n")

    selected = []
    keep = re.compile(
        r"^(counts|shelling/rank|restriction q-rays|g vectors|g determinant|"
        r"random lsop|quadratic nonfaces|degree[234] dims|M12 shape|M23 shape|"
        r"ell\^2|support system|support kernel|support-compatible|support full-rank|M34|ell\^4)"
    )
    for name, run in runs.items():
        selected.append(f"### {name}")
        selected.append("")
        selected.append("```")
        selected.extend(line for line in run["stdout"].splitlines() if keep.match(line))
        selected.append("```")
        selected.append("")
    RESULT_OUT.write_text("\n".join([
        "# g-complex shelling/Lefschetz first-contact certificates",
        "",
        f"Conventions: {CONVENTIONS}",
        "",
        "Exact verdict: the canonical construction is order-raising and strong "
        "Lefschetz in hereditary A3 and A4. It fails on the 32-wide out-fork: "
        "for the natural g-vector l.s.o.p. every supported class has singular "
        "middle Lefschetz map, while for the explicit seed-1 generic l.s.o.p. "
        "the forbidden-coefficient system has rank 8 and only the zero class.",
        "",
        "Reproduction:",
        "",
        "```bash",
        "SHELLING_CASE=all bash tools/uv-run python experiments/wide-sperner/gcomplex_shelling_lefschetz_probe.py",
        "```",
        "",
        *selected,
        "Full exact stdout and the A3 matrix are in "
        "`data/wide-sperner/gcomplex_shelling_lefschetz_v1.json`.",
        "",
    ]) + "\n")
    print(f"wrote {DATA_OUT.relative_to(ROOT)} and {RESULT_OUT.relative_to(ROOT)}")
    raise SystemExit


def get(path):
    with urllib.request.urlopen(f"{BASE}{path}?client_id={CID}", timeout=60) as r:
        return json.load(r)


def post(path, body):
    req = urllib.request.Request(
        f"{BASE}{path}?client_id={CID}",
        data=json.dumps(body).encode(),
        headers={"Content-Type": "application/json"},
    )
    with urllib.request.urlopen(req, timeout=60) as r:
        return json.load(r)


def configure_applet():
    if CASE == "a4":
        body = {
            "quiver": {
                "vertices": ["1", "2", "3", "4"],
                "arrows": [
                    {"label": "a", "from": "1", "to": "2"},
                    {"label": "b", "from": "2", "to": "3"},
                    {"label": "c", "from": "3", "to": "4"},
                ],
            },
            "monoRelations": [],
            "biRelations": [],
        }
    else:
        body = {
            "quiver": {
                "vertices": ["1", "2", "3", "4"],
                "arrows": [
                    {"label": "a", "from": "1", "to": "2"},
                    {"label": "b", "from": "2", "to": "3"},
                    {"label": "c", "from": "2", "to": "4"},
                ],
            },
            "monoRelations": [["a", "b"], ["a", "c"]],
            "biRelations": [],
        }
    req = urllib.request.Request(
        f"{BASE}/algebra?client_id={CID}",
        data=json.dumps(body).encode(),
        headers={"Content-Type": "application/json"},
    )
    with urllib.request.urlopen(req, timeout=60) as response:
        response.read()
    with urllib.request.urlopen(f"{BASE}/rf-algebra?client_id={CID}", timeout=60) as response:
        response.read()


configure_applet()


tors = [frozenset(map(str, x)) for x in get("/subcat/tors")]
stt = [frozenset(map(str, x)) for x in get("/module/s_tau_tilt")]
sbricks = [frozenset(map(str, x)) for x in get("/module/sbrick")]
wides = [frozenset(map(str, x)) for x in get("/subcat/wide")]
indecs = list(map(str, get("/indec/all")))
print("counts", len(indecs), len(tors), len(stt), len(sbricks), len(wides))

arrow_vertices = {"a": (1, 2), "b": (2, 3), "c": (3, 4)}
outfork_support = {
    "1": {1}, "2": {2}, "3": {3}, "4": {4},
    "a": {1, 2}, "b": {2, 3}, "c": {2, 4}, "!b*c": {2, 3, 4},
}


def interval(name):
    if name.isdigit():
        i = int(name)
        return i, i
    letters = name.split("*")
    return arrow_vertices[letters[0]][0], arrow_vertices[letters[-1]][1]


def support(modset):
    ans = set()
    for name in modset:
        if CASE == "a4":
            i, j = interval(name)
            ans.update(range(i, j + 1))
        else:
            ans.update(outfork_support[name])
    return ans


q = [f"q{i}" for i in range(1, 5)]


def min_container(classes, subset):
    hits = [x for x in classes if subset <= x]
    size = min(map(len, hits))
    ans = [x for x in hits if len(x) == size]
    assert len(ans) == 1, (subset, ans)
    return ans[0]


facet_by_tors = {}
for M in stt:
    T = min_container(tors, M)
    supp = support(M)
    facet = frozenset(M | {q[i - 1] for i in range(1, 5) if i not in supp})
    assert len(facet) == 4
    assert T not in facet_by_tors
    facet_by_tors[T] = facet
assert len(facet_by_tors) == len(tors)

wide_by_tors = {}
rank_by_tors = {}
semibrick_by_tors = {}
for S in sbricks:
    T = min_container(tors, S)
    W = min_container(wides, S)
    assert T not in wide_by_tors
    wide_by_tors[T] = W
    rank_by_tors[T] = len(S)
    semibrick_by_tors[T] = S
assert len(wide_by_tors) == len(tors)


def all_faces(facet):
    return {frozenset(c) for r in range(5) for c in combinations(facet, r)}


order = sorted(tors, key=lambda T: (len(T), tuple(sorted(T))))
old = set()
restrictions = {}
for pos, T in enumerate(order):
    F = facet_by_tors[T]
    R = frozenset(v for v in F if F - {v} in old)
    new = all_faces(F) - old
    pred = {face for face in all_faces(F) if R <= face}
    assert new == pred, (pos, T, F, R)
    assert len(R) == rank_by_tors[T], (T, R, semibrick_by_tors[T])
    restrictions[T] = R
    old.update(all_faces(F))
print("shelling/rank check PASS", {r: sum(len(R) == r for R in restrictions.values()) for r in range(5)})
print("restriction q-rays", [(sorted(T), sorted(R)) for T, R in restrictions.items() if any(v.startswith("q") for v in R)])

# For A4, g([i,j])=e_i-e_{j+1} (j<4), e_i (j=4).  For the
# out-fork, obtain each minimal projective presentation from the applet.
gvec = {}
if CASE == "a4":
    for name in indecs:
        i, j = interval(name)
        g = [0] * 4
        g[i - 1] = 1
        if j < 4:
            g[j] = -1
        gvec[name] = sp.Matrix(g)
else:
    for name in indecs:
        resolution = post("/calculator/1/resol/proj", {"first": [name], "second": 1})
        p0 = list(map(int, resolution[0]["first"]))
        p1 = list(map(int, resolution[0]["second"]))
        g = [p0.count(i) - p1.count(i) for i in range(1, 5)]
        gvec[name] = sp.Matrix(g)
for i, qi in enumerate(q):
    g = [0] * 4
    g[i] = -1
    gvec[qi] = sp.Matrix(g)
print("g vectors", {name: list(map(int, gvec[name])) for name in indecs})
print("g determinant set", sorted({abs(sp.Matrix.hstack(*(gvec[v] for v in F)).det()) for F in facet_by_tors.values()}))

# Eliminate q_i from theta_i=sum_v g_i(v)x_v. Work in ten module variables.
xs = sp.symbols(" ".join("x_" + name.replace("*", "_") for name in indecs))
x = dict(zip(indecs, xs))
facets = list(facet_by_tors.values())
qexpr = {}
lsop_seed = os.environ.get("LSOP_SEED")
if lsop_seed is None:
    for i, qi in enumerate(q):
        qexpr[qi] = sp.expand(sum(gvec[name][i] * x[name] for name in indecs))
else:
    rng = random.Random(int(lsop_seed))
    while True:
        coeff = [[rng.randint(-3, 3) for _ in indecs] for _ in range(4)]
        if any(all(coeff[i][j] == 0 for i in range(4)) for j in range(len(indecs))):
            continue
        trial = {q[i]: sp.expand(sum(coeff[i][j] * x[name]
                                     for j, name in enumerate(indecs)))
                 for i in range(4)}
        # theta_i=-q_i+trial_i.  Its coefficient columns on every facet
        # must be independent.
        dets = []
        for F in facets:
            cols = []
            for v in F:
                if v.startswith("q"):
                    col = [0] * 4
                    col[int(v[1:]) - 1] = -1
                else:
                    j = indecs.index(v)
                    col = [coeff[i][j] for i in range(4)]
                cols.append(sp.Matrix(col))
            dets.append(sp.Matrix.hstack(*cols).det())
        if all(d != 0 for d in dets):
            qexpr = trial
            print("random lsop seed/coeff/dets", lsop_seed, coeff, dets)
            break
symbol = {**x, **qexpr}
ideal2 = []
vertices = indecs + q
for u, v in combinations(vertices, 2):
    if not any({u, v} <= F for F in facets):
        ideal2.append(sp.expand(symbol[u] * symbol[v]))
print("quadratic nonfaces", len(ideal2))


def monomials(degree):
    ans = []
    for inds in combinations_with_replacement(range(len(xs)), degree):
        e = [0] * len(xs)
        for i in inds:
            e[i] += 1
        ans.append(tuple(e))
    return ans


def polyvec(poly, mons):
    P = sp.Poly(sp.expand(poly), *xs)
    return sp.Matrix([P.coeff_monomial(m) for m in mons])


def rmon(T):
    ans = sp.Integer(1)
    for v in restrictions[T]:
        ans *= symbol[v]
    return sp.expand(ans)


rank_T = {r: [T for T in order if rank_by_tors[T] == r] for r in range(5)}
mons2 = monomials(2)
H2 = sp.Matrix.hstack(*(polyvec(rmon(T), mons2) for T in rank_T[2]))
I2 = sp.Matrix.hstack(*(polyvec(f, mons2) for f in ideal2))
span = H2.row_join(I2)
print("degree2 dims", len(mons2), H2.rank(), I2.rank(), span.rank())
h2 = len(rank_T[2])
assert H2.rank() == h2 and span.rank() == len(mons2)


def coord2(poly):
    sol = sp.linsolve((span, polyvec(poly, mons2)))
    tup = next(iter(sol))
    # H-coordinates are unique even if ideal coefficients have parameters.
    ans = sp.Matrix(tup[:h2])
    assert not any(z.free_symbols for z in ans)
    return ans


ell = sum(xs, sp.Integer(0))
M12 = sp.Matrix.hstack(*(coord2(ell * rmon(T)) for T in rank_T[1]))
print("M12 shape/rank", M12.shape, M12.rank())
for r, T2 in enumerate(rank_T[2]):
    W2 = wide_by_tors[T2]
    for c, T1 in enumerate(rank_T[1]):
        W1 = wide_by_tors[T1]
        if not W1 <= W2 and M12[r, c] != 0:
            print("FORBIDDEN12", r, c, sorted(semibrick_by_tors[T1]), sorted(semibrick_by_tors[T2]), M12[r, c])

# Degree three: quotient dual = left nullspace of the degree-three ideal.
mons3 = monomials(3)
ideal3 = [sp.expand(f * xv) for f in ideal2 for xv in xs]
I3 = sp.Matrix.hstack(*(polyvec(f, mons3) for f in ideal3))
left3 = I3.T.nullspace()
print("degree3 dims", len(mons3), I3.rank(), len(left3))
h3 = len(rank_T[3])
assert len(left3) == h3
Q3 = sp.Matrix.vstack(*(v.T for v in left3))
H3 = sp.Matrix.hstack(*(polyvec(rmon(T), mons3) for T in rank_T[3]))
B3 = Q3 * H3
print("H3 quotient determinant", sp.factor(B3.det()))
B3inv = B3.inv()


def coord3(poly):
    return B3inv * Q3 * polyvec(poly, mons3)


M23 = sp.Matrix.hstack(*(coord3(ell * rmon(T)) for T in rank_T[2]))
print("M23 shape/rank", M23.shape, M23.rank())
for r, T3 in enumerate(rank_T[3]):
    W3 = wide_by_tors[T3]
    for c, T2 in enumerate(rank_T[2]):
        W2 = wide_by_tors[T2]
        if not W2 <= W3 and M23[r, c] != 0:
            print("FORBIDDEN23", r, c, sorted(semibrick_by_tors[T2]), sorted(semibrick_by_tors[T3]), M23[r, c])

M13 = M23 * M12
print("ell^2 A1->A3 determinant", sp.factor(M13.det()))

# Solve the complete linear support system for an arbitrary degree-one class
# ell_z=sum z_i x_i, with the l.s.o.p. and restriction basis fixed.
M12_by_var = [sp.Matrix.hstack(*(coord2(xv * rmon(T)) for T in rank_T[1])) for xv in xs]
M23_by_var = [sp.Matrix.hstack(*(coord3(xv * rmon(T)) for T in rank_T[2])) for xv in xs]
support_equations = []
support_labels = []
for r, T2 in enumerate(rank_T[2]):
    W2 = wide_by_tors[T2]
    for c, T1 in enumerate(rank_T[1]):
        if not wide_by_tors[T1] <= W2:
            support_equations.append([M[r, c] for M in M12_by_var])
            support_labels.append(("1->2", tuple(sorted(semibrick_by_tors[T1])),
                                   tuple(sorted(semibrick_by_tors[T2]))))
for r, T3 in enumerate(rank_T[3]):
    W3 = wide_by_tors[T3]
    for c, T2 in enumerate(rank_T[2]):
        if not wide_by_tors[T2] <= W3:
            support_equations.append([M[r, c] for M in M23_by_var])
            support_labels.append(("2->3", tuple(sorted(semibrick_by_tors[T2])),
                                   tuple(sorted(semibrick_by_tors[T3]))))
E = sp.Matrix(support_equations)
kernel = E.nullspace()
print("support system equations/rank/kernel", E.rows, E.rank(), len(kernel))
print("support kernel basis", [list(v) for v in kernel])
if E.rank() == len(xs):
    _, independent_rows = E.T.rref()
    independent_rows = independent_rows[:len(xs)]
    certificate = E[list(independent_rows), :]
    print("support full-rank row certificate indices", independent_rows)
    print("support full-rank row certificate labels", [support_labels[i] for i in independent_rows])
    print("support full-rank row certificate matrix", certificate)
    print("support full-rank row certificate determinant", sp.factor(certificate.det()))
params = sp.symbols("p0:" + str(len(kernel)))
zvec = sum((p * v for p, v in zip(params, kernel)), sp.zeros(len(xs), 1))
M12z = sum((zvec[i] * M12_by_var[i] for i in range(len(xs))), sp.zeros(len(rank_T[2]), len(rank_T[1])))
M23z = sum((zvec[i] * M23_by_var[i] for i in range(len(xs))), sp.zeros(len(rank_T[3]), len(rank_T[2])))
det_support = sp.factor((M23z * M12z).det())
print("support-compatible ell^2 determinant", det_support)

if lsop_seed is not None:
    raise SystemExit

# Top degree: one-dimensional quotient.  A single left-null vector of the
# degree-four ideal gives the coordinate functional.
mons4 = monomials(4)
mons2_expr = []
for exp in mons2:
    m = sp.Integer(1)
    for xv, e in zip(xs, exp):
        m *= xv**e
    mons2_expr.append(m)
ideal4 = [sp.expand(f * m) for f in ideal2 for m in mons2_expr]
I4 = sp.Matrix.hstack(*(polyvec(f, mons4) for f in ideal4))
left4 = I4.T.nullspace()
print("degree4 dims", len(mons4), I4.rank(), len(left4))
assert len(left4) == 1
q4 = left4[0].T
h4vec = polyvec(rmon(rank_T[4][0]), mons4)
h4den = (q4 * h4vec)[0]
assert h4den != 0


def coord4(poly):
    return sp.factor((q4 * polyvec(poly, mons4))[0] / h4den)


M34 = sp.Matrix([[coord4(ell * rmon(T)) for T in rank_T[3]]])
print("M34", M34)
print("ell^4 top coefficient", coord4(ell**4))
