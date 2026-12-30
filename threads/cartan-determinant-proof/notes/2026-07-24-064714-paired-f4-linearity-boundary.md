# Paired F4 monad and resolution-linearity boundary

Date: 2026-07-24T06:47:14+09:00
Agent: codex

## Outcome

The paired finite-field route needs more than an augmented monad, matched
projective-to-simple top maps, and a bounded resolution pattern.  These
structures, considered side by side after restriction to the semisimple
quotient, admit an exact determinant-negative model.  Their first
incompatibility is already the `A`-linearity of the first resolution map.

Over `F_4`, Claim 29 identifies the sign of the projective/simple
comparison on

```text
K_1(F_4)^n=(F_3)^n
```

with `det C(A)`.  Matching the projective and simple factors does remove
the semisimple relabeling ambiguity on the relative determinant line, but
it does not orient the radical contribution.

For an actual finite-global-dimension algebra, the unresolved finite-field
target is a sign-refined homotopy-coherent comparison between the canonical
bar resolution and a finite `A`-projective simple resolution.  The
orientation character of that comparison is already `det C`; merely
asserting that it is trivial is equivalent to the conjecture.

## A determinant-negative augmented monad

Let

```text
S=F_4 direct-sum F_4,
C_-=[[2,3],
     [3,4]],
R=C_--I=[[1,3],
         [3,3]].
```

Choose an `S`-bimodule `J` with dimension matrix `R` and form

```text
A_-=S direct-sum J,       J^2=0.
```

This is a genuine finite-dimensional split-basic algebra.  The functor

```text
T=A_- tensor_S -
```

is a strictly associative augmented monad on `S`-modules.  Its unit is
`S -> A_-`, its augmentation is `A_- -> S`, and the latter gives the
matched projective-cover maps

```text
A_-e_j -> S_j.
```

Thus the multiplication, unit, augmentation, top transformations, and
ordinary module flags all exist.  Nevertheless

```text
det C_-=-1,
C_- mod 3=diag(-1,1),
```

so the induced permutation of `(F_3)^2` is odd.

The precise failure is perfection.  In the normalized relative bar
resolution,

```text
Tor_d^(A_-)(S,S)=J^(tensor_S d)       for d>=1.
```

The matrix `R` is strictly positive, hence every tensor power is nonzero
and the simples have infinite projective dimension.

The loop-free square-zero algebra with Cartan matrix

```text
[[1,2],
 [1,1]]
```

gives the same multiplication-versus-perfection boundary without loops.

## The semisimple swap cancels only relatively

In projective and simple coordinates put

```text
L_P=K_1(F_4)^n,
L_S=K_1(F_4)^n,
O_rel=det(L_S) tensor det(L_P)^(-1).
```

For `A=S`, the top maps identify the two coordinate systems.  A factor
permutation `W` acts on `O_rel` by

```text
det(W) det(W)^(-1)=+1.
```

The matched top maps therefore eliminate the separate-orientation
objection from Claim 29.  The negative algebra `A_-` shows that the radical
sector can still carry an odd relative comparison.

## Adding the complete bounded rank pattern

Keep the genuine monad `T` above and use Claim 12's finite matrices

```text
B_0=I,
B_1=[[0,2],[2,0]],
B_2=[[5,1],[1,3]],
B_3=[[6,0],[0,5]],
B_4=[[0,4],[4,0]],
B_5=[[4,0],[0,1]].
```

They satisfy

```text
sum_d (-1)^d B_d=C_-^(-1).
```

Starting with `X_0=I`, set

```text
X_(d+1)=C_-B_d-X_d.
```

The resulting nonnegative matrices are

```text
X_0=[[1,0],[0,1]],
X_1=[[1,3],[3,3]],
X_2=[[5,1],[5,3]],
X_3=[[8,10],[14,12]],
X_4=[[4,5],[4,8]],
X_5=[[8,3],[12,4]],
X_6=0.
```

Thus

```text
C_-B_d=X_d+X_(d+1)                                   (1)
```

in every degree.  Split each underlying `S`-linear free-monad term
according to (1), and use the identity from its `X_d` summand to the
preceding `X_d` summand.  This gives a bounded split exact complex

```text
0 -> T F_(B_5) -> ... -> T F_(B_0) -> Id -> 0
```

after forgetting to `S`.  Because all displayed `C_-` and `B_d` are
symmetric, the opposite-side rank data terminate as well.

Hence the following data coexist with the odd sign:

- a genuine finite augmented monad with multiplication and matched tops;
- free-monad terms with the entire Claim 12 rank pattern;
- a bounded natural split resolution after restriction to `S`; and
- terminating left and right numerical syzygy recurrences.

This combined object is not an algebra counterexample because its
differentials are not `A_-`-linear.

## The first A-linear lift is impossible

The augmentation kernel is `J`.  Since `J^2=0`, it is semisimple with
simple-multiplicity matrix

```text
top(J)=X_1=C_--I.
```

Use the campaign's row-simple/column-projective convention.  On input
`S_j`, the proposed degree-one free term is

```text
direct-sum_i P_i^(B_1(i,j)).
```

Its top has multiplicity column `B_1(-,j)`, while the target `Je_j` has
multiplicity column `(C_--I)(-,j)`.  An `A_-`-linear surjection onto
`Je_j` would therefore require

```text
B_1>=C_--I
```

entrywise.  But

```text
B_1=[[0,2],[2,0]],
C_--I=[[1,3],[3,3]],
```

and both diagonal inequalities already fail.  No first `A_-`-linear
syzygy map with these free multiplicities exists.

This proves a stronger boundary than failure of a later coherence diagram:
the same multiplication and bounded rank pattern cannot even begin to form
the desired module resolution.

Claim 12 supplies the complementary failure.  Its finite square-zero DGA
has the bounded derived data but its completed cobar has
infinite-dimensional degree-zero cohomology, so there is no finite
ordinary augmented monad realizing that data.  The two negative models
therefore meet at the exact seam

```text
finite multiplication + finite rank resolution after forgetting to S
                         versus
an A-linear resolution using that same multiplication.
```

## Flag, building, and simple-homotopy limits

Waldhausen additivity records

```text
C=I+(C-I),
C sum_d(-1)^dB_d=I,
```

but does not control the parity of the resulting permutation on `K_1`.
Even over the semisimple category in characteristic two,

```text
0 -> Id -> Id direct-sum Id -> Id -> 0
```

is a natural exact sequence while the middle functor acts on
`F_4^x=F_3` by inversion, an odd permutation.  Thus ordinary exact and
2-Segal additivity alone cannot supply the sign.

Untwisted Hall homotopy cardinality uses the constant local system and
forgets determinant characters.  A hypothetical determinant-twisted
refinement would recover the discrepancy `det C mod 3` on the top
character line but would still need a canonical trivialization.

Central scalars act trivially on the ordinary `F_4` Tits building, so its
untwisted Steinberg module does not itself retain the needed scalar
character.  This does not mean that every noncentral representative of a
determinant class acts trivially.

Every `F_4`-linear automorphism of a finite-dimensional vector space is an
even permutation of its underlying additive set: transvections and
coordinate swaps have `6*4^(d-2)` transpositions for `d>=2`, while
nontrivial diagonal scalars act in three-cycles.  Lifting to the additive
set therefore erases, rather than orients, the parity on `F_4^x`.

Finally, a factorization of `C mod 3` into transvections exists exactly
when `det C=1`; stipulating such a factorization or an oriented bordism is
again equivalent to the desired conclusion.

## Precise remaining finite-field target

For this route, a paired simple structure would consist of:

1. a finite `A`-projective replacement of `S`;
2. a homotopy-coherent comparison with the augmented bar resolution using
   the same multiplication and unit;
3. normalization by the projective-to-simple top maps;
4. coherence under refinement, direct sum, and cell interchange; and
5. a trivialization of the induced determinant-character local system on
   the relative projective/simple `K_1(F_4)` line.

Perfection gives the finite replacement, and standard comparison theory
gives noncanonical maps and homotopies.  It does not give item 5.  The
obstruction character of item 5 is

```text
det C in {+1,-1}.
```

The radical-square-zero model fails item 1.  Claim 12 fails to provide the
finite ordinary monad needed for items 1--3.  Semisimple algebras have the
positive normalized orientation.  Actual cyclic finite-global-dimension
examples show that any successful comparison must allow genuine
homotopy-coherent cyclic cancellation rather than a strict finite bar
contraction.

This is a precise target for the paired finite-field route, not a theorem
that every possible proof must have this form.

## Verification

Run

```text
uv run python \
  .research-scratch/cartan-determinant-proof/f4-paired-orientation/\
  verify_paired_boundaries.py
```

The verifier checks the negative determinant and odd permutation, both
Euler inverse identities, every equation (1), nonnegativity and
termination of the split syzygy matrices, the two diagonal top deficits,
strict positivity of the radical matrix and its first eight powers, and
the additive-set parity of all `180` elements of `GL_2(F_4)`.

An independent internal audit checked the Tor calculation, the split
complex, the row/column conventions in the `A`-linearity obstruction, and
the general finite-set parity proof.

## Canonical implications

- Add Claim 32: paired monad and bounded rank data first fail at
  `A`-linearity in the determinant-negative combined model.
- Treat the projective/simple top maps as removing semisimple relabeling
  only on the relative orientation line.
- Exclude unsigned flags, untwisted buildings, additive-set lifts, and
  split resolutions after forgetting to `S` from the paired `F_4` route.
- Refine its remaining burden to a sign-refined homotopy-coherent
  bar-to-finite-resolution comparison using the same multiplication.
