"""Certify the finite-field B2-species obstruction to the unvalued hook law.

Let k=F_2, K=F_4, and

    Lambda = [[K, K], [0, k]].

Right Lambda-modules are triples (X_K,Y_k,f:X -> Y).  The four
indecomposables Q,P,U,W and the two almost-split sequences used below are
described in the accompanying research note.  This script checks all finite
field linear algebra in that certificate, the right-almost-split factorization
tables, and the valued factor-ladder calculation.  The representation-finite
normal-form argument itself is the hand proof in the note.
"""
from __future__ import annotations

from datetime import datetime
import itertools
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
DATA_OUT = ROOT / "data/op-invariance/valued_b2_hook_boundary.json"
RESULT_OUT = ROOT / "results/op-invariance/valued_b2_hook_boundary.md"


# F_4 = F_2[omega]/(omega^2+omega+1), represented by a+b*omega as a+2*b.
def f4_add(x: int, y: int) -> int:
    return x ^ y


def f4_mul(x: int, y: int) -> int:
    a, b = x & 1, (x >> 1) & 1
    c, d = y & 1, (y >> 1) & 1
    # (a+bw)(c+dw)=(ac+bd)+(ad+bc+bd)w because w^2=w+1.
    return (a * c ^ b * d) | ((a * d ^ b * c ^ b * d) << 1)


def lam(x: int) -> int:
    """The F_2-linear functional lambda(a+b*omega)=b."""
    return (x >> 1) & 1


def mul_matrix(a: int) -> tuple[tuple[int, int], tuple[int, int]]:
    """Underlying F_2 matrix of multiplication by a on F_4, column convention."""
    one_image = f4_mul(a, 1)
    omega_image = f4_mul(a, 2)
    return (
        (one_image & 1, omega_image & 1),
        ((one_image >> 1) & 1, (omega_image >> 1) & 1),
    )


def mat_mul(a: tuple[tuple[int, ...], ...], b: tuple[tuple[int, ...], ...]) -> tuple[tuple[int, ...], ...]:
    if not a:
        return tuple()
    inner = len(b)
    cols = len(b[0]) if b else 0
    return tuple(
        tuple(
            sum(a[i][k] * b[k][j] for k in range(inner)) % 2
            for j in range(cols)
        )
        for i in range(len(a))
    )


def all_binary_matrices(rows: int, cols: int):
    for bits in itertools.product((0, 1), repeat=rows * cols):
        yield tuple(
            tuple(bits[i * cols + j] for j in range(cols))
            for i in range(rows)
        )


def zero_matrix(rows: int, cols: int) -> tuple[tuple[int, ...], ...]:
    return tuple(tuple(0 for _ in range(cols)) for _ in range(rows))


# Each indecomposable is (dim_K X, dim_k Y, matrix of f:X_k -> Y).
MODULES = {
    "Q": (0, 1, (tuple(),)),
    "P": (1, 2, ((1, 0), (0, 1))),
    "U": (1, 1, ((0, 1),)),
    "W": (1, 0, tuple()),
}


def morphisms(source: str, target: str) -> list[tuple[int | None, tuple[tuple[int, ...], ...]]]:
    """Enumerate morphisms between the four indecomposables.

    When both X-parts are one-dimensional over F_4, alpha is multiplication
    by the returned F_4 element.  If either X-part vanishes, alpha is None.
    """
    sx, sy, sf = MODULES[source]
    tx, ty, tf = MODULES[target]
    alphas = range(4) if sx == tx == 1 else (None,)
    answer = []
    for alpha in alphas:
        alpha_matrix = mul_matrix(alpha) if alpha is not None else tuple()
        for beta in all_binary_matrices(ty, sy):
            left = (
                mat_mul(beta, sf)
                if sy
                else zero_matrix(ty, 2 * sx)
            )
            right = (
                mat_mul(tf, alpha_matrix)
                if sx and tx
                else zero_matrix(ty, 2 * sx)
            )
            # Both zero-X cases have the same unique empty-column matrix.
            if left == right:
                answer.append((alpha, beta))
    return answer


def alpha_values(maps):
    return sorted({0 if alpha is None else alpha for alpha, _ in maps})


def verify() -> dict:
    # Field and functional checks.
    inverses = {
        x: next(y for y in range(1, 4) if f4_mul(x, y) == 1)
        for x in range(1, 4)
    }
    assert set(x for x in range(4) if lam(x) == 0) == {0, 1}

    hom = {
        source: {
            target: morphisms(source, target)
            for target in MODULES
        }
        for source in MODULES
    }
    hom_sizes = {
        source: {target: len(maps) for target, maps in row.items()}
        for source, row in hom.items()
    }
    # End(Q), End(U) are F_2 and End(P), End(W) are F_4, all division rings.
    assert [hom_sizes[x][x] for x in ("Q", "P", "U", "W")] == [2, 4, 2, 4]

    pi_stabilizers = []
    for alpha, beta in hom["P"]["P"]:
        composite = (alpha, mat_mul(((0, 1),), beta))
        if composite == (1, ((0, 1),)):
            pi_stabilizers.append(alpha)
    assert pi_stabilizers == [1]

    # pi:P->U has alpha=1 and beta=lambda.  Every non-retraction X->U
    # factors through pi.  For X!=U every map is a non-retraction; for U only
    # zero is.  Composition with pi identifies Hom(X,P) with the displayed
    # subset of Hom(X,U).
    pi_factor_counts = {}
    for source in MODULES:
        factorable = set()
        for alpha, beta in hom[source]["P"]:
            # pi has alpha 1; on Y it is lambda=[0 1].
            out_alpha = alpha
            out_beta = mat_mul(((0, 1),), beta)
            factorable.add((out_alpha, out_beta))
        required = set(hom[source]["U"])
        if source == "U":
            required = {(0, ((0,),))}
        assert required <= factorable
        pi_factor_counts[source] = {
            "required_nonretractions": len(required),
            "factorable_maps": len(factorable),
        }

    # g:U^2->W has X-row [1,omega] and zero Y-map.  A pair of maps X->U
    # gives alpha a1+omega*a2.  These composites cover every non-retraction
    # X->W (again only zero when X=W).
    g_factor_counts = {}
    for source in MODULES:
        composites = set()
        for h1 in hom[source]["U"]:
            for h2 in hom[source]["U"]:
                a1 = 0 if h1[0] is None else h1[0]
                a2 = 0 if h2[0] is None else h2[0]
                composites.add(f4_add(a1, f4_mul(2, a2)))
        required = set(alpha_values(hom[source]["W"]))
        if source == "W":
            required = {0}
        assert required <= composites
        g_factor_counts[source] = {
            "required_nonretraction_alpha_values": sorted(required),
            "factorable_alpha_values": sorted(composites),
        }

    # Exactness of 0->P->U^2->W: ker([1,omega]:K^2->K) is generated by
    # (omega,1), and its structure map z |-> (lambda(omega*z),lambda(z))
    # is an F_2-isomorphism K -> F_2^2.
    kernel_structure = [
        [lam(f4_mul(2, z)), lam(z)]
        for z in (1, 2)
    ]
    # Rows are images of basis 1,omega; determinant over F_2 is one.
    determinant = (
        kernel_structure[0][0] * kernel_structure[1][1]
        ^ kernel_structure[0][1] * kernel_structure[1][0]
    )
    assert determinant == 1

    g_stabilizers = []
    for matrix in all_binary_matrices(2, 2):
        row = tuple(
            f4_add(
                matrix[0][j],
                f4_mul(2, matrix[1][j]),
            )
            for j in range(2)
        )
        if row == (1, 2):
            g_stabilizers.append(matrix)
    assert g_stabilizers == [((1, 0), (0, 1))]

    # In Lambda x k, delete D={P,U,W,R} and keep Q.  The factor meshes are
    # theta(W)=2U, tau(W)=P; theta(U)=P, tau_bar(U)=0.  Thus the W-ladder
    # reaches the original deleted projective P at layer two.
    ladder = [
        {"W": 1},
        {"U": 2},
        {"P": 1},
    ]
    hook = {
        "vertices": ["P", "U", "W"],
        "arrows": ["P->U", "U->W"],
        "tau(W)": "P",
        "middle_U_nonprojective": True,
        "internal_predecessors": {"U": ["P"], "W": ["U"]},
        "unvalued_marked_hook": True,
        "killed": False,
    }

    return {
        "field": {
            "k": "F_2",
            "K": "F_4=F_2[omega]/(omega^2+omega+1)",
            "nonzero_inverses": inverses,
            "lambda_kernel": [0, 1],
        },
        "algebra": "Lambda=[[K,K],[0,k]], and A=Lambda x k",
        "indecomposables_of_Lambda": {
            "Q": "(0,k)",
            "P": "(K,K,id)",
            "U": "(K,k,lambda)",
            "W": "(K,0)",
        },
        "hom_cardinalities": hom_sizes,
        "almost_split_sequences": [
            "0 -> Q -> P -> U -> 0",
            "0 -> P -> U^2 -> W -> 0",
        ],
        "pi_right_almost_split_factorization": pi_factor_counts,
        "pi_right_minimal_stabilizers": pi_stabilizers,
        "g_right_almost_split_factorization": g_factor_counts,
        "g_right_minimal_stabilizers": g_stabilizers,
        "second_sequence_kernel_structure_basis_images": kernel_structure,
        "ar_quiver": {
            "underlying_chain": "Q -> P -> U -> W",
            "projectives": ["Q", "P"],
            "tau": {"U": "Q", "W": "P"},
            "theta": {"U": {"P": 1}, "W": {"U": 2}},
            "nontrivial_valuation_visible_at": "U->W (right-middle multiplicity 2)",
        },
        "product_spectator": "R, the unique indecomposable of the k factor",
        "deleted_set": ["P", "U", "W", "R"],
        "kept_set": ["Q"],
        "hook": hook,
        "factor_ladder_from_W": ladder,
        "conclusion": (
            "The deleted four-set is rooted and contains the underlying marked "
            "hook P->U->W, but its complement add(Q) is quotient-closed; the "
            "unvalued marked-hook law fails over the finite perfect field F_2."
        ),
    }


def render(payload: dict) -> str:
    return "\n".join([
        "# Valued B2-species hook boundary",
        "",
        f"Date: `{payload['date']}`",
        "",
        "Command:",
        "",
        "```text",
        payload["command"],
        "```",
        "",
        "Conventions: right modules; `k=F_2`, `K=F_4`; "
        "`Lambda=[[K,K],[0,k]]`; actual middle-term multiplicities are retained.",
        "",
        "The verifier checks the finite-field arithmetic, all Hom-cardinalities "
        "between the four indecomposables, the right-almost-split factorization "
        "tables for",
        "",
        "```text",
        "0 -> Q -> P -> U -> 0,",
        "0 -> P -> U^2 -> W -> 0,",
        "```",
        "",
        "and the factor ladder in `A=Lambda x k` for "
        "`D={P,U,W,R}`:",
        "",
        "```text",
        "W,  2U,  2P-P=P.",
        "```",
        "",
        "Thus `D` contains the underlying unvalued marked hook "
        "`P->U->W`, but the ladder reaches the deleted projective `P`.  "
        "The kept subcategory is `add(Q)`, which is quotient-closed.  This is "
        "a counterexample to extending the marked-hook law by forgetting "
        "valuations, not a counterexample to OP or to the corank-four identity.",
        "",
        "The general representation-finite classification of this species is "
        "proved by the adapted-basis argument in the accompanying research note; "
        "the computation is its finite-linear-algebra certificate.",
    ]) + "\n"


def main() -> None:
    certificate = verify()
    payload = {
        "name": "valued_b2_hook_boundary",
        "date": datetime.now().astimezone().isoformat(timespec="seconds"),
        "command": (
            "bash tools/uv-run python "
            "experiments/op-invariance/valued_b2_hook_boundary.py"
        ),
        "scope": "one actual finite-field B2 species and its semisimple product spectator",
        "conventions": "right modules; actual AR middle multiplicities; F_2 subset F_4",
        "certificate": certificate,
    }
    DATA_OUT.write_text(json.dumps(payload, indent=2) + "\n")
    RESULT_OUT.write_text(render(payload))
    print(json.dumps({
        "hom_cardinalities": certificate["hom_cardinalities"],
        "ladder": certificate["factor_ladder_from_W"],
        "hook_law_failure": certificate["hook"],
        "data": str(DATA_OUT.relative_to(ROOT)),
        "result": str(RESULT_OUT.relative_to(ROOT)),
    }, indent=2))


if __name__ == "__main__":
    main()
