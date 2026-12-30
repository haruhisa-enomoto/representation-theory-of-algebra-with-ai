# The finite subsequence-kernel theorem

Date: 2026-08-12T21:04:38+09:00
Agent: codex
Type: theorem
Strand: BIP-I / ORI-KERNEL

## Summary

Fix `r>=0`.  This note proves that the rank-`r` defect for image closure on
an arbitrarily oriented path is a universal weighted subsequence statistic
of order at most `2r`.

For a word `u in {L,R}^m`, define a nonnegative integer `K_(r,m)(u)` inside
the single finite path `A_(m+1)`: it is the number of non-image-closed
`r`-sets of intervals whose union of boundary cuts is all of `[m]`.  Then,
for every orientation word `w=w_1...w_(n-1)`,

```text
F_r(w):=binom(n(n+1)/2,r)-[q^r]R_I(Q_w;q)

 =sum_(m=0)^(min(2r,n-1))
   sum_(u in {L,R}^m)K_(r,m)(u) N_u(w),            (1)
```

where `N_u(w)` is the number of subsequences of `w` equal to `u`.

Thus one finite nonnegative kernel, supported in lengths at most `2r`,
governs the rank-`r` coefficient in every path length and every orientation.
This is stronger than merely saying that the Fourier degree is at most
`2r`: it identifies the coefficient as an element of the noncommutative
subsequence-count algebra with nonnegative integral kernel.

There are immediate exact numerical consequences.  If the orientations are
prefixes of a fixed period-`d` infinite word, then

```text
[q^r]R_I(Q_n;q)
```

is an exact quasipolynomial in `n`, of period dividing `d` and degree exactly
`2r`.  Equivalently, each residue class modulo `d` is a degree-`2r`
polynomial, the sequence is annihilated by

```text
(E^d-1)^(2r+1),                                    (2)
```

and its ordinary generating function has denominator dividing

```text
(1-t^d)^(2r+1).                                    (3)
```

In particular:

- every fixed coefficient for the linear orientation is an exact polynomial
  of degree `2r` and is determined by `2r+1` values;
- every fixed coefficient for the bipartite orientation is an exact parity
  polynomial of degree `2r` and is determined by `2r+1` values in each
  parity.

These are finite identities, not asymptotic statements.  The theorem is
`proved/agent` and field-independent.

## 1. Boundary cuts

Let the arrow cuts of `A_n` be `[n-1]`.  For an interval `I=[a,b]`, put

```text
beta(I)=({a-1} if a>1) union ({b} if b<n).          (4)
```

For a set `C` of intervals, write

```text
B(C)=union_(I in C)beta(I).                         (5)
```

If `|C|=r`, then `|B(C)|<=2r`.

Suppose

```text
B(C)={t_1<...<t_m}.
```

Compress `C` to intervals of `A_(m+1)` by replacing

```text
a=1       by bar a=1,
a-1=t_p   by bar a=p+1,

b=n       by bar b=m+1,
b=t_q     by bar b=q.                              (6)
```

Every internal endpoint cut of an interval in `C` belongs to `B(C)`, so (6)
is defined.  Boundary cuts, together with the two exterior flags, determine
an interval uniquely; hence compression is injective on `C`.  Its image
`bar C` satisfies

```text
B(bar C)=[m].                                       (7)
```

Conversely, for every `m`-subset `B={t_1<...<t_m}` of `[n-1]`, formula (6)
is a bijection between

```text
{r-sets C in A_n:B(C)=B}
```

and

```text
{r-sets bar C in A_(m+1):B(bar C)=[m]}.            (8)
```

## 2. Compression preserves image closure

Give the compressed path the orientation word

```text
w|_B=w_(t_1)...w_(t_m).                            (9)
```

Claims 60 and 63 show that compression preserves every rooted image circuit.
Here is the mechanism.  A rooted circuit splits into a q-stem and an s-stem.
At a root's left boundary, q-extension and s-extension require opposite
arrow directions, so some premise exposes that left endpoint; dually, some
premise exposes the right endpoint.  Every internal q- or s-stem test is also
made at a premise's left cut or right cut.  The complete circuit criterion
therefore uses only:

- the order of the cuts belonging to the premises;
- their `L/R` labels;
- whether a premise reaches the exterior boundary.

All three data are preserved by (6) and (9).  Thus, for every `S subseteq C`
and every possible root, `(S,J)` is a rooted circuit before compression if
and only if its compressed pair is a rooted circuit afterward.  Since `C`
is nonclosed exactly when it contains the premise set of a rooted circuit,

```text
C is image-closed for w
 iff bar C is image-closed for w|_B.                (10)
```

This is the point at which boundary cuts, rather than ordinary endpoint
coordinates, are essential: numerical gaps between cuts carry no further
closure information.

## 3. The universal kernel

For `u in {L,R}^m`, define

```text
K_(r,m)(u)=# {C subseteq Int(A_(m+1)):
                   |C|=r,
                   B(C)=[m],
                   C is not image-closed for u}.   (11)
```

This is a nonnegative integer determined by a finite path depending only on
`r` and `m`.  It is zero for `m>2r`.

Partition all `r`-sets of intervals in `A_n` by their boundary-cut set `B`.
For a fixed `B`, the bijection (8) and closure equivalence (10) say that the
number of nonclosed sets in that part is exactly

```text
K_(r,|B|)(w|_B).                                   (12)
```

Summing (12) over all `B subseteq[n-1]` proves

```text
F_r(w)=sum_(B subseteq[n-1])K_(r,|B|)(w|_B).       (13)
```

Grouping the subsets `B` according to the word `u=w|_B` gives (1).

Vector-space duality reverses every arrow and preserves image closure and
rank.  Hence

```text
K_(r,m)(bar u)=K_(r,m)(u),                         (14)
```

where `bar u` interchanges `L` and `R`.  Taking the ordinary Boolean Fourier
expansion of each finite kernel in (13) immediately recovers Claim 62:
`F_r` has degree at most `2r`, and (14) kills all odd degrees.

## 4. Periodic words give exact quasipolynomials

Let `v=v_1v_2...` be an infinite word of period `d`, and let `w_N` be its
prefix of length `N=n-1`.  Fix a pattern `u=u_1...u_m`.

After scanning a prefix, let `c_j` be the number of subsequences equal to
`u_1...u_j`, with `c_0=1`.  Reading one letter updates

```text
c_j <- c_j+1_(letter=u_j)c_(j-1)                  (15)
```

in descending order of `j`.  Thus each letter acts by an upper-unitriangular
integer matrix of size `m+1`.  Let `M` be the product over one period.  It is
again unitriangular, so `M=I+N_0` with `N_0^(m+1)=0`.  Therefore

```text
M^h=sum_(j=0)^m binom(h,j)N_0^j.                  (16)
```

For `N=dh+s`, the residual prefix of length `s` contributes one fixed matrix.
Equations (15)--(16) prove that `N_u(w_N)` is, for each `s`, an exact
polynomial in `h` of degree at most `m`.

Substitution into (1) shows that `F_r(w_N)` is a quasipolynomial of period
dividing `d` and degree at most `2r`.  The total number

```text
binom(n(n+1)/2,r)
```

is a degree-`2r` polynomial, so the same upper bound holds for
`[q^r]R_I`.

The degree is exactly `2r`.  Given any `2r` vertices

```text
t_1<...<t_(2r),
```

the `r` intervals

```text
[t_1,t_2], [t_3,t_4], ..., [t_(2r-1),t_(2r)]     (17)
```

are pairwise disjoint.  There are no morphisms between distinct members,
and every endomorphism of one thin interval has image zero or itself.
Consequently (17) is image-closed for every orientation and every field.
This supplies `binom(n,2r)` closed `r`-sets, so no residue-class polynomial
can have degree smaller than `2r`.

The recurrence (2), generating-function denominator (3), and the finite
determination statements follow from elementary finite differences of a
degree-`2r` quasipolynomial.

## 5. Consequence for orientation extremality

For fixed `r`, coefficientwise bipartite maximality in rank `r` is exactly
the finite-kernel subsequence inequality

```text
sum_(m<=2r)sum_(u in {L,R}^m)K_(r,m)(u)N_u(w)
 >= same expression for an alternating word.       (18)
```

Thus no new module-theoretic configurations occur as `n` grows.  All
representation-theoretic information is contained in the finitely many
nonnegative integers `K_(r,m)(u)` with `m<=2r`; the remaining problem is an
extremal theorem for weighted binary subsequence counts.  Claims 63--64 are
the complete Fourier analysis of this kernel for `r=4`.

## 6. Exact boundary of elementary phase-merger proofs

For the rank-four kernel, write the deviation signs as

```text
y_i=(-1)^i x_i,
```

so a bipartite word has constant `y`.  Flipping a suffix of `y` at a phase
boundary merges two adjacent alternating phases.  This does not always lower
the defect.  In `A_13`, take

```text
y=+++--+++++++.
```

There are phase boundaries after positions `3` and `5`.  Exact substitution
in Claim 64's Fourier formula gives the two merger gains

```text
F_4(y)-F_4(y with the corresponding suffix flipped)
 =-3528, -752.                                     (19)
```

Thus neither endpoint phase merger is improving.  Flipping the trapped
middle block at positions `4,5`, however, has gain `17294`.

The most immediate averaging arguments for maximal-block flips also fail.
For `A_17`, the deviation runs

```text
++ | -- | + | -- | + | -- | +++++
```

have exact block-flip gains

```text
-33651, 75259, -97022, 113261, -120531, 79907, -37709,
```

whose sum is `-20486`.  Weighting an interior block by two and an endpoint
block by one repairs this witness, but not uniformly: for the analogous
`A_18` pattern

```text
++ | -- | + | -- | + | -- | ++++++
```

the gains are

```text
-40835, 96203, -155445, 149338, -166102, 103924, -47261,
```

and the boundary-incidence-weighted sum is `-32260`.                 (20)

Equations (19)--(20) are exact arithmetic consequences of Claim 64, not
bounded evidence against bipartite extremality.  They rule out only these
specific local induction and averaging mechanisms.  A successful proof of
(18) must use a different kernel-local polarization or rearrangement.

## Canonical implications

- Add (1), the universal nonnegative boundary kernel, as Claim 65.
- Record exact degree-`2r` polynomiality for the linear orientation and exact
  degree-`2r` parity-polynomiality for the bipartite orientation in every
  fixed rank.
- Record the period-`d` quasipolynomial and recurrence
  `(E^d-1)^(2r+1)` for every periodic orientation family.
- Reframe fixed-rank `BIP-I` as the finite weighted-subsequence inequality
  (18), with Claim 64 giving its complete `r=4` kernel in Fourier form.
