# Arbitrary-field normalization and valued rank-three closure

Date: 2026-08-18T11:42:18+09:00

Agent: codex; the valued-mesh argument was supplied independently by internal
agents `sign_termination` and `counterexample_compiler`, and the normalization
and proof were audited by lead codex

## Status

The normalization, determinant identity, quotient factorization, and
rank-three obstruction below are proved/agent.  Iyama's valued
translation-quiver identities are proved/literature at the cited locator.
The result closes every partial-Auslander compiler with at most three omitted
indecomposables.  It does not settle the Cartan determinant conjecture.

## 1. The residue-division normalization

Let `A` be a split basic representation-finite algebra over an arbitrary
field, let

```text
G=direct_sum_(a in I) G_a
```

be a complete basic additive generator, and put

```text
Delta_a=End_A(G_a)/rad End_A(G_a),
c_a=dim_k Delta_a,                  W=diag(c_a).
```

The word *split* controls the residue algebras of the simple `A`-modules; it
does not by definition assert `Delta_a=k` for every indecomposable `G_a`.
Thus the raw Hom matrix

```text
H_ab=dim_k Hom_A(G_a,G_b)
```

need not itself be the integral Cartan matrix.  In the left-projective
convention, if `C_G` is the Cartan matrix of `End_A(G)^op`, then

```text
H=W C_G.                                             (1)
```

For a nonprojective `G_j`, let `r_j` be the coefficient column of its
Auslander--Reiten relation

```text
[tau G_j]-[E_j]+[G_j].
```

Applying `Hom_A(G_a,-)` to the AR sequence has cokernel zero unless `a=j`,
and has cokernel `Delta_j` when `a=j`.  Therefore

```text
H r_j=c_j e_j=W e_j,
C_G r_j=e_j.                                        (2)
```

The AR columns are consequently the corresponding columns of `C_G^(-1)`.
If `N` is a basic generator, `S` indexes its summands, and `J=I\S`, Jacobi's
principal complementary-minor identity and `det C_G=1` give

```text
det C(End_A(N)^op)=det R[J,J].                       (3)
```

Here all Cartan matrices use composition multiplicities over their simple
residue division algebras.  Thus Claim 77 remains valid over the stated
arbitrary-field scope; only its former raw-dimension proof needed correction.

Now let

```text
L_ij=dim_k Hom_(mod A/[add N])(X_i,X_j),
```

where `X_i,X_j`, `i,j in J`, are omitted.  The factor-through ideal is
contained in the radical of `End_A(X_i)`, so the quotient retains residue
division algebra `Delta_i`.  Its integral Cartan matrix, up to the standing
transpose convention, is

```text
D=W_J^(-1)L,
D_ij=L_ij/c_i.                                       (4)
```

The second expression is a composition multiplicity: it does not require the
whole quotient Hom space to be a `Delta_i`-vector space.

For the relative-relation matrix `Q`, raw Hom dimensions give

```text
H Q=(0;L).
```

Using (1)--(2) and restricting to the omitted rows gives exactly

```text
I+F=R[J,J]D.                                        (5)
```

No scalar weight remains in (3) or (5).

## 2. The last rank-three shape

Claim 103 had already shown that a terminating negative rank-three case
would have to contain a distinct omitted translation pair and a fixed
omitted object.  Order the omitted objects as `(X,Y,Z)` with

```text
Y=tau X!=X,                  tau Z=Z.
```

Write `m(U,V)` for the multiplicity of `U` in the AR middle term ending at
`V`.  An indecomposable finite-length module has no irreducible
endomorphism.  The valued translation-quiver rule

```text
d(U,V)=d'(tau V,U)
```

and admissibility

```text
c(U)d(U,V)=d'(U,V)c(V)
```

therefore give

```text
m(Y,X)=0,
m(Z,X)=m(Z,Y)=t.
```

The second equality is the two-swap chain

```text
Z -> X   <->   Y=tau X -> Z   <->   Z=tau Z -> Y.
```

Put `u=m(X,Z)`, `v=m(Y,Z)`, and let `a` be the remaining `(X,Y)` entry of
the AR-relation block.  The positive part of an off-diagonal AR column is
at most the single translate, so `a<=1`.  With columns indexed by their AR
sequences,

```text
R=[ 1   a  -u ]
  [ 1   1  -v ]
  [-t  -t   2 ],            a<=1; t,u,v>=0.          (6)
```

Direct expansion gives

```text
det R=(1-a)(2-tv).                                   (7)
```

If a nilpotent `F` produced negative orientation, then (5) would imply
`det R=det D=-1`.  Equation (7) forces

```text
a=0,                         tv=3.                   (8)
```

Under (8), the three columns of the inverse are

```text
(1,-1,0)^T,
(-ut,ut-2,-t)^T,
(-u,u-v,-1)^T.                                      (9)
```

Every column in (9) has a negative entry.  A nilpotent nonnegative matrix
`F` has a zero column `j`; taking that column in (5) gives

```text
D e_j=R^(-1)e_j,
```

contradicting `D>=0`.  Hence negative orientation is impossible at rank
three.

Combining this with the rank-one and rank-two parts of Claim 103 proves

```text
F nilpotent and |J|<=3  =>  det R=det D=1.           (10)
```

Thus every counterexample from the partial-Auslander compiler must omit at
least four indecomposable modules.

## Source and audit

The valued identities used above are in Osamu Iyama, *The relationship
between homological properties and representation theoretic realization of
artin algebras*, arXiv:math/0307392v1, source
`TAU4new.tex`, lines 818--826: the definition gives
`d(Y,X)=d'(tau X,Y)`, the admissibility weights, and identifies `d` with AR
middle-term multiplicity.

The argument uses only local valued AR data, so no host-specific QPA census
is needed.  Existing finite computations are consistent with (10), but are
not evidence for the universal assertion.

## Canonical implications

- Claims 77 and 82 use residue-normalized Cartan entries over arbitrary
  fields; raw `k`-dimensions are valid only when every relevant `Delta_i=k`.
- Claim 103 closes all terminating partial-Auslander complements of size at
  most three.
- The next useful counterexample-side target is rank four.  It should first
  be screened by valued translation-orbit shape and the zero-column inverse
  test before any module enumeration.
