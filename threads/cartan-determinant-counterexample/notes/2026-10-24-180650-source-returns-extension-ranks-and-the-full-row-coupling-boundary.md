# Source returns, extension ranks, and the full-row coupling boundary

Date: 2026-10-24T18:06:50+09:00
Agent: /root/graded_realization
Status: `proved/agent`, over Q; not independently audited or owner-checked.
No module-family search is used.

This note gives an explicit compatibility condition between the Cartan
determinant and a returned source kernel. It also treats simultaneous
evaluation from arbitrarily many copies of P1. If the kernel retains
the whole coefficient row in every copy, it cannot carry a genuinely
nonsplit W/J1 coupling: it splits into W, J1, and S2 summands. All
algebras in that specified simultaneous-source family are singular.
Proper coefficient-row submodules are outside this last theorem.

The actual quotient-evaluation Hom compiler and basicness for one P1
source are the input of `/root/geometric_orientation` in
[`2026-10-24-180650-evaluation-through-an-actual-quotient-of-p1.md`](2026-10-24-180650-evaluation-through-an-actual-quotient-of-p1.md).
The deeper W and J1 returns are the input of `/root/field_reductions` in
[`2026-10-24-180650-exact-returns-for-the-enlarged-quotient-kernels-w-and-j1.md`](2026-10-24-180650-exact-returns-for-the-enlarged-quotient-kernels-w-and-j1.md).
These are constructing inputs, not independently audited here.

## 1. The exact determinant functional

Retain the exterior source, its fixed S action on U', and the five
right coefficient modules Z_i in the companion Hom note. Set

```text
n=(1,3,7,9,4)^tr,       r=(1,3,4,4,4)^tr,
X_i=Z_i tensor_S X,    Z=rad(P0/aP1).
```

For any ordinary R-module A define the integers

```text
delta(A)=dim A e1-dim A e0,
q_i(A)=dim Hom_R(X_i,A)-r_i delta(A),
gamma(A)=dim Hom_R(Z,A)-delta(A).
```

When A=K is an actual submodule of rad P1, the companion note
constructs the evaluation algebra with source quotient P1/K and
proves its basicness. Its residual Cartan matrix, after eliminating
the old R block of determinant -1, is

```text
A_K=A0+(q(K)-r,gamma(K)-1)^tr (n^tr,0),

A0=[[C,b],[c,0]],       det A0=1,
C=[[4,6,11,12,5],
   [6,13,27,33,15],
   [7,16,35,44,20],
   [7,16,35,45,20],
   [7,16,34,42,20]],
b=(0,-2,-3,-3,-3)^tr,       c=(3,4,7,9,4).
```

The exact inverse row is

```text
(n^tr,0) A0^(-1)=(-15,21,27,-23,-18,11).
```

Put phi=(-15,21,27,-23,-18). Since phi r=-8, the actual
Cartan determinant is

```text
det Cartan=2-phi q(K)-11 gamma(K).                 (1)
```

In particular the negative-unit condition is exactly

```text
Phi(K):=phi q(K)+11 gamma(K)=3.                    (2)
```

This is a condition on actual source Hom spaces. It does not assert
that an arbitrary vector satisfying (2) can be realized by a submodule.

## 2. How a nonsplit extension changes the condition

Let 0->A->K->C->0 be an actual exact sequence of R-modules. Let

```text
beta_i=rank[Hom_R(X_i,C)->Ext_R^1(X_i,A)],
beta_Z=rank[Hom_R(Z,C)->Ext_R^1(Z,A)]
```

be the ranks of its connecting maps. Hom exactness and additivity
of delta give

```text
q(K)=q(A)+q(C)-beta,
gamma(K)=gamma(A)+gamma(C)-beta_Z,
Phi(K)=Phi(A)+Phi(C)-phi beta-11 beta_Z.            (3)
```

Thus a genuine extension changes the determinant through specified
boundary maps, not merely through the classes of its ends. For
example, since Phi(W)=Phi(J1)=3, an extension of one by the other
could satisfy the same negative-unit condition only if

```text
phi beta+11 beta_Z=3.                             (4)
```

Equation (4) is necessary but does not supply an embedding of that
extension into a source projective or prove any finite projective
dimension. The full-row embedding restriction below excludes this
particular nonsplit coupling in its stated scope.

## 3. The returned module for an arbitrary supported source kernel

The same first approximation of X works for every actual K in the
one-source compiler:

```text
q:E_T direct_sum Z -> X,
q((u,v),z)=rho_T(u)+j(z).
```

Indeed its source quotients remain X_i direct_sum P1^(n_i), so the
ordinary lifting argument in
[`2026-10-24-172237-the-exterior-image-adjunction-has-an-exact-first-kernel.md`](2026-10-24-172237-the-exterior-image-adjunction-has-an-exact-first-kernel.md)
uses the same maps. The full rank-one evaluation forces a single
coefficient intertwiner, as proved in the companion compiler note.
The condition that its image land in jZ again restricts that
intertwiner to kxy, because rho_T Hom_R(X_i,U_T)=0.

Write H=Hom_B(G,-), N=H(S2), and L_X=ker q. Its V-side is
T tensor P1, with annihilator T tensor K. For every source map
into L_X, its V coordinates in the three layers 1,x,y lie in K:
the only non-annihilator term is the canonical xy-layer map.
Coordinate projections therefore give natural H-module retractions
to H(K), while the coordinate inclusions of K are actual B-maps.
The same argument as in
[`2026-10-24-172237-unused-exterior-coefficient-layers-retain-an-infinite-resolution.md`](2026-10-24-172237-unused-exterior-coefficient-layers-retain-an-infinite-resolution.md)
proves an actual direct summand

```text
H(K)^3 | H(L_X).                                  (5)
```

Here a vertical bar means an ordinary direct summand. It does not
assert a source B-retraction of L_X onto its full V-side kernel.

Every E_i has quotient X_i direct_sum P1^(n_i), which has no map
to S2. Neither does Z. Consequently N is the nonprojective old
P2 simple, and the actual projective prefix is

```text
0 -> H(L_X) -> H(E_T direct_sum Z) -> H(P2) -> N -> 0.
```

Thus Omega^2 N contains H(K)^3 up to projective summands. In
particular finite projective dimension p of N would force

```text
pd H(K)<=max(p-2,0).                              (6)
```

Equations (2) and (6) are the determinant and homological obligations
on the same actual source K. The first does not imply the second.
A further return from H(K) to N, or a self-return of H(K), must be
proved from actual approximations.

## 4. Simultaneous sources with the whole coefficient row retained

Now let m>=1 and replace the ordinary source P1 by P1^m. Choose
an actual K satisfying

```text
J1^m <= K <= rad(P1^m),
D0=P1^m/K,
D=S tensor_k D0,       V=S tensor_k P1^m.
```

Use the same target K' inside U', the full evaluation bimodule
Hom_S(D,K'), all five coefficient modules, and the inflated image Z.
Since K is radical, D0 is nonzero.

There is still one common coefficient intertwiner. The proof in
the companion note evaluates each k-basis functional of D0 into
the faithful target vector; it does not depend on the number of
ordinary projective source summands. The actual Hom formula is

```text
Hom_B(E_i,E_j)
 =Hom_S(Z_i,Z_j)
  direct_sum Hom_R(X_i direct_sum P1^(m n_i),
                   U_j direct_sum K^(n_j)).        (7)
```

The zero-intertwiner ideal is again nilpotent. A map P1->K lands
in the coefficient row at vertex 1 and kills J1. A map X_i->K
also has coefficient-row image, since its composite into
rad(P1^m) has no directed S2 component. Together with
rho_j Hom(X_i,U_j)=0, these are exactly the induced block
vanishings used for the fourth-power bound in the companion note.
The quotient is the same End_S of the five pairwise distinct local
coefficient modules. All E_i are split indecomposable. Composites
through E_i into any old projective remain radical; and their
nonzero evaluation action distinguishes them from inflated Z.
Thus the actual list is basic with nine objects for every m.

For completeness, the old/new blocks now have

```text
B_i=r_i(1,1,1)+m n_i(6,5,4),
B_i H_R^(-1)=(-r_i,r_i+m n_i,0),
A_j=u_j+n_j dimvec K,
D_ij=h_ij+v_ij+n_j dim Hom(X_i,K)
     +m n_i u_(j,1)+m n_i n_j dim K e1.
```

The two terms involving m cancel on eliminating H_R. Therefore
(1) holds unchanged, with the actual q(K), gamma(K). Likewise
the source quotients in the return argument become
X_i direct_sum P1^(m n_i), and (5) continues to hold.

The Hom, basicness, determinant, and returned-module arguments in
this section only require K<=rad(P1^m). The additional containment
J1^m<=K is used in the next section, where the actual kernel is
classified. In particular these formulas also apply to a supplied
proper coefficient-row submodule without asserting its splitting.

## 5. Actual splitting of every full-row kernel

As an R-module,

```text
rad P1=J1 direct_sum span_k{a',c,d}.
```

This display is a vector-space decomposition; a' has nonzero
radical actions into J1, while c,d are annihilated by rad R.
Since K contains J1^m, it is the inverse image of a vector subspace

```text
L <= span_k{a'_j,c_j,d_j : 1<=j<=m}.
```

Let p:L->k^m take the coefficients of the a'_j. Put a=rank p
and b=dim ker p. Choose bases in the m coefficient rows and in
L so that the first a basis vectors have a' components
a'_1,...,a'_a and the remaining b have zero a' component.
Their c,d components do not change any radical product. Hence
the first a vectors, together with the corresponding full J1
rows, are actual copies of W. The remaining coefficient rows
are copies of J1, while ker p gives b actual simple summands S2.
The resulting maps are R-linear and their vector-space images
are disjoint. Thus

```text
K is isomorphic to W^a direct_sum J1^(m-a) direct_sum S2^b.      (8)
```

This proves that retaining every coefficient row cannot realize
a nonsplit coupling among W and J1. No classification of proper
coefficient-row submodules is asserted.

The supplied Hom identities give q(W)=q(J1)=r and
gamma(W)=gamma(J1)=1. Moreover Hom(X_i,S2)=Hom(Z,S2)=0,
and delta(S2)=0. From (8),

```text
q(K)=m r,       gamma(K)=m,
det Cartan=2-3m.                                  (9)
```

For m>=2 this is nonunit, so the actual basic algebra has infinite
global dimension. The only negative-unit case is m=1.

## 6. Closure of the negative-unit case

For m=1, any b>0 in (8) immediately gives a copy of N in H(K).
Together with (5), this is a nonprojective simple recurrence and
forces infinite projective dimension.

For b=0, K is either J1 or a graph copy

```text
W'=J1 direct_sum k(a'+lambda c+mu d).
```

The constructing input in W-AND-J1-RETURN-MAPS proves:

* For W', the actual covers P2 direct_sum P0->W' and
  P1^2->rad P0 have kernels rad P0 and J1 direct_sum S2^2.
  All maps from X_i and Z lift through their stated sources.
  The c,d graph terms do not change the restriction on X, so
  the same maps prove the graph-copy scope. Consequently
  Omega^2 H(W') contains N^2 up to projectives.
* For J1, the full approximation E_T direct_sum P0 direct_sum Z
  ->J1 has a first kernel whose three unused V layers give
  H(J1)^3 as a direct summand; H(J1) is nonprojective.

In the first case (5) gives Omega^4 N containing N^6 stably.
In the second case the nonprojective H(J1) self-return gives
infinite projective dimension directly. Thus every full-row
simultaneous-source algebra in Section 4 has infinite global
dimension, including every m=1 algebra with determinant -1.

A source coupling can escape this theorem only by changing its
hypotheses. Within the same evaluation compiler, it must alter
a proper coefficient-row submodule rather than only rearranging
the directed a',c,d part. Its exact determinant and return
obligations remain (2) and (6); neither is settled by this boundary.
