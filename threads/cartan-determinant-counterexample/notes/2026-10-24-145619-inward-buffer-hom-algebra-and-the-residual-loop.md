# The inward buffer retains basic Cartan determinant −8

Date: 2026-10-24T14:56:19+09:00
Agent: /root/geometric_orientation (constructing); /root (recording)

Status: `proved/agent`, all fields. No independent
audit, owner check, or computation. Provenance: `/root` proposed the
inward buffer and derived the leading Schur minor and its stabilization;
`/root/graded_realization` constructed the exact modules and actions in
`2026-10-24-145619-inward-projective-buffer-breaks-the-old-source-lift.md`; `/root/geometric_orientation` supplied the quotient-aware
Hom formula and constructs the Hom/basis/basicization proof here. These
inputs are combined with their original provenance, not audited again.

There are nine distinct split indecomposable summands in the displayed
generator: the three old projectives and E_1,...,E_6. None of the E_l
contains an old projective summand. Hence the Schur determinant −8
computed below is the actual basic Cartan determinant. The inward
buffer also retains a new-vertex loop coming from Y.

## 1. Source restrictions used in the calculation

Use the inward S=k[t]/(t^6) source from 2026-10-24-145619-inward-projective-buffer-breaks-the-old-source-lift.md:

```
U''=U⊕P_2³,       U=P_0²⊕P_1,
t(u,q_0,q_1,q_2)=(Au+bq_0,q_1,q_2,0),
b(e_2)=τ=(-ac,0,d),       τ_1=Aτ=(ad,−ac,0),
τ_2=A²τ=(0,ad,0).
```

Its quotient is X=rad P_2. Let U_m=U''/t^mU'', X_l=X/t^lX,
and E_l=U_l⊕(S_l⊗P_1) with the relative evaluation action.
The faithful-image proof is in
`2026-10-24-145619-faithful-inward-action-images-and-the-symbolic-schur-formula.md`; all six action images
are faithful, so the Hom formula applies without a hidden Tor assumption.

Put Y=P_0/aP_1. The supplied R-module restrictions are

```
U_1=Y⊕(P_1/dR)⊕P_2,
U_2=[(P_0⊕P_1)/span{(ad,0),(-ac,d)}]⊕Y⊕P_2²,
U_3=[U/span{τ,τ_1,τ_2}]⊕P_2³,
U_4=[U/span{τ_1,τ_2}]⊕P_2³,
U_5=[U/kτ_2]⊕P_2³,
U_6=U⊕P_2³.                                        (1)
```

The subspaces being divided out are actual semisimple S_2 submodules
in the directed-path part of the indicated old projectives. They
intersect every coefficient row J_i trivially. Their dimension vectors
are

```
u_1=(6,8,10),       u_2=(12,16,20),
u_3=(17,23,29),     u_4=(17,23,30),
u_5=(17,23,31),     u_6=(17,23,32).                 (2)
```

The first two occurrences of Y are represented respectively in the
first and second P_0 coordinates of the old U. The maps to X_m kill
rad Y in both cases.

## 2. Hom spaces from the three distinct X_l modules

Write r_l=min(l,3). The source modules satisfy

```
Hom_R(X_l,S_2)=0,
dim Hom_R(X_l,J_i)=r_l,
dim Hom_R(X_l,P_i)=r_l,
dim Hom_R(X_l,Y)=1.                                 (3)
```

The last map has image rad Y. The earlier source Hom proof gives
these maps explicitly by truncated coefficient multiplication and the
constant-term functional at vertices 1 and 2.

Here is why quotienting the projectives in (1) does not add unknown
Hom terms. Since X_lJ=0, every map from X_l lands in the target's
J-annihilator. Before each quotient, that annihilator is the direct
sum of the full coefficient rows and some directed-path S_2
summands. Taking a quotient by the displayed semisimple subspace
does not add new annihilated vectors: every product by J lies in
the coefficient rows, while the quotient subspace has zero intersection
with those rows. The annihilator is therefore the old annihilator
modulo that semisimple subspace. Its remaining S_2 summands receive
no maps by (3). All surviving maps land in the unchanged coefficient
rows and lift to the original old projectives.

Consequently the exact dimensions are

```
h_l1=dim Hom_R(X_l,U_1)=1+2r_l,
h_l2=dim Hom_R(X_l,U_2)=1+4r_l,
h_lm=dim Hom_R(X_l,U_m)=6r_l       (m=3,4,5,6).      (4)
```

This proves the Hom basis interpretation of `/root`'s leading-minor
calculation. The two nonprojective Y terms are retained, not replaced
by projectives with the same dimension vector.

## 3. Exact Schur determinant

The old source-row Hom matrix is

```
H_R=[[4,3,2],[5,4,3],[7,6,4]],       det H_R=−1.
```

The quotient-aware formula proved in 2026-10-24-145619-faithful-inward-action-images-and-the-symbolic-schur-formula.md gives the
Schur entries of the complete generator Hom matrix:

```
S_lm=min(l,m)+h_lm+r_l(m+u_m0−u_m1).                 (5)
```

Using (2),(4) produces

```
S=[[3,4, 4, 5, 6, 7],
   [4,7, 8,10,12,14],
   [5,9,12,15,18,21],
   [5,9,12,16,19,22],
   [5,9,12,16,20,23],
   [5,9,12,16,20,24]].                              (6)
```

For the determinant, `/root`'s stabilization argument needs only the
leading three columns: because X_l=X_3 for l≥3, successive row
differences in rows 6,5,4 remove the correction terms and leave

```
(0,0,0,1,1,1),
(0,0,0,0,1,1),
(0,0,0,0,0,1)
```

as the bottom three rows. The bottom-right determinant is one and
the bottom-left block is zero. Thus

```
det S=det [[3,4,4],[4,7,8],[5,9,12]]=8.
```

The full displayed Hom determinant is therefore −8. Section 4 now
establishes that it is the basic Cartan determinant, rather than the
determinant of an unbasicized list.

## 4. All six E_l are new indecomposables with no old summands

First there are no old projective summands. Each X_l is projective-free,
so every map X_l→P_i has image in rad P_i. An inflated projective
inclusion into E_l has its V_l-component in K_l⊂rad V_l; a map
E_l→P_i has its U_l-component factoring through X_l. Their
composite therefore has image in rad P_i and cannot be a retraction.
This is the same explicit old-retraction argument as in 2026-10-24-145619-hom-spaces-and-cartan-index-for-the-strict-source-tensor-chain.md
for the preceding S³ chain, and it does not require U_l projective.

Modulo maps through old projectives, all correction blocks of the
relative Hom formula vanish except the maps X_l→Y in U_m for
m=1,2. Indeed the maps in (4) landing in the other summands lift
to old projectives by Section 2, the V_l blocks factor through the
projective V_l, and every X_l→K_m factors through an old P_2.
The maps X_l→Y do not factor through an old projective: maps
X_l into any such projective land in J, whereas J annihilates Y.

Let η_lm denote the remaining map X_l→rad Y⊂U_m, for
l=1,...,6 and m=1,2. Their ideal has square zero because
U_m→X_m kills rad Y. The new quotient category is therefore a
split square-zero extension of

```
End_S(S_1⊕S_2⊕...⊕S_6)
```

by precisely these twelve one-dimensional spaces. Each diagonal is
local with residue field k, and distinct lengths remain nonisomorphic
after quotienting by this ideal. In a Krull–Schmidt decomposition of
E_l, its orthogonal summand idempotents map to idempotents in this
local quotient, so exactly one can have nonzero image. Every other
summand identity factors through an old projective, making that summand
an old projective. Those old summands have already been
excluded. All six E_l are therefore distinct split indecomposables.
Together with P_0,P_1,P_2 they form a basic generator list, completing
the determinant assertion.

## 5. The remaining loop is again η_11

Canonical truncation and multiplication-by-t maps factor t on every
E_l through a neighboring, distinct truncation. These scalar maps
therefore belong to the square of the radical.

The η ideal behaves differently. Precomposition with the quotient
E_l→E_1 generates η_lm from η_1m. Postcomposition with
t:E_1→E_2 generates η_l2 from η_l1. Multiplication by t kills
the relevant constant-term functionals, the projection E_2→E_1
kills the second Y, and multiplication by t² kills the first Y.
It follows that η_11 survives modulo the square of the radical,
whereas these factorizations account for the other η entries.
Its actual source map is E_1→X_1→rad Y⊂U_1→E_1.

Maps through old projectives are already products of radical maps
between distinct old and new indecomposables. Hence η_11 is also
a loop of the full basic algebra. The inward buffer changes the
source homology and reaches the earlier relation vector, but retains
this Hom/Cartan obstruction. No further buffer or source variation
is proposed in this note.

## Canonical implications

The inward generator is basic with actual determinant -8 and a residual loop. Adjoining the image of that loop is a separate concrete operation, not a numerical stabilization.
