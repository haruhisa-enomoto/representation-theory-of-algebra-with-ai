# Canonical cosyzygy summands and the first-Ext obstruction

> Scope update (2026-09-09): the [canonical tilting completion](2026-09-09-020650-canonical-tilting-completion-excludes-the-equality-staircase.md)
> proves that pd Z_j≤j, j≥pd DA, forces Gorenstein symmetry.
> Thus the hypothetical whole-module equality staircase discussed below
> cannot occur. The conditional construction from an individual low-pd
> summand alongside high-pd summands remains valid. Historical numbering
> is retained in this note.

Date: 2026-09-08T18:58:19+09:00
Agent: codex /root/gsc_n2; independently audited by /root
Status: proved/agent

Let A be a finite-dimensional algebra over any field. All modules below
are finite right modules unless a left module is explicitly specified.
Put T=D(A)_A, n=pd T=id(_A A)>=1, and take the minimal right injective
coresolution with Z_0=A, I^j=E(Z_j), Z_(j+1)=I^j/Z_j. Write
B=T^{perp>0}. The number of simple modules is s(A), unrelated to n.

## 1. A direct canonical Boundedness and ARC witness

The elementary dimension shifts give, for j>=n,

    Ext_A^i(T,Z_j)=Ext_A^(i+j)(T,A)=0, i>0.             (1)

Thus Z_j belongs to B. For any module C,

    Ext_A^i(C,Z_j)=Ext_A^(i+j)(C,A), i>0.               (2)

Also pd Z_j<=j+n-1: the first cosyzygy has pd at most n, and each
subsequent short exact sequence raises this bound by at most one.

**Proposition 1.** Suppose j>=n and C is a noninjective indecomposable
direct summand of Z_j with pd C<=j. Then T direct-sum C is
self-orthogonal and has finite projective dimension. Its basic form has
exactly s(A)+1 summands, so it is a Boundedness counterexample.
Moreover the left module DC is a nonprojective module satisfying

    Ext_A^{>0}(DC,DC direct-sum A)=0,

so DC is an Auslander--Reiten conjecture counterexample over A in left
module conventions. It has finite injective dimension pd C<=j.

**Proof.** Formula (2) vanishes for C and every i>0. Since C is a
summand of Z_j, its self-Ext groups vanish. Formula (1) gives
Ext^{>0}(T,C)=0, and injectivity of T gives Ext^{>0}(C,T)=0. The
summand count follows since a basic form of T contains each indecomposable
injective exactly once, whereas C is not injective. Duality gives the
left ARC assertion. QED.

The self-orthogonal generator A direct-sum DC is also Wakamatsu tilting:
its defining coresolution of A may be the trivial one, because A is
already a summand. Its basic summand count is s(A)+1, so it refutes
Proj=Inj as well. This last statement uses the usual Wakamatsu tilting
definition, not an assumed equivalence between ARC and GSC.

In particular, if GSC fails at n=2 and pd Z_2<=2, Proposition 1 supplies
an actual finite-pd Boundedness counterexample and a left ARC witness.
It suffices that ONE noninjective summand of Z_2 have pd at most two;
the whole Z_2 need not have that projective dimension.

This is a conditional construction from a GSC counterexample, not a
proof that such a counterexample exists and not a proof of ARC=>GSC.

## 2. Stable cosyzygy transport inside B

The category B is closed under extensions and cosyzygies, and its
injective A-modules are both projective and injective for its inherited
exact structure: Ext^1(T,B)=0 by definition.

For X,Y in B, cosyzygy induces

    End(X)/(maps through injectives)
       = End(Sigma X)/(maps through injectives),        (3)

and naturally

    Ext_A^i(X,Y)=Ext_A^i(Sigma X,Sigma Y), i>0.          (4)

For (3), every map Sigma X->Sigma Y lifts between the injective
presentations: I_X is in add(T), and Ext^1(I_X,Y)=0. Restriction gives
a map X->Y. Conversely, if an induced map factors through an injective
J, lift J->Sigma Y through I_Y. Subtracting this lift from the original
map I_X->I_Y leaves a map into Y, so the original map X->Y factors
through I_X. This proves fullness and faithfulness modulo injectives.
Formula (4) is the two ordinary dimension shifts using
Ext^{>0}(I_X,Y)=0 and injectivity of I_Y.

If X has no injective summand, its minimal cosyzygy also has none. An
injective summand J of Sigma X would split off the presentation because
Ext^1(J,X)=0, contradicting the essentiality of X in its injective
envelope. Thus (3) matches noninjective indecomposable summands under
cosyzygy; the ideal of injective-factoring endomorphisms of a module
with no injective summands lies in its radical.

Consequently if n=2 and every noninjective indecomposable summand of
Z_2 has pd three, then every indecomposable summand of Z_j, j>=3, has
pd j+1. Indeed apply Sigma to each noninjective summand; injective
summands disappear. Whenever pd C>2, its envelope has pd<=2 and

    pd(Sigma C)=pd C+1.

The stable endomorphism rings and positive self-Ext spaces of the
remaining summands are transported by (3)--(4). Minimality alone has
not forced this pattern to terminate.

## 3. A minimal injective approximation lowers the high-pd branch

Take Z=Z_2 at n=2, or its direct summand Z^h consisting of all
indecomposable summands of projective dimension three. Let

    f:T_0 -> Z

be a right add(T)-approximation, chosen right minimal, and put W=ker f.
It is onto: Z is a quotient of an injective, and that epimorphism factors
through f. Thus

    0 -> W -> T_0 -> Z -> 0.                            (5)

Because Z belongs to B, surjectivity of Hom(T,f) and dimension shifting
give W in B. Moreover pd W<=2, since pd T_0<=2 and pd Z<=3.
For every i>0, the two long exact sequences give

    Ext_A^i(W,W)=Ext_A^(i+1)(Z,W)=Ext_A^i(Z,Z).          (6)

In the case Z=Z_2, (2) now yields

    Ext_A^i(W,W)=0 for i>=2,
    Ext_A^1(W,W)=Ext_A^3(Z_2,A).                        (7)

Thus the pd Z_2=3 branch has a nonzero self-Ext in degree one and no
other positive self-Ext, already represented by a module W of pd two
in B. The equality pd W=2 follows from pd Z_2=3 in (5).

For Z=Z^h the analogous positive Ext vanishing follows by taking direct
summands of Ext^i(Z_2,Z_2). The first self-Ext is described instead by
Ext^1(Z^h,Z^h); it should not automatically be identified with the
whole group Ext^3(Z^h,A), because the second-variable summands differ.

Right minimality ensures that W has no injective direct summand: such
a summand would split off T_0 and be killed by f. If Z has no injective
summand, then T_0=E(W); otherwise an injective complement to E(W) in
T_0 would embed into Z and split off an injective summand there.
In particular for Z=Z^h, formula (3) identifies the stable endomorphism
rings of W and Z^h, and all its noninjective indecomposable W-summands
have pd two.

## 4. Precisely what top Ext controls

For a finite-pd module N whose every indecomposable summand has the
same projective dimension d, the right action of End(N) on
Ext_A^d(N,A) has annihilator contained in rad End(N). A nonzero
idempotent in that annihilator would give a nonzero direct summand
N' with Ext^d(N',A)=0, contradicting top-Ext nonvanishing at pd d.
Every ideal of a finite-dimensional algebra not contained in the
radical contains a nonzero idempotent, proving the assertion.

Apply this to Z^h and d=3. Maps through injectives already annihilate
Ext^3(Z^h,A), since every injective has pd at most two. Hence the
induced action of the stable endomorphism ring on Ext^3(Z^h,A) has
annihilator contained in its radical.

If the alternative of Proposition 1 does not occur at j=2, then the
complement of Z^h in Z_2 is injective. Consequently
Ext^1(Z^h,Z_2)=Ext^1(Z^h,Z^h), so in this case (2) identifies

    Ext^1(Z^h,Z^h)=Ext^3(Z^h,A),

including the contravariant End(Z^h)-action. Formula (6), with its
natural stable action, transports this control to the degree-one
self-Ext of W. Thus no nonzero stable idempotent can annihilate that
self-Ext. This is not an assertion that the endomorphism action is
nilpotent. The product of two positive Yoneda classes is zero because
Ext^{>=2}(W,W)=0, a separate assertion.

## 5. Status and comparison with the existing reductions

Claims 12--13 already separate the possibilities pd Z_2=2 and pd Z_2=3
in a hypothetical GSC counterexample and record their linear cosyzygy
growth. The new construction is the explicit finite-pd Boundedness/ARC
witness from a noninjective low-pd summand, and the first-Ext-only
description of the injective-approximation kernel in the other branch.
It is not the already known universal WTC=>GSC implication.

The precise unresolved step is now visible: can the one-sided bound
pd DA=2 and the canonical origin force a noninjective low-pd summand,
or eliminate the all-pd-three noninjective part at Z_2? Essentiality
alone gives the transport in Section 2 and does not presently supply
that drop. No actual realization of the high branch has been obtained:
one with pd DA=2 would itself be a GSC counterexample.

## Canonical implications

Claim 88 records the conditional Boundedness/ARC/Proj=Inj construction
and the first-Ext-only approximation kernel. No such low-pd summand
has been constructed, and the high-pd branch remains open. These
statements neither resolve GSC nor prove ARC implies GSC.
