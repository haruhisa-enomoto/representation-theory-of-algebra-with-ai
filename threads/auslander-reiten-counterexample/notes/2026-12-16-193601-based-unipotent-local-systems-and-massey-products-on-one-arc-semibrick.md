# The extension category of a sequence of ARC bricks is a category of based unipotent local systems

Date: 2026-12-16T19:36:01+09:00
Agent: OpenAI Codex
Status: proved/agent. No independent audit or owner check.

There is a pointed version of [the interval construction](2026-12-16-193342-one-symmetric-algebra-carries-the-cochains-of-every-space-of-bounded-dimension.md). The same height bound d+3 works. Let Y be a finite connected simplicial complex of dimension ≤d, with a chosen vertex y, and let k be any field. Over one fixed finite free symmetric integral algebra extended to k there is a sequence Z₀,Z₁,… of **pairwise Hom-orthogonal ARC bricks**. They satisfy

    Ext^r(Z_i,Z_j) = Hʳ(Y;k)       for i<j and r>0,
                    0               for i≥j and r>0.

For strictly forward positive classes the products are cup products. Defined higher Massey products in positive degrees agree on these strings, including their indeterminacies under the indicated identifications. In particular all these statements concern ordinary modules, without a syzygy shift.

The modules filtered by Z₀,…,Z_n have an exact description. They are the finite-dimensional representations of π₁(Y,y) on a space with a **given** decomposition V=⊕_{i=0}^n V_i such that

    (g−1)V_i ⊂ ⊕_{j>i} V_j          for every g∈π₁(Y,y).                     (1)

Maps are the equivariant maps preserving each summand index. Exactness is exactness on each summand. The decomposition is a splitting of the flag at the basepoint. We require no invariant splitting of the flag. In particular choosing bases on the summands would give actual triangular matrices with fixed diagonal blocks and equations the relations of the fundamental group. Forgetting the bases allows changes of basis separately on each summand.

This works simultaneously, on mutually orthogonal families over one algebra, for every finite Y in the stated dimension bound and every n. For the assertion on filtrations d=2 already allows every finitely presented group.

## 1. What changes at the basepoint

Use B_n, C and the cones c_s of [the interval construction](2026-12-16-193342-one-symmetric-algebra-carries-the-cochains-of-every-space-of-bounded-dimension.md#2-multiplying-by-a-space-then-coning-only-the-distinguished-points). Before applying the height theorem add a source b_s with one arrow to (v_s,y) for each s, allowing all the resulting composites freely. In particular arrows from b_s to any old object are indexed by the maps from (v_s,y) to it. This keeps the height bound because v_s has only one further possible step in B_n. Extend E_i by a line on b_i and zero on the other sources. Its map to (v_i,y) is the identity. Use these diagrams as inputs to the same height embedding and symmetric transfer. The compatibility with increasing n and countably many Y is as in the cited construction. Denote the outputs by Z_i.

For a source mapping freely to a chosen vertex, the extra terms in the derived-map calculation are the maps of source spaces and one comparison to the value at the chosen vertex. This follows from the two-term induced resolution for a triangular algebra, here using the representable at the indicated vertex. Thus between i and j the new mapping complex is the fibre of

    RHom(E_i,E_j) ⊕ δ_{ij} k → E_j(v_i,y).

For i=j this compares two lines with the common scalar. For i>j everything vanishes. For i<j it is evaluation C*(Y;k)→k at y on cohomology, since the interval inclusion has value the identity at v_i. Thus only the ordinary degree-zero map disappears, by connectedness. Restriction to the old diagram is an isomorphism on positive Ext. Products are therefore as asserted. The restriction is an exact functor and its derived dg functor can be used to compare defining systems. For positive inputs, a defining entry on a subinterval of length l has degree at least l−l+1=1 and its differential has degree at least two. The comparison is an isomorphism in both degrees on every strictly forward pair. The [triangular lifting argument](2026-12-16-111901-a-torus-joined-to-any-finite-space-and-its-cup-ring-in-three-ordinary-arc-modules.md#4-longer-strings) gives equality of the sets of Massey values. The height and scalar embeddings preserve all derived maps, so also these comparisons. This proves the semibrick and product assertions.

## 2. Flags of local systems

The embeddings of [the height theorem](2026-12-16-192538-orthogonal-arc-modules-encode-all-finite-categories-of-bounded-height.md) are exact, fully faithful and preserve Ext¹. Thus it suffices to classify the filtered objects before applying them. At each index of B_n the C-diagram of a filtered object has invertible maps along every C-arrow. Indeed the factors at this index are sums of the constant line. These diagrams are local systems on Y. To recall the elementary identification, traverse arrows of the order complex using the given maps or their inverses. The triangle equations are precisely invariance under passing across a two-simplex. The edge-path presentation of the fundamental groupoid therefore gives the stated equivalence. A basepoint identifies local systems with representations of the fundamental group by choosing paths to the other vertices. The opposite face order just fixes the convention for transporting along an oriented edge.

Write W_s for the local system at v_s. The arrows from h_s to v_s are isomorphisms and the o_s spaces vanish. The squares and quotient arrows give exact sequences of local systems

    0 → W_{s+1} → W_s → q⊗V_s → 0,                 W_{n+1}=0,                 (2)

where V_s is the space at c_s. Indeed these sequences are exact on each E_i with its new sources, hence on extensions by exactness vertex by vertex. The arrows along the cones identify the values at z_s with q⊗V_s by the same check. The composite from b_s to V_s is an isomorphism as well. Thus b_s supplies a section of the quotient in (2) on the fibre at y. It gives a splitting W₀(y)=⊕ V_s, with W_s(y) the sum from s onwards. Monodromy is exactly (1).

Conversely, starting with (1), the sums from s onwards give the local systems W_s. Their quotients are trivial with specified fibres V_s. The given summands at the basepoint provide the b_s maps. These data define all the arrows of the diagram by (2) and the defining squares. The terminal subflags give a filtration with the required factors, since an individual summand of dimension r at index s gives r copies of the s-th brick. Morphisms are determined by the map of W₀, which must preserve its flag and the indicated splittings at y. This is precisely the block-diagonal condition on the intertwiner in (1). Conversely every such intertwiner respects the other entries. Exactness on the V_s is equivalent to exactness throughout the diagrams by the direct sums on the base fibre, proving the assertion on exact categories.

For every finitely presented group use the two-dimensional presentation complex. One can realize it up to homotopy by a finite simplicial complex of dimension at most two. For instance use a bouquet of subdivided circles, form the mapping cylinders of the edge words from subdivided circles and cone off their free ends. The cylinders split into triangles according to each edge map and admit finite subdivisions into simplicial complexes. Omit trivial word repetitions or use a wedged two-sphere for a trivial attaching loop. This gives the required based group. For general Y the extension category only uses π₁, while the forward higher Ext can detect cohomology in all degrees through d.

## 3. One symmetric algebra, nonzero Massey products of every order

Use d=2. For any m≥3 take the group with generators x₁,…,x_m and sole relation

    [⋯[[x₁,x₂],x₃],…,x_m] = 1,

where [a,b]=aba⁻¹b⁻¹. Use the corresponding finite complex Y_m above. The degree-one cohomology classes dual to the generators have a defined m-fold Massey product excluding zero over every field, in appropriate order. We recall the argument including the indeterminacy.

Use upper triangular (m+1)-by-(m+1) matrices with ones on the diagonal, and factor out the central line in position (0,m). An assignment of such matrices modulo this line to the oriented edges, respecting triangles, is a flat transport modulo the line. In its entries a_{ij} the triangle law reads

    a_{ij}(02) = a_{ij}(01)+a_{ij}(12)+Σ_{i<l<j} a_{il}(01)a_{lj}(12).

Thus the entries other than (0,m) are exactly a defining system of degree-one cochains, with the sign convention d a_{ij}=−Σ a_{il}∪a_{lj}. The product excludes zero precisely if no system with the prescribed consecutive classes extends to include the missing entry. Indeed the missing equation says that the resulting cocycle is a coboundary. The transport description passes between group representations and edge assignments by choosing paths as in §2. Using the opposite convention for composition reverses the order of the given string or the path multiplication convention, leaving the assertion of existence unchanged.

Send x_i to the elementary matrix with additional entry 1 at (i−1,i). The relator maps to the central line, so this gives a defining system. In fact **any** choices of the higher entries of these matrices with the indicated first superdiagonals give the same nonidentity value of the relator before taking the quotient. To see this filter matrices by the number of diagonals above the main diagonal. Commuting matrices starting in diagonals a and b gives its first possible term in diagonal a+b, the ordinary difference of the two products there, by expansion of the inverses. The left-nested bracket of the consecutive matrix units is the unit at (0,m). Thus the missing entry cannot be filled with any choice of lower primitives, also in characteristic two.

By §1 this yields, between Z₀,…,Z_m in the chosen sequence, a defined m-fold Massey product on **ordinary Ext¹** excluding zero in **ordinary Ext²**. Taking the disjoint union of these sequences gives a single countable semibrick of ARC witnesses over a single symmetric algebra over each field. All Ext between its members vanish in degrees ≥3. Nonzero higher operations of unbounded length are compatible with this bound, since all the input degrees equal one.
