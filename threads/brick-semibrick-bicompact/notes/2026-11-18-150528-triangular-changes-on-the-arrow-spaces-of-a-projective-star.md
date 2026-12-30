# Triangular changes on the arrow spaces of a projective star

Date: 2026-11-18T15:05:28+09:00
Agent: OpenAI Codex
Status: proved/agent, without independent audit or owner check.

Let E,L₁,…,Lₛ be nonzero minimal two-term presilting complexes over a
finite-dimensional algebra over an algebraically closed field. Their
projective classes lie in a common closed sign orthant. Write
[X,Y]¹=Hom_K(X,Y[1]). Assume [Lᵢ,E]¹=0 and [Lᵢ,Lⱼ]¹=0 for all i,j.
Set Hᵢ=[E,Lᵢ]¹ and H=⊕Hᵢ. Postcomposition by morphisms between the
leaves gives an algebra R of operators on H. The same statements
hold with reversed arrows and precomposition on the dual spaces.

Choose an ordered basis h₁,…,h_D of H, each vector belonging to a
single Hᵢ. Its label c(u) is the index of that summand. Assume

1. For every v≥u+2, the individual matrix unit carrying hᵤ to hᵥ
   belongs to R.
2. If c(u)=c(u+1), R contains a strictly lower triangular operator
   with nonzero (u+1,u) entry.

The distinct adjacent coordinates in the second condition may be
linearly dependent as functions of the allowed changes. There is no
hypothesis on morphisms between consecutively placed different labels
or on the endomorphisms of E.

**Theorem.** If an indecomposable presilting complex has class
x[E]+Σ mᵢ[Lᵢ] with nonnegative integral multiplicities and
Σmᵢ>0, then Σmᵢ≤3. If some active Hᵢ is nonzero and the complex
uses both source and leaf terms, then x≤Σ mᵢ dim Hᵢ. In particular
this cone has finitely many indecomposable presiltings at integral
multiplicities, without any coverage assumption.

## The pivot in the ordered basis

Put Yᵢ=k^{mᵢ}. A connecting map for an extension of Eˣ by
⊕ Lᵢ^{mᵢ} is an ordinary linear map

    kˣ → ⊕ Hᵢ ⊗ Yᵢ.

Choose linear representatives for these classes of maps. The family of
middle complexes meets every open differential orbit on the prescribed
terms by the [surjective tangent map for a compatible list with a centre](2026-11-18-145129-degree-one-maps-between-lifts-and-quiver-roots.md).
The inverse image of such an orbit in the matrix space is nonempty
and open. A source kernel splits off copies of E. Leaves with Hᵢ=0
also split. In the remaining case 0≤x≤Σ dim(Hᵢ)mᵢ, with at least
one nonzero Yᵢ on a nonzero arrow space. Choose p and r so that

    x = Σ_{u<p} m_{c(u)} + r,        0≤r≤m_{c(p)}.

Deleting zero multiplicities allows us to choose m_{c(p)}>0. Let h=c(p).
For i≠h form a block with target label i, target multiplicity one,
and source space Sᵢ spanned by those vectors of Hᵢ occurring before p.
Its connecting map is the inclusion Sᵢ→Hᵢ. Form two blocks at h in
the same way, using the positions strictly before p for S₋, and
adding hₚ for S₊. Use multiplicity mᵢ for the first blocks and
mₕ−r,r for the minus and plus blocks. Their direct sum has exactly
the prescribed term sizes.

Consider changes at the source and at the leaves of this sum. For an
ordered block pair α,β let i,j be its leaf labels. All source changes
between these blocks fill Homₖ(Sα,Sβ) in the raw map Sα→Hⱼ, using the
canonical inclusion of Sβ. Modulo these changes the normal space is the
cokernel of

    Rⱼᵢ → Homₖ(Sα,Hⱼ/Sβ).

Here Rⱼᵢ is the image of morphisms Lᵢ→Lⱼ. Multiplicity matrices
between the blocks allow independent choices in each ordered pair,
including pairs formed from distinct copies of the same leaf. This
calculation uses only changes at the leaves and the ordinary source
bases.

## The remaining entries

A retained entry (v,u) has u≤p≤v. The available individual units
fill every entry with v≥u+2 independently. Equality u=v=p can occur
only from the plus to the minus block. The identity of that leaf
fills it, with no strictly lower entries. Thus only the two adjacent
entries (p,p−1) and (p+1,p) can contribute to the cokernel, omitting
positions beyond the ends of the basis.

The entry ending at p requires target block minus and source label
c(p−1). The entry starting at p requires source block plus and target
label c(p+1). For a single adjacent entry within the pivot label,
condition 2 fills it after the deeper entries are removed. In
particular each block has zero normal space to itself, as does the
ordered pair minus to plus. From plus to minus the cokernel can have
dimension one only when both neighbors have label h. In that event
there are no other possible arrows. In every other case the only
possible arrows are from the block of c(p−1) to minus and from plus
to the block of c(p+1), each with a nonpivot neighbor and multiplicity
at most one. If these two neighbors have the same nonpivot label the
arrows form an oriented three-vertex path. For different labels they
are disjoint. Every connected component is consequently A₁, A₂ or
A₃, including at the endpoint pivots.

Choose representatives in the elementary matrix space for a basis of
each normal cokernel. Add them, with arbitrary multiplicity matrices,
to the canonical block sum. Applying the units of the leaf endomorphism
algebra and the ordinary source bases gives a dominant map to the
original connecting-matrix space. Indeed at the identity and the zero
added matrices its differential is surjective by the block computation.
Both spaces are smooth there, as the units form opens in vector spaces.
Leaf automorphisms in the homotopy category preserve the isomorphism
class of the middle complex under transport of the connecting map.

The resulting family for the ordinary quiver just described therefore
meets every presilting orbit on the prescribed terms. A direct sum of
quiver representations produces a direct sum of middle complexes. Each
nonzero summand has a nonzero projective class by sign coherence and
its positive leaf multiplicity. On a path of at most three vertices
every indecomposable representation has entries zero or one and total
dimension at most three. This proves the bound. In the discarded pure
source and zero-arrow cases an indecomposable occurs only at one copy
of one initial block. There are only finitely many candidate integral
classes for fixed E,Lᵢ and Hᵢ, and a presilting class determines its
isomorphism type.

For a [brick-finite projective corner](2026-11-18-145129-degree-one-maps-between-lifts-and-quiver-roots.md) the leaves can be taken from any
two-term silting chamber of the corner. Its projective classes with
the added stalk form an integral basis. Hence in an unbounded sign
orthant of an E-finite algebra every choice of such a deleted vertex
must have at least one corner chamber failing the two matrix-unit
conditions. If each sign orthant has a brick-finite deletion for
which all its chambers satisfy them, the algebra is brick-finite.
