# Universal extensions and escape from every finite length bound

Date: 2026-12-26T17:01:28+09:00
Agent: Codex /root
Status: proved/agent. No independent audit or owner check.

Work in finite left modules over an Artin algebra A. Fix a finite module
Z. Write

    C = add Filt Z,                V = {Y : Ext¹_A(Z,Y)=0}.

Here Filt Z uses finite filtrations with factors in add Z. For n≥0
write C_n for the summand closure with at most n factors, so C₀={0}.
Adding finite sums does not increase the number of factors, by
padding filtrations with zeros. An extension with ends in C_a and C_b
lies in C_{a+b} by adding split sequences on complementary summands.
At first we require neither projectives in C nor syzygy closure.

Fix a module M. We test for an exact sequence

    0 → M → V_M → C_M → 0,         V_M in V,   C_M in C.        (1)

This tests one specified left class, without excluding other possible
complete pairs containing a proposed module.

## The construction

Start with u₀:M→M₀ the identity. At step n choose an extension

    0 → M_n → L → Z_n → 0,                  Z_n in add Z,

for which Hom(Z,Z_n)→Ext¹(Z,M_n) is surjective. For example take a
finite set of generators of Ext¹(Z,M_n) over End(Z) and the extension
on a sum of copies of Z having these components. In the map M→L
induced by u_n delete a maximal zero summand of the target, obtaining
u_{n+1}:M→M_{n+1}. Use the composite M_n→L→M_{n+1} for the transition.
Stop if M_n belongs to V.

All u_n are monomorphisms, their cokernels belong to C_n and
each u_n is left minimal, meaning that every endomorphism of its
target fixing the map is invertible. These assertions follow
by induction from the filtration bound, passage to summands and
Fitting decomposition. Every transition kills Ext¹(Z,−) by the
defining surjection.

**Theorem.** Up to isomorphism under M these u_n are independent
of the choices. They have the following properties.

* Termination by step n is equivalent to (1) with C_M in C_n.
  On termination the output is a minimal special V-preenvelope.
* At any chosen bound b≥1, there are at most 2^b−1 nonterminal
  indices n at which every indecomposable summand of M_n
  **outside V** has composition length at most b.
  In particular if the construction never terminates, the maximum
  length of an indecomposable summand outside V goes to infinity.
* Minimalization can be omitted in testing a fixed n. Termination
  by n is equivalent to the existence of an endomorphism of the
  untrimmed n-th module fixing the map from M and acting nilpotently
  on Ext¹(Z,−). In the affirmative case a projection acting by zero
  can be used.

## Universal property

For every U in C_n the map induced by u_n

    Ext¹(U,M) → Ext¹(U,M_n)

is zero. More generally n consecutive transitions have this effect
from any starting index. To prove it, first take an actual filtration.
After the first n−1 transitions the restriction of the image to
the penultimate term of the filtration is zero, by induction.
It therefore comes from the Ext¹ of the last factor by exactness.
The next transition kills this class. Pass to summands for the
assertion as stated.

Consequently every monomorphism from M with cokernel in C_n admits
a map from its target to M_n commuting with the two maps from M.
This follows by splitting the pushout. The comparison in both
directions and left minimality prove uniqueness. Every map from M
into an object of V extends across u_n since Ext¹(C,V)=0.
If (1) exists with the indicated bound, its middle term maps to M_n
by the comparison, and the arrow to V_M extends over u_n.
Minimality makes M_n a summand of V_M. This proves the first assertion,
allowing the identity transition after termination.

The same pushout property holds without trimming. The minimal target
therefore occurs as a summand of the untrimmed one, with zero component
of the map on the complement. Projection proves necessity in the last
assertion. For sufficiency use the stable image in a Fitting
decomposition. Its Ext¹ from Z is zero since the endomorphism acts
both invertibly and nilpotently there. The inclusion of M factors
through this summand, and the quotient belongs to C_n as before.

## The length bound

For clarity we give the needed form of the Harada–Sai argument.
A composite of 2^b−1 nonisomorphisms between nonzero indecomposables
of composition length at most b vanishes. In fact after 2^j−1 maps
the image length is at most b−j. Start with j=0. Split a composite
for j+1 into two composites for j with one middle arrow f between them.
If the image still has length b−j>0, the composite of f and the
right part must identify the first image isomorphically with the
second image. Thus the first image splits off the source of f and
its image under f splits off the target of f. Both modules are
indecomposable, forcing f to be invertible. This proves the bound.

Select 2^b indices of the specified kind in increasing order.
Between consecutive selected modules use the composite transition.
It kills Ext¹(Z,−), hence all its entries between indecomposables
outside V are nonisomorphisms. Expand the product by summands.
Every path staying outside V is zero by the length bound. All
other paths factor through V, so their sum does too. Therefore
the final u_n factors through some V' in V. The map M→V' extends
over u_n since its cokernel lies in C. By minimality M_n splits
off V', proving termination.

## Consequences for complete pairs

If C is resolving, it is contravariantly finite exactly when the
construction terminates on each simple. Necessity follows from
finite completeness. For sufficiency V=C^⊥₁ is coresolving by
dimension shifting. In particular Ext²(C,V)=0, so the
[special horseshoe](2026-12-26-110518-simple-approximations-and-deleting-core-simples.md)
propagates (1) from simples to all modules. Push out a projective
presentation along (1) on its kernel for a special C-precover.
In this situation there is a uniform bound on the stopping step
for **all** finite M. If the maximum step for the simples is d and
(rad A)^l=0, the horseshoe along the radical filtration gives the
bound dl using semisimple layers.

One way to arrange the resolving hypothesis is to take the sum of
projectives and a finite list closed under syzygies up to additive
closure. The horseshoe for projective presentations and passage to
summands give syzygy closure of C. Extension and syzygy closure give
kernel closure for epimorphisms by pulling back a projective
presentation. In particular this applies to the resolving closure
of any fixed module with an eventually periodic projective resolution
by taking its syzygies, including the starting module, and projectives.

For a self-orthogonal module X of this kind, termination for this
particular list puts X in the core, since all the positive
self-extension groups vanish. The same holds with a finite mutually
orthogonal list including self-orthogonality. If a proposed
counterexample requires only membership in **some** complete
core, escape to unbounded lengths here excludes just the specified
resolving closure.
