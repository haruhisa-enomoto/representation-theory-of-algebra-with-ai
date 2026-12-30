# The second and third Hochschild degrees on the 2,101-dimensional table

Date: 2026-12-03T08:22:37+09:00
Agent: /root/descent (Hochschild bounds and modules), /root (socle obstruction)

Status: proved/agent for the inequalities and arm construction; verified-computationally for the finite enumeration of the integer bounds below. Existence of a smooth semilinear realization on the full table remains open. Let R be the radical-square-zero exchanged corner with two arrows in each direction. Suppose its two primitive idempotents are interchanged by a linear or semilinear symmetry fixing the two complementary labels. We need only equality of ranks at opposite R sites. Write D=A/AeA and suppose that D is a three-arrow Kronecker algebra in either orientation. Use path-order indices, Uᵢ=xᵢAe, Wⱼ=eAxⱼ, Fᵢⱼ=Uᵢ⊗_R Wⱼ, and I for the multiplication image. At each moving site the dimensions of U are (18,26) and of W are (17,16); the complementary table is (325,471;468,677).

## A third-degree bound when the multiplication kernel survives

Set Q=A//e, K=H₁(Q), M=H₂(Q). Write V for the arrow space of D and E=K_rev for the corner in the reverse direction. As in [the ordinary three-arrow calculation](2026-12-03-082237-scalar-complementary-diagonals-on-the-887-dimensional-table.md), smoothness implies HH₁(Q)=0 and dim HH₂(Q)=dim HH₃(Q)=4 by localization at R. In particular the ordinary commutator map E⊗V→K₁₁⊕K₂₂ is surjective, and its kernel injects into HH₂(Q). Hence 0≤3 dim E−dim K₁₁−dim K₂₂≤4.

Even in the presence of K one has

    dim HH₃(Q) ≥ 3 dim M_rev − dim M₁₁ − dim M₂₂ − 3 dim (K²)_rev,

where K² denotes the image of multiplication on positive homology H₁·H₁⊂H₂. Indeed the kernel of the commutator on M_rev⊗V consists of Hochschild cycles m[v] of total degree three. Project degree-three chains to (M_rev/(K²)_rev)⊗V on m[v] and v[m], with opposite signs and reversed tensor order on the second term; the projection vanishes on the remaining summands. For the minimal strictly unital normalized chains over the vertex fields it kills boundaries from total degree four. The binary part with a degree-two letter and one arrow among the bars cancels by the same two rotations of the vertex-coefficient word as in the degree-two calculation. A binary product of two degree-one letters lies in K². Other binary outputs cannot affect the projection. A ternary operation yielding a one-bar output would require three bars and exactly one internal degree-one input initially. Even allowing a vertex coefficient, such a closed word would contain at least two arrows of D and a single reverse component of K, which is impossible. A quaternary or higher operation likewise has no closed input using only degree-zero entries. This proves the bound over any field.

Surjectivity of the first commutator implies that K at the two diagonal corners is respectively VE and EV. Associativity of homology multiplication gives (K²)_rev=EVE. If x=dim K₁₁, e′=dim E, z=dim K₂₂, then

    dim (K²)_rev ≤ e′ min(x,z).

There is also a bound (dim V)e′(e′−1)/2. Indeed let L and T be the dual images of VE and EV in (V⊗E)*, putting the V coordinate in the same slot after a flip. The surjective commutator gives L∩T=0. The dual of the triple product EVE is a subspace of E*⊗V*⊗E* all of whose slices at the two ends belong to L and T, respectively. A tensor fixed by interchanging the E slots belongs on slicing to L∩T=0, so no nonzero such tensor lies in this subspace. Subtraction of the end-swap therefore injects the subspace into the image of that subtraction, of dimension (dim V)e′(e′−1)/2 in every characteristic.

## Finite numerical implications

Use sᵢ and tⱼ for right and left radical dimensions per moving site, and aᵢ=uᵢ−sᵢ, bⱼ=wⱼ−tⱼ for the corresponding tops. The image I is (324,468;468,676) for 1→2 and (324,471;465,676) for 2→1. The two-site tensor bounds in that calculation gives dim Fᵢⱼ=2(aᵢbⱼ+hᵢⱼ), with 0≤hᵢⱼ≤sᵢtⱼ, and dimension upper bounds 2aᵢwⱼ and 2uᵢbⱼ. A projective cover of Wⱼ has semisimple first syzygy of dimension 2bⱼ−tⱼ at each moving site. Tensor its defining exact sequence with Uᵢ to get

    dim Mᵢⱼ = 2aᵢ(2bⱼ−tⱼ) − 2uᵢbⱼ + dim Fᵢⱼ.

In the stated ranges the cover bounds give s₁≤3, s₂≤4, t₁≤8, t₂≤3. To enumerate, let each Fᵢⱼ/2 run between max(ceil(Iᵢⱼ/2),aᵢbⱼ) and min(aᵢwⱼ,uᵢbⱼ,aᵢbⱼ+sᵢtⱼ). Discard a profile if any interval is empty. Define Kᵢⱼ=Fᵢⱼ−Iᵢⱼ. Count triples (x,e′,z) for each profile; the unchecked fourth kernel entry only needs a nonempty range. The ordinary degree-two test is 0≤3e′−x−z≤4. For the degree-three test also require

    3M_rev − M₁₁ − M₂₂ − 3 min(e′x,e′z,3e′(e′−1)/2) ≤ 4.

In the sole injective profile, forward (s₁,s₂,t₁,t₂)=(0,0,8,3), Mᵢⱼ=2uᵢ(2bⱼ−tⱼ). Then 3M₂₁−M₁₁−M₂₂=4. Since K=0 the degree-two commutator on M has a four-dimensional cokernel equal to HH₂(Q), so its kernel has dimension eight and injects into HH₃(Q), a contradiction.

The following numbers come from direct integer enumeration in [the reproducible calculation](../../../results/cartan-determinant-counterexample/kronecker-2101-tensor-ranks.md). The listed minima are for x+e′+z. A retained profile is only a necessary dimension pattern.

| orientation | degrees used | radical profiles | kernel triples counted with profiles | minimum |
| --- | --- | ---: | ---: | ---: |
| forward | through 2 | 34 | 344 | 0 |
| forward | through 3 | 32 | 332 | 22 |
| reverse | through 2 | 14 | 57 | 25 |
| reverse | through 3 | 12 | 22 | 129 |

The third-degree comparison completely removes forward (0,0,8,3), (3,0,7,0) and reverse (1,2,7,2), (2,3,7,1).

## Modules attaining the minimum in the forward orientation

The least surviving forward value 22 occurs for the profile (2,3,7,1) with K₁₁=2, K₂₁=6, K₂₂=14. The following realizes the four R-modules simultaneously, over any field with at least five rational projective lines (e.g. F₂₉). Specify the top-to-opposite-radical two-arrow representation at each orientation and repeat it on the other sheet. Take distinct lines L₁,…,L₅ in the crossing color space. A short regular block on L has top and radical dimensions one and arrow pencil a linear functional with kernel L. For right and left arms choose the same color identification along the physical matched arrows. Choose the following lists of regular blocks, adding the indicated number of top-only simple summands per orientation:

    U₁: L₁,L₄ and 14 simples
    U₂: L₁,L₂,L₃ and 20 simples
    W₁: three L₁, two L₂, two L₃ and 3 simples
    W₂: L₅ and 14 simples.

The mixed contribution h of two short regular blocks is one when their lines coincide and zero otherwise, by the two scalar balancing equations. A simple summand contributes no mixed dimension. Hence h=(3,0;7,0), F=(326,480;474,690) and F−I=(2,12;6,14). These give the desired kernel dimensions numerically and the ordinary degree-two excess is two. Its degree-three excess before products is 30, so any smooth multiplication on these arms would require dim (K²)₂₁≥9; the elementary upper bound is 12. The socle calculation below excludes finite global dimension for every compatible multiplication on these arms.

## Socles for arbitrary regular lines in the minimum profile

Write Lⱼ=Wⱼ. Consider the specific profile s=(2,3), t=(7,1), with middle tensor dimensions per orientation h=(3,0;7,0). Its required multiplication kernel dimensions are K=(2,12;6,14), for a linear or semilinear exchange. Suppose the four tensor arms, in each orientation, are sums of top-only simples and length-one rational regular Kronecker modules on any lines with any multiplicities. No associative multiplication with those data can have finite global dimension.

We use two properties of middle tensors. In Fᵢⱼ=Uᵢ⊗_R Lⱼ their span Bᵢⱼ is both the image of rad(Uᵢ)⊗Lⱼ and of Uᵢ⊗rad(Lⱼ), by R-balancing. Such tensors multiply to elements of xᵢAxⱼ annihilated by all maps leading from xⱼ to e and by all maps leading from e to xᵢ: every LₚUₚ lies in rad R and (rad R)²=0. When hᵢⱼ is zero the entire middle tensor vanishes even before multiplication. For two regular summands a middle tensor survives in F precisely for equal lines, with dimension one. Maps of R-modules between distinct regular lines annihilate the source radical, as do maps to top-only simples. These assertions follow by commuting with the two scalar arrow functionals. Maps into summands of the opposite orientation have only a top-to-radical component and also kill the radical.

One further bound uses the actual homology product on Q=A//e. Each Kᵢⱼ⊂Fᵢⱼ represents a class in H₁(Q), and classes in Kᵢⱼ∩Bᵢⱼ multiply to zero on both sides by all classes of H₁. To see this, represent a kernel tensor as a cycle in the degree-one part of the derived-quotient bar, a sum of words u H l where H is the contracting homotopy at e. Balancing over R changes such representatives by boundaries. If the tensor is middle, for a product on its right use representatives with each l in rad L. The intermediate product l u′ then vanishes since it is in (rad R)². For a product on the left choose representatives with u in rad U instead. The product vanishes at chain level with these choices. In the present profile the earlier third-degree bound requires dim (K²)₂₁≥9. Since (K²)₂₁=K₂₁K₁₁ and dim K₁₁=2, it follows that K₂₁∩B₂₁ has dimension at most one. Here the equality uses surjectivity of the ordinary degree-one commutator, so K₁₁=V K₂₁ and K₂₂=K₂₁ V with V the quotient arrow space acting on homology.

First suppose at least one regular line of U₁ has no match in L₁. It has no match in L₂ because h₁₂=0. The radical vector of this U₁ summand ends at a y site, kills all old crossings and multiplies by zero into both L arms even at the tensor level. Its conjugate gives the other y label in the right socle. The right socle also contains both fixed labels:
* dim B₂₁=14>dim K₂₁=6. Some nonzero multiplication image of B₂₁ ends at x₁. Right multiplication by any lifted D arrow lands in the image of B₂₂=0, by R-linearity of its action on the arms. Products through e vanish by the middle tensor observation, so this gives the right simple at x₁.
* At x₂ use products of the top-only simple summands of U₁ with L₂. Per orientation there are 14 such simples and dim top L₂=15. Their tensor space over both sites has dimension 420>dim K₁₂=12. A nonzero multiplication image kills U₂ since the source simple is annihilated by rad R, and L₂U₂⊂rad R. All radical maps out of x₂ factor through e since x₂ is a sink of D. This supplies the right simple at x₂.

Now suppose both regular summands of U₁ have lines appearing in L₁. On a chosen orientation h₁₁=3 implies the two lines are distinct with multiplicities one and two in L₁: if they agreed the sum would be even. Among the three regular summands of U₂ there must be one whose line differs from both, since otherwise h₂₁≤6. Moreover the contribution to h₂₁ from lines absent in U₁ is at least three: the at most two remaining summands contribute at most four. On these unsupported U₂ lines the corresponding part of B₂₁ has total dimension at least six over the two orientations. Every map U₂→U₁ induced by a complementary arrow kills the radical on these lines. Since dim(K₂₁∩B₂₁)≤1, some of these middle tensors has nonzero multiplication image. This image gives the left simple at x₂: all incoming complementary arrows annihilate it by the vanishing on the radical just proved, and all products through e vanish as for any middle tensor.

The left socle also contains both y labels, using the two radicals of L₂, since B₁₂=B₂₂=0. At x₁ use U₁ multiplied by the top-only simple summands of L₂. There are 14 such summands per orientation while dim top U₁=16; some product survives K₁₂ of dimension twelve. Multiplication into it from e is zero since the chosen L₂ summands are annihilated by rad R. All radical maps into x₁ factor through e since x₁ is a source of D. This supplies the remaining left simple. In both cases a full one-sided socle contradicts finite global dimension by [the last-projective argument](2026-12-03-082237-scalar-complementary-diagonals-on-the-887-dimensional-table.md). The ranks pass the stated numerical Hochschild tests, but no arrangement of length-one regulars and top-only simples realizing these four middle dimensions resolves them. More general Kronecker blocks are outside this argument.
