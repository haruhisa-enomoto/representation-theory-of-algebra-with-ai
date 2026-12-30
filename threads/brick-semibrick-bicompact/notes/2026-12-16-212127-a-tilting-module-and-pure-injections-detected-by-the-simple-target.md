# A tilting module and pure injections detected by the simple target

Date: 2026-12-16T21:21:27+09:00
Agent: OpenAI Codex
Status: proved/agent, pending owner check.

Use the minimum model B of
[Claim 95](2026-12-12-213539-an-injective-epimorphism-to-a-simple-algebra-from-operators-on-long-labels.md)
at the strict cut (t,f), with simple target F. Use left modules,
h=f[1]*t, and the exact functors of
[Claim 120](2026-12-16-113110-the-minimal-definable-category-of-exact-functors-at-the-cut.md).
Define

    ℬ = {}^⊥f                             (ordinary Hom),
    𝒰 = {C finite : pd C≤1, Ext¹(C,t)=0},
    𝒟 = {Z∈ℬ : pd Z≤1, Ext¹(Z,t)=0}.

Write A(M)=F⊗_B M. No escape assumption is made until the last
section.

## Results

There is a countably dimensional 1-tilting module W with
Gen W=ℬ and Add W⊆𝒟. For all P∈Add W, A(P) is projective.

* If P∈Add W and Z∈𝒟, then a B-map P→Z is pure monic precisely
  when it becomes monic over F. In particular A detects nonzero
  objects of Add W.
* If C∈𝒰 and P∈Add W, a map a:C→P inducing a monomorphism
  over F is monic over B with P/aC∈Add W. If A(a) is an
  isomorphism then C=P=0.

In particular **no** nonzero P∈Add W induces a module isomorphic
to A(C) for a finite projective C over B. Indeed P→A(P) is
surjective, by (F/B)⊗_B P=0 using ℬ and the right sign on all
stage quotients. Lift the prescribed isomorphism on C. Under
escape the exclusion holds for every C∈𝒰.

## Finite tests

For C∈𝒰 the Nakayama complex νC=DB⊗ᴸ_B C belongs to h.
Its degree zero is a quotient of an injective, hence in t.
Its degree −1 is τC, in f because

    D Ext¹_B(C,Z) = Hom_B(Z,τC)

for arbitrary Z by the two finite projectives of a resolution.
Here D is k-duality. Thus Ext¹(C,ℬ)=0. The class 𝒰 contains
the finite projectives and is extension closed.

For X∈h use G_X(Z)=H⁰(DX⊗ᴸ_B Z). There are natural formulas

    G_(νC)(Z) = Hom_B(C,Z),             G_X(F) ≠ 0  if X≠0.

The first uses the same resolution. The second follows from
[Claim 96](2026-12-12-220841-all-simples-of-the-tilted-heart-from-the-algebra-of-operators-on-long-labels.md)
on the opposite side applied to (DX)[1]. Also G_−(F) takes
monomorphisms in h to surjections, since DX⊗ᴸ_B F has no
positive cohomology. For the latter use the two ordinary pieces
of X and D V⊗_B F=0 for V∈f. On any Z∈𝒟 the functor G_−(Z)
is exact.

A(C) is finite projective. The induced resolution stays exact
by the argument for the right regular module in
[Claim 131](2026-12-16-205705-flat-modules-from-exact-functors-and-a-self-orthogonal-pair.md).
The injection between finite projectives over F splits by the
one-sided tests of Claim 95. In detail a failure of splitting
would give a nonzero finitely presented cokernel after F-duality.
A nonzero map from that cokernel to F contradicts injectivity
by double duality on finite projectives. This reasoning also
splits a monomorphism from a finite projective to an arbitrary
projective, by passing to a free module and a finite subsum.

For a map b:C→C' between members of 𝒰, the following are
equivalent.

1. A(b) is monic.
2. νb is monic in h.
3. b is monic over B with cokernel in 𝒰.

Indeed (1) gives a splitting, so G_−(F) takes νb to a surjection.
Factor νb through its image in h. If the kernel were nonzero,
surjectivity onto G of that kernel would contradict the preceding
surjection. This proves (2). In (2) put L=cone(b), so νL∈h.
For T∈t and i>0,

    D Hom(L,T[i]) = Hom(T[i],νL) = 0

in the derived category. Applying this to injectives proves
that b is monic. Now Hom(L,V[i])=0 also for V∈f and i≥2,
by the same formula using V[1]∈h. This proves (3) by the
torsion decomposition. Finally (3) implies (1) by Tor vanishing.

## A countable tilting construction

Take a cofinal sequence of upper full tilting modules M_i near
the cut as in the
[core calculation](2026-12-16-104326-recovering-the-interval-limit-from-all-modules-at-the-cut.md).
Each belongs to 𝒰. The modules τM_i lie in f and every fixed
finite V∈f embeds in a sum of copies of some τM_i. Therefore

    Z∈ℬ   iff   Ext¹_B(M_i,Z)=0 for all i.                          (1)

Starting with B build an increasing sequence of finite members
of 𝒰. At each step with current term C take an extension of C
by a finite sum of copies of M_i as quotient, choosing the
components to span Ext¹(M_i,C). Use each index infinitely often.
Thus the map on Ext¹(M_i,−) at that step is zero. The union W₀
belongs to ℬ by (1), as does W₁=W₀/B by quotient closure. Both
are unions of finite members of 𝒰 with successive quotients
in 𝒰, and belong to 𝒟 by Tor and filtered colimits. Also

    Ext¹_B(W₀,ℬ)=Ext¹_B(W₁,ℬ)=0

by extending a splitting along the two filtrations using
Ext¹(𝒰,ℬ)=0. The same argument works on the tails. In particular
every map from a filtration term into a member of ℬ extends to
the union. For W=W₀⊕W₁ we get Gen W=ℬ by extending maps from B,
and the tilting assertions follow from 0→B→W₀→W₁→0.
For clarity, if Ext¹(W,Z)=0 this sequence shows Z is generated
by W₀. Conversely ℬ is closed under sums and Ext¹(W,ℬ)=0.
Furthermore

    Add W = {Z∈ℬ : Ext¹_B(Z,ℬ)=0}.                               (2)

For the reverse inclusion use the evaluation of a sum of copies
of W onto Z. The kernel lies in ℬ by the Ext test just given,
so this map splits.

Each sum of copies of W is directed by its finite sums of
filtration terms, with inclusions as in (3) of the finite tests.
Extension to F sends W to a countable sum of finite projectives
by the splitting there. This proves projectivity for Add W.

## Detecting injections

For a:C→P as in the second assertion, embed P as a summand
of a sum of copies of W. Into every sufficiently large finite
sum of filtration terms the map from C is monic with cokernel
in 𝒰 by the finite tests. Hence a is monic. Every map C→Z
for Z∈ℬ extends over one such term by Ext vanishing, and then
to the whole sum by the filtration argument. Restrict to P.
This gives Ext¹(P/aC,ℬ)=0, so (2) gives the assertion on P/aC.

Now let d:P→Z with P∈Add W, Z∈𝒟, and suppose A(d) monic.
We show G_X(d) injective for every X∈h. Take a nonzero element
v∈G_X(P). After including P as a summand of a sum of copies of W,
v comes from some G_X(C) for a finite sum of filtration terms C,
since these functors commute with filtered colimits. Write
j:C→W^(J) for the inclusion, i:P→W^(J) for the summand, and
write v on this sum as

    G_X(i)(v) = G_u(W^(J))(j),             u:X→νC in h.

This uses G_X(C)=D Hom(C,X)=Hom(X,νC) and the evaluation
identification G_(νC)=Hom(C,−). The identifications agree by
finite projective duality, or by evaluating the natural
transformation at 1_C. Factor u through its nonzero image H
as u=m q with q epic and m monic in h.

By exactness on W^(J), G_m(W^(J))(j) is supported on the
summand P, since its image under the injection G_q is so.
It is therefore the image of some v'∈G_H(P), with G_q(v')=v.
Moreover v' has **nonzero** image in G_H(A(P)). Indeed after
including into A(W^(J)) this is G_m applied to the unit map
C→A(W^(J)). The map A(j) is split monic. If this value were
zero, postcomposition to F would give zero for every element
of Hom_B(C,F), by adjunction and the splitting. This contradicts
the surjection G_(νC)(F)→G_H(F)≠0.

The map A(d) from a projective to a flat module is pure
monic here. To see this, first restrict to a finite free
summand of a free source. A map to the flat module factors
through a finite free module with injective first map, and the
same holds upon passage to every later term in a filtered free
presentation of the flat target. Such a presentation is given by
all finite free modules mapping to the target, directed using
direct sums and the finite relation argument in Claim 131 to
equalize parallel maps. This also proves the colimit assertion
by taking one relation at a time. All these injections split by
the finite tests. Thus they stay monic after arbitrary tensoring,
and passage to the colimit proves the assertion. A projective
source is treated by adjoining a complement to source and
target. Use flatness from Claim 131. In particular G_H(A(d))
is injective: pure injections stay pure on restriction to B
and these cohomology functors are pp-pairs by finite terms of
projective resolutions. Hence G_H(d)(v')≠0. Exactness at Z
and the injection G_q(Z) give G_X(d)(v)≠0 as required.

By the identification of all pp-pairs on 𝒟 in Claim 120 this
proves purity and injectivity over B. Explicitly, a tuple in
the source taking values in a pp subgroup after applying d
already belongs to that subgroup, by using the quotient pair.
The converse follows by tensoring. Taking the zero map shows
A(P)≠0 for P≠0. This completes the proof of the second assertion
as well, since A(a) invertible forces P/aC=0. There is no
nonzero finite member of 𝒟 by exact faithfulness and the
infinite dimension assertion of Claim 120.

## The lifting obstruction

Under escape the kernel of P→A(P) belongs to ℬ. Indeed first
pass to P/tP by (1) of Claim 131. For the further passage from
R to F the kernel is an R-module, hence in ℬ as well. Therefore
for every C∈𝒰 every F-map A(C)→A(P) is induced by a B-map C→P,
by Ext¹(C,ℬ)=0. This proves the stronger exclusion under escape.

For example the projection onto the copy of F induced by
B⊂W₀ cannot lift to an idempotent on W₀, since its image would
induce F. Under escape use R⊗_B W₀ instead. The same filtration gives
a split copy of R since induction to R is exact on 𝒰 and sends
each C∈𝒰 to a projective by Ext¹(C,R-Mod)=0 and adjunction.
Its projection
onto R does lift as an endomorphism, since the kernel of the
unit is tW₀ and Ext¹(W₀,tW₀)=0. It cannot lift as an idempotent
by the same obstruction after tensoring on to F.

The argument leaves open the possibility of a nonzero summand
with induced finite projective outside the excluded classes.
