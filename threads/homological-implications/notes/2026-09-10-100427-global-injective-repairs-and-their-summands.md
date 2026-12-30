# Global injective repairs and their actual summands

Date: 2026-09-10T10:04:27+09:00
Agent: /root/fresh_arc_route, with /root
Status: proved/agent; full frozen text independently audited by /root/fresh_gsc_route; not an ARC resolution
Scope: finite-dimensional algebras over every field; left modules

## 1. Setup and whole-cokernel nonrigidity

Let M be an indecomposable noninjective module, E=End_A(M), and

    Ext_A^1(M,M)=Ext_A^2(M,M)=0.

Choose alpha in rad(E). Put K=ker(alpha), let h:K->I be its injective envelope,
extend h to j:M->I, and set

    f=(alpha,j):M->D=M direct_sum I,   L=coker(f).

The map f is monic. Write J_inj for the ideal in E of maps factoring through
injectives. The distinction between E/J_inj and the endomorphism ring modulo
PROJECTIVES is essential here.

The following whole-cokernel calculation was frozen and independently
audited earlier; we include its proof to keep the present result complete.
In fact it works for ANY finite injective I and j for which f is monic.
Applying Hom_A(M,-) to the repaired short exact sequence gives
Ext_A^1(M,L)=0. Applying Hom_A(-,L) then gives a surjection

    Ext_A^1(L,L) -> Ext_A^1(I,L).

For every r>=1 the target-variable long exact sequence gives

    0 -> coker(alpha_*:Ext_A^r(I,M)->Ext_A^r(I,M))
      -> Ext_A^r(I,L)
      -> ker(alpha_*:Ext_A^(r+1)(I,M)->Ext_A^(r+1)(I,M))
      -> 0.

These induced maps are nilpotent. Thus Ext_A^1(I,L) can vanish only if
Ext_A^1(I,M)=Ext_A^2(I,M)=0. In this last case, source dimension shifting
instead gives

    Ext_A^1(L,M)=E/(E alpha+Hom_A(I,M)j),
    Ext_A^2(L,M)=0.

The first denominator is E alpha+J_inj. Indeed any factorization
M --u--> J --v--> M through an injective extends along f to a map
(u_1,u_2):M direct_sum I->J, and
v u=(v u_1)alpha+(v u_2)j. This does not require j to be monic.
Applying Hom_A(L,-) now yields the vector-space quotient

    Ext_A^1(L,L)=E/(E alpha+alpha E+J_inj).

Every term of the denominator lies in rad(E), since M is indecomposable
noninjective. The quotient is nonzero. Together these two cases prove

    Ext_A^1(L,L) != 0.                                     (0)

The displayed sum need not be a two-sided ideal; no algebra structure on
that quotient is asserted.

Under the FULL ARC hypothesis Ext_A^{>0}(M,M direct_sum A)=0, the same
short exact sequence also gives

    Ext_A^r(L,A)=Ext_A^r(I,A)  for r>=2,
    0 -> Hom_A(M,A)/(Hom_A(M,A)alpha+Hom_A(I,A)j)
      -> Ext_A^1(L,A) -> Ext_A^1(I,A) -> 0.

Thus regular orthogonality of the whole repair requires regular
orthogonality of I and the indicated Hom surjectivity. An injective I
already has vanishing positive self-Ext. If it has a nonprojective summand,
regular orthogonality makes that summand an injective ARC candidate before
any summand of L is extracted. No decrease in dimension is automatic.
If I is projective, this construction stays in thick(A direct_sum M).
These observations alone say nothing about the regular Ext of an
individual summand of L; the decomposition arguments below retain that gap.

## 2. The nonzero costable branch with one cross-Ext vanishing

**Claim.** If alpha is nonzero in E/J_inj and Ext_A^1(I,M)=0, then L is
indecomposable. By (0), it has Ext_A^1(L,L) nonzero, so it has no nonzero
rigid summand.

First, f is left minimal without the cross-Ext assumption. Suppose a block
endomorphism g=(u,r;s,v) of D satisfies gf=f. Its equations are

    u alpha+r j=alpha,   s alpha+v j=j.

If u is a nonunit of the local ring E, then 1-u is a unit; the first equation
would make alpha factor through I. Thus u is a unit. The second equation
restricted to K says v h=h. Essentiality of h implies that v is injective,
hence invertible. Every map I->M->I lies in rad End_A(I): an invertible block
between indecomposable injectives would make one a direct summand of M.
Therefore v-s u^{-1}r is invertible, and so is g.

Consider the two-term complex C=[M --f--> D], in degrees -1 and 0, in
Kb(add(M direct_sum I)). Its differential is radical: the M-to-M entry is
alpha and M has no injective summand. This is a minimal complex. It is
indecomposable there. Indeed, minimal homotopy equivalences are degreewise
isomorphisms, and decomposition in this homotopy category can be realized
by decomposition of minimal complexes (equivalently use bounded minimal
projective complexes over the finite-dimensional endomorphism algebra).
Only one summand can contain the degree -1 copy of M. The degree 0 copy of
M must lie in that same summand: under any degreewise basis change the
M-to-M entry, modulo injective factorizations, is alpha multiplied by units,
so it cannot be zero. Any remaining complex summand is an object of add(I)
in degree 0. Projection away from it contradicts left minimality of f.

Now Ext_A^1(D,M)=0. Every endomorphism ell of L lifts to a chain
endomorphism of C: lift ell pi:D->L to b:D->D; monicity of f then gives a
unique a:M->M with bf=fa. A chain map inducing zero on L is null-homotopic:
write b=f s, whence a=s f. Consequently the natural ring map is an isomorphism

    End_Kb(add(M direct_sum I))(C)  ->  End_A(L).

The ring on the left is local since C is indecomposable in this
Krull--Schmidt homotopy category. This proves the claim. Notice that
Ext_A^2(I,M)=0 was NOT needed for indecomposability.

There is also an exact obstruction when Ext_A^1(I,M) does not vanish.
Let xi in Ext_A^1(L,M) be the repaired extension. An endomorphism ell of L
lifts precisely when

    (ell pi)^* xi=0 in Ext_A^1(D,M)=Ext_A^1(I,M).             (1)

These obstruction classes belong to the kernel of postcomposition by
alpha, because alpha_*xi=0. Even without the cross-Ext vanishing, End_Kb(C)
is local by the preceding minimal-complex argument. Its image in End_A(L)
is therefore local. Thus EVERY nontrivial idempotent of End_A(L) has a
nonzero obstruction (1). This locates the possible decomposition in the
actual cross-Ext group, rather than just recording failure of a proof.

## 3. The zero costable branch splits exactly

The following sharper argument was supplied independently by /root.
Suppose alpha belongs to J_inj, and write alpha=v u through an injective J.
Extend u along the monomorphism f to (u_1,u_2):M direct_sum I->J. Then

    alpha=(v u_1)alpha+(v u_2)j.

Since M is indecomposable noninjective, J_inj lies in rad(E). Thus
1-v u_1 is invertible, and alpha=b j for some b:I->M. The map j is now
monic: its kernel is contained in the kernel of f. An automorphism of
M direct_sum I removes the alpha component of f. Moreover h(K) is
essential in I and contained in j(M), so j is the injective envelope of M.
For the MINIMAL repair, this proves the literal ordinary-module identity

    L = M direct_sum Omega^{-1}M.                           (2)

It is not merely an identity modulo injectives.

For a full ARC module M, write C=Omega^{-1}M and I=E(M). The exact sequence
0->M->I->C->0 gives, for every r>=1,

    Ext_A^r(C,C) = Ext_A^(r+1)(I,M).                         (3)

To include r=1, observe that every map M->C lifts to M->I by
Ext_A^1(M,M)=0, and then extends to I->I by injectivity. Thus
Hom_A(I,C)->Hom_A(M,C) is onto. Together with Ext_A^{>0}(M,C)=0 this
identifies Ext_A^r(C,C) with Ext_A^r(I,C); target injectivity of I gives (3).
The regular-target long exact sequence gives

    C is a full ARC module iff
    Ext_A^{>0}(I,A)=0,
    Hom_A(I,A)->Hom_A(M,A) is onto,
    Ext_A^{>=2}(I,M)=0.                                    (4)

If this occurs and I has a nonprojective indecomposable summand, that
injective summand is already an ARC candidate. If I is projective, C is
in the old syzygy chain. Neither case supplies an automatic strict decrease
in dimension or stable endomorphism ring. In particular the original ARC
vanishing on M does not establish (4).

## 4. A seven-dimensional decomposition with nonzero costable alpha

Here is a symbolic all-field fixture for the remaining cross-Ext branch.
The family uses r>=1 and makes its decompositions transparent; take r=2 for
the seven-dimensional instance. Let A have a loop epsilon at vertex 1,
r arrows a_i:1->2, and the sole relation epsilon^2=0. Paths multiply
right to left. A has basis e_1,e_2,epsilon,a_i,a_i epsilon, hence dimension
2r+3. Let M=P_1=Ae_1. Its vertex bases and maps are

    M_1=<x,y>,  M_2=<z_i,w_i : 1<=i<=r>,
    epsilon x=y,  a_i x=z_i,  a_i y=w_i.

M is projective, so it satisfies the full ARC condition. It is
indecomposable and noninjective. Let alpha be right multiplication by
epsilon: x maps to y, z_i maps to w_i, and y,w_i map to zero.

The indecomposable injectives are I_1, the length-two epsilon module
supported at vertex 1, and I_2 with bases v_i,u_i at vertex 1 and t at
vertex 2, where

    epsilon v_i=u_i,  a_j u_i=delta_(ij)t,  a_j v_i=0.

Both Hom_A(I_1,M) and Hom_A(I_2,M) are zero. For I_1, the arrow conditions
kill its vertex-1 image in M. For I_2, the conditions a_j v_i=0 first kill
all images of v_i, then those of u_i and t. Thus J_inj=0 in End_A(M), and
alpha is genuinely NONZERO costably. Also End_A(M)=k[epsilon]/epsilon^2.

The kernel of alpha has bases y,w_i and socle S_2^r. Its injective envelope
is I=I_2^r. In copy k write the above vectors v_(i,k),u_(i,k),t_k. An
extension of the envelope map is

    jx=sum_i v_(i,i),  jy=sum_i u_(i,i),
    jz_i=0,           jw_i=t_i.

It is the MINIMAL injective correction. The quotient by (alpha,j) has
relations

    y+sum_i v_(i,i)=0,  sum_i u_(i,i)=0,  w_i=0,  t_i=0.

Its vertex-2 space is <z_i>. Its vertex-1 space is free of rank r^2 over
k[epsilon]/epsilon^2. One free generator is x, whose epsilon image is
-sum_i v_(i,i); choose the other r^2-1 generators as a complement to that
diagonal sum in the v-space. All arrows kill these other free generators
and their epsilon images, whereas a_i x=z_i. Hence the actual decomposition is

    L = L_0 direct_sum I_1^(r^2-1),
    L_0=P_1 / <a_i epsilon : 1<=i<=r>.                     (5)

The module L_0 is indecomposable, since it has simple top. Its resolution
0->S_2^r->P_1->L_0->0 and a_i epsilon L_0=0 give

    dim Ext_A^1(L_0,L_0)=r^2.

Thus the sole noninjective summand remains nonrigid. The other summands
are rigid injectives but fail regular orthogonality. Indeed
0->S_2^(2r)->P_1->I_1->0 gives

    dim Ext_A^1(I_1,A)=4r^2+2r-2 > 0.                     (6)

The same resolution of L_0 also gives

    dim Ext_A^1(L_0,A)=2r^2+r-1 > 0.

Here Hom_A(S_2^r,A) has dimension r(2r+1), and the restriction from
Hom_A(P_1,A) has rank one: on the span of the a_i epsilon, right
multiplication by epsilon is zero and the identity restricts nontrivially.
Both L_0 and I_1 have projective dimension one, so their higher regular
Ext groups vanish. These are exact first-degree failures for every
indecomposable summand, not merely a failure for their direct sum.

For the exact cross-Ext size, the projective cover P_1^r->I_2 is an
isomorphism at vertex 1 and has kernel S_2^(2r^2-1). Since Hom_A(I_2,M)=0,

    dim Ext_A^1(I_2,M)=4r(r^2-1),
    dim Ext_A^1(I,M)=4r^2(r^2-1).                          (7)

At r=2, therefore, dim A=7, L=L_0 direct_sum I_1^3,
dim Ext_A^1(L_0,L_0)=4, dim Ext_A^1(L_0,A)=9,
dim Ext_A^1(I_1,A)=18, and the cross-Ext space
in (1) has dimension 48. At r=1 the cross-Ext vanishes, and the same
calculation instead gives the indecomposable L=P_1/(a epsilon), providing
a five-dimensional instance of section 2.

This example does not exhibit a nonprojective ARC module: its input M is
projective. It refutes unconditional ORDINARY indecomposability of a minimal
repair even with full ARC input, nonzero costable alpha and a radical map.
It does not refute indecomposability modulo injectives, and it yields no
new ARC summand. No QPA calculation or finite-field search is used.

## 5. Remaining opening

The costably zero branch has the exact alternatives (2)--(4). In the
nonzero branch, all summand extraction is excluded when Ext_A^1(I,M)=0.
Otherwise a decomposition idempotent has a necessarily nonzero class (1).
The seven-dimensional example realizes such decompositions, but only by
adding injective summands whose regular Ext fails. There is no proof here
that this is the only possible decomposition pattern, or that any full ARC
summand can be extracted in the remaining case. In particular no reduction
of general ARC to a division stable endomorphism ring has been obtained.


## Canonical implications

[HI115](../CLAIMS.md) records the whole-cokernel nonrigidity and
minimal-repair alternatives. Unlike the finite constructions in
[HI113](2026-09-10-092540-full-auslander-reiten-reductions-preserve-the-syzygy-chain.md),
the added injective may lie outside thick(A direct_sum M). The
nonzero costable class and first cross-Ext now locate the remaining
summand-extraction problem precisely. No general extraction or
classical resolution follows, and the full campaign remains active.

The root supplied the exact costably-zero splitting and checked all
proofs and the arrow-family calculations. The independent full-text
audit is preserved at
`.research-scratch/homological-implications/2026-09-10-negative-return/gsc/minimal-injective-repair-summands-independent-audit.md`.
All examples are verified by the symbolic proofs above; no computation
data files were produced. Publication novelty has not been assessed.
