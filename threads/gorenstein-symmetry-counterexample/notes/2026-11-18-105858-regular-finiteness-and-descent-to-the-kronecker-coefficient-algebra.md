# Regular finiteness and descent to the Kronecker coefficient algebra

Date: 2026-11-18T10:58:58+09:00
Agent: Codex /root
Status: proved/agent, without independent audit or owner check.

Use the [aligned algebra B and module L](2026-11-18-104547-regular-resolutions-from-an-aligned-quantum-exterior-bimodule.md)
with r≥2 and n=r+1. Let κ be the path algebra of n arrows from s to t.
Write Y=(K_Y,U_Y;f₀=j_Y,f₁,…,fᵣ) for a representation with source
K_Y and target U_Y. In V=rad H₀ use the basis v₀=y, vᵢ₊₁=−wᵢ of the
[Kronecker construction](2026-11-18-104734-kronecker-summands-preserving-the-regular-resolutions.md).
Its presentation is H(Y)=(H₀⊗U_Y)/ρ_Y(K_Y), where
ρ_Y(a)=Σvᵢ⊗fᵢ(a). Denote the two quiver projectives by P_t=(0,k)
and P_s=(k,kⁿ) with arrows the coordinate inclusions.

Let T=P_t⊕P_s⊕C be basic, with C nonzero and every indecomposable of
C having injective first arrow and jointly spanning arrow images. Put

    E=End_κ(T),     G=B⊕L⊕H(T),     R=End_B(G),     S=End_κ(C).

Endomorphisms multiply by composition. The two vertex spaces K_C,U_C
are left S-modules. The exact finite-side test is

    id(_R R)<∞  ⇔  id(_E E)<∞
                ⇔  id(_S S), id(_S K_C), id(_S U_C) are all finite.

If C contains the deficient Z of the [rank construction](2026-11-18-105033-a-rank-defect-forces-both-regular-dimensions-to-be-infinite.md)
and Hom_κ(C,Z)→Hom_κ(C,Z₋) is onto, finite id(_R R) forces finite
id(_S S) and infinite id(S_S). In particular any counterexample
obtained with these hypotheses already occurs at the strictly smaller
algebra S.

## Proper approximations on the two sides of the comparison

Write M_E(Y)=Hom_κ(T,Y), M_R(Y)=Hom_B(G,H(Y)). For every Y with
j_Y injective, these right modules have the same projective dimension.
To see this, take a minimal right add(T)-approximation T₀→Y. It is onto
at both vertices because T contains both quiver projectives. Its kernel
Y₁ still has injective first arrow. In the presentations H₀⊗U modulo
ρ(K), the source, target and relation sequences are exact, so
0→H(Y₁)→H(T₀)→H(Y)→0 is exact. On applying Hom_B(G,−) it remains
exact. Maps from B lift on elements. Maps from L land in the socle,
and the socle equals the radical of every H(Y) with injective first
arrow. Radical elements lift since U_{T₀}→U_Y is onto. Between
coefficients the degree-zero maps lift by the approximation and the
degree-one maps lift on socles. Every endomorphism of H(T₀) is the
sum of a coefficient endomorphism in degree zero and a map from top
to socle in degree one. The latter ideal is square-zero. Thus
minimality is preserved. Applying this to successive kernels gives
minimal projective resolutions terminating in the same degree.
Indeed the right Hom functors here detect zero and the construction
sends the indecomposable summands of T to distinct indecomposables.

Use the coefficient injectives I_t=(kⁿ,k;pr₀,…,prᵣ) and I_s=(k,0),
and I'=(kʳ,k;0,pr₁,…,prᵣ). Restriction along I'⊂I_t and the quotient
to I_s identify the exact sequence

    0 → M_E(I') → M_E(I_t) → M_E(I_s) → 0

with the duals of U_T/jK_T, U_T and K_T, in that order. Surjectivity
uses injectivity of j_T. We will need the following three tests. Here
S_B,S_L are the right simples at B,L and Q_k=Hom_B(G,k).

| right R-module of finite pd | equivalent right E-module of finite pd |
| --- | --- |
| S_B | M_E(I_t) |
| S_L | M_E(I') |
| Q_k | M_E(I_s) |

For I_t choose a right add(T)-approximation T₀→I_t. It is specified
by its target functional d, its source map being (df₀,…,dfᵣ). Lift d
to a module map H(T₀)→rad B along rad B→k. Such a lift exists by the
formula for Hom(H(Y),B). Together with the inclusion J=Lʳ→rad B
this is a right G-approximation. Every map from a coefficient to
rad B gives a target functional, all of which lift after composition
from T₀. Any difference lands in J. Maps from B lift on elements,
and every L→rad B lands in J. The kernel is the kernel of H(T₀)→k.
It equals H(ker(T₀→I_t)) since H(I_t)=k, the coefficient approximation
is epic at both vertices and I_t has independent relations. This is
the second kernel for S_B and the corresponding coefficient kernel
gives the first kernel for M_E(I_t).

For I' we have H(I')=L. A degree-zero map H(Y)→L is a functional
on U_Y annihilating j_Y K_Y, precisely the datum of a map Y→I'.
The right approximation for I' covers rad Q_L after applying H and
Hom_B(G,−). Indeed the socle surjection covers all degree-one maps
and covers exactly the radical at L, since L→H(T₀) lands in its
socle. Again the kernel is H of the coefficient kernel, which has
injective first arrow.

For I_s write h:K_{T₀}→k for the approximation, and extend h over the
first arrow to a functional d:U_{T₀}→k. Use L⊕H(T₀)→k given by the
top quotient on L and d on H(T₀). For a coefficient Y every top
functional restricts along j_Y to a map Y→I_s. Lift its restriction
through T₀ first. The difference vanishes on j_Y K_Y and therefore
lifts through L. Maps from B or L also lift. The kernel is H of the
coefficient kernel, with generator space U_{T₀} and relation space
ker h. Indeed map H₀⊗U_{T₀} into L⊕H(T₀) by a lift of −d on the
first component and the quotient on the second. A relation ρ(a)
maps to −h(a) times the socle generator of L. Since h is onto, this
map fills the kernel, and the remaining relations are exactly ρ(ker h).
This proves the three tests by comparison of the displayed kernels.

## Necessity of the coefficient condition

Put Q_Y=Hom_B(G,Y) and F_Y=D Hom_B(Y,G). The modules F_B,F_L have
projective dimension at most one and two respectively, throughout
these enlargements. The following sequences hold for every such T:

    0 → S_B → F_B → F_{H₀} → 0,
    0 → J' → F_L → F_k → 0,        0 → S_L → J' → S_Bʳ → 0,
    0 → F_k → F_{H₀}ⁿ → F_{H(P_s)} → 0.

For the first sequence use B→H₀. For the middle two restrict L→G
to soc L. The images at B,L are the entire socles there, of
dimensions r,1. Every L→H(Y) kills soc L, and every B→L kills soc B.
The radical of End_B(B) kills its socle as well. For the last sequence
the single relation of H(P_s) has coefficients a basis of V. Thus
any k→G extends over its inclusion in H₀ⁿ. At B one uses y rad B=soc B,
and at L,H(T) one uses rad=soc. These observations prove exactness
after the indicated duals.

If id(_R R) is finite then all right R-injectives have finite pd.
The sequences therefore give finite pd for S_B, F_k and S_L. The
three tests above give finite E-pd for D U_T and D(U_T/jK_T).
Restrict a graded right R-projective to the H(T) vertices and to
the degree-zero coefficient algebra E. For Q_{H(Y)} the layers are
the projective M_E(Y) in degree zero and copies of D U_T in degree
one. For Q_L they are D(U_T/jK_T) and D U_T in these degrees.
For Q_B the degree-one layer maps onto D U_T by the top quotient
rad B→k. Its kernel is D(U_T/jK_T)ʳ, corresponding to maps of
degree one into J=Lʳ. Its degree-two layer is (D U_T)ʳ. These
identifications commute with precomposition by coefficient maps.

Taking a single graded layer on these vertices is exact. Every layer
just described has finite E-pd. Graded modules of finite projective
dimension have finite graded projective resolutions here, by lifting
homogeneous generators of successive tops. The algebra is nonnegatively
graded, its positive part is nilpotent, and the primitive idempotents
are homogeneous of degree zero. Apply the degree-zero layer to a finite
resolution of F_{H(Y)} for each summand Y of T. Its degree-zero term as
a module is D Hom_κ(Y,T). This proves finite pd for every right
E-injective, hence id(_E E)<∞.

## Sufficiency of the coefficient condition

Suppose id(_E E)<∞. In particular M_E(I_t) and M_E(I_s) have finite
pd, since they are D Hom_κ(P_t,T) and D Hom_κ(P_s,T). So does
M_E(I'). The three tests give finite R-pd for S_B,S_L,Q_k, and the
short exact sequences give finite R-pd for F_{H₀} and F_k.

Projection R→E kills the B,L vertices and retains the degree-zero
block between coefficients. It is an algebra epimorphism since
composites between coefficients through B or L have positive degree.
Inflate a right E-module along this map. For a summand Y of T the
surjection Q_{H(Y)}→Inf M_E(Y) has in its kernel the maps into
soc H(Y), a copy of Q_k for each socle dimension. After these maps are
factored out, the remaining kernel is supported just at B and is a sum
of dim U_Y copies of S_B. At L every map lands in soc H(Y), at a
coefficient the top map is the coefficient morphism itself, and at B
the quotient of all elements by the socle is U_Y. Inflated projectives
therefore have finite R-pd. The same holds for the inflation of any
right E-module of finite pd.

Writing d=dim K_Y and u=dim U_Y, the relation presentation of H(Y)
yields an exact sequence of right R-modules

    0 → Inf D Ext¹_κ(Y,T) → F_kᵈ → F_{H₀}ᵘ → F_{H(Y)} → 0.

To verify the term at the left, apply Hom_B(−,G) to the presentation
before taking duals. At a coefficient W the possible restrictions
to ρ_Y K_Y give the quotient

    Hom(K_Y,(V⊗U_W)/ρ_W K_W) / {a ↦ (1⊗g)ρ_Y(a),  g:U_Y→U_W}.

Lifting the numerator to V⊗U_W and then quotienting by maps
ρ_W h, h:K_Y→K_W, gives the usual two-term arrow complex for
Ext¹_κ(Y,W). The formula is natural in W. Positive-degree coefficient
maps kill its socle values. At L every functional on K_Y extends
along j_Y; a top map of H₀ᵘ into L gives this restriction. At B choose
the images of the generators in J=Lʳ. Multiplication by y there
reaches the whole socle and all wᵢ kill J, so the same extension gives
every prescribed restriction. This proves the formula including the
action of R. Finally, take a two-term quiver projective resolution of
Y. Both terms belong to add(T). Applying D Hom_κ(−,T) expresses
D Ext¹_κ(Y,T) as the first term of an exact sequence with three finite-pd
modules, namely the right E-injectives corresponding to the two
projective terms and to Y. Its inflation therefore has finite R-pd.
The displayed sequence gives finite pd for F_{H(Y)}. This covers the
right R-injectives.

## Removing the two quiver projectives

A spanning coefficient has no map to P_t. A nonzero map from an
indecomposable spanning coefficient to P_s must be onto at the source,
since otherwise its target map also vanishes. The target image then
contains all n coordinate vectors. Such an epimorphism splits since
P_s is projective. Thus no summand of C maps to P_s.

Removing P_t and then P_s consequently gives two triangular algebras
with a field in the upper left corner and zero upper right block. The
first has lower right algebra S₀=End_κ(P_s⊕C) and lower left module
U_{P_s⊕C}. The second has lower right algebra S and lower left module
K_C. For A=[[k,0],[N,S₁]], a right A-module has finite pd exactly
when its lower component has finite S₁-pd. Restriction sends the two
types of right projectives to zero or to S₁-projectives. Conversely
lift a finite projective resolution of the lower component, at each
stage adding upper field projectives to obtain an epimorphism. After
the lower component vanishes, the remaining kernel is a sum of upper
field projectives. For the dual of the left regular module the lower
components are D N and D S₁. Applying this criterion twice gives the
claimed three injective dimensions over S, since restriction of
D U_{P_s⊕C} to S gives D U_C.

## The deficient coefficient forces the opposite infinity below

Write A for the square-zero target map of Z, b=dim ker A−rank A>0.
In the coefficient category the kernel of Z→Z₋ is Z₋⊕P_tᵇ. Because
Hom_κ(C,P_t)=0 and Hom_κ(C,Z)→Hom_κ(C,Z₋) is onto, the right S-module
N=Hom_κ(C,Z₋) has an exact projective resolution with every term
Hom_κ(C,Z) and every internal differential postcomposition with ε.
Indeed the embedded image of Z₋ uses ε at the source and im A at the
target, so the quotient followed by that embedding is the endomorphism
ε of Z. Tensor the resolution with the left S-module U_C. Evaluation
at the summand Z identifies every projective term tensored with U_C
as U_Z and every internal differential as A. Hence

    Tor_i^S(N,U_C) ≅ ker A/im A ≠ 0        for every i≥1.

In particular pd(_S U_C)=∞. If id(_R R)<∞, the comparison already
proved gives finite id(_S U_C) and finite id(_S S). Finite id(S_S)
would make all left S-injectives of finite pd by duality. A finite
injective resolution would then make U_C of finite pd, a contradiction.
This proves id(S_S)=∞. The degree-zero C corner occurs as a subspace
of R alongside the nonzero B and L corners, so dim S<dim R.

## Canonical implications

An arbitrarily large simultaneous addition retaining the two quiver
projectives and the deficient recurrence can only succeed if its
coefficient algebra already has the same one-sided regular finiteness.
The [explicit pair](2026-11-18-105858-a-pair-with-injective-dimensions-three-and-infinity-at-one-idempotent.md) exhibits a finite injective dimension at the
previously failing idempotent while another opposite projective remains
infinite.
