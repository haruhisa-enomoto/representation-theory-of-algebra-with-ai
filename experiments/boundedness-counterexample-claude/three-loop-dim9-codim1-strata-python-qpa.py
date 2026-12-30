"""Codim-1 dim-9 strata: shapes (2,6,1) and (2,5,2) — the only
claim-23 shapes at d = 9, b = 1 (T ≤ 2.49, s ≤ 2.49 force T = 2,
t3 ≤ 2).  dim K = 1: (2,6,1) is P^2/W1 with W1 a line in W^2
(3 per host); (2,5,2) is P^2/span(u + w) with u a nonzero joint
kernel vector of theta_full: V^6 -> (W^2)^3 and w in W^2 (4
shifts).  d = 10 is P^2 itself (projective, excluded), so closing
d = 9 moves the codim-1 frontier to d = 11 (first T = 3 shapes).
"""
import importlib.util
import json
import time
from pathlib import Path

import qpa

_here = Path(__file__).parent
_spec = importlib.util.spec_from_file_location(
    "hunt", _here / "three-loop-subspace-local-hunt-python-qpa.py")
_hunt = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_hunt)
_spec6 = importlib.util.spec_from_file_location(
    "d6", _here / "three-loop-dim6-231-stratum-python-qpa.py")
_d6 = importlib.util.module_from_spec(_spec6)
_spec6.loader.exec_module(_d6)

quotient_of_free = _d6.quotient_of_free
ext_profile = _d6.ext_profile
prop = _d6.prop

CODIM1_OPEN = [0x001, 0x002, 0x00a, 0x00b, 0x00c, 0x013, 0x014]


def main():
    started = time.perf_counter()
    b, n = 1, 10
    wpos = [4, 9]
    vpos = [1, 2, 3, 6, 7, 8]
    results = {"261": [0, 0], "252": [0, 0]}
    profiles = []
    for v in CODIM1_OPEN:
        vt = 0
        for i in range(3):
            for j in range(3):
                if (v >> (8 - 3*i - j)) & 1:
                    vt |= 1 << (8 - 3*j - i)
        for tag, form in (("", v), ("op", vt)):
            label = f"codim1-{v:03x}{tag}"
            field, alg = _hunt.build_host([form])
            QA = qpa.QuiverAlgebra.from_quotient_algebra(alg)
            fm = [[[(form >> (8 - 3*i - j)) & 1 for j in range(3)]
                   for i in range(3)]]

            def build_and_test(kvecs, shape):
                m = quotient_of_free(QA, field, fm, b, 2, kvecs)
                assert int(prop(m.dimension)) == 9
                results[shape][0] += 1
                if int(m.ext1(m).dimension) == 0:
                    results[shape][1] += 1
                    prof = ext_profile(m)
                    profiles.append({"host": label, "shape": shape,
                                     "ext": prof})
                    tag2 = "ALL-DEGREE <<< ALARM" if \
                        all(p == 0 for p in prof) else "check"
                    print(f"{label} ({shape}): RIGID profile "
                          f"{prof} {tag2}", flush=True)

            # (2,6,1): K = line in W^2
            for wb in (1, 2, 3):
                vec = [0] * n
                vec[wpos[0]] = wb & 1
                vec[wpos[1]] = (wb >> 1) & 1
                build_and_test([vec], "261")
            # (2,5,2): K = span(u + w), u in ker theta_full
            thf = []
            for g in range(3):
                for c in range(2):
                    thf.append([fm[0][i][g] if cc == c else 0
                                for cc in range(2)
                                for i in range(3)])
            kerf = _hunt.kernel_basis_gf2([r[:] for r in thf], 6)
            useen = set()
            for bits in range(1, 1 << len(kerf)):
                u = [0] * 6
                for i in range(len(kerf)):
                    if (bits >> i) & 1:
                        u = [a ^ c for a, c in zip(u, kerf[i])]
                key = tuple(u)
                if not any(u) or key in useen:
                    continue
                useen.add(key)
                for wb in range(4):
                    vec = [0] * n
                    for k, p in enumerate(vpos):
                        vec[p] = u[k]
                    vec[wpos[0]] ^= wb & 1
                    vec[wpos[1]] ^= (wb >> 1) & 1
                    build_and_test([vec], "252")
    print(f"STRATA TOTALS: (2,6,1) {results['261'][0]} modules "
          f"{results['261'][1]} rigid; (2,5,2) {results['252'][0]} "
          f"modules {results['252'][1]} rigid "
          f"[{round(time.perf_counter()-started, 1)}s]", flush=True)
    out = Path("data/boundedness-counterexample-claude/"
               "three-loop-dim9-codim1-strata.json")
    out.write_text(json.dumps({
        "scan": "codim-1 dim-9 shapes (2,6,1)+(2,5,2), all 7 open "
                "hosts + op-hosts",
        "totals": results, "profiles": profiles,
        "seconds": round(time.perf_counter() - started, 1)},
        indent=1))
    print(f"wrote {out}", flush=True)


if __name__ == "__main__":
    main()
