# The remaining upper interval and the trace at a single negative

Date: 2026-12-29T14:07:51+09:00
Agent: OpenAI Codex, brick subagent, 2026-12-29 campaign
Status: proved/agent, pending owner check.

Use [the descending path](2026-12-29-140751-a-descending-path-with-persistent-positive-labels.md), with lower endpoint zero. No
chain hypothesis is required for the next two facts.

* Every negative label in 𝒦 occurs among the Iᵢ. Indeed at its
  first exclusion from gᵢ₊₁ it maps nontrivially to Iᵢ, hence
  monically by its own label property and epically by the
  gᵢ-label property of Iᵢ.
* If i<j and ξ∈Ext¹(Iⱼ,Iᵢ) is nonzero, its middle E belongs to
  Filt{I_s : i<s<j}. In fact E belongs to gᵢ₊₁ by nonsplitting and
  Hom(Iⱼ,Iᵢ)=0. Its gⱼ-radical vanishes. Otherwise a nonzero
  submodule in gⱼ maps nontrivially to Iⱼ with kernel in gⱼ^⊥,
  since this kernel is contained in Iᵢ. This is a monomorphism in
  the tilt at gⱼ, and Iⱼ is simple there, so the extension
  splits. Now filter E by its successive g_s-radicals, using
  g_s∩gₛ₊₁^⊥=Filt I_s at each step. In particular
  Ext¹(Iᵢ₊₁,Iᵢ)=0.

## If exactly one member has negative weight

Suppose that Sᵢ∩f consists of Iᵢ alone for every i≥i₀. This
holds, for example, if a birth in f occurs at every sufficiently
late step of the path. Then the entire torsion interval [t,gᵢ₀]
consists precisely of the chain of gᵢ for i≥i₀ and its limit t.
Moreover the only bricks in gᵢ₀∩f are the Iᵢ, all true negative
labels. Their lengths strictly increase, and for i<j there is
a monomorphism Iᵢ→Iⱼ.

Indeed a shortest member of gᵢ∩f is a negative label and belongs
to Sᵢ, so is Iᵢ. All members of gᵢ are filtered by Sᵢ, hence
gᵢ=t∨tors Iᵢ. Every nonzero Y∈gᵢ∩f receives a nonzero map from
Iᵢ, necessarily monic. To see this, take the first term of a
filtration by Sᵢ. Every Y∈gᵢ∩f outside gᵢ₊₁ also surjects onto
Iᵢ, since Iᵢ is a positive label for gᵢ. If Y is a brick these
maps force Y≅Iᵢ. Any torsion class in the interval distinct
from t has a first j for which it is contained in gⱼ but not
in gⱼ₊₁. A member mapping nontrivially to Iⱼ must surject onto
it, proving the assertion on the interval.

Fix i≥i₀. Write U=Iᵢ, V=Iᵢ₊₁. The mutation rule gives

    0 → U → V → Q → 0,           hom(U,V)=ext¹(Q,U)=1.           (1)

Indeed V is a new birth and its immediate predecessor Q belongs
to t. Thus Q is a true positive label. If Y is an Iⱼ, j>i+1,
then no embedding of U in Y has positive-label quotient.
All such quotients belong to t and have the same class. The
canonical embedding through V gives one containing Q as a proper
subobject. If any other quotient were a positive label, it would
receive a nonzero map from this one by the equal-class test, hence
an isomorphism by positivity and equal dimensions.

## The unique visible positive and successive traces

For any Y∈f and any monomorphism U→Y with positive-label
quotient D and hom(U,Y)=1, one has Y≅V and D≅Q. Indeed Y
belongs to gᵢ by (1)'s setup and extension closure, and the
extension is nonsplit since Y∈f. Thus Y belongs to gᵢ₊₁ and
receives an embedding V→Y. Restriction to U is the given
inclusion up to a nonzero scalar. Passing to the quotient
gives an embedding Q→D, which must be invertible.

Take i sufficiently large to have [joint injectivity](2026-12-20-050045-joint-injectivity-from-variation-of-an-extension.md)
for U and V. For a finite X∈f write tr_U X and tr_V X for
the sums of images of all maps from U and from V respectively.
Every positive label D embedding in X/tr_U X is Q. Moreover

    Hom(V,X) ≅ Hom(Q, X/tr_U X),                                  (2)

induced by (1). To see the assertion on D, pull back
0→U^d→X→X/tr_U X→0 along its embedding, where d=hom(U,X).
The middle E is in f and hom(U,E)=d. A nonzero extension
component by U is [unique up to scalar](2026-12-29-120841-bricks-after-removing-a-full-negative-trace.md) and gives a
summand Y⊆E with hom(U,Y)=1 and quotient D. The preceding
result applies. For (2) note Hom(V,U)=0. A map Q→X/tr_U X
gives a class in Ext¹(Q,U^d), hence a pushout of (1) along
some U→U^d by ext¹(Q,U)=1. A morphism of extensions yields
the desired map V→X, and injectivity follows from Hom(V,U)=0.

Every nonzero map from Q in (2) is in fact monic. Its image
belongs to t, hence contains a positive sublabel. This sublabel
must be Q, so the image already has the full dimension of Q.
Consequently the sum of all positive sublabels is precisely
(tr_V X+tr_U X)/tr_U X.

More generally the complete list of t-bricks D that can embed
in X/tr_U X for some X∈f consists of

    Iⱼ/U,       j>i,    hom(U,Iⱼ)=1,    Iⱼ/U a brick.               (3)

The embeddings U→Iⱼ are unique up to scalar here. To see the
assertion apply the same trace argument to D. In detail the
pullback of the trace extension gives a nonzero class. Any map
U→D whose pullbacks of all classes in Ext¹(D,U) vanish would
lift to X, hence have zero composite into X/tr_U X. Thus the
[mixed-products theorem](2026-12-20-050812-independent-entries-in-the-trace-pairing-of-two-bricks.md)
gives ext¹(D,U)=1 as in [the trace argument](2026-12-29-120841-bricks-after-removing-a-full-negative-trace.md). Splitting
off all but one trace direction yields Y∈f∩gᵢ₊₁ with
hom(U,Y)=1 and quotient D by U. Any endomorphism of Y is
determined by its restriction to U since Hom(D,Y)=0, hence Y
is a brick and is some Iⱼ. Conversely take X=Iⱼ.

The list in (3) lies along a finite chain of actual submodules
of a single Iₖ/U. The indices with hom(U,Iⱼ)=1 form a finite
initial interval by monotonicity and the linear Hom estimate.
Use the canonical embeddings through successive Iⱼ. The same
containment along this chain applies to the visible t-bricks
in [the trace argument](2026-12-29-120841-bricks-after-removing-a-full-negative-trace.md) using arbitrary F-modules.

## Joint injectivity in the quotient

In (2) evaluation gives an injection

    Q⊗Hom(V,X) → X/tr_U X,

and hence

    tr_V X ∩ tr_U X = tr_U(tr_V X).

Indeed for any t-brick D embedded in X/tr_U X, (3) implies
hom(Q,D)=1. To verify this, realize D=Iⱼ/U with hom(U,Iⱼ)=1.
Apply (2) with X=Iⱼ and note hom(V,Iⱼ)=1 by restriction to U.
Let R⊆X/tr_U X be generated by copies of Q. Every indecomposable
summand of R is again generated by copies of Q. If such a summand
is a brick, it must be Q by the one-dimensional Hom space.
Otherwise it admits a nonzero noninvertible endomorphism whose
image is generated by copies of Q and embeds in X/tr_U X.
By induction on dimension that image is a sum of copies of Q.
This gives a surjection of the summand onto Q, necessarily split
since generation by Q gives a nonzero composite Q→R→Q on
extending by zero to the remaining summands. This contradicts
indecomposability. Thus R is a sum of copies of Q. Taking the
trace of Q gives joint injectivity by brickness. The intersection
formula follows by comparing the quotient of tr_V X=V⊗Hom(V,X)
with the displayed injection.
