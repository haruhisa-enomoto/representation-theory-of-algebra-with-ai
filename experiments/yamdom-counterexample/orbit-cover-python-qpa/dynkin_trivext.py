"""Probe: windows over T(kQ) using QPA's own trivial_extension().

For each Dynkin quiver, build T(kQ) via the engine, inflate every
indecomposable kQ-module along the projection T -> kQ (restrict scalars
through trivial_extension_projection if usable; otherwise match arrows
by name), and measure phi.  Prediction: max phi = 2h - 3.
"""

from __future__ import annotations

import sys
import time

sys.path.insert(0, ".")
import qpa

P = 13


def dynkin_quiver(name: str):
    if name.startswith("A"):
        n = int(name[1:])
        vertices = [f"v{i}" for i in range(1, n + 1)]
        arrows = [(f"v{i}", f"v{i+1}", f"a{i}") for i in range(1, n)]
        return vertices, arrows
    if name.startswith("D"):
        n = int(name[1:])
        vertices = [f"v{i}" for i in range(1, n + 1)]
        arrows = [(f"v{i}", f"v{i+1}", f"a{i}") for i in range(1, n - 1)]
        arrows.append((f"v{n}", f"v{n-2}", f"a{n-1}"))
        return vertices, arrows
    if name.startswith("E"):
        n = int(name[1:])
        vertices = [f"v{i}" for i in range(1, n + 1)]
        arrows = [(f"v{i}", f"v{i+1}", f"a{i}") for i in range(1, n - 1)]
        arrows.append((f"v{n}", "v3", f"a{n-1}"))
        return vertices, arrows
    raise ValueError(name)


def scalar_int(scalar) -> int:
    text = scalar.print_obj() if hasattr(scalar, "print_obj") else str(scalar)
    return int(text.split(" mod ")[0])


def main() -> None:
    name = sys.argv[1] if len(sys.argv) > 1 else "A3"
    depth = int(sys.argv[2]) if len(sys.argv) > 2 else 12
    syz_cap = int(sys.argv[3]) if len(sys.argv) > 3 else 600

    vertices, arrows = dynkin_quiver(name)
    field = qpa.Field.prime(P)
    quiver = qpa.Quiver(vertices, arrows)
    parent = qpa.PathAlgebra(field, quiver)
    wrapped = qpa.QuiverAlgebra.from_path_algebra(parent)
    trivial = wrapped.trivial_extension()
    if trivial is None:
        print("trivial_extension unavailable", flush=True)
        return
    concrete = (
        trivial.quotient_algebra if trivial.is_quotient else trivial.path_algebra
    )
    print(
        f"{name}: T quiver arrows: "
        f"{[arr.print_obj() for arr in trivial.quiver.generators]}",
        flush=True,
    )
    print(f"dim T = {concrete.dimension()}", flush=True)
    projs_t = concrete.indecomposable_projectives()
    print("self-injective:", all(m.is_injective for m in projs_t), flush=True)

    modules = []
    for proj in parent.indecomposable_projectives():
        member = proj
        while not member.is_zero:
            modules.append(member)
            member = member.tr_d()
    print(f"{len(modules)} indecomposables", flush=True)

    arrow_names = [label for (_, _, label) in arrows]
    best = (0, None)
    for module in modules:
        dims = list(module.dimension_vector)
        mats = module.arrow_matrices
        actions = []
        for index, (src, dst, label) in enumerate(arrows):
            src_i = int(src[1:]) - 1
            dst_i = int(dst[1:]) - 1
            if dims[src_i] and dims[dst_i]:
                matrix = [[scalar_int(e) for e in row] for row in mats[index]]
                actions.append((label, matrix))
        try:
            inflated = concrete.module_from_integer_matrices(dims, actions)
        except Exception as err:  # noqa: BLE001
            print(f"dv {dims}: inflate failed: {err}", flush=True)
            continue
        if inflated.is_projective:
            continue
        started = time.perf_counter()
        profile = []
        syzygy = inflated
        phi = None
        for i in range(1, depth + 1):
            if i > 1:
                syzygy = syzygy.first_syzygy()
                if syzygy.is_zero or syzygy.dimension > syz_cap:
                    break
            value = syzygy.ext1(inflated).dimension
            profile.append(value)
            if value:
                phi = i
                break
        print(
            f"dv {dims} phi {phi} (profile {','.join(map(str, profile))}, "
            f"{time.perf_counter() - started:.1f}s)",
            flush=True,
        )
        if phi and phi > best[0]:
            best = (phi, tuple(dims))
    print("BEST phi:", best, flush=True)


if __name__ == "__main__":
    main()
