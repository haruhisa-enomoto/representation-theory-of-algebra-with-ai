# Image adjunction removes the loop and creates a nonexact coefficient return

Date: 2026-10-24T13:51:14+09:00
Agent: /root/geometric_orientation (constructing agent); /root (recording)

Status: `proved/agent`; constructing proof by
`/root/geometric_orientation`, 2026-10-24. No independent audit, owner
check, or new computation. All fields are allowed. The source algebra
and cycle ideals come from `/root/field_reductions`'s
`2026-10-24-131721-two-channel-kernel-and-explicit-surviving-cycle.md`. The image-adjunction operation was
proposed by `/root` after the explicit loop in
`2026-10-24-135114-cycle-ideal-coefficients-and-projective-fiber-reduction.md` was identified.

The coefficient algebra below has finite global dimension. Its actual
fiber has a four-dimensional first self-extension space and no higher
self-extensions. Equivalently, its dual-fiber resolution returns a
nonzero first Tor module. This is an actual failure of exactness in the
coefficient transport, not a finite-global-dimension assertion about the
final common-channel endomorphism algebra.

## 1. The four actual modules and all maps needed below

Keep A, V=vA, B_1=bA, and S=hA=S_2 from the preceding note. Adjoin
Q=im n, where n:B_1→B_1 sends b to ε² at position (0,1), ba' to
ε² at position (0,2), and kills B_1∩J. Thus Q has basis q_1,q_2
and its only nonzero radical action is q_1a'=q_2.

Write

```
α:B_1→Q,       b↦q_1, ba'↦q_2, J↦0,
β:Q→B_1,       q_i↦ε² at position (0,i).
```

These are A-linear, αβ=0, and βα=n. Consequently the old loop n
now factors through a distinct indecomposable module.

Let p_0,p_1,p_2,q_2^V be the basis of V from the preceding note. Define

```
F_0:V→B_1,  p_i↦ε_(0,i),     q_2^V↦ε²_(0,2),
F_1:V→B_1,  p_i↦ε²_(0,i),    q_2^V↦0.
```

These form a basis of Hom_A(V,B_1). Indeed the image of p_0 lies in
span(ε_(0,0),ε²_(0,0)); the actions a,a',c then force all other
images exactly as displayed. The remaining basis maps are

```
j_0,j_1:S→V,       1↦p_2,q_2^V,
γ_0,γ_1,γ_2:S→B_1, 1↦1,ε,ε² at position (0,2),
ι:S→Q,             1↦q_2.
```

Besides the identities and n, all nonzero Hom spaces between distinct
objects are spanned by these maps and by α,β. In particular

```
Hom(B_1,V)=Hom(B_1,S)=Hom(V,Q)=Hom(Q,V)=Hom(Q,S)=Hom(V,S)=0.
```

For example a map Q→V must send q_1 to λp_1; applying c forces
λ=0. A map V→Q vanishes first at vertex 0, then at vertex 1 by a,
and finally on both basis vectors at vertex 2 by a' and c. A map
Q→B_1 sends q_1 to λb+uε+vε² at vertex 1; applying c gives
λ=u=0, leaving β. The maps B_1→Q are determined freely by the
image of b and are multiples of α.

The compositions needed in the proof are

```
αβ=0,     βα=n,     αF_0=αF_1=0,
F_0j_0=γ_1,  F_0j_1=F_1j_0=βι=γ_2,  F_1j_1=0,
αγ_i=0,    nF_i=0.
```

These follow by evaluating the specified maps on their displayed bases.

## 2. The coefficient algebra passes the loop gate

Set W=V⊕B_1⊕S⊕Q and C=End_A(W). Every summand is split
indecomposable; V,S,Q are bricks and End(B_1)=k[n]/(n²). Its Hom
matrix, in this order and in source-row convention, is

```
C_W = [[1,2,0,0],
       [0,2,0,1],
       [2,3,1,1],
       [0,1,0,1]].                                  (1)
```

Its determinant is 1. The only possible diagonal radical element is
n, and n=βα is now in rad² C. Thus C has no quiver loops. In the
two-object full subcategory on B_1,Q, the maps α,β form the standard
two-vertex algebra with αβ=0 and βα≠0, of global dimension two.
The vertex V only maps toward this subcategory, and S only maps
toward V and that subcategory. Hence C is obtained by two triangular
one-point attachments with diagonal algebra k. A triangular attachment
to a finite-global-dimension finite-dimensional algebra again has finite
global dimension: its off-diagonal module has finite projective
dimension over that algebra, and the new simple has the corresponding
finite projective resolution. Applying this twice proves gldim C<∞
(the coarse bound four is sufficient here).

The actual fiber dimensions are w=(4,9,1,2). Solving C_W x=w gives
x=(-10,7,5,-5), and therefore

```
w^tr C_W^(-1)w=18.                                  (2)
```

The common-channel Schur determinant is 1+18q_R(L,K). In particular,
on a negative unimodular old host it preserves determinant −1 whenever
the actual source pair has q_R(L,K)=0. No such source pair or terminating
final resolution is inferred just from (2).

## 3. Actual left-C projective presentations of the fiber

The right A-idempotents decompose the left C-module W as

```
W=N_0⊕N_1⊕N_2,       N_i=W e_i.
```

Write P_X=C e_X for the left C-projective at coefficient object X.
Its elements are maps X→W, and its component at Y is Hom_A(X,Y).
Let S_B be the left C-simple supported at B_1.

Evaluation on p_0 identifies P_V with N_0. Indeed its two B_1
components F_0,F_1 map to ε_(0,0),ε²_(0,0), respectively.

Evaluation on p_1 and b gives a surjection

```
P_V⊕P_B → N_1.
```

At B_1 the only dependence is F_1(p_1)=n(b)=ε²_(0,1).
At Q the vector α maps to q_1 and introduces no further dependence.
Consequently the kernel is S_B, embedded by the vector (F_1,−n):

```
0 → S_B --(F_1,−n)→ P_V⊕P_B → N_1 → 0.             (3)
```

There is also the exact projective resolution

```
0 → P_Q --α→ P_B → S_B → 0.                         (4)
```

The indicated map sends the Q generator to α∈P_B and its B_1
component β to n. These are linearly independent at their separate
vertices and span rad P_B, proving exactness directly.

Finally, evaluation on the S generator and ba' gives

```
0 → P_Q --(ι,−α)→ P_S⊕P_B → N_2 → 0.              (5)
```

At Q the relation is ι(1)=α(ba')=q_2. Applying β gives at B_1
the relation γ_2(1)=n(ba')=ε²_(0,2). There are no other relations:
the images j_0,j_1 span V e_2, γ_0,γ_1,γ_2 span the J-part of
B_1 e_2, ba' is its remaining independent vector, and ι spans Q e_2.
Thus the kernel in (5) is exactly P_Q, with the displayed embedding.

In particular N_1 is not projective. If (3) split, its S_B kernel
would be a direct summand of P_V⊕P_B. Neither indecomposable projective
is the simple S_B: P_V has two B_1 radical components, while P_B has
the nonzero radical P_Q. Krull–Schmidt excludes such a summand. Thus
the regular-coefficient Morita reduction from the preceding note does
not apply to this fiber.

## 4. The four-dimensional return obstruction

For any X in the coefficient list,
Hom_C(P_X,W)=W_X, the actual vector space of that A-module. Also

```
Hom_C(S_B,W)=soc_B(W)=ker(α:B_1→Q)=B_1∩J,
```

of dimension seven. Applying Hom_C(-,W) to (3), the restriction map
from W_V⊕W_B is

```
(x,y) ↦ F_1(x)−n(y).                               (6)
```

Its image is the three-dimensional space spanned by ε² at positions
(0,0),(0,1),(0,2). Indeed F_1 has exactly this image, and im n is
contained in it. Therefore

```
Ext_C^1(N_1,W) ≅ (B_1∩J)/F_1(V),       dimension 4. (7)
```

From (4), Ext_C^1(S_B,W) is the cokernel of
α:B_1→Q, hence is zero. This gives Ext_C^2(N_1,W)=0, and all higher
groups vanish from the two-step projective resolution supplied by
(3)–(4). From (5), Ext_C^1(N_2,W) is the cokernel of

```
W_S⊕W_B → W_Q,       (s,y)↦ι(s)−α(y),
```

which is surjective because α is. N_0 is projective. We have proved
the full statement

```
dim Ext_C^1(W,W)=4,       Ext_C^n(W,W)=0 for n≥2.    (8)
```

The surviving four-dimensional right A-module in (7) has bases ε at
vertices 0 and 1, and 1,ε at vertex 2. Its nonzero radical actions
are a:ε_0↦ε_1 and a':ε_1↦ε_2. Thus it is the direct sum of the
length-three path module on a,a' and S_2. This identifies the actual
quotient map responsible for (8), beyond its dimension.

Duality over k gives

```
D Tor_n^C(DW,W) ≅ Ext_C^n(W,W).
```

Accordingly,

```
dim Tor_1^C(DW,W)=4,       Tor_n^C(DW,W)=0 for n≥2.  (9)
```

The projective resolution of the right C-module DW is finite because
C has finite global dimension. Nevertheless tensoring it with the
actual left C-fiber W is not exact: (9) is its precise first homology.
This proves why finite coefficient projective dimension cannot, by
itself, be used to claim exactness of the returned coefficient complex.
It does not refute a stronger eventual-reset theorem; it identifies a
nonzero homological term that such a theorem would have to handle.

For reference, the Euler form and (2),(8) also give
dim End_C(W)=18+4=22. This is a consequence of the actual projective
presentations, not a prescribed double-centralizer dimension.

## 5. First common-channel kernel and the remaining obligation

The socle of the left C-fiber lies entirely at B_1 and has multiplicity
seven there: the maps F_0:V→B_1 and β:Q→B_1 are injective, the
S-component is detected by j_0, and the B_1 component is ker α.
Hence the projective cover of DW is

```
(e_B C)^7 → DW.
```

In the coefficient-object order V,B_1,S,Q, its kernel has dimension
vector

```
7(2,2,3,1)−(4,9,1,2)=(10,5,20,5).                 (10)
```

Choose functionals λ_1,...,λ_7 on B_1 dual to the seven basis vectors
of B_1∩J and zero on b,ba'. The cover is the actual natural map

```
Hom_A(W,B_1)^7 → DW,       (g_r)↦Σ_r λ_r g_r.       (11)
```

For an inflated old module X with h=dim underlineHom_R(L,X), the
common-channel approximation uses E_(B_1)^(7h), with U-block maps
given by stable-Hom representatives L→X tensor the λ_r, together
with an old projective cover of X. Its kernel Z satisfies the exact
sequence proved in the common-channel note:

```
0 → H_G(ann_M Z) → H_G(Z) → (Ω_C DW)^h → 0,
ann_M Z ≅ Ω_R X ⊕ K^(63h) ⊕ (an R-projective).      (12)
```

The exponent is dim(B_1)·7h=9·7h. Formula (11) supplies the actual
maps, while (9) shows that returning a finite resolution of the last
term to coefficient modules introduces a nonzero first homology.
Thus neither the coefficient loop gate nor the regular exact-functor
gate closes this operation. The live task is the extension interaction
in (12), including the four-dimensional return (7), and its effect on
the old infinite syzygies. No cancellation or termination is asserted
without those connecting maps.

## Canonical implications

Image adjunction factors the identified coefficient loop and supplies an actual partial family with finite-global-dimension coefficient algebra but nonzero returned Tor. The remaining obligation is the interaction of its explicit coefficient-kernel extension with the old syzygies; no finite-global-dimension result for the final common-channel algebra follows.
