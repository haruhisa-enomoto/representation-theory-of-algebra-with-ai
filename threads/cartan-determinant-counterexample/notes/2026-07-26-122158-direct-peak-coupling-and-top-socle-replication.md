# Direct peak coupling and top-socle replication

Date: 2026-07-26T12:21:58+09:00
Agent: codex, with independent audits by internal agents
`top_bimodule_attack` and `repair_homology_attack`
Status: proved/agent, using the cited Keller--Vossieck stabilization formula

## Result

Let `A` be a split-basic algebra with three simple modules,

```text
gldim(A)<=3,   det C(A)=-1,
```

in the genuinely new branch of Claims 181 and 185.  Thus its ordinary
quiver is strongly connected, its nonempty left- and right-projective
Loewy-maximum sets `M_L,M_R` are disjoint, and every peak complementary
minor is at most `-2`.

Every right peak returns directly to every left peak:

```text
R(r,l)>0  for all r in M_R,l in M_L.               (1)
```

More precisely, if `m` is the third vertex and

```text
d_r=-det C(A)[hat r],
d_l=-det C(A)[hat l],
E=C(A)^(-T),
```

then

```text
R(r,l)(-E(l,r))=C_(m,m)+d_r d_l.                   (2)
```

In particular `E(l,r)<0`, and the direct-arrow multiplicity `R(r,l)`
divides the right side.  Since `d_i-1` is the tensor rank in the
corresponding peak derived quotient from Claim 184, equation (2) is an
exact compatibility between the two singular repairs and the third
vertex.

There is also an exact description after the top radical is killed.  Put

```text
J=rad A,   L=LL(A),   T=J^(L-1),   bar A=A/T,
t_(r,l)=dim_k e_r T e_l,
d=sum_(r in M_R,l in M_L)t_(r,l)R(r,l).
```

Then `d>0` and

```text
det C(bar A)=-(d+1),
gldim(bar A)=infinity.                              (3)
```

For `s,r in M_R`, define

```text
D_(s,r)=sum_(l in M_L)R(s,l)t_(r,l).
```

The minimal third syzygies over `bar A` are

```text
Omega_(bar A)^3(S_s)
  isomorphic to direct sum_(r in M_R) S_r^(D_(s,r)).
                                                               (4)
```

Thus `D=R_(M_R,M_L) T_(M_R,M_L)^T`, `rank D<=1`, and
`trace D=d`.  Moreover,

```text
D_sg(bar A)=thick(S_r : r in M_R),                 (5)
coker C(bar A) isomorphic to Z/(d+1).               (6)
```

There is a nonzero semisimple module `X`, supported on the right peaks,
whose class generates (6) and which satisfies

```text
Omega_(bar A)^3(X) isomorphic to X^d,
X[-3] isomorphic to X^d in D_sg(bar A).             (7)
```

The singularity category `D_sg(bar A)` is Hom-finite if and only if `d=1`.
This forces both peak sets to be singletons and

```text
dim_k(e_rTe_l)=R(r,l)=1,
det C(bar A)=-2,
Omega_(bar A)^3(S_r) isomorphic to S_r.             (8)
```

Consequently a singular Iwanaga--Gorenstein top-radical quotient can occur
only in the period-three case (8).  The converse Hom-finiteness assertion
does not claim that `bar A` is Iwanaga--Gorenstein.

## Desnanot--Jacobi forces the return arrow

Fix `r in M_R,l in M_L`; they are distinct.  Let `m` be the remaining
vertex.  Desnanot--Jacobi applied to the complementary principal minors
gives

```text
C_(m,m) det C
 =det C[hat r] det C[hat l]
  -cof_(r,l)(C)cof_(l,r)(C).                       (9)
```

Since `det C=-1`,

```text
cof_(i,j)(C)=-E_(i,j).
```

Claim 181's cross-peak zero says

```text
E_(r,l)=-R(r,l),
cof_(r,l)(C)=R(r,l).                               (10)
```

If `R(r,l)=0`, the right side of (9) is the product of two negative
principal minors and is therefore positive, while the left side is
`-C_(m,m)<0`.  This proves (1).

Substituting

```text
det C[hat r]=-d_r,   det C[hat l]=-d_l
```

into (9), and using (10), gives

```text
-C_(m,m)=d_r d_l+R(r,l)E(l,r),
```

which is (2).

## The quotient projective resolutions

Claim 185 gives

```text
T=direct sum_(r in M_R,l in M_L)e_rTe_l.
```

Every relevant row or column of this matrix is nonzero.  Equation (1)
therefore makes `d>0`, and Claim 185's determinant formula becomes (3).

Fix `s in M_R`.  Its minimal `A`-resolution stops in degree two:

```text
0 -> Q_2(s) -> Q_1(s) -> Ae_s -> S_s -> 0.         (11)
```

The cross-peak zero removes every `Ae_l`, `l in M_L`, from `Q_2(s)`,
whereas `Q_1(s)` contains `Ae_l` with multiplicity `R(s,l)`.  Quotienting
by `T` changes only those left-peak projectives:

```text
(bar A)e_l=(Ae_l)/(Te_l).
```

In particular `TQ_2(s)=0`.  The first differential in (11) kills

```text
TQ_1(s)
 =direct sum_(r in M_R,l in M_L)
    S_r^(t_(r,l)R(s,l)),                            (12)
```

because it is radical and `TJ=0`.  Exactness and injectivity identify
(12) with its inverse image in `Q_2(s)`.  Claim 185's buried-top statement
places this inverse image in `JQ_2(s)`, so the resulting `bar A`-complex
remains minimal.  Its degree-two kernel is (12), proving (4).

The matrix identity and trace assertion follow immediately.  The rank is
at most one because the two disjoint nonempty peak sets occupy at most
three vertices, so one of them is a singleton.

## Singular generation and scalar replication

For any `bar A`-simple `S_j`, derived extension and restriction of scalars
give the counit triangle in `D(bar A)`:

```text
bar A tensor_A^L Res(S_j) -> S_j -> K_j -> .        (13)
```

The first term is a bounded complex of projective `bar A`-modules because
`gldim(A)<=3`.  Its degree-zero homology maps isomorphically to `S_j`.
The other homology is controlled by the positive groups
`Tor_n^A(bar A,S_j)`.

From the right-`A`-module sequence

```text
0 -> T -> A -> bar A -> 0,
```

these Tor modules are homology or subquotients of
`T tensor_A Q_*(S_j)`.  Every term is a sum of the semisimple modules
`Te_h`, all supported on `M_R`.  Standard truncations therefore put
`K_j` in `thick(S_r:r in M_R)`.  Killing the perfect first term of (13)
proves (5).

To obtain (7), distinguish the only two possible shapes:

- if `M_R={r}`, take `X=S_r`;
- if `M_L={l}`, take
  `X=Te_l=direct sum_(r in M_R)S_r^(t_(r,l))`.

Additivity in (4) gives

```text
Omega_(bar A)^3(X)=X^d.
```

This makes `X` infinite-projective-dimensional and proves the singular
identity in (7).

## Cartan cokernel and the Hom-finite boundary

The top-layer Cartan update has rank one.  Factor it as

```text
C(bar A)=C(A)-uv',
```

choosing `u` to be the composition vector of `X`: take `u=e_r` when
`M_R={r}`, and `u=(t_(r,l))_r` when `M_L={l}`.  Since `C(A)` is
unimodular, left multiplication by `C(A)^(-1)` identifies the cokernel
with that of

```text
I-av',   a=C(A)^(-1)u.
```

The column relations express every standard basis vector as a multiple
of `[a]`, and the remaining relation has order

```text
|det(I-av')|=d+1.
```

Thus (6) holds and `[X]` is its generator.  In particular `X` is nonzero
in the singularity category.

If that category is Hom-finite, (7) gives

```text
dim_k End(X)=dim_k End(X^d)=d^2 dim_k End(X).
```

The finite dimension is positive, so `d=1`.  Equation (1) and the nonzero
top rows and columns then force exactly one peak on each side and both
positive integer factors in `d=t_(r,l)R(r,l)` to equal one.  This proves
(8).

Conversely, suppose `d=1`.  Then (8) holds, so
`Omega_(bar A)^3(S_r)` is isomorphic to `S_r`.  The Keller--Vossieck
stabilization formula identifies singular morphisms between modules with

```text
colim_a stable Hom(
  Omega_(bar A)^a(U),Omega_(bar A)^a(V)).
```

See Xiao-Wu Chen, arXiv:1104.4006v1,
`references/items/arxiv/1104.4006v1/source/arxiv-source.tex`, lines
241--274.  For shifts of `S_r`, this direct system is three-periodic among
finite-dimensional vector spaces.  Its colimit is finite dimensional.
Equation (5) and the closure of Hom-finiteness under shifts, cones, finite
sums, and summands then show that all morphism spaces in
`D_sg(bar A)` are finite dimensional.

## Canonical implications

- The zero-return-arrow escape is impossible: every rank-three disjoint
  peak pair is joined directly from the right peak to the left peak.
- Every such candidate is a finite-global-dimension socle repair of a
  non-unimodular top-radical quotient with exact third-syzygy replication.
- The top quotient is Hom-finite exactly in one sharply specified
  period-three, determinant-`-2` case; every other top quotient is
  non-Hom-finite.
- A full contradiction for `A` must constrain the socle-extension class
  that kills this replication, rather than merely detect the quotient's
  infinite global dimension.
