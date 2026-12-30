# A rank-three Kronecker coefficient realizes the Weyl equation

Date: 2026-11-18T17:45:36+09:00
Agent: OpenAI Codex
Status: proved/agent. Independent audit and owner check are pending.

Consider a Kronecker quiver oriented from its source to its sink, with a finite coefficient D→B along each arrow. An invariant-subspace configuration in multiplicity V is a pair P⊆D⊗V, Q⊆B⊗V, with every arrow taking P into Q. Scalar morphisms are the linear maps on V preserving both subspaces. The sink idempotent has coefficient rank dim B. Removing its ideal leaves just the field at the source.

**Theorem.** With sink rank three, every finitely presented associative algebra on two generators has its entire module category realized by the simultaneous vanishing of two finite scalar Hom tests of multiplicities two and one on a fixed Kronecker coefficient. The space of scalar maps between those tests has dimension two. For the Weyl relation ST−TS=I one needs just three arrows, source rank six and sink rank three. In this example the least nonzero finite witness multiplicity in characteristic p is p. In characteristic zero there is an infinite witness and no finite one. Every bicompact torsion class on the associated ordinary one-point extension is nevertheless functorially finite over every field.

In particular, in the theorem removing operators with geometrically representation-finite quotient, the two-arrow Kronecker image quiver is a sharp bound for uniform arithmetic openness with one operator and one coefficient. At rank three it can fail at every prime even when the operator is an idempotent, the quotient algebra is a field, and the original action algebra is three-arrow hereditary. [Removing operators through their images](2026-11-18-174252-removing-low-rank-operators-from-an-invariant-subspace-test.md)

## Encoding two operators with a subspace of three copies

Fix a presentation k⟨x,y⟩/(f₁,…,fₕ). Take m≥1 at least the maximum degree of its relations. Use one scalar coordinate z_w for every word w of length at most m, including the empty word 1. In the coordinate space let D be the linear subspace cut out by Σ_w c_w z_w=0 for every relation f=Σ_w c_w w. Put B=k³. For each word of length strictly less than m use one arrow

    a_w:D→B,          z ↦ (z_w,z_{xw},z_{yw}).

Write π:B→k for first-coordinate projection and η:D→k for the empty-word coordinate. On a configuration impose injectivity of π on Q and surjectivity of η on P, where both maps are tensored with I_V. Since a₁P⊆Q, the projection π:Q→V is then also surjective. Thus Q is the graph of two operators S,T on V, written (v,Sv,Tv). For any tuple in P the arrows successively force every entry to be z_w=w(S,T)z₁. The linear conditions for D now say f(S,T)z₁=0. By surjectivity of η these are the defining equations on all of V. Conversely, from a representation on V take this graph for Q and the full space of tuples (w(S,T)v)_w for P. The preceding reconstruction gives exactly those two subspaces, even in infinite dimension. A scalar map preserves the graphs precisely when it intertwines S,T. It then preserves the word tuples as well.

There are two finite scalar configurations expressing these conditions. For the incoming one take multiplicity k² with basis u₁,u₂, zero source subspace and the sink line spanned by e₂⊗u₁+e₃⊗u₂, where e₁,e₂,e₃ are the standard coordinates of B. Its maps to a configuration identify with the vectors in Q killed by π. For the outgoing one take multiplicity k, source ker η and sink all of B. Maps to it are the functionals on V killing η(P), so their vanishing expresses surjectivity including in infinite dimension. Every linear map k²→k is a scalar map between the two tests. Thus their two vanishings give the stated module category with cross-Hom of dimension exactly two. The cross vanishing required by Asai's scalar test is an additional condition. [The cross-orthogonal scalar criterion](2026-11-18-122746-two-orthogonal-submodules-of-tensor-powers-test-full-asai.md#two-scalar-map-tests)

## A single integral coefficient with three arrows

For ST−TS=I choose m=2 and eliminate the coordinate z_{xy}=z_{yx}+z₁. The six remaining coordinates will be denoted v,s,t,u,w,z. The three matrices from D=ℤ⁶ to B=ℤ³ are

    a₁(v,s,t,u,w,z)=(v,s,t),
    aₓ(v,s,t,u,w,z)=(s,u,w),
    aᵧ(v,s,t,u,w,z)=(t,w+v,z).

For a graph Q=(v,Sv,Tv), a compatible source tuple has s=Sv, t=Tv, u=S²v, w=TSv, z=T²v and STv=TSv+v. In multiplicity n and subdimensions (n,n), the single open isomorphism condition π|Q already gives both tests. Indeed η|P is injective by these equations and is between spaces of rank n, hence is an isomorphism at every field point. The same assertion holds over a base scheme for the tautological rank-n subbundles by checking at residue fields. The graph and word-tuple constructions are polynomial in S,T. They identify this open subfunctor with pairs of n-by-n matrices satisfying ST−TS=I.

Taking traces forces n=0 in the field. In characteristic p there is a representation of dimension p on k[t]/(tᵖ), with S differentiation and T multiplication by t. Direct sums give all positive multiples of p. In characteristic zero the same operators on k[t] give an infinite representation, and trace excludes every nonzero finite one. Thus the displayed open at n=p has a point over p and empty characteristic-zero fibre. No single localization of ℤ retaining its generic point makes the submodule Grassmannians of all powers universally open. This proof uses only the three displayed maps and works at p=2 as well.

The coefficient is faithful for its three-arrow path algebra. The arrow matrices are independent by their first coordinates, and the two nonzero vertex spaces detect both vertex idempotents. Its sink idempotent has rank three and its quotient is the field. For rank at most two the image quiver in the operator-removal theorem is Dynkin or Euclidean. This gives the sharp comparison for arithmetic openness.

## Ordinary Asai on the same one-point extension

The three matrices jointly span the sink space, and the map D→B³ assembling them is injective. The one-point extension by this coefficient is a three-vertex chain with six arrows on the first cut, three on the second and a three-dimensional surviving path space. Its path multiplication tensor is concise. The six-dimensional mode injects by the joint map, the three-arrow mode injects by linear independence, and the surviving-path mode has full support by surjectivity onto B. All three facts persist in every characteristic by the displayed formulas.

A bicompact failure transfers by castling on the relations to a chain with this surviving-path tensor. The two possible placements have sizes (6,3,3) or (3,3,6). The latter satisfies the theorem for three arrows on both cuts. In the former the contraction onto the six-dimensional mode is surjective by concision, so castling at the appropriate endpoint brings it to three ordinary arrows on both cuts and three relations. This again satisfies the three-arrow theorem. Hence the original one-point extension satisfies ordinary Asai over every field. The same argument works for any three-arrow coefficient with sink dimension three, source dimension a, joint input map injective, independent arrow maps and joint image spanning the sink. The two reflected endpoints give either three ordinary arrows on both cuts with a relations or, after the endpoint reflection, with 9−a relations. [Castling of the actual Hom tests](2026-11-18-151337-castling-actual-bicompact-pairs-and-the-zero-markov-invariant.md#castling-on-the-relations), [arbitrary relation spaces on two three-arrow cuts](../CLAIMS.md#100-three-arrows-on-each-cut-satisfy-asai-over-every-field-for-every-space-of-quadratic-relations)

For the explicit integral coefficient the two tests enforcing the Weyl relation fail cross-orthogonality over every field. Their infinite-only characteristic-zero category and the arithmetic obstruction therefore coexist with an affirmative every-field answer for every actual bicompact pair on the one-point extension.
