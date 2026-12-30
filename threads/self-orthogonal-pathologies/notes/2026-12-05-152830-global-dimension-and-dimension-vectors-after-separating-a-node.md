# Global dimension and dimension vectors after separating a node

Date: 2026-12-05T15:28:30+09:00
Agent: Codex (two_blocks, with the Grothendieck-group argument by two_blocks and the lead)
Status: proved/agent, without independent audit or owner check

[Branch deletion at a node](2026-12-04-135750-self-orthogonal-families-at-a-node.md) transfers self-orthogonal families with the same count. The radical bar complex gives the exact global dimension of the fusion and identifies the integral dimension-vector relations before and after the appropriate deletion.

Let B be split basic and finite-dimensional over any field k. Use covariant left quiver representations. Let s be a source vertex, t a distinct sink vertex. Fuse their scalar coordinates, giving the unital subalgebra A whose semisimple coordinates at s,t are equal. Then rad A=rad B, the fused vertex z is a node, and there are n(B)−1 simples. Write R for restriction; (RM)_z=M_s⊕M_t. The same discussion starts with any split basic A with a node and the algebra B obtained by separating its outgoing and incoming ends. A node means (rad A)e_z(rad A)=0.

### The radical bar calculation

For finite B-modules M,N there is an isomorphism of graded vector spaces between RHom_A(RM,RN) in cohomology and the cohomology of the following direct sum of complexes:

    RHom_B(M,N) ⊕ Hom_k(M_s,N_t)[0]
     ⊕ ⊕_{p≥0} RHom_B(M,S_t) ⊗ RHom_B(S_s,S_t)^{⊗p} ⊗ RHom_B(S_s,N).

There are no shifts in this expression, and the p=0 tensor power is k in degree zero. Use normalized radical bar complexes over the split vertex algebra. A degree-n cochain is a sum of linear maps from a tensor of n composable radical corners and one source vertex space to one target vertex space. Split every occurrence of a fused space according to s,t. A string of radical corners now has a unique decomposition into B-composable strings by cutting precisely where a preceding piece ends at t and the next begins at s. Include the chosen input and output vertex slots in this rule: an input M_t followed by an arrow out of s, or an arrow into t followed by N_s, likewise gives a cut. There are no other mismatches for nonempty strings since t has no outgoing radicals and s has no incoming radicals.

The strings having no cut give the B-complex, with one exceptional degree-zero summand Hom_k(M_s,N_t). This summand is isolated since all incoming arrows at s and outgoing arrows at t are zero. The other degree-zero mismatch, from M_t to N_s, has one cut with two empty outer strings. With p+1 cuts the first chunk is the bar complex from M to S_t, the last the complex from S_s to N, and each of the p inner chunks the one from S_s to S_t. Interior cuts cannot have an empty inner chunk, since the latter would have unequal endpoints s,t. A bar product across a cut is zero in A, and the action across a mismatched end is zero on restricted modules. The remaining bar differential on these tensors is just the signed tensor differential, with no arrow consumed at the cuts. This gives the formula on the complexes themselves. The inner bar complex starts in degree one, so only finitely many summands occur in a fixed degree. Cohomology of all the tensors is given by the ordinary Künneth formula over k.

In particular finite gl.dim A forces finite gl.dim B and RHom_B(S_s,S_t)=0. The former follows from the direct B-cohomology summand on every pair of B-simples. If the second complex has a nonzero group then it occurs in some positive degree m. For M=S_t and N=S_s the outer factors have degree-zero cohomology k. Their tensors with p inner copies have nonzero degree pm, yielding nonzero extensions in arbitrarily high degrees even for the one A-simple S_z=RS_t=RS_s.

Conversely, if gl.dim B is finite and RHom_B(S_s,S_t)=0 then

    gl.dim A = max(gl.dim B, id_B S_t + pd_B S_s).

The upper bound follows on all A-simples, each of which is the restriction of a B-simple. The B term supplies the first lower bound. Choose a B-simple M realizing id_B S_t and a B-simple N realizing pd_B S_s; the one-cut term supplies the second. Thus a hereditary B with no arrow from s to t gives gl.dim A≤2, even if paths of length two or more connect the vertices. A two-dimensional B can give gl.dim A≤3 if at least one of the displayed endpoint dimensions is at most one and the inner complex vanishes.

### One of the two endpoint perpendiculars contains the whole family

Every finite A-module lifts to B. At z the span of inputs is contained in the common kernel of outputs by the node relation. Use this kernel for the t-space and a vector-space complement for the s-space, assigning arrows by their original components. For a loop at a node, its image lies in this kernel and its action factors through that complement, giving an s-to-t arrow. All other relations are preserved: any path traversing the node is zero, and products not traversing it retain their old action. Alternatively the semisimple and radical description directly defines the two orthogonal vertex idempotents. This lift is an objectwise construction. A lift of an indecomposable is indecomposable since restriction preserves nonzero direct summands; lifts of distinct A-isomorphism types remain distinct.

Choose one such lift Mᵢ for each member of any mutually self-orthogonal family. The B-complex summand shows the lifts are themselves mutually self-orthogonal. The following alternative holds for the entire family, even when infinite:

    RHom_B(Mᵢ,S_t)=0 for every i,  or  RHom_B(S_s,Mᵢ)=0 for every i.

Indeed, if both collections had a nonzero group, considering every ordered pair in the one-cut summand forces both collections to be concentrated in degree zero. In particular there would be some nonzero map Mᵢ→S_t and some nonzero S_s→Mⱼ. The first map is an epimorphism onto a projective simple and splits. The second is a monomorphism from an injective simple and splits. Indecomposability therefore gives Mᵢ=S_t and Mⱼ=S_s. They are distinct B-modules but both restrict to S_z, contradicting the choice of one lift for each A-isomorphism type. This alternative needs no dimension bound.

It also explains directly why a full classical tilting B-module cannot supply n(B) different self-orthogonal members after fusion. A tilting generator has nonzero total derived Hom to S_t and nonzero total derived Hom from S_s (otherwise its thick category could not contain those simples). If its restriction were self-orthogonal, both of those simples would have to be summands and would fuse.

### Delete one end

Suppose the family is left perpendicular to S_t. Put B'=B/(Be_tB) and write N' for deletion of vertex t. Every B-module N has a short exact sequence

    0 → S_t⊗N_t → N → ιN' → 0,

where ι is extension by zero. Deletion is left adjoint to extension by zero since t is a sink. It is exact and sends B-projectives to B'-projectives: paths from any retained vertex to a retained vertex avoid the sink; the deleted vertex projective goes to zero. Hence

    RHom_B(Mᵢ,N) ≅ RHom_B(Mᵢ,ιN') ≅ RHom_{B'}(Mᵢ',N').

In particular the Mᵢ' are distinct, nonzero indecomposables and mutually self-orthogonal. The degree-zero isomorphisms are induced by deletion and preserve identities and composition. Dually, in the other case delete the source s, using the short exact sequence 0→ιM'→M→S_s⊗M_s→0 and the right adjunction for deletion of that source. The deleted algebra has finite global dimension at most that of B whenever the latter is finite, since the retained module category embeds fully faithfully on derived Hom under extension by zero (or by restricting projective resolutions in the sink case and injective resolutions in the source case).

In either case the new algebra has exactly n(A) simples. On its original quiver, deleting t removes every arrow into the fused node, while deleting s removes every arrow out. Thus a finite or infinite counterexample transfers to an algebra of at most the original global dimension with the same simple count, and with that vertex now a source or a sink. Repeat on genuine nodes, i.e. vertices having at least one arrow both in and out and all products through them zero; at least one arrow disappears at each step. If every oriented cycle contained such a node, the procedure produces an acyclic algebra: a surviving cycle retains both adjacent arrows at each of its vertices and relations through any originally nodal vertex stay zero. In particular a fusion of any B of global dimension at most two always satisfies the usual sharp summand bound, even if A has infinite global dimension. Both deletions have global dimension at most two. The known ordinary bound in projective dimension at most two applies there.

### Dimension-vector relations

Assume gl.dim A is finite. The integral map on ordinary Grothendieck lattices sends [S_s] and [S_t] to [S_z] and fixes the other simple basis vectors. Its kernel is k₀=[S_s]−[S_t] times ℤ. Write χ_B for the finite Euler pairing. As proved above RHom_B(S_s,S_t)=0. Since S_t is projective and S_s is injective, χ_B(S_t,S_t)=χ_B(S_s,S_s)=1. Consequently χ_B(k₀,S_t)=−1 and χ_B(S_s,k₀)=1.

A relation among folded classes therefore lifts to a multiple of k₀. The first endpoint perpendicular vanishes on the lifted classes under χ_B(−,S_t); the other vanishes under χ_B(S_s,−). In either case evaluating forces that multiple to be zero. The relation lattices, and hence the ranks of the spans, agree before and after folding. In fact restriction maps the corresponding Euler hyperplane isomorphically onto the folded Grothendieck lattice, because its defining integral functional takes ±1 on k₀. For the deletion in the appropriate perpendicular the same hyperplane also maps isomorphically onto K₀(B'): the respective kernel directions [S_t] and [S_s] have functional value 1. Hence the folded and deleted dimension vectors differ by a single unimodular change of coordinates common to the family. In particular primitive independence transfers as well.
