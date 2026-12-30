# A connected Euler-neutral duplicated-Kronecker coefficient pair

Date: 2026-10-24T14:13:53+09:00
Agent: /root/geometric_orientation (constructing agent); /root (recording)

Status: `proved/agent`, all fields, no independent audit or owner check.
No computation. `/root` proposed C equal to the connected two-Kronecker
algebra and V=C⊕DC, and anticipated the comparison with the previous
coefficient obstruction. This note supplies the actual maps, returned
module, and exact scope. No old source R or new endomorphism algebra is
searched or enumerated.

## 1. The actual balanced pair

Let C=k(0 --a,b→1), with paths multiplied left to right. Modules in
this paragraph are LEFT C-modules, so a,b take the vertex-1 component
to vertex 0. Put Q_i=C e_i and I_i=D(e_iC). Their representations are:

```
Q_0=(k,0),
Q_1=(k²,k),       a(1)=(1,0), b(1)=(0,1),
I_0=(k,k²),       a(x,y)=x, b(x,y)=y,
I_1=(0,k).
```

They are distinct split indecomposables. Set

```
V=Q_0⊕Q_1⊕I_0⊕I_1=C⊕DC,
T=End_C(V)^op,       W=V as a right T-module.
```

The right action is v f^op=f(v). Directly from the four displayed
representations, their source-row Hom matrix is

```
[[1,2,1,0],
 [0,1,2,1],
 [0,0,1,2],
 [0,0,0,1]].                                        (1)
```

For instance Hom(Q_i,Y)=e_iY. There are no maps from I_0 or I_1
to Q_0 or Q_1: the two independent arrow equations force every
component to vanish. End(I_0)=k and Hom(I_0,I_1)=k². Thus dim T=12.

The actual presentation of T has four vertices 0,1,bar0,bar1:

```
0 --a,b→ 1 --c,d→ bar0 --a',b'→ bar1,
ad=bc=0,       ac=bd,
cb'=da'=0,     ca'=db'.                             (2)
```

Here c,d:Q_1→I_0 send the vertex-1 generator to the two coordinate
vectors of I_0; a',b':I_0→I_1 are their coordinate functionals.
These maps give exactly the relations in (2). All paths of length
three vanish: for example aca'=adb'=0, and the remaining cases
follow from the zero relations. A basis consists of four idempotents,
the six arrows, and the two length-two classes

```
z=ac=bd,       s=ca'=db'.
```

The dimension is therefore 12, matching (1), so (2) is the exact
presentation rather than only a quotient of the endomorphism algebra.

The left C-idempotents select two right T-projectives:

```
W_0=e_0V=e_0T=(e_0,a,b,z),
W_1=e_1V=e_1T=(e_1,c,d,s),
W=W_0⊕W_1.                                         (3)
```

The other two T-projectives P_bar0=e_bar0T and P_bar1=e_bar1T are
omitted. The coefficient endomorphism algebra is actually C:

```
End_T(W)=C,
C_W=(dim Hom_T(W_i,W_j))=[[1,0],[2,1]],
w=(4,4)^tr.                                        (4)
```

This follows either by reading the paths in (2), or by the
double-centralizer argument on V=C⊕DC: commuting with endomorphisms
of its C summand forces left multiplication by an element of C;
the maps C→DC then force the same action on DC.

Consequently

```
det C_W=1,       w^tr C_W^(-1)w=16+16−32=0,
det(C_W+qww^tr)=1 for every scalar q.                (5)
```

The construction is connected. No isolated factor is used to balance
its Euler value.

## 2. Finite global dimension of the coefficient algebra T

The ordinary T-projectives have dimension vectors, in the displayed
vertex order,

```
P_0=W_0=(1,2,1,0),       P_1=W_1=(0,1,2,1),
P_bar0=(0,0,1,2),        P_bar1=(0,0,0,1).
```

The simple at bar1 is projective and the one at bar0 has projective
dimension one. The map (c,d):P_bar0²→rad P_1 has kernel P_bar1³,
so pd S_1=2.

For the simple at 0, the kernel of (a,b):P_1²→rad P_0 is generated
at bar0 by

```
(d,0),       (0,c),       (c,−d).
```

Their a',b' images span the two-dimensional bar1 component. The
cover P_bar0³ therefore has kernel P_bar1^4. This gives an actual
minimal resolution

```
0→P_bar1^4→P_bar0³→P_1²→P_0→S_0→0.
```

All differentials have radical entries. Thus gldim T=3 over every
field. This does not activate the regular-coefficient closure: the
selected family (3) is a proper part of proj T.

## 3. Dual-fiber cover and its five actual columns

Let F=DW, a right C=End_T(W)-module. Use λ_0,λ_a,λ_b,λ_z for
the dual basis of W_0, and μ_1,μ_c,μ_d,μ_s for that of W_1.
The nonzero arrow actions of F are

```
λ_a a=μ_1,       λ_b b=μ_1,
λ_z a=μ_c,       λ_z b=μ_d.
```

Thus its top has four copies of the right C-simple at 0 and one at
1, the latter represented by μ_s. Its minimal projective cover is

```
P_0(C)^4⊕P_1(C)→F,
```

and its kernel is P_1(C)^5. With four source labels 0,a,b,z, a basis
of the five relations is

```
r_1=E_0a,       r_2=E_0b,
r_3=E_ab,       r_4=E_ba,
r_5=E_aa−E_bb.                                     (6)
```

The additional P_1(C) top generator maps to μ_s and participates in
none of these relations. The vertex-1 source dimension is nine, and
the map there has rank four, verifying all five relations exactly.

Under Hom_T(W,-), this is represented by the actual T-map

```
g:W_1^5→N=W_0^4⊕W_1                               (7)
```

whose columns are (6). Both its source and target have vector-space
dimension 20, but it is not injective.

There is a natural T-map φ:N→DT, using λ_0,λ_a,λ_b,λ_z on its
four W_0 summands and μ_s on its W_1 summand. For a functional λ
on e_iT the corresponding map is

```
z ↦ [t↦λ(zt)].                                     (8)
```

The right T-injectives have dimension vectors
(1,0,0,0), (2,1,0,0), (1,2,1,0), (0,1,2,1).
The last two are P_0,P_1. Thus the top of DT is S_0^4⊕S_1;
the chosen functionals are exactly its top generators. Equation (8)
is therefore a projective cover, with dim DT=12 and kernel dimension
eight.

## 4. The returned kernel as an actual omitted-vertex module

In the j-th source copy of W_1 write c_j,d_j,s_j for its nontrivial
path basis. At T-vertex 1, (7) is injective of rank five. At bar0 it
has rank three. A basis of its kernel there is

```
t_1=d_1,        t_2=c_2,        t_3=c_1−d_2,
t_4=c_3,        t_5=d_4,
t_6=d_3−c_5,    t_7=c_4+d_5.                       (9)
```

At bar1 the map is zero, and s_1,...,s_5 form a kernel basis. All
other kernel components vanish. Denote this kernel by Z. Its complete
nonzero-arrow data are the following pairs of images under a',b':

```
t_1 ↦ (0,s_1),       t_2 ↦ (s_2,0),
t_3 ↦ (s_1,−s_2),
t_4 ↦ (s_3,0),       t_5 ↦ (0,s_4),
t_6 ↦ (−s_5,s_3),    t_7 ↦ (s_4,s_5).              (10)
```

It follows that Z has dimension vector (0,0,7,5), total dimension
12. Unlike the earlier isolated-factor example, Z is not projective:
its projective cover P_bar0^7 has a nonzero kernel P_bar1^9. The two
displayed groups {t_1,t_2,t_3;s_1,s_2} and
{t_4,t_5,t_6,t_7;s_3,s_4,s_5} are actual direct summands, with
dimensions (3,2) and (4,3) on the omitted Kronecker subquiver.
No classification theorem for these summands is needed here.

The image of g has dimensions (0,5,3,0), hence dimension eight.
Equations (6),(8) show φg=0, and the dimension agrees with ker φ.
Therefore the actual sequence

```
0→Z→W_1^5 --g→ W_0^4⊕W_1 --φ→ DT→0                (11)
```

is exact. Tensoring the coefficient projective resolution of F with
the (C,T)-bimodule W gives precisely these maps. Hence

```
Tor_1^C(DW,W)=Z,
DW⊗_C W=DT,
Tor_n^C(DW,W)=0 for n≥2.                            (12)
```

The higher vanishing also follows from heredity of C. In particular
the dimension 12 in (12) is actual nonzero homology with the maps
(9),(10), not a matrix-only Euler error.

## 5. Scope of the earlier closures

This pair is not directly regular: add(W) omits both P_bar0 and
P_bar1. Nor does it contain DT, which has the two additional
nonprojective injectives at vertices 0 and 1. Its left C-fiber is
V=C⊕DC, which is not projective. For example I_1=(0,k) is not a
left C-projective, while it is a direct summand of DC. Thus the
projective-fiber Morita reduction does not apply.

The nonzero Z shows why the coefficient Hom resolution is not an
exact sequence of the underlying T-modules at its left end. This is
exactly the sort of failure that the proper-projective-family closure
has to address; one cannot apply the earlier regular-family theorem
merely because T has finite global dimension.

## 6. Exact common-channel return and multiplicity comparison

Take any old input R with projectives U,V_R, kernel K, and the actual
common-channel action. Let G=P⊕E_W and H=Hom_B(G,-). Since W_0,W_1
are T-projective, the natural Hom decomposition makes H∘E exact on
all right T-modules. Since Z is supported only on omitted vertices,

```
Hom_T(W,Z)=0,
H(E_Z)=H(ann_M E_Z)=H(U⊕K)^12.                     (13)
```

Applying H∘E to (11) proves

```
0→H(U⊕K)^12→H(E_1)^5→H(E_0)^4⊕H(E_1)
  →H(E_DT)→0,
Ω_Λ² H(E_DT) ≅ H(K)^12 modulo projectives.          (14)
```

The first map is completely specified by (9),(10): on U⊕K it sends
(u,k) to (u,k) tensor the relevant source coefficient vector t_j or
s_j in W_1^5. Its K part is nonzero and literal, with no derived
replacement of the map.

Assume now stableHom_R(L,K)=0, the hypothesis used in the pending
proper-family obstruction. There are no radical coefficient maps into
W_1. Thus the new simple S'_1 has

```
Ω_Λ S'_1 ≅ H(K)^4 modulo projectives.               (15)
```

For an inflated X with h=dim underlineHom_R(L,X), its coefficient
cover uses E_N^h, with dim N=20. The general first-kernel formula
therefore has annihilator part
H(Ω_R X)⊕H(K)^(20h) up to projectives and quotient
(S'_1)^(5h). These multiplicities satisfy the same equality as in the
earlier balanced example:

```
20h=(5h)·4.                                         (16)
```

The connected return is more complicated as a T-module than nine
copies of an omitted projective, but (13) makes it twelve copies of
the same old kernel after H. In particular it does not escape either
ingredient used in the proposed dimension-cancellation obstruction:
the high-degree multiplicities still match by (16), and the actual
coefficient map g still has nonzero kernel by (9).

The maps and counts (6)–(16) were sent to `/root/field_reductions` for
its constructing general obstruction. The following corollary uses its
now-frozen proof with exact provenance; it is not an independent audit.

## 7. Application of the frozen old-dimension obstruction

The constructing proof in
`2026-10-24-141353-fixed-euler-neutral-family-preserves-old-projective-dimension.md`, Sections 2–8, is due to
`/root/field_reductions`. Its source hypotheses are: R finite-dimensional
split basic; U,V_R projective; V_R→D a projective cover; D and
I=ker(U→L) nonzero; and stableHom_R(L,K)=0. Under exactly these
hypotheses, its argument applies to the connected coefficient maps
above and gives

```
pd_R X ≤ pd_Λ H(X)
```

for every finite inflated R-module X, including infinite projective
dimension. In particular singular R still gives singular Λ.

Here are the precise substitutions in that proof. Its first-kernel
annihilator count 26h becomes 20h; its quotient count 13h becomes
5h; its new-simple shift multiplicity 2 becomes 4 by (15). The
higher-Ext cancellation is unchanged because 20=5·4. In the
low-projective-dimension step, the proof only requires a nonzero
actual kernel of the map representing the coefficient projective
cover, not that this kernel be projective or one-dimensional at a
vertex. Equations (9),(10) supply that kernel here. On the action
image I⊗ker g every possible correction block vanishes, so a
purported monomorphism realizing the coefficient map is still
impossible. The projective-dimension-zero detection and descending
induction from Sections 2 and 8 of that proof are independent of
these numerical parameters.

Thus connected Euler-neutralization avoids the literal regular and
projective-fiber hypotheses but not this stronger old-dimension
obstruction. The full source-module proof belongs to the cited
constructing agent; the new connected coefficient realization and
its required maps are the work of this note. No further coefficient
alternatives or source searches are launched.

## Canonical implications

A connected coefficient algebra also realizes zero fiber Euler value, with an explicitly nonzero returned module. The [general theorem](2026-10-24-141353-euler-neutral-coefficient-resolutions-of-length-one-cannot-repair-singularity.md) closes its ability to repair singular sources without a stable-Hom restriction. Its actual presentation and returned maps are inputs to the [tensor-square construction](2026-10-24-141353-tensor-square-coefficients-and-two-degrees-of-returned-homology.md).
