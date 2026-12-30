# Claims: characteristic-two multiplicative bases and forms

### 1. Completed order-two folds are externally isolated

Status: proved/agent

Statement: Let `A` be a basic finite-dimensional representation-finite
algebra over an algebraically closed field, put `P=ray(A)`, and let a
completed order-two fold furnished by the characteristic-free carrier theorem
have base `b`, loop `r`, support `S`, and nonbase object `x∈S`.  For every
`z∉S`,

```text
P(z,b)r=0,                         rP(b,z)=0,
P(z,b)≠0  ⇒  P(x,z)=0,             P(b,z)≠0  ⇒  P(z,x)=0.
```

The proof reduces every outside contact to a direct entrance or a terminal
factorization through `x`.  Divisor-closed ray sets and zero detection give
honest finite algebra quotients; affine Hom-retract occurrences make all five
possible quotient tables representation-infinite.  The proof and certificate
are characteristic-independent and use no covering theorem, BGRS isolation
lemma, missing-length theorem, or pre-existing multiplicative basis.

Evidence:

- [Human exhaustedness and quotient proof](notes/2026-08-29-215816-completed-fold-isolation.md).
- [Field-independent finite certificate](../../experiments/multiplicative-basis-characteristic-two/fold_isolation_certificate.py).
- [Certificate scope and output](../../results/multiplicative-basis-characteristic-two/fold-isolation-certificate.md).
- [Compact isolation interface](notes/2026-08-30-074120-three-lemma-refactored-closure.md), Section 1.

Dependencies: `multiplicative-basis-away-from-two` Claims 1--6 at the
characteristic-free scopes listed in the proof note

### 2. Characteristic two has an intrinsic marked normal form

Status: proved/agent

Statement: Let `k` be algebraically closed of characteristic two, let `A` be
a basic connected finite-dimensional representation-finite `k`-algebra, and
put `P=ray(A)`.  There is an intrinsic finite set `R(P)` of critical completed
order-two folds and a unique subset `Y⊆R(P)`, relative to the fixed ray
identification, such that

```text
A≅kP_Y.
```

At a fold in `Y` the only new primitive multiplication is the normalized seam
`δβ=δrβ≠0`; every other primitive zero product remains zero.  A terminating
seam rewrite and full fold isolation determine all contextual products.
The ray-indexed basis is normed multiplicative and its intersection with every
radical power is a basis.  The subset `Y` is the zero/nonzero locus of the
exact characteristic-two fold invariant, and

```text
Y=∅  ⇔  A≅kP.
```

Moreover, `A` is standard in the mesh-category sense if and only if `Y=∅`.

Evidence:

- [Three-lemma refactored closure](notes/2026-08-30-074120-three-lemma-refactored-closure.md).
- [Relative contour exactness](../multiplicative-basis-away-from-two/notes/2026-08-30-074022-relative-contour-exactness.md).
- [Direct regression audit](notes/2026-08-30-075105-refactor-regression-audit.md).
- [Mesh standardness is equivalent to ray standardness](../multiplicative-basis-away-from-two/notes/2026-09-01-194156-mesh-standard-iff-ray-standard.md).

Dependencies: 1; `multiplicative-basis-away-from-two` Claims 1--7 and 11 at
the characteristic-free scopes listed in the proof notes

### 3. Matrix units transport the characteristic-two basis

Status: proved/agent

Statement: Every finite-dimensional representation-finite algebra over an
algebraically closed field of characteristic two, without basicness or
connectedness assumptions, has a normed multiplicative basis compatible with
every radical power.  For a basic algebra `B` with its basis from Claim 3,
decorate the rectangular matrix units in the endomorphism algebra of a split
progenerator by the elements of the basic basis.  Matrix multiplication gives
the normed table, and the radical powers are the corresponding rectangular
amplifications of `rad^m B`.

Evidence:

- [Three-lemma refactored closure](notes/2026-08-30-074120-three-lemma-refactored-closure.md), Section 5.
- [Characteristic-free matrix-unit proof](../multiplicative-basis-away-from-two/notes/2026-08-27-112627-normed-basis-standardness-and-matrix-assembly.md), Section 2.

Dependencies: 2
