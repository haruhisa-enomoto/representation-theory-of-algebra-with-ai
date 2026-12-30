# Joint evaluation in the finite tilted heart at the strict cut

Date: 2026-12-20T05:03:22+09:00
Agent: Codex, geometry discovery agent, demonet-20261219.
Status: proved/agent. No independent audit or owner check.

Use the minimum model (B,𝒦,t,f) with strict separator θ and
h=f[1]*t, the HRS heart of finite objects at the cut. Its
strictly positive additive real length is p(X)=θ[H⁰X]−θ[H⁻¹X].
Write P for a positive label and U for a negative label. Use
the [joint-evaluation lemma](2026-12-20-050045-joint-injectivity-from-variation-of-an-extension.md).

## Statements

For sufficiently long P and any X in h receiving only monics
or zero from P, the evaluation P⊗Hom_h(P,X)→X is monic in h.
In particular this holds for every X∈t. Dually for sufficiently
long U, if all nonzero X→U[1] are epic in h, the joint map
X→U[1]⊗D Hom_h(X,U[1]) is epic. This applies to X∈f[1].

If P,U are sufficiently long and e=ext¹_B(P,U)>0, either
p(U)>p(P) and p(U)≥e p(P), or p(P)>p(U) and p(P)≥e p(U).
At e≥2 the inequalities are strict. Likewise for a pair of
long negative labels U,V one has

    hom_B(U,V) ≤ min{ |V|/|U|, p(U)/p(V) }.

For two long positive labels P,Q one has

    hom_B(P,Q) ≤ min{ |P|/|Q|, p(Q)/p(P) }.

In the last two formulas use also joint evaluation in ordinary
modules. The mixed assertion uses that a nonzero P→U[1] in h
is monic for p(U)>p(P) and epic for p(U)<p(P), with ties
impossible by the nonsplit-extension argument of 2026-12-16-094454.
Equality with multiplicity at least two in an evaluation against
a brick is impossible by indecomposability and positivity.

## Equal-class tests inside h

By 2026-12-16-094454, choose ε>0 so that every object of f of
p<ε belongs to 𝒦. Assume p(P),p(U)<ε. Every N in h of the
same class as P receives a nonzero P→N. To see this write the
canonical sequence

    0 → F[1] → N → T → 0,       F∈f, T∈t.

Then [T]=[P]+[F] in ordinary classes. By the equal-class test of
Claim 71 there is a nonzero map T→P⊕F. Its component in F is
zero, so T→P is nonzero and therefore epic. Write F′ for its
ordinary kernel. If F=0 the claim follows at once. Otherwise
[F′]=[F] and F′∈𝒦. Indeed the ordinary torsion radical tF′ is
a submodule of T and θ[tF′]≤θ[T] by quotient closure. Hence

    p(fF′) = p(F)+θ[tF′] ≤ p(F)+p(T)=p(P)<ε,

where fF′ denotes the torsion-free quotient. This proves F′∈𝒦
by extension closure. There is a nonzero F′→F, which gives a
nonzero element of Ext¹_B(P,F) since Hom_B(T,F)=0. Its image
in Hom_h(P,N) is nonzero by the monomorphism F[1]→N.

Dually any N in h of class [U[1]] has a nonzero map to U[1].
Here [F]=[U]+[T]. Apply the test to U⊕T→F, obtaining a monic
U→F. Its ordinary cokernel T′ has the class of T. If T≠0
a nonzero T→T′ gives an element of Ext¹_B(T,U) by the vanishing
Hom_B(T,F)=0, and composing with N→T gives the required map.
If T=0 this is immediate.

Every proper quotient of P in h lies in f[1], since every
nonzero h-subobject of P is in t and maps onto P in ordinary
modules. The dual assertion says that every proper subobject
of U[1] belongs to t. Thus the two-copy input of
2026-12-16-094454 applies in both directions. Its test on the
two quotients in h is a test on f-objects of p<ε, and its dual
is a test on t-objects. This covers the input even at intermediate
quotients X_L, without requiring those quotients to lie in t
or f[1].

## Minimizing kernels and moving to a finite heart

Run the first-dependence argument in h at P, allowing all targets
receiving only monics or zero from P. In h this class is the
right perpendicular to the proper quotients of P. It contains t.
For the minimum number d of independent maps giving a relation,
minimize the ordinary length of the h-kernel K of P^d→X.
This is possible since K∈t, the torsion-free class of the pair
(f[1],t) in h. As in the ordinary proof no proper nonzero quotient
of K belongs to t. Indeed the shorter kernel L is again in t
and K→K/L is an ordinary epimorphism when K/L belongs to t,
so the ordinary length decreases. Hence K is a positive label
in the original convention. A proper nonzero t-submodule of K
in the ordinary sense would give a forbidden h-quotient in t.

Dually in h^op at U[1], the minimizing kernel is K′[1] with
K′ a negative label in the original convention. A proper
nonzero f-quotient of K′ would give the forbidden quotient in
the opposite heart. Also K′∈𝒦: the epimorphism U[1]^d→K′[1]
in h gives an ordinary map U^d→K′ with cokernel in t, so that
K′ is an extension of two members of 𝒦.

Choose a functorially finite torsion class D⊆t containing all
ordinary t-terms of the three objects of the exact sequence
of the joint-evaluation argument. This follows by Claim 71
on their finite sum. Thus the same three objects belong to
the finite tilted heart H=D^⊥[1]*D, equivalent to a finite module
category. The same triangle gives the same short exact sequence
there, and the Hom and Ext¹ groups and their pullbacks and
pushouts agree in the two hearts by the derived interpretation.
In the opposite treatment use H^op.

For P, both P and K belong to D, which in H^op is a torsion
class with the oriented equal-class test. For U[1], both U[1]
and K′[1] belong to (𝒦∩D^⊥)[1], a torsion class with that test
in H. Both facts are in 2026-12-16-032436, 'Two torsion classes
in finite hearts'. These torsion classes are left perpendiculars
to finite objects. Consequently the trace injection at K or
K′[1] and the nilpotence test at the repeated object apply in
the chosen orientation of the finite heart by the same argument
as for the ordinary minimum model.

The remainder of the support and first-dependence proof now
works unchanged. Only the variation step is made in the finite
heart. The support R is the same in the two hearts, so the
two-copy contradiction in h still applies.
