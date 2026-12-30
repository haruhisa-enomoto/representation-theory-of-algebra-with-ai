# Computation: principal interval certificates do not detect all `I^1` impurity

Date: 2026-08-06T21:01:18+09:00
Agent: Codex (GPT-5)
Status: proved/agent over every field; verified computationally over `GF(2)`
and `GF(3)`; conjecture refuted

## Result

The proposed completeness of the principal-interval exit certificates is
false. Let `P` be the bounded nine-element poset with Hasse covers

```text
0<1, 0<2,
1<3, 1<4, 2<3, 2<4,
3<5, 3<7, 4<6, 4<7,
5<8, 6<8, 7<8.
```

Thus `0` and `8` are the minimum and maximum. For the incidence algebra
`A=KP`, the structure formula

```text
I^1 = direct-sum_b direct-sum_{x maximal in P \ U(b)} I(x)
```

puts `I(7)` in `I^1` with multiplicity three. Inside `I(7)` is the thin
three-dimensional submodule `N` with dimension vector

```text
(0,0,0,1,1,0,0,1,0),
```

supported on the two-source fork `3 -> 7 <- 4`.

Over both `GF(2)` and `GF(3)`, QPA computes

```text
Hom_A(N,A) = 0,
Ext_A^1(N,A) = 0,
dim Ext_A^2(N,A) = 1,
grade N = pd N = 2.
```

This calculation is field-independent. Writing `p_uv` for the incidence path
from `u` to `v`, the witness has minimal projective resolution

```text
0 -> P(8) -> P(5)+P(6)+P(7) -> P(3)+P(4) -> N -> 0,
```

where the middle map has columns
`(p_35,0)`, `(0,p_46)`, `(p_37,-p_47)` and the left map has column
`(-p_58,p_68,p_78)`. Applying `Hom(-,A)` gives
`Ext^1(N,A)=0` and `Ext^2(N,A)=K` over every field. Thus the displayed poset
is an all-fields counterexample; the QPA runs are independent checks in two
characteristics.

Hence `N` is a nonzero wrong-grade submodule of `I^1`, so `I^1` is impure.
On the other hand, exhaustive evaluation of the exit-set criterion on all 62
eligible triples `(b,x,a)` finds no principal interval `J[a,x]` of grade at
least two inside a summand `I(x)` occurring in `I^1`. This poset therefore
refutes the internal Conjecture C from the thread ledger. That conjecture was
introduced during this project and is not stated in the source paper. The
obstruction has two minimal support vertices, explaining why no principal
interval sees it.

## Exact boundary census over `GF(2)`

The discovery computation classified the certificate-free cases exactly.
For each indecomposable `I(x)` occurring in `I^1`, it enumerated every nonzero
submodule and used the proved criterion

```text
grade N >= 2  iff  Hom(N, P(0)/P(b)) = 0 for every b.
```

This decides purity of the full direct sum: any nonzero submodule has a
nonzero coordinate image in some indecomposable summand, and composing that
projection with a nonzero map to a cosyzygy detects grade one.

- At size eight: 318 bounded posets; 281 have a principal exit certificate;
  all 37 certificate-free cases have pure `I^1`.
- At size nine: 2,045 bounded posets; 1,926 have a principal exit certificate;
  among the 119 certificate-free cases, 118 have pure `I^1` and the displayed
  poset is the unique impure case over `GF(2)`.

The size-nine uniqueness statement is an exact finite computation over
`GF(2)`, not a field-independent uniqueness theorem. The single displayed
counterexample itself works over every field by the explicit resolution and
was separately verified over `GF(2)` and `GF(3)`.

## Conventions and engine

- Engine: `qpa-rust` Python binding version `0.1.0`; repository QPA preflight
  passed at port commit `d4ffd709c8bbe9e82be2413cd05c5d20c85aaf99`.
- Modules: finitely generated right modules.
- Presentation: the Hasse quiver with all parallel-path commutativity
  relations.
- Coefficient fields: arbitrary for the proved counterexample; `GF(2)` for
  the boundary census; `GF(2)` and `GF(3)` for the QPA verifier.
- The computations are deterministic and use exhaustive QPA submodule
  enumeration; no random seeds or coverage caps occur.

## Reproduction

Verify the compact counterexample certificate:

```bash
uv run python tools/research_preflight.py --profile qpa
uv run python \
  experiments/pure-injective-lattice-distributivity/verify-i1-principal-certificate-counterexample.py
```

Regenerate the exact `GF(2)` boundary data:

```bash
uv run python \
  experiments/pure-injective-lattice-distributivity/i1-principal-certificate-census.py \
  --size 8 --prime 2 \
  --out data/pure-injective-lattice-distributivity/i1-principal-certificate-census-n8-gf2.json
uv run python \
  experiments/pure-injective-lattice-distributivity/i1-principal-certificate-census.py \
  --size 9 --prime 2 \
  --out data/pure-injective-lattice-distributivity/i1-principal-certificate-census-n9-gf2.json
```

Machine-readable records (ignored by Git):

- `data/pure-injective-lattice-distributivity/i1-principal-certificate-counterexample.json`
- `data/pure-injective-lattice-distributivity/i1-principal-certificate-census-n8-gf2.json`
- `data/pure-injective-lattice-distributivity/i1-principal-certificate-census-n9-gf2.json`
