"""Bounded ordinary check with split semisimple input at j,a, comparing the products."""

from importlib.metadata import version
import json
import qpa


VERTICES = ["j", "a", "q", "b", "d", "k", "f", "g"]


def presentation(nonzero_product):
    arrows = [
        ("q", "a", "h"),
        ("b", "d", "u"),
        ("j", "f", "s"),
        ("d", "f", "t"),
        ("f", "g", "x"),
        ("g", "f", "y"),
        ("g", "k", "v"),
        ("g", "b", "w"),
        ("g", "q", "z"),
    ]
    # The first returning arrow is wut; the second one is y.
    maximal_paths = ["s", "y", "utx", "xwu", "wut", "xzh"]
    if nonzero_product:
        maximal_paths.append("txv")  # This is the old arrow d -> k.
    else:
        arrows.append(("d", "k", "c"))
        maximal_paths.extend(["c", "xv"])
    allowed = {
        path[i:j]
        for path in maximal_paths
        for i in range(len(path))
        for j in range(i + 1, len(path) + 1)
    }
    ends = {a: t for _, t, a in arrows}
    starts = {a: s for s, _, a in arrows}
    quiver = qpa.Quiver(VERTICES, arrows)
    path_algebra = qpa.PathAlgebra(qpa.Field.rational(), quiver)
    zeros = sorted(
        {
            prefix + arrow
            for prefix in allowed
            for arrow in ends
            if ends[prefix[-1]] == starts[arrow]
            and prefix + arrow not in allowed
            and (prefix + arrow)[1:] in allowed
        }
    )
    return path_algebra.quotient(
        [path_algebra.element(quiver.path(list(p))) for p in zeros]
    )


def run(nonzero):
    algebra = presentation(nonzero)
    simples = dict(zip(VERTICES, algebra.simple_modules(), strict=True))
    projectives = dict(zip(VERTICES, algebra.indecomposable_projectives(), strict=True))
    injectives = dict(zip(VERTICES, algebra.indecomposable_injectives(), strict=True))
    assert int(algebra.dimension()) == 29
    assert injectives["g"].isomorphic_to(projectives["b"])
    assert injectives["k"].isomorphic_to(projectives["d"]) == nonzero
    omega_d = injectives["d"].first_syzygy()
    assert omega_d.isomorphic_to(
        qpa.MatrixModule.direct_sum([projectives["k"], projectives["q"]])
    )
    omega2_f = simples["f"].first_syzygy().first_syzygy()
    assert omega2_f.isomorphic_to(qpa.MatrixModule.direct_sum([simples["f"]] * 2))
    old_b = algebra.module_from_integer_matrices(
        [int(v in ("b", "d")) for v in VERTICES], [("u", [[1]])]
    )
    new_fg = algebra.module_from_integer_matrices(
        [int(v in ("f", "g")) for v in VERTICES], [("x", [[1]])]
    )
    old_K = qpa.MatrixModule.direct_sum([projectives["k"], old_b, projectives["q"]])
    assert old_b.first_syzygy().isomorphic_to(new_fg)
    assert new_fg.first_syzygy().isomorphic_to(old_K)
    assert old_b.is_direct_summand_of(injectives["q"].first_syzygy())
    record = {
        "dimension": int(algebra.dimension()),
        "I_g=P_b": True,
        "I_k=P_d": nonzero,
        "omega_I_d=P_k+P_q": True,
        "omega2_S_f=2S_f": True,
        "omega_iP_b_old=fD": True,
        "omega_fD=iK": True,
        "iP_b_old_splits_in_omega_I_q": True,
    }
    if not nonzero:
        kernel_k = injectives["k"].first_syzygy()
        assert kernel_k.isomorphic_to(qpa.MatrixModule.direct_sum([old_K, new_fg]))
        record["omega_I_k=iK+fD"] = True
    return record


if __name__ == "__main__":
    print(
        json.dumps(
            {
                "qpa-rust": version("qpa-rust"),
                "field": "Q",
                "vertices": VERTICES,
                "old_new_old_nonzero": run(True),
                "old_new_old_zero": run(False),
            },
            indent=2,
        )
    )
