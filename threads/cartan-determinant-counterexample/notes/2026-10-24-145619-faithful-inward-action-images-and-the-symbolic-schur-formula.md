# Faithful action images and a symbolic Schur formula for the inward buffer

Date: 2026-10-24T14:56:19+09:00
Agent: /root/geometric_orientation (constructing); /root (recording)

Status: `proved/agent`, arbitrary field; no independent audit, owner
check, or computation. The inward buffer was proposed by `/root`.
`/root/graded_realization` owns its Tor, action-image and truncation-module
construction. This note proves faithfulness and leaves the resulting
module-Hom terms symbolic; it does not duplicate that construction or
assert a determinant for a basic algebra.

## 1. Every action image is faithful

Keep U=P_0²⊕P_1, A(x,y,z)=(az,x,0), ρ:U→X=rad P_2 and
I=ker ρ. Write

```
τ=(-ac,0,d)∈I,       σ=Aτ=(ad,−ac,0),
ω=A²τ=(0,ad,0).
```

These are linearly independent, as is seen successively from their
third, first and second coordinates. The map b:P_2→U sending
e_2 to τ has image the simple τR≅S_2 and lands in I.

Define

```
U''=U⊕P_2³,
T(u,q_0,q_1,q_2)=(Au+bq_0,q_1,q_2,0),
ρ''=(ρ,0,0,0),       I''=I⊕P_2³.
```

Then T^6=0, and ρ'' is S''=k[t]/(t^6)-linear when t acts on
X by ε. Let

```
J_l=(I''+T^lU'')/T^lU'',       1≤l≤6.
```

Take e=(0,0,0,e_2)∈I''. Its chain under T is

```
e, (0,0,e_2,0), (0,e_2,0,0), (τ,0,0,0),
(σ,0,0,0), (ω,0,0,0).
```

For l=1,2,3, the nonzero buffer coordinate of T^(l−1)e is absent
from every vector of T^lU''. For the remaining levels the explicit
powers give

```
T^4U''=span_k{σ,ω},
T^5U''=kω,       T^6U''=0
```

inside the old U coordinate. Thus T^(l−1)e survives modulo T^lU''
at every level l. A nonzero ideal of k[t]/(t^l) contains t^(l−1),
so J_l is faithful over S_l=k[t]/(t^l) for all six l.

This proof concerns the actual image J_l. It neither assumes nor
asserts that I''/t^lI'' injects into U''/t^lU''.

## 2. Hom matrix strategy after the module restrictions are supplied

Put U_l=U''/t^lU'', X_l=X/t^lX, V_l=S_l⊗P_1 and
E_l=U_l⊕V_l with relative evaluation. The faithful-image lemma in
`2026-10-24-145619-relative-evaluation-hom-spaces-with-noninjective-tensor-maps.md` applies at every pair of levels. Define

```
u_mi=dim(U_m e_i),
r_l=min(l,3),
h_lm=dim Hom_R(X_l,U_m).
```

The X_l modules stabilize at l=3. Their already constructed source
representations give dim Hom_R(X_l,P_i)=r_l for each old i and
dim Hom_R(X_l,K)=r_l, where K=rad P_1. Consequently

```
dim Hom_B(E_l,E_m)
 =min(l,m)+h_lm+3lm+l u_m1+m r_l.                    (1)
```

The old-to-new column is

```
a_m=(u_m0,u_m1,u_m2)^tr+m(3,3,6)^tr,
```

and the new-to-old row is

```
b_l=l(5,4,3)+r_l(1,1,1).                            (2)
```

The old source-row Hom matrix is

```
H_R=[[4,3,2],[5,4,3],[7,6,4]],       det H_R=−1.
```

Direct multiplication gives

```
b_l H_R^(-1)=(-r_l,l+r_l,0).
```

Therefore the exact Schur matrix of the full displayed Hom matrix is

```
S_lm=min(l,m)+h_lm+r_l(m+u_m0−u_m1).                 (3)
```

Its determinant controls the displayed generator-Hom determinant via
det H=−det S. Formula (3) remains valid for nonprojective U_m and
noninjective I''/t^mI''→U_m. The only remaining numerical inputs
are the actual U_m dimension vectors and the 18 source Hom spaces
Hom_R(X_l,U_m) with l=1,2,3 and m=1,...,6; later source indices
repeat X_3. They must come from the actual R-module restrictions,
not from dimension-vector substitution or an assumed exact Hom sequence.

## 3. Basicization guard

There are no old projective direct summands of E_l. As in
`2026-10-24-145619-hom-spaces-and-cartan-index-for-the-strict-source-tensor-chain.md`, every map X_l→P_i has image in rad P_i, since
X_l is projective-free. An inflated projective inclusion into E_l
has its V_l component in K_l⊂rad V_l, and a projection from E_l
to an old projective has its U_l component factoring through X_l.
Their composite cannot be the identity.

This does not prove that each E_l is indecomposable. The kernel of
its induced coefficient map can now involve nonprojective summands
of U_l, and its multiplication must be checked from U_l→X_l.
Thus (3) is presently a generator-Hom formula. It is a basic Cartan
formula only after the new summands and their multiplicities are
established. No full determinant arithmetic or source scan is done
in this note.

## Canonical implications

All six inward action images are faithful. The symbolic Schur formula is valid before a determinant or basicization conclusion, which is supplied by the separate inward Hom note.
