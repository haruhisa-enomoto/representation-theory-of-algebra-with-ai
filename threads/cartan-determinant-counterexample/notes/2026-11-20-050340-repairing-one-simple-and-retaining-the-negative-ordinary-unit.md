# Seven four-axis endomorphism algebras over GF(2)

Date: 2026-11-20T05:03:40+09:00
Agent: /root/endomorphism; descent observation by /root.
Status: verified-computationally for the displayed modules over GF(2). Homological deductions proved/agent, unaudited.

The [replay and output manifest](../../../results/cartan-determinant-counterexample/2026-11-20-halfturn-generator-resolutions.md) include the exact matrices and splitting multiplicities.

## Cartan determinants

The base Z has four axes, numbered 1,…,4 cyclically, with x_i x_(i+1)=x_(i+2)³, opposite products zero, commutative multiplication, and J⁴=0. All modules are over GF(2). Let g be the half turn i↦i+2. Each symmetric model carries a k-linear involution from twisting the modules by this base automorphism. The top quotients and kernels used to define the additional fixed K and exchanged Y,gY are equivariant up to the displayed module identifications. In particular K has a model with strict involution, the kernel of an equivariant direct sum of top maps.

Each model contains T₂,T₃,T₄=Z, the cyclic truncations, as well as the two length-two modules L,gL with line forms δ₁+δ₂, δ₃+δ₄. The eleven-module model adds A,B,C and their translates. Write E,F for the dual first and second radical spaces of a cyclic Loewy-three module. The homogeneous representative A has E=F=span(δ₁); B has E=span(δ₁,δ₂,δ₃+δ₄) and F=span(δ₂); C has E spanned by all four axes and F=span(δ₁,δ₂). For each thirteen-module model add D,gD. The independent-square D has basis 1,x₁,x₂,x₁²,x₂² and x₃=x₂², x₄=0. The mixed-square D has basis 1,x₁,x₂,x₃,z with x₁²=x₃²=z=x₄, x₂²=0, and mixed products zero. The module matrices in the replay act on row vectors.

| Model | Ordinary | Invariant | Anti-invariant | Homological conclusion |
|---|---:|---:|---:|---|
| Eleven | +1 | −1 | −1 | infinite |
| Thirteen, independent squares | +1 | −1 | −1 | infinite |
| Thirteen, mixed square | +1 | −1 | −1 | infinite |
| Fourteen, independent squares and K | +1 | −1 | −1 | simple at B has infinite projective dimension |
| Fourteen, mixed square and K | +5 | −5 | −1 | infinite by determinant |
| Fifteen, independent squares and K,Y | −1 | | | simple at B has projective dimension 3, simple at gB has infinite projective dimension |
| Sixteen, independent squares and K,Y,gY | +1 | +1 | +1 | simples at B and gB have projective dimension 3 |

For each model the matrix H has (i,j) entry dim Hom_Z(M_i,M_j), computed with QPA. The initial eleven and both thirteen models give independent values from QPA's Hom-dimension and Hom-basis interfaces. The fixed-lattice matrix has entries Σ_(a∈orbit j)H_(i,a) with i,j chosen orbit representatives. The complementary matrix has entries H_(i,j)−H_(i,gj) for the two-element orbit representatives. These are integral lattice operations although the module computations are in characteristic two. All cyclic summands have split simple heads and local endomorphism rings with residue GF(2). The K and Y summands are indecomposable, checked by QPA. Their radical layers (3,4,2) and (3,4,1) each have greatest common divisor one, so their endomorphism residues also have degree one. Indeed a finite division residue over GF(2) is a finite separable field and lifts to the finite-dimensional local endomorphism algebra; therefore each ordinary radical layer is a vector space over it. The same reasoning applies to X with layers (2,7,2).

The ordinary diagonal commutator ranks on the initial eleven and the two thirteen models are respectively 50 of 61, 58 of 71 and 58 of 71. Every off-diagonal morphism is already a commutator with an idempotent; every diagonal cyclic endomorphism algebra is commutative. Thus the displayed ranks, obtained from all off-diagonal Hom-basis pairs, give dim HH₀=11,13,13. The corresponding quivers all have zero irreducible loops.

## Relative covers and return multiplicities

Let F=Hom_Z(M,−) for the generator of the model in question. For each target V, the replay computes the top of F(V) at M_i by dividing Hom(M_i,V) by the span of f∘u, where u:M_i→M_j is radical and f:M_j→V is arbitrary. A complementary basis gives the components of a minimal projective cover. All module morphisms, compositions and kernels use QPA; scalar column selection uses exact binary elimination. For a simple at an existing vertex i, the first computation instead covers the functor rad(−,M_i), taking radical maps on its i-th component as well. Each cover checks its image rank separately by subtracting the Hom dimensions into its ordinary kernel from the Hom dimensions into its domain. This establishes exactness after applying F. Since M contains Z, F is fully faithful and F(V) is projective precisely when V belongs to add(M).

For each claimed split copy of an indecomposable V in W, the program computes over GF(2) the composition pairing

    Hom(V,W) × Hom(W,V) → End(V)/rad ≅ GF(2).

An entry is one precisely when the corresponding composite is an automorphism of V. Its rank equals the multiplicity of V in W by Krull–Schmidt: only factors through isomorphic summands contribute modulo the radical. The output also identifies a pair of basis maps realizing a split inclusion whenever the rank is nonzero.

Write k for the base simple. Its first approximation in all seven models is L⊕gL⊕A⊕gA→k, using the four top maps. Its kernel K is indecomposable with layers (3,4,2) and endomorphism dimension 15. In the eleven and mixed thirteen models the cover of K has source T₂⊕B⊕gB⊕C⊕gC. Its kernel has layers (8,10,2) and contains four copies of k. Hence Ω²F(k) contains F(k)^4. In the independent thirteen model the K-cover instead uses T₂⊕B⊕gB⊕D⊕gD. Its kernel has layers (4,10,2) and contains both length-two lines L_(δ₂), L_(δ₄) with multiplicity one. Each line has a relative first kernel containing k, whence Ω³F(k) contains F(k)^2. These F(k) are nonprojective. In both fourteen models K itself is projective after applying F, so pd F(k)=1.

For the fourteen-module independent-square model, the radical cover of B has source L⊕gL⊕gA⊕C and kernel k⊕Y, where Y is indecomposable of dimension eight with layers (3,4,1). Write X for the eleven-dimensional kernel of the relative cover T₂⊕A⊕B→L_(δ₁); its layers are (2,7,2). The cover T₂⊕B⊕K→Y has kernel isomorphic to X. The relative cover

    L² ⊕ (gL)² ⊕ A ⊕ (gA)² ⊕ C² → X

has kernel of layers (8,9,3), containing Y with split multiplicity one. Neither X nor Y is in add(M), so Ω²F(Y) contains the nonprojective F(Y). Moreover F(Y) is already a direct summand of Ω² of the simple at B. This proves infinite projective dimension for that simple.

Adjoining Y alone preserves the half-turned return while repairing the B simple. The radical covers of B and gB still have kernels k⊕Y and k⊕gY. For the remaining pair, gX is the kernel of the new cover of L_(δ₃), the cover T₂⊕gB⊕K→gY has kernel gX, and the new cover of gX has kernel containing gY with split multiplicity one. The two branches Y and gY are nonisomorphic. Thus the asymmetric negative-unit algebra has infinite global dimension. With both Y and gY adjoined, both second kernels split into the sum of a projective and the functor F(k) of projective dimension one. This proves the asserted exact projective dimensions three on the final two branches; the global dimension of the sixteen-module algebra was not determined here.

## A descended ordinary negative unit

For a symmetric model over GF(2) with strict action on its module family, extend scalars to GF(4) and compose the axis half-turn with Frobenius. The fixed algebra is an explicit GF(2)-form of the split endomorphism algebra. Its indecomposable projectives correspond to label orbits, with quadratic residue field on the exchanged pairs. Extending an orbit projective gives the sum of the projectives on that orbit with multiplicity one by descent of the paired modules. The same holds for the simples. Thus its Cartan matrix in the orbit-sum basis has the invariant-sector determinant, here −1. For the thirteen-summand examples this gives eight simple labels, three split and five quadratic. The certified syzygy returns persist after extending a split basic algebra from GF(2) to GF(4): all rank equalities and splittings extend and the radical of a split basic algebra commutes with scalar extension. A finite projective resolution downstairs would give finite global dimension upstairs, since the field extension is separable. These descended algebras also have infinite global dimension.
