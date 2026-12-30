# The partial-generator compiler does not require selfinjectivity

Date: 2026-08-10T10:05:28+09:00

Agent: codex

## Status

The determinant identity, transition criterion, quotient factorization, and
the local Auslander--Reiten compatibility lemma below are proved/agent.  They
extend Claims 77, 81, and 82 from representation-finite selfinjective hosts to
arbitrary split representation-finite hosts.  No Cartan counterexample is
constructed: the remaining task is to realize an orientation-reversing
quotient together with an acyclic relative transition.

Correction (2026-08-18): the original version identified raw `k`-dimensions
with Cartan entries for all indecomposable summands.  Over an arbitrary field
one must divide row `a` by the dimension of
`End_A(G_a)/rad End_A(G_a)`.  The corrected weighted proof below preserves
all determinant and factorization statements.  See
[`2026-08-18-114218-arbitrary-field-normalization-and-valued-rank-three-closure.md`](2026-08-18-114218-arbitrary-field-normalization-and-valued-rank-three-closure.md).

## 1. General representation-finite setup

Let `A` be a split basic representation-finite algebra over `k`, and choose a
complete basic additive generator

```text
G=direct_sum_(a in I) G_a.
```

Let `N` be any basic generator, so all indecomposable projective modules occur
among its summands.  Write `S` for the indices selected by `N` and
`J=I\S` for the omitted indices.  Every `X_j=G_j` with `j in J` is therefore
nonprojective.  Put

```text
H_ab=dim_k Hom_A(G_a,G_b),
Delta_a=End_A(G_a)/rad End_A(G_a),
c_a=dim_k Delta_a,
W=diag(c_a),
B=End_A(N)^op.
```

If `C_G` is the integral Cartan matrix of the classical Auslander algebra
`End_A(G)^op`, in the left-projective convention, then

```text
H=W C_G.                                               (1)
```

This algebra has global dimension at most two, so the
global-dimension-two Cartan theorem gives `det C_G=1`.

For every omitted `X_j`, let

```text
0 -> tau X_j -> E_j -> X_j -> 0
```

be its Auslander--Reiten sequence and let `r_j` be the coefficient column

```text
r_j=[tau X_j]-[E_j]+[X_j]
```

in the split Grothendieck group on the indecomposables.  The right
almost-split property gives

```text
H r_j=c_j e_j=W e_j,
C_G r_j=e_j.                                          (2)
```

Indeed, the cokernel of `Hom_A(G_a,E_j)->Hom_A(G_a,X_j)` is zero unless
`G_a=X_j`; in that case it is the residue division algebra `Delta_j` and has
dimension `c_j`.  Thus the AR columns are the corresponding columns of
`C_G^(-1)`.  The Cartan matrix of `B` is `C_G[S,S]` up to transpose.
Jacobi's principal complementary-minor identity and `det C_G=1` therefore
give

```text
det C(B)=det R[J,J].                                  (4)
```

When `A` is selfinjective, `R[J,J]` is precisely the principal stable-mesh
block used in Claim 77.  Selfinjectivity was needed only for that stable
triangulated interpretation, not for the determinant identity.

## 2. Relative transition and finite global dimension

For each omitted module take its minimal right `add(N)` approximation

```text
0 -> K_j -> N_j -> X_j -> 0.
```

It is surjective because `N` contains all projectives.  Decompose

```text
K_j=N'_j direct_sum direct_sum_(i in J) X_i^(f_ij),
N'_j in add(N),
```

and write `F=(f_ij)`.  Minimal approximations and their kernels commute with
finite direct sums, so omitted multiplicity vectors evolve exactly by powers
of `F`.  Since `A` has only finitely many indecomposables,

```text
all A-modules have finite add(N)-resolution dimension
  <=> F is nilpotent
  <=> support(F) is acyclic.                           (5)
```

The standard generator form of relative Auslander theory identifies these
relative resolutions with projective resolutions over `B`.  The functor
`Hom_A(N,-)` detects exactness because `A` belongs to `add(N)`, and its
restriction to `add(N)` is the equivalence onto the projective `B`-modules.
Thus

```text
gldim B<infinity <=> F is nilpotent.                  (6)
```

No cogenerator or selfinjectivity hypothesis is used in (5)--(6).

## 3. Quotient factorization

Let

```text
X=direct_sum_(j in J) X_j,
E=End_(mod A/[add N])(X)^op,
L_ij=dim_k Hom_(mod A/[add N])(X_i,X_j),
D=W_J^(-1)L,
D_ij=L_ij/c_i.
```

The factor-through ideal lies in the radical of every omitted
`End_A(X_i)`, so the quotient retains residue division algebra `Delta_i`.
Consequently `D_ij` is the corresponding composition multiplicity and `D`
is `C(E)` up to transpose.  No action of `Delta_i` on the whole quotient Hom
space is being asserted.  For a relative approximation column

```text
q_j=[K_j]-[N_j]+[X_j],
```

applying `Hom_A(G_a,-)` gives zero cokernel on selected rows and precisely
the quotient Hom space on omitted rows.  In matrix form,

```text
H Q=(0;L).
```

The omitted-row block of `Q` is `I+F`.  Multiplication first by `W^(-1)`
and then by `C_G^(-1)` gives the integral identity

```text
I+F=R[J,J]D.                                         (7)
```

Combining (4), (6), and (7), this general compiler produces a Cartan
counterexample exactly when

```text
support(F) is acyclic and det R[J,J]=-1,
```

or equivalently when the complementary quotient has `det D=-1` and the
relative transition is acyclic.  A successful host may therefore be
nonselfinjective; its projective boundary is additional construction data
rather than a correction that has to disappear in the stable category.

## 4. A forced AR-kernel compatibility condition

The three matrices in (7) cannot be synthesized independently.  Suppose the
`j`-th column of `R[J,J]` is

```text
e_j+e_i,   i!=j,
```

with no negative omitted coefficient.  Then `tau X_j=X_i`, and the AR middle
term `E_j` has no omitted summand.  Hence `E_j->X_j` is already the minimal
right `add(N)` approximation.  Its kernel is `X_i`, so necessarily

```text
F e_j=e_i.                                           (8)
```

Likewise, a column `2e_j` forces `tau X_j=X_j` and `F e_j=e_j`, immediately
excluding nilpotence.  This is an exact local realizability screen which is
stronger than the numerical factorization (7).

It rejects the first rank-three matrix atom obtained from (7) alone:

```text
D = [[1,1,2], [2,1,2], [1,0,1]],
F = [[0,1,2], [0,0,0], [0,0,0]],
R = [[1,0,0], [0,1,-2], [1,-1,1]].
```

These matrices do satisfy `R D=I+F`, `det D=det R=-1`, and `F^2=0`.
However, the first column of `R` is `e_0+e_2`, whereas the first column of
`F` is zero, contradicting (8).  Thus they cannot arise from any
representation-finite partial-generator construction.  The orientation
atom remains a useful numerical warning, not a realizable candidate.

## 5. Construction consequence

The next host search should not be restricted to selfinjective RFS algebras.
It should seek a split representation-finite algebra with a projective
boundary and omitted nonprojectives for which:

1. the principal AR-relation block has determinant `-1`;
2. the exact relative transition is acyclic;
3. every pure positive AR column obeys (8); and
4. the quotient Hom matrix has determinant `-1`.

Ray or coray insertions, one-point extensions of a cyclic representation-
finite core, and nonselfinjective Nakayama or biserial hosts are natural
finite families because their projective boundary can change relative
approximations while retaining local AR cycles.  Ordinary representation-
directed hosts remain poor candidates: their AR relations can be ordered
triangularly and their complementary principal determinants are `+1`.

## Canonical implications

- Claims 77, 81, and 82 hold for every split representation-finite host and
  every basic generator `N`; selfinjectivity is only needed to identify the
  AR-relation block with a stable mesh and to phrase the kernels as cones.
- A counterexample from this compiler may be created by a nonselfinjective
  projective boundary around a cyclic AR core.
- The first synthesized rank-three boundary atom is unrealizable because it
  violates the forced AR-kernel condition (8).
- Future matrix synthesis must impose AR-kernel compatibility before a
  numerical atom is promoted to a categorical target.
