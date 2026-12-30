# Semifree degree purity and properness boundary

Date: 2026-07-24T08:40:54+09:00
Agent: codex; proof attack supplied by internal agent
`semifree_koszul_orientation`, independently audited by internal agent
`audit_semifree_koszul`, with the bounded arithmetic check rerun by lead
codex

## Outcome

Let `E` be a minimal strictly unital positive augmented `A_infinity`
algebra over `S=k^n`.  Suppose `S` is perfect and

```text
P -> S
```

is a finite minimal semifree model.  If

```text
B=H^0 RHom_E(S,S)
```

and all other cohomology of `RHom_E(S,S)` vanishes, then every semifree
generator of `P` has total cohomological degree zero.  Moreover, its
vertex-cell matrix is exactly

```text
M=C(B).
```

In the right-module double-dual convention for an original campaign
algebra `A`, one has `B=A^op`, and therefore

```text
M=C(A)^T.                                            (1)
```

This is a useful normalization but not an orientation.  In the positive-DG
case, Schnürer's heart identifies `P` with the injective cogenerator; its
semifree flag is just the injective composition flag.  The ordering of
individual cells does not give one simultaneous ordering of the vertex
types and does not factor (1) into determinant-positive elementary
matrices.

A formal homologically smooth tensor algebra realizes the negative matrix

```text
M=[[2,3],[3,4]],       det M=-1                      (2)
```

with a finite unshifted augmentation resolution and finite degree-zero
Koszul dual.  It fails properness, and hence fails generation.  Thus
smoothness, degree concentration, finite semifreeness, and degree purity do
not orient the determinant.  Properness must be used essentially.

The model in (2) is not a finite-global-dimension Cartan counterexample.

## Degree purity

Use right modules and write the finite filtered semifree model as

```text
P=direct-sum_a x_a E,
```

where each `x_a` has a vertex type and total degree.  Minimality means that
reduction along the augmentation has zero differential:

```text
bar(P)=P tensor_E S,
d_bar(P)=0.
```

For a finite twisted model there is a degreewise identification

```text
Hom_E(P,S)=Hom_S(bar(P),S).                          (3)
```

The right side has zero differential.  The unary reduced differential
vanishes by minimality, and every positive twisting coefficient is killed
by the augmentation.  In the strictly unital `A_infinity` twisted
category, the same statement follows because the morphism complex from a
representable cell to `S` is its vertex copy of `S`, while every twisting
term is reduced and augmentation-zero.

Since `P->S` is a resolution, (3) computes `RHom_E(S,S)`.  A cell of degree
`d` gives a nonzero dual class of degree `-d`; there is no differential
which could cancel it.  Concentration of `RHom_E(S,S)` in degree zero
therefore forces

```text
degree(x_a)=0
```

for every cell.  This is literal degree purity, not only parity or Euler
cancellation.

Choose multiplication on `B` so that

```text
e_j B e_i=Hom(S_i,S_j).
```

If `P_i` resolves the `i`th augmentation simple and `m_(ji)` counts its
cells of vertex type `j`, then (3) gives

```text
m_(ji)=dim_k e_j B e_i.                              (4)
```

Under the campaign left-module Cartan convention, (4) is `M=C(B)`.  For
the right-module Koszul double dual of the original algebra,
`B=A^op`, proving (1).

## Positive-DG heart interpretation

This subsection is restricted to positive DG algebras; no general
`A_infinity` heart theorem is asserted.

Assume

```text
E^i=0 for i<0,
E^0=S is semisimple,
d(E^0)=0.
```

Schnürer constructs a bounded finite-length heart inside `per(E)` whose
simple objects are

```text
Q_i=e_iE
```

and whose objects are the homotopically minimal DG modules with finite
unshifted `Q_i`-flags.  The exact local source is Olaf M. Schnürer,
*Perfect Derived Categories of Positively Graded DG Algebras*,
arXiv:0809.4782v2:

```text
references/items/arxiv/0809.4782v2/source/arxiv-source.tex

lines 662--688:   hypotheses, including d(E^0)=0;
lines 775--798:   finite flags and bounded finite-length heart;
lines 1683--1736: unshifted minimal models in the heart;
lines 1826--1858: the Q_i are the simple objects;
lines 1894--1913: injective iff H^1 vanishes;
lines 1928--1957: injective cogenerator and module-category criterion;
lines 2010--2069: soc(M)=Z^0(M)E and socle filtration;
lines 2107--2127: minimality criterion;
lines 1959--1972: derived-category/heart realization warning.
```

Degree purity puts `P` in this heart.  Since `H(P)=S`,

```text
H^1(P)=0,
Z^0(P)=H^0(P)=S,
```

and Schnürer's results give

```text
soc(P)=Z^0(P)E=E=direct-sum_i Q_i.
```

Thus each `P_i` is the injective envelope of `Q_i`, `P` is the injective
cogenerator, and

```text
heart(E) ~= mod(B^op).
```

The unshifted semifree flag is therefore the ordinary composition/socle
flag of the injective cogenerator.  A flag orders copies inside each
injective; it does not impose a common order on the isomorphism classes
`Q_1,...,Q_n`.  Intermediate flag stages need not be tilting objects or
generators.  This explains categorically why degree purity alone does not
make `M` triangular.

## Smooth formal negative stress model

Let

```text
S=ke_1 direct-sum ke_2
```

and let `V` be a finite `S`-bimodule, placed in cohomological degree one,
with dimension matrix

```text
R=(dim e_i V e_j)_(i,j)
 =[[1,3],
   [3,3]].
```

Set

```text
E=T_S(V),       d=0.                                 (5)
```

Let `bar(V)` be a copy of the underlying bimodule placed in generator
degree zero.  The right DG module

```text
P=E direct-sum (bar(V) tensor_S E),
d(bar(v) tensor a)=va                               (6)
```

is a two-stage minimal semifree module with all cells in degree zero.
Tensor length gives an isomorphism

```text
V tensor_S E^q -> E^(q+1)
```

for every `q>=0`, so

```text
H^0(P)=S,
H^q(P)=0 for q!=0.                                  (7)
```

For the root cell at vertex `i`, every element of `e_iVe_j` supplies one
additional cell of type `j`.  Therefore

```text
M=I+R^T
 =[[2,3],
   [3,4]],
det M=-1.                                            (8)
```

Applying `Hom_E(-,S)` to (6) kills the differential and gives

```text
B=S direct-sum D(V)
```

in total cohomological degree zero.  Radical chain representatives vanish
on the root summand and land in it, so any composite of two radical
representatives is zero:

```text
D(V)^2=0.                                            (9)
```

The tensor algebra has the standard bimodule resolution

```text
0 -> E tensor_S V tensor_S E
  -> E tensor_S E
  -> E
  -> 0,

a tensor v tensor b |-> av tensor b-a tensor vb.    (10)
```

Because `S=k^2` is separable and `V` is finite dimensional, the first two
terms in (10) are finite direct sums of shifted primitive
`E`-bimodule projectives.  Thus `E` is homologically smooth.

The diagonal entries of `R` provide nonzero tensor words in every length,
so `E` is infinite dimensional and not proper.  The augmentation `S`
cannot generate `per(E)`: otherwise `E` would lie in `thick(S)`, whose
objects have finite total cohomology in this model.  Equivalently, the
square-zero algebra (9) has infinite global dimension because a loop makes
the corresponding simple recur in its first syzygy.

This proves that (8) is a smooth formal stress model, not an ordinary
finite-global-dimension counterexample.

## Why properness also supplies generation

For a minimal proper positive `E`, filter the regular right module by

```text
F^pE=direct-sum_(q>=p) E^q.
```

Reduced positive inputs raise this filtration, while strict `S`-unitality
controls semisimple inputs.  Each quotient is a finite sum of shifted
augmentation simples.  Properness makes the filtration finite, so

```text
E in thick(S).
```

Hence `S` generates `per(E)`.  Properness and generation are not two
independent missing hypotheses in this positive setup.

For the actual Yoneda `A_infinity` algebra of a finite-global-dimension
ordinary algebra, the underlying Ext space is finite, so `E` is proper.
Higher products do not make it proper or change its underlying
cohomology vector space; they encode inhomogeneous relations and
differentials in the Koszul double dual.  Any proposed theorem saying that
this proper higher-product-coupled situation changes the injective flag
only through determinant-positive operations is an open desired
mechanism, not a consequence established here.

## Verification and evidence status

The exact matrix (8), its determinant, and the displayed dimension-matrix
powers and recurrence through tensor length eight are checked by:

```text
uv run python \
  experiments/cartan-determinant-proof/\
  verify-semifree-koszul-stress-matrix.py
```

The script passed under `Python 3.12.11`; Ruff lint and format checks also
passed.  It does not certify (7), (9), (10), infinite growth, or
non-generation; those are the agent proofs above.

- Degree purity, the exact cell matrix, the DG-heart deductions from the
  cited theorems, the tensor model, smoothness, nonproperness, and
  properness-implies-generation are `proved/agent`.
- Schnürer's heart, simple, injective, socle, and module-category statements
  are `proved/literature` under the cited DG hypotheses.
- The bounded matrix arithmetic is `verified-computationally` in its stated
  scope.
- An orientation from properness plus the higher products is `open`.

No Cartan determinant proof or counterexample is claimed.

## Canonical implications

- Record literal degree purity of the minimal augmentation resolution and
  the exact identity `M=C(A)^T`.
- Restrict the injective-cogenerator interpretation to the positive-DG
  case.
- Record that smooth formal degree-pure data admit determinant `-1`; the
  stress model fails properness, which in the positive setup also explains
  failure of generation.
