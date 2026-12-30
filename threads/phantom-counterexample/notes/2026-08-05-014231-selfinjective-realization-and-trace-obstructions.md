# Selfinjective realization and trace obstructions

Date: 2026-08-05T01:42:31+09:00
Agent: codex

## Status and scope

This note audits whether the Krah phantom or its KLS periodization can be the
stable category of an ordinary finite-dimensional selfinjective algebra.  It
separates three issues that had been conflated: vanishing triangulated
`K_0`, one-periodicity, and Hochschild invisibility.

Cartan unimodularity alone is no obstruction: a nonsemisimple symmetric
algebra can have zero stable `K_0`.  The actual one-period obstruction is
stronger--a nonzero one-periodic stable module category always has nonzero
`K_0`.  Without periodization, properness rules out realizing Krah's phantom
as a whole stable module category.  In every period, a symmetric realization
also retains a nonzero degree-zero/one singular-Hochschild trace defect.

These are durable closures, not a new counterexample and not campaign
completion.

## 1. Unimodular Cartan matrices do occur for symmetric algebras

For a finite-dimensional selfinjective algebra `R`,

```text
K_0(stmod R) = coker(C_R: Z^r -> Z^r),                     (1)
```

where `C_R` is the Cartan matrix.  This is triangulated `K_0`, not the split
Grothendieck group of the additive stable category.

There is no general symmetric-algebra obstruction to the cokernel in (1)
vanishing.  Let `B=CQ/(a^2,ca)`, where `Q` has a loop `a` at vertex `2` and
two arrows `b,c:1->2`; paths are written left to right.  A basis is

```text
e_1,e_2,a,b,c,ba,
```

and, in the convention used here,

```text
C_B = [1 0; 3 2].
```

The trivial extension `R=T(B)` is nonsemisimple symmetric and

```text
C_R=C_B+C_B^T=[2 3;3 4],       det(C_R)=-1.                (2)
```

Thus `K_0(stmod R)=0`.  In particular, the zero `K_0` of a universal
phantom cannot by itself exclude a symmetric stable realization.

## 2. The one-periodic obstruction

Suppose `R` is finite dimensional and selfinjective and its stable
suspension is isomorphic to the identity.  For every nonprojective simple
`S`, its minimal syzygy then satisfies

```text
Omega(S) ~= S.
```

Stable isomorphism is actual isomorphism here because both modules have no
projective summand.  Hence the projective cover of `S` has radical `S` and
no other composition factor.  Blockwise, every connected nonsemisimple
block is therefore Morita equivalent to `C[epsilon]/(epsilon^2)`.  It follows
that

```text
K_0(stmod R) ~= (Z/2)^s,                                  (3)
```

where `s` is the number of nonsemisimple blocks.

The exact KLS singularity category is nonzero, one-periodic, and has zero
triangulated `K_0`.  Equations (1)--(3) therefore prove that it is not the
stable module category of any finite-dimensional selfinjective algebra.
This is stronger than a Cartan-determinant argument and does not assume
symmetry.

## 3. The unperiodized phantom is too proper

Krah's phantom `P` is proper: for any two objects, the sum of the dimensions
of all shifted Hom-spaces is finite.  In contrast, let `R` be a
nonsemisimple selfinjective algebra and choose a nonprojective simple `S`.
Its minimal projective resolution is infinite.  Each nonzero projective term
has a simple top `T` with

```text
Ext_R^n(S,T) != 0.
```

There are only finitely many simples, so one `T` occurs for infinitely many
`n`.  Consequently `stmod R` is not proper in the above total-Hom sense.
Thus the nonzero phantom `P` itself cannot be the whole stable category of a
finite-dimensional selfinjective algebra, independently of `K_0`.

## 4. Symmetric stable categories retain a trace defect

For a finite-dimensional algebra `R`, the Wang--Angeleri
Hügel--Koenig singular-Hochschild sequence contains

```text
0 -> HH_1(D_sg,dg(R)) -> HH_0(R) --tau_R--> D HH_0(R)
  -> HH_0(D_sg,dg(R)) -> 0.                                (4)
```

Wang--Liang identify the rank of `tau_R` with the rank of the Cartan matrix;
see arXiv:2606.11641v1, `shh.tex` lines 492--545 and 713--745.  If `R` is
symmetric, the symmetrizing form identifies `dim HH_0(R)=dim Z(R)`, and the
Cartan rank is the dimension of the projective center.  The latter facts are
reviewed in Liu--Zhou--Zimmermann, *Higman ideal, stable Hochschild homology
and Auslander--Reiten conjecture*, derivative lines 259--326 and 351--371.

For a connected nonsemisimple symmetric algebra, the identity is not in the
projective center, so

```text
dim HH_0(D_sg,dg(R))
 = dim HH_1(D_sg,dg(R))
 = dim Z(R)-rank(C_R) > 0.                                 (5)
```

Therefore a nonzero symmetric stable category can never be completely
Hochschild-homology invisible: degrees zero and one retain the stable-center
trace defect.  In higher degrees the same source gives

```text
HH_p(D_sg,dg(R)) ~= HH_{p-1}(R),       p>=2.                (6)
```

Thus a hypothetical symmetric Han/Happel construction from a phantom would
still have to accommodate the forced low-degree residue (5), even if all
groups in (6) vanished.

## 5. Endomorphism algebras of generator folds are not selfinjective

The following general lemma repairs the gap in trying to extend P7's
one-period exact-sequence argument to longer folds.

**Lemma.** Let `Lambda` be a finite-dimensional Iwanaga--Gorenstein algebra
which is not selfinjective.  If `M` is a generator and
`add(M) subset Gproj(Lambda)`, then `B=End_Lambda(M)` is not selfinjective.

Indeed, because `Lambda in add(M)`, the restricted Yoneda functor

```text
F=Hom_Lambda(M,-)
```

is fully faithful.  If `B` were selfinjective, then

```text
F(D Lambda)=Hom_Lambda(M,D Lambda) ~= D M
```

would first be an injective `B`-module: the generator summand makes `M` a
projective module over `B`, and tensor--Hom adjunction transfers injectivity
of `D Lambda`.  Selfinjectivity of `B` would make it projective.  Projectives
lie in the image of `add(M)`,
so full faithfulness would give `D Lambda in add(M)`.  Hence `D Lambda` is
Gorenstein-projective.  Iwanaga--Gorensteinness also gives it finite
projective dimension, and a Gorenstein-projective module of finite
projective dimension is projective.  Thus `D Lambda` would be projective and
`Lambda` selfinjective, a contradiction.

Every pure finite-period KLS fold uses such a generator inside the
Gorenstein-projectives of a nonselfinjective IG ambient algebra.  Therefore
all of its fold-endomorphism algebras, including the formerly undecided
period-two case, are nonselfinjective.  The old P7 Hom-resolution proof
remains valid in period one but must not be iterated through a longer fold
without additional Ext exactness; the lemma is the uniform replacement.

## Canonical implications

- Do not use Cartan unimodularity alone to exclude a symmetric stable
  realization; (2) is an explicit counterexample to that heuristic.
- The exact one-periodic KLS singularity category nevertheless has no
  finite-dimensional selfinjective stable realization, by (3).
- The proper unperiodized Krah phantom is not the whole stable category of a
  finite-dimensional selfinjective algebra.
- No standard finite-period fold-endomorphism algebra in the current KLS
  construction is selfinjective, in every period.
- Any remaining selfinjective compiler must be genuinely different from an
  endomorphism algebra of a generator in the present IG ambient category.
- Any symmetric compiler necessarily has the nonzero trace residue (5).
