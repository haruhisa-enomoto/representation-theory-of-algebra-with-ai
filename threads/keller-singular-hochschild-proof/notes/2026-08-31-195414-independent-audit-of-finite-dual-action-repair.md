# Independent correctness audit of the finite-dual action repair

Date: 2026-08-31T19:54:14+09:00
Agent: Codex (`/root/keller_finite_dual_auditor`)

## Scope and method

This is a mathematical-correctness audit of frozen commit
`1e41492bbcd8167098b924c1468689789ecc2aa0`, chiefly
[`2026-08-31-192711-finite-dual-koszul-moore-action-repair.md`](2026-08-31-192711-finite-dual-koszul-moore-action-repair.md).
The exact statement under audit is the strong Keller singular-Hochschild
conjecture for every finite-dimensional split basic algebra over an arbitrary
field, with arbitrary radical multiplication: the constructed isomorphism in
`Ho(B_infinity)` must induce Keller's specified map `Phi_A`.

I first read the frozen repair, the category-Morita, semi-free, weak-comparison,
and split-normalization inputs, and the cited Wang, Keller, CKWW, and
Chen--Li--Wang source passages.  I reached the provisional verdict below before
opening any earlier audit report or historical candidate repair.  I then used
those records only as a regression checklist.  This report audits correctness,
not exposition, novelty, the manuscript, or any broader algebraic scope.

## Verdict

**FAIL / NOT CERTIFIED.**

The finite-stage syzygy map is legitimate, and the proposed construction avoids
the previously rejected standard derived tensor involving the acyclic object
kernel `U_L`.  The first load-bearing gap is nevertheless Lemma 2.1 and its use
in (3.7).  Formula (2.5) proves the elementary finite transpose of
`1_N tensor a`; it does not construct the required dg-natural comparison between
Keller's restricted right-adjoint category kernel

```text
R_T(X)(M,N)=RHom_A(M,N tensor_A^L X)
```

(after restriction and the fixed opposites) and the enveloping
Koszul--Moore object `K^e(DX)`.  In particular, the proof supplies neither the
comparison map on chosen bar/cofree replacements nor a commutative square
showing that `R_T(a)` is carried to `K^e(Da)`, with both `T`-actions and the
right-adjoint totalization included.

This is not a merely omitted label.  The balanced-tensor/cotensor transpose
controls the tensor factor inside Keller's formula, whereas Keller's `H=F^!G^*`
also contains `RHom`, hence the right adjoint `F^!`.  Keller explicitly warns
that this right adjoint is why the intermediate complexes are not automatically
explicit or cofibrant (arXiv:1809.05121v10, TeX lines 797--817).  Keller's
Koszul--Moore paper proves that the enveloping twisting functor sends the
coalgebra diagonal to a resolution of the algebra diagonal
(arXiv:1911.00965, TeX lines 468--555); it does not identify that functor with
this `F^!G^*` action on an arbitrary bimodule morphism.  CKWW likewise construct
the main and appendix equivalences, but do not state the needed mate square.

A simple type check exposes what remains to be proved.  At `X=A` and
`M=N=E`, the bar model for the restricted `RHom` is a one-sided model of the
regular `T`-module, while `K^e(DA)=Q_T` is a two-sided cofibrant resolution.
They are related by the augmentation `Q_T -> T`, not identified term by term by
the pairing (2.5).  For general `X` the repair must construct the analogous
natural comparison and prove compatibility with morphisms.  The sentence that
(2.5) "identifies the whole bar complex" does not do this.  Consequently the
central equality

```text
[Gamma_p(z)] = the CKWW-Morita restriction of Keller's p^*H([z])
```

in (3.7) remains unsupported.  The theorem is not refuted; the frozen proof
does not certify it.

## Detailed findings

### 1. Wang's finite syzygy representative: passes

For a stage-`p` cocycle of degree `d=n-p`, the bimodule extension of

```text
z:(sJ)^tensor n -> (sJ)^tensor p tensor_E Lambda
```

does descend to a homogeneous map

```text
bar(z):Omega_sy^n -> Omega_sy^p
```

once the stalk degrees `-n` and `-p` are retained.  A coboundary factors through
the projective bar term, and the next form-stage representative is the lift
through the two syzygy sequences.  This is exactly Wang's construction at
arXiv:1801.07990v1, TeX lines 485--518.  The relative `E=k^r` version has the
same proof because the normalized relative bar terms are projective, and all
terms are finite-dimensional.  Finite duality therefore gives the correctly
reversed degree-`d` bicomodule map

```text
D bar(z):D Omega_sy^p -> D Omega_sy^n.
```

The fixed `A=Lambda^op` transpose is necessary but is consistent with the
already established right-form convention.

### 2. Lemma 2.1: does not prove the Keller comparison

The cell identity (2.5) and the duality between a finite balanced quotient and
the corresponding cotensor equalizer are correct.  They show that the map on
the tensor factor transposes to `Da`, and the internal and external bar faces
transpose to multiplication/comultiplication and action/coaction faces.

What is missing is the load-bearing next step.  No map or zigzag is defined
between the product-totalized bar model of `RHom_A(M,N tensor_A^L X)` and the
category bimodule represented by `K^e(DX)`.  In particular, the proof does not
check:

- the pre- and postcomposition actions giving the two `T`-actions;
- the left/right-module duality and final opposite needed to compare with the
  selected covariant CKWW Morita functor;
- the passage from the elementary tensor--cotensor mate to Keller's right
  adjoint `F^!`; or
- naturality of the comparison in a bimodule morphism `a`.

The earlier morphism-level `chi` formulas do prove a dg-natural comparison for
the selected CKWW functor on Yoneda *category morphisms*.  They do not supply
this new comparison for Keller's finite-stage *bimodule morphism* through
`F^!G^*`.  Thus the paragraph after Lemma 2.1 cannot be used to fill the gap.

### 3. Localized dual syzygies and the maps `b_q`: pass as a standalone construction

The dual `D B_q` of a finite relative bar term is a cofree `C^e`-bicomodule.
Under enveloping Koszul--Moore duality its image lies in the thick subcategory
generated by the augmentation module `E`; two-sided extension along `T->L`
kills it because CKWW's derived localization kills `E`.  Thus the dual syzygy
triangle does give a one-step isomorphism

```text
S_(q+1) -> S_q
```

and iteration has the claimed direction `b_q:S_q->S_0`.  At `q=0`,
`D Lambda=C`, so `S_0=Q_L`.

CKWW's cone roof and degree-`-1` homotopy (arXiv:2109.11278v3, TeX lines
1420--1465) represent the stabilization isomorphism and its inverse with the
stated orientation.  Hence the `b_q` exist in `D(L^e)`, and their roof models
are sufficiently specified to define the derived composite below.  This
standalone conclusion does not identify that composite with Keller's action;
that identification still depends on Lemma 2.1.

### 4. The composite `Gamma_p(z)`: defined, but not proved to be Keller's lower path

Using the preceding derived isomorphisms, the expression

```text
epsilon_Q[d] b_n K^e(D bar(z)) b_p^(-1)
```

is a well-defined morphism `Q_L -> L[d]` in `D(L^e)`, and naturality of the
syzygy triangles makes its class stable under Wang stabilization.  What fails
is precisely equation (3.7): without the missing mate comparison, this is a
Koszul--Moore transform of the finite dual syzygy map, not yet a proved model
of Keller's quotient-defined lower path.

### 5. Reduced-cell value, sign, and arbitrary multiplication

The proposed value is internally consistent with the certified small-model
calculation.  Finite transpose gives the input word, form contractions give
the ghost word, and the ordered coevaluation
`sum_i m_i tensor f_i` gives the terminal `beta_0^*`.  CKWW's cone homotopy
contributes the outer minus sign, while crossing the reduced degree-one cell
with a degree-`d` map contributes `(-1)^d`.  Together with
`Theta(s d_univ(f))=-u f`, this gives

```text
-(-1)^d w_1 f.
```

This agrees with Chen--Li--Wang's suspended coordinate convention at
arXiv:2007.06895v3, TeX lines 3771--3778, and their primal-generator formula at
lines 3843--3882.  The arbitrary multiplication `mu` is present in the reduced
coproduct of `C`, hence in the twisting and syzygy differentials; it is not
silently replaced by the square-zero differential.

Even granting this calculation of the Koszul--Moore-side composite, it cannot
repair (3.7): the same two-cell values have not been shown to be those of
Keller's actual `F^!G^*` image.  Thus (4.6) may identify the constructed
Koszul--Moore class with `rho_mu`, but it does not certify that class as
Keller's lower path.

### 6. Noncircular quasi-isomorphism and normalization: pass

The weak comparison remains independent of canonicality.  The semi-free
resolution gives a bar deformation retract, `rho_mu` is a graded isomorphism
and a cochain map, and

```text
F_1^mu=pi_mu^* rho_mu
```

is therefore a quasi-isomorphism without using Keller's invertibility theorem.
The split triangular normalization is also independent of Lemma 2.1: for
`E=k^r` its two strict `B_infinity` restriction maps induce the identity on the
same singular bimodule Ext group.  It preserves Keller's specified map if the
relative comparison is first identified with that map, but it cannot supply
the missing identification.

## Regression checklist

The earlier reports do not change the provisional verdict.

- The rejected formula using standard derived tensor with the acyclic
  `U_L` is not used here; that regression is closed.
- The category-Morita base-change square and `Q_L` as its restricted diagonal
  survive.
- The morphism-level `chi` formulas, all-stage stabilization, arbitrary-`mu`
  differentials, and signed candidate cell values survive.
- The former finite-stage gap has been narrowed to a concrete map
  `K^e(D bar(z))`, but the proof still does not identify this map with the
  right-adjoint `F^!G^*` image.  Lemma 2.1 asserts exactly that missing step
  without constructing the required category-bimodule comparison.

## Audit conclusion

- Finite Wang syzygy map and its degree/side reversal: **pass**.
- Localized dual syzygy triangles and direction of `b_q`: **pass**.
- Existence of `Gamma_p(z)` as a Koszul--Moore-side derived morphism: **pass**.
- Identification of `Gamma_p(z)` with Keller's specified lower path: **not
  proved**.
- Signed two-cell candidate, arbitrary multiplication, weak quasi-isomorphism,
  and split normalization: **survive**, but do not close the preceding gap.
- Exact strong split-basic arbitrary-multiplication theorem: **FAIL / NOT
  CERTIFIED**.

The strong theorem remains open at the evidence level audited here.  This
report finds no counterexample.
