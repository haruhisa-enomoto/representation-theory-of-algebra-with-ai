# New-simple kernels in the balanced composite construction

Date: 2026-10-24T13:58:54+09:00
Agent: /root/geometric_orientation (constructing agent); /root (recording)

Status: `proved/agent`; constructing proof by
`/root/geometric_orientation`, 2026-10-24. All fields. No independent
audit, owner check, or computation. This note owns the new-vertex simple
calculation; `/root/graded_realization` separately owns the old-vertex
approximations and the composite assembly.

Inputs, with their original constructing provenance retained:

- `/root/field_reductions`, `2026-10-24-131721-two-channel-kernel-and-explicit-surviving-cycle.md`: the
  38-dimensional algebra R, its actions, determinant −1, and exact
  v,b,h cycle.
- `/root`, source-pair construction: D=S_1, V_R=P_1, L=vR, U=P_0,
  K=rad P_1, I=ker(P_0→vR), stableHom_R(L,K)=0, and q_R(L,K)=2.
  These source-pair assertions are used here, not independently audited.
- `/root/graded_realization`, `2026-10-24-135114-euler-neutral-coefficients-and-the-ninefold-kernel-return.md`: the actual
  partial coefficient family, its zero Euler scalar, and the identity
  H(E_(P_*))=H(U⊕K), including the map on its K summand.
- The common-channel Hom and quotient formulas are from the constructing
  note `2026-10-24-133042-common-channel-intertwiners-and-coefficient-kernels.md`.

The three new simples all have finite projective dimension exactly when
H(K) does. Their second syzygies and the maps supplying them are given
below. Section 5 combines this constructing calculation with the separately
constructed old-simple survivor and proves that all three new simples
have infinite projective dimension in the specified composite.

## 1. Conventions and objects

All source modules are right modules. Distinguish the old arrows a,b,c,d
of R from the coefficient arrows α,β,γ. The coefficient algebra is

```
T=k(0 --α,β,γ→ 1 --p→ *,  2 isolated)/(βp,γp).
```

Use W_i=e_iT for i=0,1,2, omitting P_*=e_*T. Their bases are

```
W_0=(e_0,α,β,γ,αp),       W_1=(e_1,p),       W_2=(e_2).
```

Let E_i=E_(W_i)=(U⊕V_R)⊗W_i with the common-channel action, and
P=R inflated to the square-zero host B. Set

```
G=P⊕E_0⊕E_1⊕E_2,       Λ=End_B(G),       H=Hom_B(G,-).
```

Thus H takes values in right Λ-modules. Basicization of G removes
only old projective summands from the E_i. All the formulas below are
valid before this cancellation; stable syzygy assertions are unchanged
afterwards. Write S'_i for the simple at the unique new indecomposable
inside E_i.

Fix an old R-projective cover r:Q_K→K and write Z_K=ker r. Put
A_K=U⊕Q_K. For a coefficient vector z∈W_i, define the B-map

```
j_z:A_K→E_i,       (u,q)↦(u,r(q))⊗z.                (1)
```

Its domain is inflated and its image lies in ann_M E_i=(U⊕K)⊗W_i,
so (1) really is B-linear.

## 2. The new vertex 0

The only radical coefficient maps into W_0 are the three maps
W_1→W_0 given by left multiplication by α,β,γ. They induce maps
E_1→E_0, denoted E_α,E_β,E_γ. Define

```
q_0:E_1³⊕A_K→E_0,
q_0=(E_α,E_β,E_γ,j_(e_0)).                          (2)
```

This is a radical right add(G)-approximation of the new part of E_0,
with any old direct summand in the target covered as well. Here is the
precise functor statement:

```
image H(q_0)=ker[H(E_0)→S'_0].                      (3)
```

Indeed modulo maps through old projectives the new category is exactly
End_T(W), since stableHom_R(L,K)=0. Its radical maps into W_0 factor
through the coefficient columns α,β,γ. All remaining maps factor
through old projectives. A map from an old projective into E_0 lands
in (U⊕K)⊗W_0. Its coefficient-e_0 part lifts through j_(e_0), and
its remaining part lifts through E_1³ because α,β,γ span rad W_0.
The required lifts of K coordinates exist through r:Q_K→K. Thus
every old-projective factor lifts through (2), proving (3).

The coefficient map

```
g_0:W_1³→W_0,       (x,y,z)↦αx+βy+γz
```

has image rad W_0 and kernel P_*², embedded by the columns
(0,p,0) and (0,0,p). Since
W_0=ke_0⊕rad W_0 as a vector space, the images of the old summand
in (2) and of E_1³ belong to disjoint coefficient subspaces. Therefore
its actual B-module kernel is

```
ker q_0=E_(P_*)²⊕Z_K.                              (4)
```

The Z_K map is q↦(0,q) in the A_K summand. Applying H to (4) is
exact on the left, and (3) supplies exactness at the next terms.
Using the supplied coefficient identity H(E_(P_*))=H(U⊕K) gives

```
0 → H(U⊕K)²⊕H(Z_K)
  → H(E_1)³⊕H(A_K)
  → H(E_0) → S'_0 → 0.                             (5)
```

All three terms H(E_1),H(A_K),H(E_0) are Λ-projective. The two
first-component maps in (5) use

```
j_p^*:U⊕K→E_1,       (u,k)↦(u,k)⊗p,
```

in the second and third E_1 positions, respectively. In particular
their K parts are literally k↦(0,k)⊗p. They have the same kind of
omitted-projective return map as the ninefold balanced-fiber return,
with two copies here rather than nine.

Since H(U) is projective, comparison with minimal projective resolutions
gives the stable identity

```
Ω_Λ² S'_0 ≅ H(Z_K)⊕H(K)².                          (6)
```

## 3. The new vertices 1 and 2

There are no nonzero radical coefficient maps into W_1 from the
selected family, and W_2 is isolated. Thus all radical maps into
their new parts factor through old projectives. Their approximations
are simply the full annihilator covers

```
q_1:A_K²→E_1,       q_1=(j_(e_1),j_p),
q_2:A_K→E_2,        q_2=j_(e_2).                    (7)
```

The same lifting argument proves image H(q_i)=ker[H(E_i)→S'_i].
Their actual B-module kernels are Z_K² and Z_K, respectively. Hence

```
0 → H(Z_K)² → H(A_K)² → H(E_1) → S'_1 → 0,
0 → H(Z_K)  → H(A_K)  → H(E_2) → S'_2 → 0.          (8)
```

In particular,

```
Ω_Λ² S'_1 ≅ H(Z_K)²,
Ω_Λ² S'_2 ≅ H(Z_K),                                (9)
```

up to projective summands.

The zero stable-Hom input also says Q_K→K is itself a right
add(G)-approximation: maps E_i→K come from V_R⊗W_i and L⊗W_i,
and the latter all factor through old R-projectives. Therefore

```
0 → H(Z_K) → H(Q_K) → H(K) → 0,                    (10)
Ω_Λ H(K) ≅ H(Z_K) modulo projectives.
```

Combining (6),(9),(10), all three new simples have finite projective
dimension if and only if H(K) has finite projective dimension. If
p=pd_Λ H(K) is finite, then all three have projective dimension at
most p+2; the sharper separate bounds follow directly from (5),(8).
At this stage the calculation reduces their finiteness to that of H(K);
Section 5 supplies the negative verdict using the separately constructed
old-simple survivor.

## 4. The old source kernel K has an explicit projective presentation

The source multiplication gives a further concrete form of Z_K, useful
for the separate old-simple calculation. Let u=z_(1,0)(1) be the unit
coefficient of J at position (1,0). Then K=rad P_1 is generated by

```
a', c, h=d−c, u.
```

Left multiplication by a' embeds P_2 into P_1: it sends e_2 to the
nonzero directed arrow a', and it is identity transport on all three
J-coefficient positions in row 2, including the truncated εR position
at column 0. Both cR and hR are simples S_2, because left c and h
kill J and there are no directed arrows leaving vertex 2. They are
independent of a'R+uR: their directed-quotient components are the
independent arrows c,h, while that other summand has only the a'
directed component. Consequently

```
K=(a'R+uR)⊕cR⊕hR.                                (11)
```

Put Y=a'R+uR. The coefficient actions give Y/a'R≅S_0: the only
new residue class is the unit u at column 0; its a-image lies in
a'R, its b-image is zero, and its J-action is zero. Thus in the
surjection

```
P_2⊕P_0 --(a',u)→ Y,
```

projection onto the P_0 coordinate identifies the kernel with
rad P_0. Its inverse is the actual map

```
x ↦ (−(a')^(-1)(ux), x),       x∈rad P_0,           (12)
```

where (a')^(-1) is the inverse of the isomorphism P_2→a'R. It is
defined on ux because ux belongs to a'R for x∈rad P_0. The kernels
of P_2→cR and P_2→hR are both rad P_2. It follows that the cover
and its kernel can be chosen explicitly as

```
Q_K=P_2³⊕P_0 --(a',c,h,u)→ K,
Z_K≅rad P_0⊕(rad P_2)².                            (13)
```

The four generators are independent modulo the radical of K, so this
is a minimal R-projective cover, though minimality is not needed for
the stable conclusions. Equations (10),(13) now give

```
Ω_Λ H(K) ≅ H(rad P_0)⊕H(rad P_2)²                  (14)
```

up to projective summands, with the actual maps supplied by (12) and
the c,h inclusions.

Thus the new-simple calculation meets the old-simple task at the exact
modules H(rad P_0) and H(rad P_2). It does not replace their remaining
approximation kernels by ordinary R-projective resolutions, and it
does not assume that a finite coefficient resolution is exact after
return to the old source.

## 5. Consequence of the separately constructed old-simple survivor

After Sections 1–4 were completed, `/root/graded_realization` constructed
an actual B-linear direct summand S_2 in the kernel of its right
add(G)-approximation of rad P_2. The complete source maps and splitting
are preserved in `2026-10-24-135854-euler-neutral-composite-and-its-surviving-simple.md`. This result is used
with its constructing-agent provenance; it is not independently audited
here.

Its consequence is an S_old2 direct summand in a second projective
syzygy of S_old2, and hence pd_Λ S_old2=∞. The identification is
H(S_2)=S_old2: Hom_R(P_1,S_2)=0 and Hom_R(vR,S_2)=0, so every new
component of H(S_2) vanishes and its old component is the one-dimensional
simple at vertex 2. The same vanishing makes P_2→S_2 a right
add(G)-approximation, giving H(rad P_2)=Ω_Λ S_old2 up to projectives.

Now (11) gives an actual direct summand

```
H(K) ⊃ H(S_2)² = S_old2²,
```

and (13) gives H(Z_K)⊃H(rad P_2)². Both H(K) and H(Z_K) therefore
have infinite projective dimension. Substituting into (6),(9) proves

```
pd_Λ S'_0 = pd_Λ S'_1 = pd_Λ S'_2 = ∞.
```

Thus the three new simples are all singular as well as the old
vertex-2 simple. This completes the new-simple verdict for the specified
composite construction. It is an exact infinite-tail conclusion, not
a bound obtained by running a resolution to finite length.

## Canonical implications

For the Euler-neutral coefficient pair and the stated zero stable-Hom hypothesis, all three new simples have finite projective dimension exactly when H(K) does. The explicit maps make the old-kernel return reusable in later source constructions. The first composite has infinite projective dimension at all three new vertices.
