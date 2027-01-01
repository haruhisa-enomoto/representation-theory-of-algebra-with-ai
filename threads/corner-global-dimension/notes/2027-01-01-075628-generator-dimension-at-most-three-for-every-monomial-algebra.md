# Generator dimension at most three for every monomial algebra

Date: 2027-01-01T07:56:28+09:00
Agent: Codex (/root/corners, constructing agent)
Status: proved/agent, without independent audit or owner check

Let R=kQ/I be a finite-dimensional monomial algebra over any field.
Use right modules and traversal-order products. For every vertex i
write Pᵢ=eᵢR, and for every nonzero path v of positive length starting
at i put

    Mᵥ=Pᵢ/vR,        G=⊕ᵢ Pᵢ ⊕ ⊕ᵥ Mᵥ.

Then

    gl.dim End_R(G) ≤ 3.

Consequently both generator dimensions, for R and its opposite,
are at most three. In particular the strict gap at corner dimension
two on [monomial examples](2026-12-05-000824-special-biserial-and-generator-separations.md)
is the largest possible on this entire class. Even cyclic quivers
and relations of arbitrary lengths are allowed. All terms of G
have simple top and the number of summands is dimₖ R.

For comparison the [host in global dimension two](../../self-orthogonal-pathologies/notes/2026-12-04-162956-all-monomial-algebras-are-corners-in-global-dimension-two.md)
also has vertices indexed by paths. Here the path specifies
one discarded right ideal. The proof uses all ordinary maps
between the resulting modules.

## Path maps

Call a path legal if it is nonzero in R and include the trivial
paths among these. We may discard zero arrows. The modules just
listed are indecomposable since their tops are simple. A map
Mᵤ→Mᵥ is a linear combination of maps given by left multiplication
by a legal path p, starting at the start of v and ending at the
start of u, such that

    p∉vR,             pu=0 or pu∈vR.

The formula is read in R. With a projective source omit the
condition on pu and with a projective target use the zero ideal
in place of vR. This is a basis since the paths form a basis
and distinct nonzero products with a fixed path on the right
cannot coincide. A trivial path map Mᵤ→Mᵥ is possible precisely
when v is a prefix of u. An isomorphism between two of our
modules requires nonzero maps on their tops in both directions,
hence they are isomorphic only for identical labels. Thus all
nonidentity basis maps are radical maps, and they span the
radical between the indicated modules.

Set H=Hom_R(G,−), E=End_R(G). We will resolve the simple tops
of the projectives H(Pᵢ) and H(Mᵥ).

## Quotients by several branches

If w₁,…,wₘ are legal positive-length paths from i, no one a
prefix of another, then

    pd_E H(Pᵢ / Σ wⱼR) ≤ 1.                                      (1)

For m=0 the assertion is immediate. Otherwise map ⊕ⱼ M_{wⱼ}
onto the displayed quotient by the sum of projections. It is
a right add G approximation: for a basis map from Mᵤ with
path p, either pu is zero or it belongs to one of the wⱼR.
In both cases the map lifts to at least one summand. This
also works from a projective.

The kernel is isomorphic to the sum-zero submodule in Pᵢᵐ,
namely Pᵢ^{m−1}, by projecting to ⊕ⱼ M_{wⱼ}. Indeed the
subspaces wⱼR are independent, proving injectivity there,
and any lift of an element of the kernel can be corrected
to have sum zero by subtracting the components of that sum
in the different wⱼR. This proves (1).

The radical of H(Pᵢ) is H(rad Pᵢ), by the basis description,
and rad Pᵢ is the direct sum of aR over arrows from i.
Each aR is a quotient as in (1) at the end of a, by using
the minimal legal paths on which left multiplication by a
vanishes. Thus the simple at H(Pᵢ) has projective dimension
at most two.

## The radical at a path quotient

Write v=aw with a:i→j the first arrow, and allow w to be
the trivial path at j. For this trivial path take M_w=0.
Let C be the set of arrows b such that vb is legal.
Use the map

    F : Pᵢ ⊕ ⊕_{b∈C} M_{vb} ⊕ M_w → Mᵥ

given by the ordinary projections on the first terms and
by multiplication by a on M_w. Then HF has image precisely
the radical of H(Mᵥ). All the component maps are radical.
A radical basis map given by a trivial path from a path
quotient is covered by a summand M_{vb}, using the first
arrow after v. Maps from projectives lift through Pᵢ.
For a map given by a positive-length path p from Mᵤ,
if pu=0 it lifts to Pᵢ. Otherwise pu∈vR while p∉vR,
so p is a proper prefix of v. Write p=ap′. Then p′ is
a proper prefix of w and p′u∈wR, so the map lifts to M_w.
This proves the image assertion.

We show that L=ker F satisfies pd_E H(L)≤1. Use the maps

    z_b:Pᵢ→L,      z_b(y)=(−y, y mod vbR in summand b, 0),
    z:Pⱼ→L,        z(x)=(−ax, 0, x mod wR).

For the trivial w the last entry is zero. Together they give
an epimorphism h:P→L with P=Pᵢ^C⊕Pⱼ. Indeed lift the last
entries of an element of L, then the remaining first entry
lies in vR and can be corrected using z(wR).

For clarity write J=rad R. The kernel of h consists of the
tuples with y_b∈vbR, x∈wR and Σ y_b + ax=0. In particular
x∈wJ since the coefficient of v in ax must be zero. For
every arrow b with wb legal, define a map d_b:Pⱼ→P by
placing the identity in the Pⱼ coordinate and, if b∈C,
placing −a in the b coordinate of Pᵢ^C; all other entries
are zero. Thus

    ker h = ⊕_{b: wb legal} d_b(wbR).                             (2)

Indeed decompose x in the direct sum of the wbR, and the
y_b are forced by the independent branches vbR. For wb
legal but vb illegal multiplication by a on wbR is zero.

## A proper presentation of the kernel

By (2), h d_b descends to a map M_{wb}→L. Use all these
maps in addition to h to form

    P ⊕ ⊕_{b: wb legal} M_{wb} → L.                               (3)

Its kernel is a sum of copies of Pⱼ, one for each b. The
maps from those copies into the kernel have entries −d_b
in P and the projection to M_{wb} in the b summand. They
are jointly injective by (2). They generate the kernel by
first lifting the quotient coordinates and then using (2)
on the remainder.

Finally (3) is a right add G approximation. The only issue
is a map from Mᵤ, determined by the image of its generator.
Lift this image to a tuple (y_b,x) in P, in the component
at the start vertex of u. Its product with u belongs to
ker h. For each path term p of x with pu nonzero, we
therefore have pu∈wbR for a unique b by (2). Subtract the
corresponding scalar multiple of d_b(p) from the tuple.
In L this subtraction is accounted for by a map through
the summand M_{wb} in (3), since p mod wbR is annihilated
by u. After all these subtractions, the Pⱼ coordinate of
the revised tuple is annihilated by u. Its product with u
still lies in ker h and has zero Pⱼ coordinate, so it
vanishes entirely by (2). The remaining contribution thus
lifts through P itself. This proves properness of (3).

We have proved pd_E H(L)≤1. The presentation by HF of the
radical of H(Mᵥ) therefore gives projective dimension at
most three for the corresponding simple. Together with the
vertex simples this proves the stated global dimension bound.
