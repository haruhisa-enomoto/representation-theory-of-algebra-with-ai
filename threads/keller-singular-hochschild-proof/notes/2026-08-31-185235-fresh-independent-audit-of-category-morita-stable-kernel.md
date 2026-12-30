# Fresh independent audit of the category-Morita stable kernel

Date: 2026-08-31T18:52:35+09:00
Agent: Codex (`/root/keller_category_morita_auditor`)

## Scope and method

This is a mathematical-correctness audit of frozen commit
`c9492314669aa79014e678b9668fe60a745de441`, chiefly
[`2026-08-31-183347-category-morita-stable-kernel-repair.md`](2026-08-31-183347-category-morita-stable-kernel-repair.md).
The exact statement under audit is the strong Keller singular-Hochschild
conjecture for every finite-dimensional split basic algebra over an arbitrary
field, with arbitrary radical multiplication: the constructed isomorphism in
`Ho(B_infinity)` must induce Keller's specified map `Phi_A`.

I first checked the candidate against the primary Keller, CKWW, Koszul--Moore,
and Chen--Li--Wang sources and the proof records for the diagonal models.  Only
after reaching the verdict below did I use the earlier audit reports as a
regression checklist.  I did not audit exposition, novelty, the manuscript, or
any broader algebraic scope.

## Verdict

**FAIL / NOT CERTIFIED.**

The new category-Morita construction repairs the preceding derived-tensor
error.  Lemma 1.1 is valid in the applied Morita setting; square (2.6) exists
and is natural at the derived category-bimodule level; `Q_L` is a cofibrant
model of the restricted category diagonal; and this route never identifies
that diagonal with a standard derived tensor involving the acyclic complex
`U_L`.

The first remaining load-bearing gap is Section 4, especially the passage from
the abstract lower-path class `kappa_mu(z)` to formula (4.2) on the reduced
cell.  Equations (2.2)--(2.5) calculate the selected CKWW representable functor
on Yoneda **category morphisms**.  They do not calculate Keller's map on an
arbitrary finite-stage **bimodule cochain** `z`, nor do they provide a
chain-level comparison taking `R_T(H(z))` to a specified map out of the
Koszul--Moore diagonal `Q_T`.  The coevaluation contraction (4.3) and cone
homotopy (4.4) verify the proposed two-cell formula once that formula is chosen,
but the note does not prove that this chosen two-cell map is the image of
Keller's specified class under the lower path of (2.6).

Consequently `kappa_mu=rho_mu` in (4.6), and hence (5.2), remain unsupported.
This is a proof gap, not a counterexample to the conjecture.  The weak theorem
and the corrected category-diagonal construction are unaffected.

## 1. Lemma 1.1 and its application

For a small locally `k`-cofibrant pretriangulated Morita model with a classical
generator `G`, restriction of a category bimodule to `(G,G)` is the enveloping
Morita equivalence.  If `q:C->S` corresponds to `B->D`, the category bar
resolution gives naturally

```text
(Lq_!M)(qG,qG)
  ~= D tensor_B^L M(G,G) tensor_B^L D.
```

The candidate's generator calculation on
`C(Y,-) tensor C(-,X)` is the standard proof.  The pretriangulated and
idempotent-complete hypotheses implicit in the phrase "compact generator" are
available in the application: CKWW identify `Y^f` with the bounded derived dg
category, prove that `E` generates, and identify the corresponding perfect dg
category over `T`; after the quotient they do the same over `L`.  See CKWW,
`references/items/arxiv/2109.11278v3/source/arxiv-source.tex`, lines
1231--1306, 1491--1590, and 1736--1776.

The morphism-level repair supplies the required compatibility of the selected
representable functors, not just equality of endomorphism algebras.  Its
conjugation formula for a homogeneous
`g in Y_m(X,Y)` follows from CKWW's composition at source lines 1150--1168,
and its form-stage maps match CKWW's stabilization and
`End_SY(E)=L^op` calculation at source lines 1495--1510 and 1604--1711.
Thus, after the fixed opposite conversions, the quotient functor corresponds
to extension along `T->L`.  The CKWW appendix identifies this map as the
derived localization at source lines 2113--2228.

Keller's construction is also correctly placed in this square.  His source
defines the adjoints and `H=F^!G^*` at
`references/items/arxiv/1809.05121v10/source/arxiv-source.tex`, lines 525--574
and 627--650.  Over a field its value is naturally

```text
H(X)(M_0,M_1)=RHom_A(M_0,M_1 tensor_A^L X).
```

Keller's null-subcategory argument and extension through `M->S` are at source
lines 642--664.  Therefore the derived square transports Keller's specified
singular morphism, not merely some abstract isomorphism with the same source
and target.

## 2. Naturality and the acyclic-`U_L` regression

Square (2.6) is genuinely natural for morphisms in the relevant derived
category of category bimodules.  Keller's truncation colimit then supplies its
application to completed singular morphism classes.  In particular, for a
singular class represented at a finite truncation, the upper and lower paths
give the same morphism in `D(L^e)`.

This does not revive the false formula

```text
U_L tensor_Lambda^L X tensor_Lambda^L U_L^R.
```

The lower horizontal arrow is instead two-sided derived base change over
`T->L` of the restriction of a **category bimodule**.  Thus the fact that
`U_L ~= SY(E,Lambda)` is acyclic, because the perfect object `Lambda` is killed
in the singular quotient, has no implication that the restricted category
diagonal is acyclic.  The contradiction found in the previous audit is
successfully avoided.

## 3. The restricted diagonal

For `X=A`, Keller's `H(A)` is the category diagonal.  Restriction at `(E,E)`
is the regular `T`-diagonal.  The two-sided Koszul--Moore complex

```text
Q_T=T tensor_tau (E direct-sum J^vee) tensor_tau T
```

is a cofibrant resolution of that diagonal by the acyclic-twisting-cochain
criterion; see
`references/items/arxiv/1911.00965v2/source/HochschildCohomologyAndKoszulDuality.tex`,
lines 468--498 and 510--555.  Two-sided base change through the derived
localization gives

```text
Q_L=L tensor_T Q_T tensor_T L,
```

which is therefore a cofibrant model of the restricted diagonal after the
quotient.  The semi-free-resolution note correctly identifies this model with
`P_mu` via `Theta(s d_univ(f))=-u f`.  Hence `Q_L` is not an independently
invented diagonal and is not the invalid standard derived contraction over
`Lambda`.

This establishes the object transported by (2.6).  It does not by itself
identify the value on that object of every morphism transported by the square.

## 4. First exact gap: the reduced-cell calculation

Let `z` be a finite-stage relative singular cochain.  The derived square gives
an abstract class

```text
[kappa_mu(z)] in Hom_D(L^e)(Q_L,L[d])
```

when `z` is a cocycle representing a singular morphism.  To prove strong
canonicality, the proof must identify that class with the class represented by
the signed small map `rho_mu(z)`.

Section 4 does not supply the required identification.  The sentence

```text
apply (2.2)--(2.3) to the two endomorphism actions in (2.7),
evaluate the resulting enveloping Koszul--Moore transform on Q_T
```

does not define a map on a finite-stage bimodule cochain `z`.  Formula (2.3)
defines the twisting-side image `K(g)` of a homogeneous morphism
`g in Y_m(X,Y)` between objects of the Yoneda dg category.  A singular
Hochschild cochain

```text
z:(sJ)^tensor n -> (sJ)^tensor p tensor_E Lambda
```

is instead a morphism in a bimodule resolution/truncation.  The proof gives no
formula inserting this `z` into Keller's
`RHom_A(E,E tensor_A^L -)`, no chosen chain model for the right-derived functor
on that truncation, and no comparison from the resulting restricted category
bimodule morphism to a map on the reduced generator `f in J^vee` of `Q_T`.
This distinction is load-bearing: Keller himself notes that the intermediate
complexes are not automatically explicit because `H` contains a right adjoint;
see his source lines 797--817.

The subsequent calculation does verify an internally consistent separately
defined two-cell map:

- the terminal `J`-output contracts the dual basis to `beta_0^*`;
- the remaining form and input contractions give the displayed word `w_1 f`;
- CKWW's cone homotopy fixes the expected primal-generator relation; and
- `Theta` plus graded bimodule linearity gives the sign `-(-1)^d`.

But CKWW's cone homotopy at source lines 1453--1464 proves the homotopy relation
between stabilization and noncommutative forms for the object functor.  It does
not state that Keller's restricted bimodule morphism has this reduced-cell
component.  Likewise, saying that the enveloping Koszul--Moore functor sends the
coalgebra diagonal to `Q_T` identifies the diagonal object, not the action of
`H(z)` on its reduced cell.  Formula (4.3) consequently calculates the proposed
map after its identification with the lower path has been assumed.

There is a second symptom of the same missing construction.  The derived square
is natural on derived morphisms, whereas Section 4 defines `kappa_mu(z)` for an
arbitrary homogeneous cochain and concludes equality of whole cochain maps by
spanning with basis cochains, most of which are not cocycles.  Passing from the
derived square to such a chain-level map requires precisely the explicit model
of `H` and its comparison on `Q_T` that is absent.

Thus the calculation establishes the right candidate and its signs only
conditionally.  It does not prove that the candidate is Keller's lower-path
image.

## 5. Consequences and sufficient repair

Without the missing reduced-cell comparison, equations

```text
kappa_mu=rho_mu,
[K_z]=[pi_mu^*rho_mu(z)]
```

do not follow.  Hence the weak `B_infinity` quasi-isomorphism has not been
shown to induce Keller's specified `Phi_A`, and the strong theorem is not
certified.

A sufficient repair would construct, for each finite singular form stage, a
chain-level model of the lower-left functor on the bimodule cochain `z` and a
natural comparison with the Koszul--Moore diagonal, then explicitly evaluate
that model on both `1 in E` and `f in J^vee`.  Equivalently, it would give a
commutative chain-level category-bimodule diagram whose restriction to `Q_T`
proves that the reduced-cell component of `R_T(H(z))` is exactly
`-(-1)^d w_1 f`, with the form-stage stabilization, opposites, and actual
`mu`-differentials included.  A derived homotopy between the actual lower-path
map and `rho_mu(z)` would also suffice; equality on all non-cocycle basis
cochains is stronger than necessary.

No such comparison appears in the frozen proof or the cited primary sources.

## Audit conclusion

- Lemma 1.1 and the category-level base-change square: **pass**.
- Naturality on derived category bimodules and singular classes: **pass**.
- Avoidance of the acyclic `U_L` standard-derived-tensor contradiction:
  **pass**.
- `Q_L` as the restricted diagonal's cofibrant model: **pass**.
- Identification of the direct reduced-cell formula with Keller's actual
  lower-path class: **not proved**.
- Exact strong split-basic arbitrary-multiplication theorem: **NOT
  CERTIFIED**.

