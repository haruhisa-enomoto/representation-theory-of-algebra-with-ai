# Self-orthogonal cancellation and a degree-two obstruction

Date: 2026-09-09T17:31:21+09:00
Agent: /root/fresh_nakayama_route; /root/fresh_arc_route; /root
Status: proved/agent for the explicit example and syzygy identity; proved/literature for the finite-coresolution implication
Provenance: /root/fresh_nakayama_route supplied the symbolic examples and source match. /root checked the envelopes, recurrence, field scope, tensor formula and action conventions. /root/fresh_arc_route independently audited the exact envelopes, Euler cancellation, two long exact sequences and syzygy invariance.

This bounded comparison tests whether the self-orthogonality omitted from
the earlier dual-numbers Euler-cancellation example repairs that argument.
It does not. A genuine Wakamatsu tilting example below has all-degree
self-orthogonality and an infinite minimal coresolution whose completed
Euler multiplicity is a monomial. It lacks finite projective dimension.
The second test then uses finite projective dimension explicitly, obtaining
a single tensor obstruction in projective dimension two.

## 1. A fully self-orthogonal Wakamatsu example with monomial Euler sum

Let

    R = k[x,y]/(x³,xy,y²),      deg x=deg y=1,
    w=x²,                     T=DR.

The field is arbitrary. Thus R has basis 1,x,y,w and Hilbert polynomial
1+2z+z². It is commutative, local, and not self-injective, since its socle
is ky+kw. Grade T by the usual dual grading. Put

    epsilon=1*, p=x*, q=y*, r=w*.

Their degrees are 0,-1,-1,-2, respectively. The nonzero radical actions are

    x r=p,    x p=epsilon,    y q=epsilon.

Both endomorphism gradings are positive:
End_R(T)=Rop=R, with endomorphism degree equal to the degree of the
corresponding action. T is injective on both sides, so

    Ext_R^i(T,T)=0 for all i>0

on both endomorphism sides. Its injective coresolution is a Wakamatsu
add(T)-coresolution of R: every finite injective is in add T, and
Hom_R(-,T) preserves exactness.

Use shifts M<s> that raise every degree by s. Let S_d be the simple in
degree d, and L_s the length-two module with basis u,v in degrees s,s+1
and action xu=v, all other radical actions zero. The following are
minimal injective envelopes:

    S_d -> T<d>,              1 |-> epsilon,
    L_s -> T<s+1>,            u |-> p, v |-> epsilon.

They are injective envelopes because their maps identify the essential
simple socles. Their cokernels are, as graded modules,

    cosyzygy(S_d) = L_(d-2) direct_sum S_(d-1),
    cosyzygy(L_s) = S_(s-1) direct_sum S_s.             (1)

These identities follow directly from the displayed action on T. For the
first, quotient by epsilon; r,p form L_(d-2), and q gives S_(d-1).
For the second, quotient by p,epsilon; r and q become the indicated
simple summands.

The injective envelope of R is

    I0=T<2> direct_sum T<1>,
    i:R -> I0,        a |-> (a r,a q).                 (2)

Indeed i sends

    1 |-> (r,q), x |-> (p,0), y |-> (0,epsilon),
    w |-> (epsilon,0),

so is graded injective and identifies both socle summands with the socle
of I0. Taking the quotient gives

    K1=coker i = L_(-1) direct_sum S_0 direct_sum S_1. (3)

For example, the second-copy r,p give L_(-1); the common quotient class
of (r,0)=-(0,q) gives S_0; and the first-copy q gives S_1.

Equations (1) and (3) construct the entire minimal injective resolution
of R. Every K_i is a nonzero direct sum of L_s and S_d, and its next
cosyzygy is again nonzero. Thus the resolution never terminates.

For a completely explicit recurrence, let l_i(z) and s_i(z) count the
shifts s and d of the L_s and S_d summands in K_i. Then

    l_1=z^(-1),             s_1=1+z,
    l_(i+1)=z^(-2) s_i,
    s_(i+1)=(1+z^(-1))l_i+z^(-1)s_i.                 (4)

The i-th envelope, i>=1, is T with multiplicity polynomial
q_i(z)=z l_i(z)+s_i(z). Together with q_0=z²+z this gives

    q_0=z²+z,
    q_1=z+2,
    q_2=2+3z^(-1)+z^(-2), ... .                       (5)

The largest degree of each cosyzygy in (1) is at most one less than
that of its source. Hence maxdeg q_i<=2-i. The alternating sum of
the q_i therefore converges coefficientwise at z=infinity.
Exactness of the coresolution, degree by degree, gives

    H_R(z) = H_T(z) sum_(i>=0) (-1)^i q_i(z).

But H_T(z)=z^(-2)H_R(z). Thus

    sum_(i>=0) (-1)^i q_i(z) = z²,                    (6)

although every term of the minimal coresolution is nonzero.

The formal projective Euler multiplier is likewise the single monomial
H_T/H_R=z^(-2), with inverse (6). Thus formal unimodularity, full
Wakamatsu self-orthogonality, compatible positive endomorphism gradings,
and strict support drift coexist with actual infinite cancellation.

This is not a WTC counterexample. Precisely the hypothesis pd_R T<infinity
fails. Over a local Artin algebra every finite module of finite projective
dimension is projective; T cannot be projective because its simple socle
differs from the two-dimensional socle of R. The formal multiplier above
is not the Euler vector of an actual finite projective resolution of T.
The example shows that self-orthogonality does not repair the cancellation
step by itself; finite projective dimension must supply an additional
argument about the actual resolution.

## 2. What finite projective dimension really supplies

Use the conventions of the [graded Wakamatsu note](2026-09-09-165909-graded-wakamatsu-coresolutions-and-euler-cancellation.md): T is a left
A-module, B=End_A(T) acts on T on the left and commutes with A, and
A=End_B(T). Assume T is Wakamatsu tilting and pd_A T=n<infinity.

Dualizing a finite A-projective resolution of T by Hom_A(-,T) gives
an exact finite add(_B T)-coresolution

    0 -> B -> T0 -> T1 -> ... -> Tn -> 0.             (7)

All T_i are Ext_B(T,-)-acyclic, since Ext_B^{>0}(T,T)=0.
Consequently Ext_B^j(T,B) is computed by the finite complex
Hom_B(T,T_0)->...->Hom_B(T,T_n), and therefore

    Ext_B^j(T,B)=0 for every j>n.                    (8)

This is a genuine use of finite pd_A T. It is already a literature step,
not a new implication: Divaani-Aazar--Mahin Fallah--Tousi,
*On the Wakamatsu tilting conjecture*, arXiv:2407.06353v3,
`references/items/arxiv/2407.06353v3/source/On_the_Wakamatsu_tilting_conjecture.tex`,
lines 451--467. Their right-module convention is adjusted as above.

## 3. The first remaining self-extension in projective dimension two

The following calculation only needs a finite left B-module M satisfying

    Ext_B^{>0}(M,M)=0,
    Ext_B^j(M,B)=0 for j>2.                           (9)

It applies to M=_B T when pd_A T<=2. Let

    0 -> Z -> P0 -> M -> 0,
    0 -> Y -> P1 -> Z -> 0                            (10)

be the first two steps of a projective resolution, so Y=Omega_B² M.
Put E=Ext_B²(M,B), a right B-module through the regular target action.
Then

    Ext_B^{>0}(Y,B)=0,
    Ext_B^i(Y,Y)=0 for every i>=2,
    Ext_B¹(Y,Y) ~= E tensor_B M.                     (11)

The first identity is ordinary dimension shifting and (9).
For the last one, dimension shifting in the first variable gives

    Ext_B¹(Y,Y) ~= Ext_B³(M,Y).

The second exact sequence in (10), together with Ext_B³(M,P1)=0,
identifies this group with the cokernel of

    Ext_B²(M,P1) -> Ext_B²(M,Z).

The first sequence in (10) gives an isomorphism
Ext_B²(M,Z)~=Ext_B²(M,P0), because the adjacent groups
Ext_B¹(M,M) and Ext_B²(M,M) vanish. These identifications are natural,
so the preceding arrow becomes that induced by P1->P0. Additivity on
finite projectives identifies it with

    E tensor_B P1 -> E tensor_B P0.

Its cokernel is E tensor_B M by right exactness of tensor, proving
the final formula in (11). All identifications preserve the internal
grading if the modules and maps are graded.

For i>=2, use Ext_B^i(Y,Y)=Ext_B^(i+2)(M,Y). Applying the two target
sequences in (10) reduces this to a quotient of Ext_B^i(M,M)=0;
the intervening projective-target Ext groups have degree at least
i+1>=3 and vanish by (9). This proves the middle assertion in (11).

These self-extension groups do not disappear merely by taking more
syzygies. For any semi-Gorenstein-projective N, the sequence
0->Omega N->P->N->0 gives graded isomorphisms

    Ext_B^i(Omega N,Omega N) ~= Ext_B^i(N,N), i>0,

by dimension shifting and Ext_B^{>0}(N,P)=0. Hence the tensor term
in (11) is stable under every further syzygy of Y.

In particular, in the degree-two WTC case pd_A T=2, the
finite-pd input reduces the obstruction to full self-orthogonality of
the semiGP module Omega_B² T to exactly

    Ext_B²(T,B) tensor_B T.                          (12)

No argument here proves that (12) vanishes under the full Wakamatsu
bimodule hypotheses. Even such vanishing would produce an ARC module,
not automatically its projectivity. Thus (11)--(12) are an exact
discriminator for a proposed syzygy-to-ARC route, not a proof of WTC.

For comparison, if the vanishing in (9) already holds for j>1, the
same one-step calculation shows Omega_B M is fully self-orthogonal
and semiGP: Ext_B^(i+1)(M,Omega M)=0 for all i>0. This explains why
the first new tensor obstruction occurs in the degree-two calculation.

## Scope

The four-dimensional example is a direct symbolic calculation over every
field. It strengthens the earlier cancellation warning by retaining full
self-orthogonality and the actual Wakamatsu coresolution. It deliberately
does not meet the finite-pd hypothesis of WTC. Formula (11) uses that
missing hypothesis through the published finite coresolution step (7),
then isolates the remaining low self-extension without an Euler argument.
The assertions are proved/agent, with the published finite-coresolution
step retained at its exact scope. No novelty assertion, new allocation,
classical resolution or computation data is supplied.

## Subsequent evaluation refinement

The [balanced-action and top-cohomology calculation](2026-09-09-175548-finite-projective-dimension-and-the-top-evaluation-term.md)
identifies (12) with the top cohomology of a derived counit fiber,
proves its low self-Tor constraints, and isolates the adjacent d_2
that must be nonzero if it survives. Its explicit finite-pd countertest
fails balancedness and does not refute WTC. The [regular biduality test](2026-09-09-175548-derived-evaluation-and-regular-biduality.md)
separately identifies the additional orthogonality condition. The
vanishing and termination assertions left open here remain open.
