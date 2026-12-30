"""Write the full Dynkin trivial-extension window table as TSV."""

from __future__ import annotations

import re
import sys
import time

sys.path.insert(0, ".")
import qpa

from probe_dynkin2 import dynkin_quiver, scalar_int

P = 13
TYPES = ["A2", "A3", "A4", "A5", "D4", "D5", "D6", "E6", "E7"]


def run_type(name: str, depth: int, out) -> int:
    vertices, arrows = dynkin_quiver(name)
    field = qpa.Field.prime(P)
    parent = qpa.PathAlgebra(field, qpa.Quiver(vertices, arrows))
    trivial = qpa.QuiverAlgebra.from_path_algebra(parent).trivial_extension()
    concrete = trivial.quotient_algebra
    assert all(m.is_injective for m in concrete.indecomposable_projectives())
    modules = []
    for proj in parent.indecomposable_projectives():
        member = proj
        while not member.is_zero:
            modules.append(member)
            member = member.tr_d()
    best = 0
    for module in modules:
        dims = list(module.dimension_vector)
        mats = module.arrow_matrices
        actions = []
        for index, (src, dst, label) in enumerate(arrows):
            src_i = int(src[1:]) - 1
            dst_i = int(dst[1:]) - 1
            if dims[src_i] and dims[dst_i]:
                actions.append(
                    (label, [[scalar_int(e) for e in row] for row in mats[index]])
                )
        inflated = concrete.module_from_integer_matrices(dims, actions)
        if inflated.is_projective:
            continue
        profile = []
        syzygy = inflated
        phi = None
        for i in range(1, depth + 1):
            if i > 1:
                syzygy = syzygy.first_syzygy()
                if syzygy.is_zero:
                    break
            value = syzygy.ext1(inflated).dimension
            profile.append(value)
            if value:
                phi = i
                break
        best = max(best, phi or 0)
        out.write(
            f"{name}\t{','.join(map(str, dims))}\t"
            f"{','.join(map(str, profile))}\t{phi}\n"
        )
        out.flush()
    return best


def main() -> None:
    out_path = sys.argv[1] if len(sys.argv) > 1 else "dynkin_windows.tsv"
    e8_log = sys.argv[2] if len(sys.argv) > 2 else "e8.log"
    with open(out_path, "w", encoding="utf-8") as out:
        out.write("type\tdim_vector\tprofile_head\tphi\n")
        for name in TYPES:
            started = time.perf_counter()
            best = run_type(name, 24, out)
            print(f"{name}: best {best} ({time.perf_counter() - started:.0f}s)", flush=True)
        pattern = re.compile(r"^dv \[([0-9, ]+)\] phi (\d+|None) \(profile ([0-9,]*)")
        with open(e8_log, encoding="utf-8") as log:
            for line in log:
                match = pattern.match(line.strip())
                if match:
                    dims = match.group(1).replace(" ", "")
                    out.write(
                        f"E8\t{dims}\t{match.group(3)}\t{match.group(2)}\n"
                    )
    print("done ->", out_path)


if __name__ == "__main__":
    main()
