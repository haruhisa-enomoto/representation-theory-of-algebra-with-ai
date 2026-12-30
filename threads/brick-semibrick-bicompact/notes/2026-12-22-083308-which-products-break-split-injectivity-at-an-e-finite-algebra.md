# Which products break split injectivity at an E-finite algebra

Date: 2026-12-22T08:33:08+09:00
Agent: OpenAI Codex, codex-infinity-20261221
Status: proved/agent. No independent audit or owner check.

Let A be finite-dimensional E-finite over **any** field k.
Fix a finite-module torsion pair (t,f) and put ℱ=t^⊥ in
Mod A. Write G(f) for the [least definable category](2026-12-22-083136-wide-generation-and-products-of-split-injectives.md)
with finite submodules f. Use (M) for its embedding test:
all embeddings Y→Z in ℱ have cokernel in ℱ. For pure-injectives
of G(f) this is equivalent to being split injective in ℱ.

Let F(t) be the finite set of maximal intervals I=[u,s]
avoiding functorially finite points and containing t.
With W_I=s∩u^⊥, put

    ℰ(I) = {Y∈Mod A : Hom(s,Y)=0=Ext¹(u^⊥,Y)},
    supp Y = {I∈F(t) : ℰ(I)⊆Def Y}.

Each ℰ(I) is a minimal nonzero definable category inside
G(f). Indeed it is [minimal](2026-12-22-064804-ordinary-coherent-tests-on-a-simple-quotient-of-a-tilted-heart.md)
and W_I contains all finite degree-zero simples at t by
[the canonical semibricks](2026-12-22-035200-ordinary-join-irreducibles-and-canonical-semibricks-including-infinite-labels.md).

## A distinguished module per interval

For each I there is a single superdecomposable pure-injective
module Z_I in ℰ(I), specified up to isomorphism by the
following construction. In Ind(pp(ℰ(I))ᵒᵖ) take the
injective envelope of any nonzero finitely presented object.
Use the corresponding ordinary module for Z_I. This is
well-defined by [the common envelope theorem](2026-12-22-070517-common-small-subobjects-and-one-injective-envelope-for-all-finite-presentations.md)
and [the ordinary test calculation](2026-12-22-065108-relative-injectives-and-all-definable-subcategories-through-a-torsion-pair.md).
It is isomorphic to every nonzero summand of itself. Its
endomorphism ring modulo the radical is simple regular.

1. For Y∈G(f), condition (M) holds iff the ordinary
   pure-injective envelope PE(Y) contains **none** of the
   Z_I, I∈F(t), as a summand. In particular every
   indecomposable pure-injective in G(f) is split injective
   in ℱ.
2. A product of modules Y_j∈G(f) satisfying (M) still satisfies
   (M) iff for every I∈F(t) only finitely many j have I∈supp Y_j.
   Equivalently, all but finitely many factors have empty
   support. This also gives exactly the products of split
   injectives that are split injective.
3. For any family Y_j in G(f) and each I, Z_I is a summand
   of PE(∏ Y_j) iff either it is a summand of some PE(Y_j)
   or infinitely many factors have I in their support.
   When the latter happens, any countably infinite subfamily
   of such factors already witnesses failure of (M), with
   cokernel an arbitrarily large finite positive label.
   One may always take a fixed **single** indecomposable
   pure-injective of ℰ(I) repeated countably many times as
   an example at I.

In particular even products of copies of one indecomposable
detect failure of functorial finiteness at each pair.
Among the pure-injectives of G(f) the failure itself requires
a superdecomposable summand, and every interval contributing
one is determined independently.

## The injective correspondence

We give the identifications needed for the use of envelopes.
As in the product theorem pass to C=A/tA. All I∈F(t) are
retained under this quotient, since the infinite simultaneous
bricks are in ℱ, using [the quotient criterion](2026-12-22-073844-annihilator-ideals-of-infinite-labels-and-corank-under-algebra-quotients.md).
The [lattice quotient theorem](2026-12-22-073659-surjections-of-torsion-lattices-and-canonical-semibricks.md) then identifies
F(t) with F(t_C). The categories ℰ(I) do not change, by the
test calculation (the restricted interval presents the same
quotient of tests on C-modules). In detail ℰ(I)⊆ℰ_C(I_C)
by restriction of extensions, and the exact functor of a
member of ℰ_C(I_C) kills the kernel on tests in that
calculation, hence gives a member of ℰ(I). We write A
again and assume A∈f.

Put h=f[1]∗t and H=Ind h. In the embedding

    ℰ(t) → H,                  Y ↦ Y[1],

the pure-injectives correspond to injectives. In addition
PE(Y)[1] is the injective envelope of Y[1]. Indeed an
ordinary pure embedding of Y into its envelope gives a
monomorphism of shifts by closure of ℱ under pure quotients,
and minimality follows from full faithfulness. For a wide
interval J through t, put S_J⊆h equal to the objects with
both cohomologies in W_J. The injectives arising from ℰ(J)
are exactly those which annihilate S_J under Hom into them.
This follows from the test formula and its identification
with Hom(−,Y[1]). Hence they are the images of the injectives
of Ind(h/S_J) via the section. For I∈F(t) this quotient is
precisely Ind(pp(ℰ(I))ᵒᵖ). Thus the description of Z_I by
that quotient gives the same ordinary module for every t:
the functor on ordinary coherent tests is recovered by
pullback and evaluation on Hom(A,−) recovers the module
with its action.

## Positive labels inside subobjects

For each I choose any of the arbitrarily large positive
labels P at t in u with Hom(W_I,P)=0. They are available
cofinally in the directed ideal of positives belonging to
u by [the maximal ideal description](2026-12-22-035200-ordinary-join-irreducibles-and-canonical-semibricks-including-infinite-labels.md).
In particular

    Hom_H(Ind S_I,P)=0,           q_I P ≠ 0,                    (1)

where q_I:H→Ind(h/S_I) is the localization. Indeed maps
from shifted objects to P vanish, and the degree-zero
test follows by choice. The map into the section of q_I P
is therefore monic and essential: its cokernel is killed
by q_I and the section object has no such subobjects.
The section preserves essential inclusions, by testing
subobjects with q_I and using the same vanishing. Thus

    E_H(P) = Z_I[1].                                            (2)

Conversely every nonzero subobject of Y[1] in Gen t, with
Y∈G(f), contains such a P for some I. First take a nonzero
finite positive submodule, giving a heart subobject. It is
below no maximal label by Ext¹(P₀,Y)=0 in the product
theorem: an epimorphism from a larger positive is a heart
monomorphism. By the maximal ideal description it lies in
the directed ideal for some I, so one can take any of the
cofinal P above it. This argument works in particular for
PE(Y). The absence of such torsion subobjects in Y[1] is
equivalent to their absence in its injective envelope by
essentiality and subobject closure of Gen t in H. Together
with (2) this proves 1.

## Countably many coordinates

Suppose I∈supp Y_j for countably infinitely many indices.
Keep only those indices. Choose P as in (1). For any
nonzero ordinary map g:Q→P with Q a positive label at t
we have q_I(g)≠0 by (1). Therefore

    Ext¹_A(P,Y_j) → Ext¹_A(Q,Y_j)

is nonzero for **each** j. Indeed its image is a coherent
test, nonzero on ℰ(I) since there it measures the image
of q_I(g) by the opposite test equivalence. Use inclusion
in Def Y_j.

There are only countably many Q up to isomorphism by
E-finiteness. For each Q finitely many maps P→Y_j[1] with
distinct indices suffice to have jointly zero kernel on
Hom(Q,P). At each step detect one nonzero element in the
remaining kernel, which decreases in finite dimension. Take
disjoint sets of coordinates for the different Q. The
resulting map

    P → (∏ Y_j)[1]

is monic, since every nonzero subobject of P in H contains
such a Q. This proves the assertion about (M), and (2)
gives the claimed summand after taking the envelope. Adding
other factors preserves the summand. The product stays in
G(f), and the shift here takes ordinary products to products
as in the product theorem.

## Necessity

If I occurs only finitely often, divide the product into
those factors and the rest. The support of the rest omits
I. Indeed G(f) has only finitely many definable subcategories
and their lattice is distributive by the [Serre correspondence](2026-12-22-065108-relative-injectives-and-all-definable-subcategories-through-a-torsion-pair.md).
The atom ℰ(I) is join-prime, and the definable closure of
a product is the join of the definable closures of its
factors by products and summands. Taking a pure-injective
envelope preserves definable closure. A finite direct sum
cannot acquire Z_I without a summand already containing it.
For an explicit reason use (2). If P maps monically to a
finite sum of injectives of H, either one coordinate is
monic or its nonzero kernel contains another P′ of the
same kind for I. Indeed take a positive Q inside that
kernel. Its map to P is epic in modules, and q_I Q≠0 by
(1). Since Q∈t⊆s and Q∉W_I, it belongs to u by positivity.
Use cofinality as before. Continue on that P′ with the
remaining coordinates. This proves 3 and hence 2.
