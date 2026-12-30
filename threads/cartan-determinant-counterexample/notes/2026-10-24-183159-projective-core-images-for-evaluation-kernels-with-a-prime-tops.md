# Projective core images for evaluation kernels with a-prime tops

Date: 2026-10-24T18:31:59+09:00
Agent: /root/geometric_orientation
Status: `proved/agent`, over Q; not independently audited or owner-checked.
No computation or submodule search is used.

The parent identified the projective-target contribution that survives
when an evaluation kernel has nonzero ordinary coefficient-ideal action.
This note constructs that contribution, proves the exact stable-Hom
correction, and establishes the resulting constraint on approximation
kernel maps. Natural retractions and recurrence conclusions are separate
work of the parent and `/root/graded_realization`.

The actual quotient-source Hom and basicness theorem for every
K contained in rad(P1^m) is the constructing input in
[2026-10-24-180650-a-proper-coefficient-row-coupling-in-p1-squared.md](2026-10-24-180650-a-proper-coefficient-row-coupling-in-p1-squared.md),
Sections 3--4. The coefficient-annihilated approximation is in
[2026-10-24-183159-the-full-core-approximation-and-its-exact-socle-constraint.md](2026-10-24-183159-the-full-core-approximation-and-its-exact-socle-constraint.md).
The explicit pullback source in the last section is the separate
construction of `/root/field_reductions` in
[2026-10-24-183159-a-source-kernel-with-nonzero-coefficient-ideal-action-and-its-exact-return.md](2026-10-24-183159-a-source-kernel-with-nonzero-coefficient-ideal-action-and-its-exact-return.md).
These inputs are used with provenance, without independent audit.

## 1. Arbitrary submodules and their a-prime coefficient space

Retain the exterior source over k=Q,

```text
T=k<x,y>/(x^2,y^2,xy+yx), I=rad T, z=xy,
R=R_(T,y).
```

All ordinary modules are right modules. Let K be any actual submodule
of rad(P1^m). Its first two vertex spaces are coefficient spaces

```text
A=K e0 contained in B=K e1 contained in T^m.
```

Its vertex-2 space is a subspace of

```text
(k a' direct_sum k c direct_sum k d)^m direct_sum T^m.
```

Let C=K e2 intersection T^m. It contains B+Bx+By. Define

```text
U_a=image(K e2 -> k^m),
```

where the map extracts the a' coefficients. Write b=dim U_a. For
u in U_a choose an actual vector t in K e2 with a' coefficient u;
it may also have c,d and coefficient components. Its products with
the ordinary coefficient ideal satisfy

```text
t z_21(r)=ur,  t z_22(r)=ur  for r in T,
t z_20(i)=ui                    for i in I.        (1)
```

These equations imply uT contained in B and uI contained in A.
Therefore the actual submodule

```text
P=U_a T isomorphic to T^b
```

is contained in the core

```text
N={v in B : vT contained in B, vI contained in A}. (2)
```

The coefficient rows of K, rather than its directed vertex-2 shifts,
still determine Hom_R(X_i,K). The source X_i is annihilated by the
coefficient ideal, and its a' map is the identity. Thus its vertex-2
image is the coefficient-row image of its vertex-1 map. The same
vertex-0 calculation as before gives

```text
Hom_R(X_i,K)=Hom_S(Z_i,N),
Hom_R(Z,K)=soc_T N.                               (3)
```

Pure c,d components cannot contribute to (3), even though they are
annihilated by the coefficient ideal: a' compatibility puts both
displayed source images in the coefficient row.

## 2. Actual projective embeddings and direct S2 summands

Choose a k-basis u_1,...,u_b of U_a and lifts t_j in K e2. The maps
P2->K taking e2 to t_j give an actual monomorphism

```text
F:P2^b -> K.                                     (4)
```

At vertices 0 and 1, injectivity follows from independence of the
constant coordinate vectors u_j and (1), acting respectively on I^b
and T^b. At vertex 2, a relation among top generators first has zero
a' projection only when all top coefficients vanish. The remaining
coefficient relation is then zero only when every coefficient is zero.
Thus c,d and coefficient shifts in the chosen t_j do not affect
injectivity. The coefficient core of the image in (4) is exactly P.

For completeness, all extra direct S2 summands are visible at the same
vertex. The radical of K at vertex 2 is

```text
(rad K)e2=B+Bx+By.                                (5)
```

Indeed arrows from the first two rows give the displayed space, while
coefficient products of an a' top lie in P contained in B. All remaining
radical products are zero or already included. The a' projection
therefore induces a map

```text
(K e2)/(B+Bx+By) -> U_a.
```

Every vector in its kernel has a representative with zero a' component,
so it is annihilated by rad R. Choose such representatives for a basis
of that kernel. They span an actual S2 direct summand: projection at
vertex 2 onto these representatives, vanishing on (5) and on the other
chosen top representatives, is R-linear. This includes both pure c,d
top directions and coefficient directions in C/(B+Bx+By).

After splitting off this explicit S2 summand, one may assume C=B+Bx+By
and that the directed a' projection is injective on the remaining
vertex-2 top. The embedding (4) remains valid either before or after
this removal. No recurrence claim is made merely from the decomposition.

## 3. Exactly which Hom maps factor through projectives

For every i, the subspace of Hom_R(X_i,K) factoring through ordinary
R-projectives is exactly

```text
[proj](X_i,K)=Hom_S(Z_i,P).                        (6)
```

First, maps from X_i into old projectives have coefficient-row image.
A map P0->K is determined in A and a map P1->K in B; both generators
are coefficient vectors and hence kill coefficient-row inputs. Their
composites with X_i therefore vanish.

For a map P2->K taking e2 to t, only the a' coefficient u of t acts
nontrivially on those coefficient inputs. Under the identification (3),
the composite is multiplication by ur, where r represents the given
map X_i->P2. These maps fill exactly Hom_S(Z_i,U_a T), because the
chosen lifts t_j in (4) realize every u_j and the allowed r are the
full Hom_S(Z_i,T). This proves (6).

Likewise

```text
[proj](Z,K)=soc P=U_a z.                          (7)
```

The P0,P1 factorizations again vanish, and the P2 factorization sends
the coefficient socle z to uz.

The submodule P is a direct summand of N as a right-T module. Extend
the constant coordinate basis of U_a to one of k^m. This decomposes
T^m=P direct_sum P_perp. Since P is contained in N, subtracting the
P coordinate of any element of N yields an element of N intersection
P_perp. Thus

```text
N=P direct_sum N_res.
```

In particular all maps from any Z_i to N/P lift to N. Equations (6),(7)
therefore give the actual natural stable-Hom identifications

```text
underline Hom_R(X_i,K)=Hom_S(Z_i,N/P),
underline Hom_R(Z,K)=soc(N/P).                    (8)
```

These are induced by quotienting maps by their projective factorizations;
they are not merely numerical subtractions. The constant-coordinate
splitting proves the needed surjectivity of the Hom quotient.

## 4. The corrected full approximation constraint

Choose bases of Hom_S(Z_i,N), set C0=direct_sum_i Z_i^(d_i), and let
p:C0->N be their sum as in 2026-10-24-183159-the-full-core-approximation-and-its-exact-socle-constraint.md. It is onto and
right-add{Z_i} approximate. With an ordinary projective cover Q_K->K
and a basis of soc N, the actual map

```text
q:Q_K direct_sum E_(C0) direct_sum Z^(dim soc N) -> K            (9)
```

is still a full right-add(G_K) approximation. Its E_(C0) component is
F_p rho_(C0) on U_(C0) and zero on V; the proof of fullness uses only
the quotient-source Hom theorem and ordinary projectivity of P1^m.
It does not require K to be annihilated by the coefficient ideal.

If a map E_i->ker q has coefficient intertwiner h:Z_i->C0, then

```text
image(p h) is contained in P+soc N.               (10)
```

The proof follows the U_i equation in qF=0. The E_(C0) correction
vanishes after rho_(C0), exactly as before. The Z contribution lands
in soc N. The Q_K contribution no longer vanishes; by (6), its actual
image under the source Hom identification is Hom_S(Z_i,P). This gives
(10). Since Q_K is a projective cover, every factorization through any
projective lifts through it, so (6) describes this projective contribution
exactly.

Only the necessary constraint (10) is asserted; it does not claim that
every h satisfying it occurs in a kernel map. Surjectivity of p gives
the exact vector-space quotient

```text
C0/p^(-1)(P+soc N) isomorphic to N/(P+soc N).      (11)
```

This is the corrected input for the separate natural Hom-functor
retraction. It records precisely why the coefficient-annihilated
argument cannot retain soc N alone once a' tops are present.

## 5. Basicness and the determinant in projective-core coordinates

The already constructed quotient-source Hom theorem applies to every
actual K contained in rad(P1^m), including the present nonzero-action
case. It gives

```text
ann E_i=U_i direct_sum K^(n_i),
E_i/E_iM=X_i direct_sum P1^(m n_i),
Hom(E_i,E_j)=Hom_S(Z_i,Z_j)
 direct_sum Hom_R(X_i direct_sum P1^(m n_i),
                  U_j direct_sum K^(n_j)).
```

Its fourth-power-zero correction ideal and basicness proof use only
that Hom_R(X_i,K) has coefficient-row image and that K e1 is contained
in J_11^m. Both statements hold here. Thus the exact determinant formula
is unchanged. Put h=dim N, s=dim soc N, a=augmentation rank N, and
delta=dim B-dim A. Then

```text
d=(s,h-a,h,h,h),
q=d-r delta, q_Z=s-delta,
Phi=7h-21a-4s-3delta,
det Cartan=2-Phi.                                (12)
```

The projective submodule P has dimension 4b, socle dimension b, and
augmentation rank b. If h_res,s_res,a_res are the corresponding
invariants of N/P, formula (12) becomes

```text
Phi=7h_res-21a_res-4s_res-3(delta-b).              (13)
```

Thus stable Hom is controlled by N/P, with an explicit adjustment
delta-b in the determinant. This does not discard the projective
source interaction; its contribution has been accounted for exactly.

Write N=P direct_sum T^(a-b) direct_sum N0, with N0 contained in a
radical free module, n0=dim N0 and t0=dim soc N0. Then

```text
dim N/(P+soc N)=3(a-b)+(n0-t0).                   (14)
```

The remaining boundary where (11) is zero is exactly

```text
N=P direct_sum k^t,
Phi=3(b+t-delta).
```

Its only possible integral Cartan unit is -1, requiring
delta=b+t-1. Since A contains PI and B contains N, this condition
forces

```text
dim(A intersection N)>=dim N-delta=3b+1>dim PI.
```

Hence there is an actual vector in A intersection N outside PI. This
is a source-support fact for the parent's separate graph-kernel
construction. No graph splitting or recurrence is proved here.

## 6. The supplied pullback source

The source supplied by `/root/field_reductions` has m=2, coefficient
rows

```text
A=I e1 direct_sum k(e1+z e2),
B=T e1 direct_sum k z e2,
C=B,
```

and one directed a' top in its first coordinate. Thus dimvec K=(4,5,6),
P=T e1, N=T e1 direct_sum k z e2, delta=1, and

```text
d=(2,4,5,5,5)=r+(1,1,1,1,1),
q=(1,1,1,1,1), q_Z=1.
```

Its actual Schur matrix is the same column shear as in the earlier
two-copy proper-row note, so its basic nine-object determinant is -1.
The source dimensions follow from the exact Hom blocks. Relative to
the original eight-object dimension 8027, the changes are

```text
old-to-new: 24*(15-15)=0,
new-to-old: (2-1)*24*15=360,
new-to-new: 24*5+24*146+(2*5-4)*24^2=7080.
```

The eight-object dimension is 15467. The actual Z column sums to 55,
its row to 3+32+2*24=83, and its diagonal is 1. Therefore the actual
basic nine-object algebra has dimension 15606 and determinant -1.

The explicit projective-and-Z approximation and its returned rad P0
are constructed separately in 2026-10-24-183159-a-source-kernel-with-nonzero-coefficient-ideal-action-and-its-exact-return.md. The
present Hom theorem confirms that its use of the quotient-source
compiler remains valid despite K J_R^c being nonzero.
