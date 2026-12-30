# A minimal syzygy outside the injective-syzygy span

Date: 2026-09-05T16:39:51+09:00
Agent: codex
Status: verified-computationally for the displayed algebra over `GF(2)`
and `Q`, with two auxiliary algebras per field. The
[field-independent proof](../../threads/gorenstein-symmetry-proof/notes/2026-09-05-163951-minimal-syzygy-and-periodic-approximation-obstruction.md)
has status proved/agent.

## Scope and reproduction

This checks one fixed nine-dimensional algebra over two exact fields:

```text
A = k(1 --a1,a2--> 2 --b,c--> 3)/(a1*c, a2*c-a1*b).
```

The engine is the Python binding of `qpa-rust` 0.1.0 under Python
3.12.11. All modules are right modules and paths multiply in travel
order. Algebra, module, Hom, map, resolution and isomorphism computations
use QPA. The session's `qpa` research preflight passed.

Exact command from the repository root:

```bash
uv run --no-sync python experiments/gorenstein-symmetry-proof/verify_canonical_membership_obstruction.py --output data/gorenstein-symmetry-proof/canonical-membership-obstruction.json
```

The [verifier](../../experiments/gorenstein-symmetry-proof/verify_canonical_membership_obstruction.py)
reconstructs the algebra, modules and maps and asserts the listed results.
Local machine-readable output is
`data/gorenstein-symmetry-proof/canonical-membership-obstruction.json`.
The run completed all two original-algebra cases and four auxiliary-algebra
cases without assertion failure. This is a fixed calculation, not a census.

## Modules and maps

Write `P_i,I_i,S_i` for the projective, injective and simple modules.
Let `M` have dimension vector `(0,1,1)` with `b=1,c=0`, and let
`R=rad(P_1)`, of dimension `(0,2,2)`. In the proof's explicit bases,
`b` acts as the identity on `R` and `c` as a nilpotent Jordan block
of size two. The results agree over both fields:

| Quantity | Verified value |
| --- | --- |
| Projective dimensions of `S_1,S_2,S_3` | `2,1,0` |
| Projective dimensions of `I_1,I_2,I_3` | `2,2,2` |
| Syzygies of `I_1,I_2,I_3` | `R`, `R+P_2`, `R+P_3` |
| Projective dimension of `M` | `1` |
| Endomorphism dimensions of `M,R` | `1,2` |
| Minimal syzygy realizing `M` | `Omega(P_1/M)=M` |
| Dimension vector of `P_1/M` | `(1,1,1)` |
| Membership of `M` in `add(Omega D(A))` | false |

The verifier constructs nonzero maps `i:M->R` and `p:R->M`, checks
that `i` is injective and `p` surjective, that their composite is zero,
and that the cokernel of `i` and kernel of `p` are isomorphic to `M`.
It checks that the other composite is a nonzero square-zero endomorphism
of `R`. It also embeds `M` into `rad(P_1)`, constructs the quotient,
and verifies its minimal syzygy and projective cover.

The nonmembership test checks that `M` is not a direct summand of
`Omega D(A)`. Since `End(M)=k` makes `M` indecomposable,
Krull--Schmidt upgrades this to nonmembership in its additive closure.
The written proof establishes `End(R)=k[t]/(t^2)` and works over every
field; agreement of the two computations is not the field-independence
argument.

## The canonical module

For `Z_1=E(A_A)/A` and `Z_2=E(Z_1)/Z_1`, the verifier checks

```text
E(A_A)=I_3^5,  dim Z_1=(9,7,0),
E(Z_1)=I_1+I_2^7,  Z_2=I_1^6,  Omega Z_2=R^6.
```

Thus the actual canonical module belongs to `add(Omega D(A))`.
The algebra has global dimension two and satisfies GSC.

## Auxiliary endomorphism algebras

Use the basic modules `G_0=P_2+P_3+R` and `G_1=A+R`. Define
`Gamma_j=End_A(G_j)` with usual composition. QPA's multiplication
applies the left factor first, so its quiver presentations below are
`Delta_j=Gamma_j^op`. The verifier requests complete presentations
and checks that `relations_may_be_incomplete` is false.

| Presented algebra | Dimension | Right injective projective dimensions | Same for opposite algebra |
| --- | --- | --- | --- |
| `Delta_0` | `10` | `2,2,2` | `1,1,2` |
| `Delta_1` | `17` | `2,2,2,2` | `1,1,1,2` |

The maxima establish that both self-injective dimensions of each
auxiliary algebra are two over `GF(2)` and `Q`. The output stores the
quivers, conventions and dimension lists. This finite claim is restricted
to these two fields.

For each `G_j`, the computed dimensions are
`dim Hom_A(G_j,M)=3` and `dim Hom_A(G_j,R)=6`. The proof shows that
applying `Hom_A(G_j,-)` to `0->M->R->M->0` gives a projective cover
with nonzero kernel isomorphic to its target. Thus it proves a
nonprojective module of period one and infinite global dimension of
both `Gamma_j` over every field. This conclusion comes from the exact
periodic construction, not from a bounded resolution that failed to
terminate.

Infinite global dimension of these auxiliary algebras is compatible
with their computed finite self-injective dimensions. Neither `A` nor
these calculations provide a GSC counterexample.
