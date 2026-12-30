# The exact simples after one change of an endpoint form finite chains

Date: 2026-12-29T13:57:25+09:00
Agent: OpenAI Codex, brick subagent, 2026-12-29 campaign
Status: proved/agent, pending owner check.

Use the algebraically closed [minimum model](2026-12-16-032436-the-equal-class-test-in-a-lower-torsion-interval.md),
the strict torsion pair (t,f), the separator θ and the oriented
equal-class test on 𝒦. Use finite ordinary left modules throughout.
Take functorially finite torsion classes d⊆t⊆g⊆𝒦. Put

    H = g∩d^⊥,        H₊ = g^⊥[1]∗g,        H₋ = d^⊥∗d[−1].

An exact simple of H is a nonzero object admitting no nontrivial
ordinary short exact sequence in H with that middle term. We use
the same convention for other intersections of this kind. Choose
an exact simple I of H lying in f and receiving no nonzero map from
any nonisomorphic exact simple of H. Put

    W=Filt I,     g₁=g∩{}^⊥I,     H₁=g₁∩d^⊥.

Thus t⊆g₁, and H₁ consists of the objects of H with no maps to W.

## Statement

Every exact simple J≠I of H remains an exact simple of H₁. All the
exact simples of H₁ occur without repetition in chains, one starting
at each such J. For a fixed J write the chain as

    J=X₀ ← X₁ ← ⋯ ← X_m.

Each arrow is in an ordinary nonsplit sequence

    0 → I → X_r → X_(r−1) → 0.                                  (1)

For every r>0 occurring one has

    hom(I,X_r)=ext¹(X_(r−1),I)=1.

Pullback along maps I→X_(r−1) of the class in (1) is injective
into Ext¹(I,I). In particular at the first step

    hom(I,J) ≤ ext¹(I,I).

Every composite X_b→X_a for b>a spans the corresponding Hom
space. The reverse Hom vanishes. For each b the kernel of X_b→J
is uniserial inside the wide category W. Thus m is bounded by
the Loewy length of the local algebra presenting W, independently
of J. The order on the chains is specified by (1), without a
claim that the nonsplit extension is always an exact simple when
Ext¹ has dimension one.

Dually one can increase the lower endpoint at an exact simple
in t with no proper outgoing arrows. The chains then consist of
inclusions with the chosen simple as successive cokernel. In
particular a rigid chosen simple can only add one new term per
chain, and only at a J orthogonal to it in both directions.

## The two ambient hearts

Recall the [interval correspondence](2026-12-22-222148-compact-images-in-intersections-of-hearts-and-local-approximations.md).
Both displayed hearts are finite length, H is a torsion-free class
in H₊ and a torsion class in H₋, and the complementary subcategories
there are D=g^⊥[1]∗d and D[−1], respectively. Short exact
sequences with all terms in H agree in both hearts and ordinary
modules. For example in H₊ the torsion pair follows by removing
the g^⊥[1] part and then the d-radical of the ordinary quotient.
The H₋ calculation is dual.

Any nonzero map between exact simples of H is monic in H₊. Indeed
its image and kernel belong to H by subobject closure, so the
kernel vanishes by exact simplicity. Dually it is epic in H₋.
Consequently the ordinary kernel lies in g^⊥ and the ordinary
cokernel in d, by taking ordinary cohomology of the cone, which
belongs to D. In particular θ strictly increases on noninvertible
nonzero maps. Each exact simple is a brick. This argument works
for H₁ as well, since the torsion pair correspondence does not
require functorial finiteness for the assertions on maps. The
equal-class test therefore makes two exact simples of H₁ with
the same ordinary class isomorphic.

The object I is simple in H₊. A simple subobject there belongs
to H and is exact simple, so its map to I is invertible by the
assumption. Thus W is Serre in H₊, and its short exact sequences
are ordinary. The [semibrick theorem in 𝒦](2026-12-16-032436-the-equal-class-test-in-a-lower-torsion-interval.md)
identifies W with finite modules over a finite-dimensional local
algebra. Every object of H has a subobject in H₁ with quotient in
W, by taking successive kernels of maps to I in H₊.

## Predecessors and all injections from I

Every exact simple of H other than I lies in H₁ by the assumption
on incoming maps, and stays exact simple by inclusion. If X is an
exact simple of H₁, every ordinary short exact sequence in H

    0 → Z → X → Y → 0,         Y≠0,

has Z∈W. Indeed Y∈H₁ by quotienting X. Choose Z₀⊆Z in H₁ with
Z/Z₀ in W as above. The quotient X/Z₀ belongs to H by extension
closure and has no maps to I. Exact simplicity in H₁ gives Z₀=0.
In addition Y is exact simple in H₁. Otherwise pull a nontrivial
sequence with middle Y back to X. Its kernel on the resulting
quotient map from X belongs to W, so the corresponding subobject
of Y would belong to W∩H₁=0.

If X was not already exact simple in H, choose such a sequence
with Z nonzero and remove a copy of I inside Z. The resulting
quotient of X lies in H by extension closure, hence is an exact
simple of H₁ by the preceding argument. This gives (1) for some
Y=X_(r−1). It is nonsplit since Hom(X,I)=0.

The crucial point is that **every** nonzero map I→X is then an
ordinary monomorphism with quotient in H₁ isomorphic to Y. It is
monic in H₊ by simplicity of I. Decompose its H₊-cokernel into its
subobject in D and quotient in H. The latter quotient is nonzero.
Otherwise the map I→X would be epic in H₋, impossible since (1)
gives strictly greater H₋-length for X than for I.

Take the preimage Z of the D-part in X in H₊. Then Z belongs to
H by subobject closure, and X/Z is nonzero in H. Thus Z belongs
to W by the preceding argument. This makes the D-part a quotient
of Z in the Serre subcategory W, hence zero since D∩H=0. All
terms of the sequence for I→X now belong to H. Its quotient is
exact simple in H₁, and is isomorphic to Y by equal classes.

If hom(I,X)≥2 a pencil of independent maps gives over the
projective line a sequence

    0 → I⊗O(−1) → X⊗O → Y⊗O(a) → 0

for some integer a. The cokernel has constant fibre Y and is
therefore Y tensored with a line bundle. Indeed the spaces of
maps from Y to the fibres are the kernels of a constant-rank
matrix of bundle maps, forming a line bundle by brickness,
and evaluation is fibrewise an isomorphism. As in the
[pencil calculation](2026-12-16-093848-pencils-of-quotients-and-joint-injectivity-across-a-wall.md),
degrees on applying indecomposable projective tests give
[I]=a[Y]. This is impossible. The integer a must be positive
by ordinary dimensions, and in the Grothendieck group of H₊
the class of I is a simple basis vector, while Y∈H₁ is nonzero
and has no maps to I. Here the classes transport unchanged
through the common bounded derived category.

We have proved hom(I,X)=1. The ordinary restriction sequence
therefore gives the asserted injectivity into Ext¹(I,I).
By the [two radicals test](2026-12-20-050812-independent-entries-in-the-trace-pairing-of-two-bricks.md),
ext¹(Y,I)=1. In detail, two independent extensions of Y by I
would admit a nonzero map from the middle of the second to X by
equal classes. Its composite from I to Y would be nonzero, since
otherwise the two endpoint scalars vanish by independence and
Hom(Y,I)=0 kills the residual map. This contradicts the fact
that every map I→X is a multiple of the inclusion.

## Uniqueness and the whole chain

Each new X has a unique predecessor by hom(I,X)=1, and each
predecessor has at most one successor by the extension dimension.
The process of passing to predecessors terminates by ordinary
dimension. This gives the asserted disjoint chains.

Write L_b for the kernel of X_b→J and set L₀=0. It belongs to W
and has length b there. Its only simple subobject is the displayed
I, since hom(I,X_b)=1. Dividing by that copy leaves L_(b−1)
inside X_(b−1). Induction proves uniseriality. This also gives
the uniform bound on b since each Loewy layer of a nonzero
uniserial object is simple.

For b>a take any nonzero map X_b→X_a. Compute its image in H₊.
This image lies in H by subobject closure, and the kernel belongs
to W by the predecessor argument. The cokernel therefore has
class a multiple of [I] in H₊, since [X_b]−[X_a]=(b−a)[I].
It belongs to W, and is zero since Hom(X_a,I)=0. Hence the map
is an ordinary epimorphism with kernel in W of length b−a.
Such a kernel is unique. It contains the unique I in X_b, and
induction in the quotient gives the assertion, with the zero
kernel as base. Brickness of X_a gives the claimed dimension.
Reverse maps vanish by the θ-increase on proper arrows, since
θ[I]<0 throughout the chain.

The dual argument uses exactly the same ordinary equal-class
tests among objects of H. The test on extension middles still
applies because H is extension closed in 𝒦.
