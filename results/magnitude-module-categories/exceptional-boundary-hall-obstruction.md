# Exceptional-boundary obstruction to endpoint-only Hall matching

Status: verified-computationally

## Scope and conventions

The verifier uses the incidence algebra of the six-point poset with Hasse
arrows

```text
0->1, 0->2, 1->3, 1->5, 2->3, 2->4.
```

Equivalently, in QPA's right-module and left-to-right path-composition
conventions, the sole relation is

```text
(0->1->3)=(0->2->3).
```

The computation is repeated over `GF(2)`, `GF(4)`, `GF(8)`, `GF(3)`,
`GF(9)`, `GF(5)`, and `GF(25)`. Auslander--Reiten knitting is uncapped and
exhausts in every case.

For an irreducible monomorphism, its normalized label is its cokernel. For
an irreducible epimorphism, its normalized label is `tau^(-1)` of its
kernel. The endpoint-only Hall graph has the one-arm labels on the right and,
on the left, one demand for every finite arrow-translation orbit and every
three-arm mesh. An orbit sees only the one-arm labels at its two boundary
ends; a mesh sees the one-arm normalized labels on its six arm occurrences.

The exceptional-support expansion changes only the orbit rule. When an
orbit endpoint label is not one-arm, it also sees every one-arm normalized
label on the incoming and translated outgoing arms of the support mesh ending
at that exceptional label.

## Exact result

The profile is identical in all seven fields. The algebra has dimension 15,
Loewy length 3, 35 indecomposable modules, 54 irreducible-arrow occurrences,
29 nonprojective meshes, and no projective--injective indecomposable. Every
indecomposable has endomorphism-ring dimension one. The mesh profile is

```text
E1=13,  E2=12,  E3=4,  ell=5,
E1-ell-E3=4.
```

There are five finite arrow-translation orbits. One of them has no one-arm
endpoint. Its normalized boundary labels have dimension vectors

```text
(0,1,1,1,1,1),  (1,0,0,0,0,0),
```

and both have `alpha=2`. Consequently the endpoint-only graph has nine left
demands but maximum matching size eight. The original sufficient condition
of Claim 38 is therefore not a general theorem, although the numerical
terminal inequality has surplus four in this example.

The two exceptional labels are supported on two-arm meshes. Their one-arm
support candidates are respectively

```text
(0,0,1,0,1,0), (0,1,0,0,0,1),
(1,0,1,0,1,0), (1,1,0,0,0,1).
```

After adjoining those candidates to the exceptional orbit, the expanded
graph is connected, has 13 right labels and nine left demands, and has a
matching of size nine. Its left degrees are

```text
2,2,2,2,4,5,5,6,6.
```

Over `GF(2)`, all nonzero Hom relations were computed and transitively
closed. For every indecomposable `X` and nonprojective `Y`, there is no pair
of relations

```text
X <= tau Y,  Y <= X.
```

Thus the algebra is representation-directed at this exact scope. Its
standard integral incidence presentation is the order produced in the
field-specialization theorem of Kasjan--Kosakowska, so that theorem transports
the same dimension-labelled AR quiver and irreducible arrows to every field.
The source is *On Lie algebras associated with representation directed
algebras*, arXiv:0902.3348v1, source lines 750--779 and 783--856 of
`arxiv-source.tex`. This supplies the algebraically closed field scope needed
for the endpoint-only Hall obstruction.

## Bounded diagnostics for the expansion

The one-step exceptional-support expansion has a left-saturating matching in
each of the following exact diagnostic scopes:

- all 75 earlier terminal corpus states;
- Claim 37's boundary-normalization example and the `Pi(A4)/soc` example;
- all 29 positive-definite incidence algebras among the 44 connected
  unlabelled five-point posets;
- all 102 positive-definite incidence algebras among the 238 connected
  unlabelled six-point posets.

The endpoint-only graph fails for nine of the six-point incidence algebras.
The expansion repairs all nine. These finite scopes are evidence for the new
Hall target, not a proof.

There is a second uniform feature in the exhaustive incidence stratum. Every
exceptional boundary endpoint resolves completely in one step: an `alpha=2`
endpoint has four one-arm support occurrences, and an `alpha=3` endpoint has
six. Across the 131 terminal states, every Hall subset containing at least
one three-arm demand has strict slack

```text
|N(S)|-|S| >= 1.
```

Thus the same graph suggests a strict terminal theorem that would also force
positive magnitude surplus whenever a three-arm mesh exists. This remains a
conjectural inference from the finite diagnostic.

## Reproduction

```bash
uv run python tools/research_preflight.py --profile qpa
uv run python experiments/magnitude-module-categories/verify_exceptional_boundary_hall_obstruction.py \
  --output data/magnitude-module-categories/exceptional-boundary-hall-obstruction.json
uv run python experiments/magnitude-module-categories/verify_exceptional_support_hall_diagnostics.py \
  --output data/magnitude-module-categories/exceptional-support-hall-diagnostics.json
```

The run used the source-faithful Rust QPA port through its Python bindings at
commit `d4ffd709c8bbe9e82be2413cd05c5d20c85aaf99`. The `GF(5)` preflight smoke
computation passed immediately before the durable run.

Program:
[`verify_exceptional_boundary_hall_obstruction.py`](../../experiments/magnitude-module-categories/verify_exceptional_boundary_hall_obstruction.py)

The local machine-readable output is
`data/magnitude-module-categories/exceptional-boundary-hall-obstruction.json`
(220326 bytes). The exhaustive five-/six-point diagnostic output is
`data/magnitude-module-categories/exceptional-support-hall-diagnostics.json`
(1195 bytes).
