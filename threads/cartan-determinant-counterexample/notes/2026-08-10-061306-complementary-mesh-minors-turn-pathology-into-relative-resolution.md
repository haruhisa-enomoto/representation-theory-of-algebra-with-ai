# Complementary mesh minors turn pathology into relative resolution

Date: 2026-08-10T06:13:06+09:00

Agent: codex

## Status

The complementary-minor identity and the resulting relative-Auslander
compiler are proved/agent.  The derived-equivalence constraint on higher
cluster-tilting choices is proved/literature.  The exact
`Z D4/<tau^4>` finite screen is verified-computationally over `GF(2)`.  No
Cartan counterexample is obtained: the remaining gate is finite relative
resolution dimension for a negative-minor subset.  Correction: this
`tau^4` category is an abstract mesh screen, not the first standard
torsion-one RFS realization; see the note for Claim 79.

## 1. A complementary-minor identity

Let `A` be a split basic representation-finite selfinjective algebra over
`k`.  Let

```text
G = direct sum of all indecomposable A-modules
```

and let `H` be its Hom-dimension matrix.  Thus `H`, up to transpose, is the
Cartan matrix of the classical Auslander algebra `End_A(G)`.  That algebra
has global dimension at most two, so

```text
det H = 1.                                             (1)
```

Order the nonprojective indecomposables first and the projectives last.  If
`X` is nonprojective, its Auslander--Reiten sequence gives the relation
column

```text
r_X = [tau X]-[E_X]+[X].
```

The proof of Claim 75 gives

```text
H r_X = e_X.                                          (2)
```

Consequently the `X`-column of `H^(-1)` is `r_X`.  In particular, if `J` is
any set of nonprojective indecomposables, then

```text
H^(-1)[J,J] = M[J,J],                                 (3)
```

where `M` is the stable mesh matrix.

Now let `T` be a basic sum of selected nonprojective indecomposables and put

```text
N = A direct_sum T,
Gamma_T = End_A(N)^op.
```

Let `S` be the indices of the summands of `N` inside `G`, and let `J=S^c`.
Since `N` contains `A`, the complement `J` contains only nonprojectives.
The Cartan matrix of `Gamma_T` is the principal Hom submatrix `H[S,S]`, up
to transpose.  Jacobi's complementary-minor identity, (1), and (3) give

```text
det C(Gamma_T)
  = det H[S,S]
  = det(H) det(H^(-1)[J,J])
  = det M[J,J].                                       (4)
```

There is no sign factor in Jacobi's identity for a principal minor.  Formula
(4) is valid before knowing whether `Gamma_T` has finite global dimension.
It converts the determinant side of the hunt into an exact principal-minor
calculation on the stable AR quiver.

## 2. Why higher cluster tilting is too rigid in the first models

If `T` is a stable `d`-cluster-tilting object, then `A direct_sum T` is a
higher cluster-tilting generator-cogenerator and Iyama's higher Auslander
correspondence gives finite global dimension of `Gamma_T`.  This would be an
ideal counterexample compiler if a negative minor occurred.

There is a strong rigidity wall.  Bin--Han--Hu prove that in a finite
Frobenius model, the endomorphism algebras associated with any two stable
`d`-cluster-tilting objects are derived equivalent.  Hence their Cartan
determinants, and by (4) their complementary stable-mesh minors, are equal.
Mutation cannot move a determinant-one cluster-tilting choice to a negative
choice.

Literature locator: Bin--Han--Hu, *Higher cluster tilting objects in locally
finite triangulated categories*, arXiv:2607.19916v1, source lines
2657--2728, especially Theorem B and its CM-finite/selfinjective corollary.

The durable `D4` screen makes the wall concrete.  In the standard mesh
category of

```text
Z D4 / <tau^4>
```

over `GF(2)`, number the vertices by `4p+i`, with centre `i=1`, leaves
`i=0,2,3`, and `p` modulo four.  Among all 1,820 four-subsets, the
complementary-minor distribution is

```text
-2:    8
-1:  258
 0: 1396
+1:  158.
```

Thus negative orientation is abundant.  But the exact mesh-category Hom
matrix identifies the 50 type-`D4` cluster-tilting subsets, and every one of
them has minor `+1`.  The canonical slice `{0,1,2,3}` has minor `+1`, while

```text
{0,1,2,9} has minor -1,
{0,2,3,5} has minor -2.                               (5)
```

Both negative atoms are necessarily non-cluster-tilting.  The computation,
full conventions, and verifier are in
[`rfs-mesh-minor-d4-r4-gf2.md`](../../../results/cartan-determinant-counterexample/rfs-mesh-minor-d4-r4-gf2.md).

## 3. The relative-resolution compiler

Cluster tilting is sufficient for finite global dimension but not necessary.
For an arbitrary selected `T`, put `N=A direct_sum T` as above.  Because `A`
is selfinjective, `N` is a generator-cogenerator.  Standard relative
Auslander theory gives the following sufficient condition:

```text
every A-module has a finite add(N)-resolution of uniformly bounded length
    => gldim End_A(N) < infinity.                      (6)
```

Indeed, right `add(N)`-approximations may be chosen epimorphic because `A`
is a summand of `N`.  Applying `Hom_A(N,-)` turns their kernels into
projective syzygies over `End_A(N)`.  A uniform relative-resolution bound
therefore gives a uniform projective-dimension bound, with the usual two
initial presentation steps for an arbitrary endomorphism-algebra module.

The decisive point is that the recursion in (6) is visible in the stable
triangulated category.  If

```text
0 -> K_X -> N_X -> X -> 0
```

is a right `add(N)`-approximation sequence, then after deleting projective
summands it gives a triangle

```text
K_X -> T_X -> X -> Sigma K_X,
```

where `T_X` belongs to `add(T)`.  Thus the next relative kernel is, stably,
the shifted cone of a right `add(T)`-approximation.  Finite relative
resolution is equivalent to termination of this approximation-cone
dynamics for every starting object.  Finiteness of the indecomposable types
makes this a finite combinatorial recursion on multiplicity vectors, but it
does not force a nonterminating recursion to be periodic: multiplicities can
grow, as in Claims 72--74.

Combining (4), (5), and (6) gives a sharply localized abstract target.  The
`tau^4` mesh screen itself must not be promoted automatically to a standard
RFS host: standard type `(D_n,s,1)` has period `s(2n-3)`, so the first
torsion-one `D4` host has period five.  The corrected construction steps are:

1. choose a finite algebraic triangulated category with an actual Frobenius
   or selfinjective realization;
2. choose a negative complementary-minor object `T`;
3. prove that its right-approximation cone dynamics terminate;
4. then `End_A(A direct_sum T)` has finite global dimension and negative
   Cartan determinant.

Claim 79 performs the first corrected realization test on type `(D4,1,1)`,
with stable quiver `Z D4/<tau^5>`.  Negative singletons and pairs occur, but
all their symmetry orbits have expanding relative-kernel recurrences.

The same construction works at unrestricted rank and with any finite
translation quiver carrying a negative complementary mesh minor.

## 4. Relation to the requested pathology-first pattern

This is closer to the Han-counterexample architecture than the full
CM-Auslander compiler.  The pathological input is not a negative determinant
of the whole triangulated category.  It is the pair

```text
(finite algebraic triangulated category, selected object T)
```

with two properties:

```text
complementary mesh minor of T is negative,
right-add(T) approximation cones terminate.
```

The first property is purely AR-combinatorial and is already present in the
small standard `D4` category.  The second is genuinely homological and
depends on the triangulated cone structure.  This is exactly where a
nonstandard triangulated category, a deformed mesh relation in
characteristic two, an orbit construction, or a folding construction could
alter the outcome without having to discover a final quiver by brute force.

Once those two categorical properties are proved in a category satisfying
the hypotheses of a realization theorem, that theorem supplies the finite
selfinjective host and relative Auslander theory supplies the ordinary
finite-global-dimension endomorphism algebra.  Realizability is a genuine
hypothesis, not a formal consequence of having written down a finite mesh
category.  Only then is a quiver-and-relations presentation needed for
certification.

## Canonical implications

- For a split representation-finite selfinjective host, every partial
  generator `A direct_sum T` has Cartan determinant equal to a complementary
  principal minor of the stable mesh matrix.
- Negative minors already occur in the smallest non-type-`A` standard
  examples, so a negative orientation atom no longer has to be invented.
- Higher cluster-tilting choices are a poor foreground target in the first
  ADE models: derived equivalence freezes their determinant, and the exact
  `D4/<tau^4>` cluster-tilting class has determinant one.
- The live theory-first task is to construct terminating relative
  approximation-cone dynamics for a negative, non-cluster-tilting subset.
  This is an unrestricted-rank triangulated-pathology problem rather than a
  blind quiver search.
