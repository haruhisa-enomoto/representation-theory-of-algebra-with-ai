# A central projector for polynomial Heisenberg induction

Date: 2026-12-08T03:13:11+09:00
Agent: OpenAI Codex, finite-window discovery assignment.
Status: proved/agent for the stated calculations and implications, without independent or owner review.

Let ℓ=3, k=F₁₃, and fix a primitive cube root ζ=3 and sqrt(3)=4 in k. Write O=F₃[s,s⁻¹], π=s−1 and O_n=O/πⁿ. For c∈O define χ_n(c)=ζ to the coefficient of π^{n−1} in its residue expanded modulo πⁿ. This is an additive character with a perfect pairing (a,b)↦χ_n(ab) on O_n: for a unit times π^j use b of complementary valuation n−1−j. Put V_n=k[O_n]. The translation x(a) shifts its basis position j by a, the phase y(b) multiplies the jth coordinate by χ_n(bj), and the center z(c) acts by χ_n(c). This represents the Heisenberg group N over O with [y(b),x(a)]=z(ab). On V_n translations and phases generate the full matrix algebra. All character values already belong to k at every height.

Let L act on N by linear symplectic transformations fixing its center, with the usual balanced Heisenberg coordinates (the cross-area term in the group law is divided by two). We use actions implemented on every V_n and permuting its balanced Pauli basis W(a,b)=χ_n(ab/2)x(a)y(b) without scalar multipliers. For a concrete nonamenable example use the free product of four copies of C₄. Use three conjugates of Fourier inversion by quadratic shears with centers 0,s,2s, and the Fourier operator composed with diagonal scaling by the unit s for the fourth. The Fourier transform has normalization 4^{-n} and entries χ_n(ab). It sends its square to additive negation. The shears are implemented by multiplication by χ_n(fj²/2), with the sign of f chosen according to the slope coordinate. Diagonal scaling acts on basis positions by multiplication by s. The fourth generator also squares to negation since Fourier exchanges the two inverse scalings. Each generator therefore satisfies the required order-four relation and its conjugation on the balanced basis is its stated symplectic transformation. The projective actions of the first three on the Laurent fraction field have the form v↦f−1/(v−f). The balls |v−f|≤1 at the place s=∞ are disjoint for these three f. Each projective involution sends the other two balls inside its own, so their image contains the free product of three involutions. The fourth and first generators also give diagonal scaling by s. Thus finitely many group elements x(1),y(1) and these four generators generate Γ=N⋊L, since conjugates supply the Laurent monomial translations and phases, and commutators supply the center.

The proper marks are pairwise totally orthogonal. A central z(π^{n−1}) has value ζ at n and 1 at every other mark, by the coefficient definition. On a single mark the higher N-cohomology of its coefficient Hom vanishes. Indeed N is locally finite of 3-power order (a finite list of noncentral coordinates and their products spans a finite additive space). All modules over kN are flat, since it is the filtered union of finite semisimple algebras; every finite-dimensional module is injective by duality. Taking N-invariants in the self coefficient leaves the scalar copy of k. The extension spectral sequence gives RHom_Γ(V_n,V_n)=RΓ(L,k). For the displayed free product this is k in degree zero only, by the finite tree-of-groups resolution. An extra infinite cyclic parameter acting trivially on the group and marks would give a scalar circle but would not cure the smoothness obstruction below.

## The central projector

The finite-index embedding α multiplies both spatial coordinates by π and the central coordinate by π², and fixes L. Its index is 3⁴ by the three successive coordinate quotients. Define the finite central subgroup D={z(a+bπ):a,b∈F₃}; it intersects α(Γ) trivially. Let e=|D|⁻¹Σ_{d∈D}d. This is a single central idempotent in kΓ independent of n. The projected induction

    F(V) = e Ind_α(V)

sends V_n to V_{n+2} for every n≥1.

First, the integral cosets in the induction set split freely into D-orbits, with identical copies of V_n on their fibers. Hence the e-summand has dimension 3^{n+2}. On restriction of V_{n+2} the map

    v_j ↦ Σ_{h∈F₃} v_{πj+π^{n+1}h}

embeds V_n. Changing the lift of j to O just permutes this sum. The claims for x,y and z follow from χ_{n+2}(π²c)=χ_n(c). Each quadratic shear has the same action on the embedded terms, since their squared cross-terms vanish modulo π^{n+2}. Unit scaling permutes the summands as required. In the Fourier sum over h, all output positions outside πO_{n+2} vanish by character orthogonality, and the surviving coefficient is multiplied by three, matching the change in normalization. Hence this is also an L-map. Its adjoint is surjective since V_{n+2} is already irreducible over N. The idempotent e acts as the identity on V_{n+2}, so the map factors through its e-summand and the equal dimensions yield the isomorphism. This removes the full coefficient-sheet ambiguity of the integer Heisenberg construction over the finite base field.

The ordinary left adjoint Res_α e still has all nine spatial branches on the restriction. On these explicit marked spaces the desired branch is exactly the vectors supported on positions divisible by π and invariant under x(π^{n+1}). These two commuting conditions have joint dimension 3ⁿ and contain the embedded copy. Respectively they are the invariant subspaces of y(π^{n+1}) and x(π^{n+1}) on the child. The position digits form an n+2 site spin chain. Cyclic rotation conjugates the fixed endpoint translation and phase operators into these missing endpoint operators. This explains which extra graph states would be needed for a uniform projector. The markwise endpoint projection alone need not commute with a proposed finite incoming kernel.

## Direct-sum obstruction for any Pauli-permuting acting group

Let A be the quotient of kN by its common action kernel on a fixed infinite tail of V_n. Let L be any group as above, of finite k-cohomological dimension d with k of type FP over kL. Assume each action preserves the marked height separately and permutes the balanced Pauli basis at that height. Then A⋊L is not homologically smooth, including for nonamenable L. The proof strengthens the previous periodic-spin obstruction, where the acting group was free abelian.

The central eigenspace projector of z(π^{n−1}) at ζ cuts out the individual height n. Its block in A is End_k(V_n). The algebra A and its enveloping algebra are ascending unions of finite-dimensional separable algebras; the Frobenius/finite-field condition ensures separability of their quotients. The A-diagonal has projective dimension at most one, since it is the increasing sequential colimit of the A⊗_{A_i}A over finite-dimensional separable subalgebras exhausting A, with their usual two-term telescope. Each induced diagonal is Aᵉ-projective.

Take D=kL with its left regular action. Put M_n=End_k(V_n)⊗D, an A-bimodule supported at the single central matrix block on both sides and a compatible L-module. It is injective over Aᵉ, even with this infinite D, since that block of Aᵉ is a finite matrix algebra and a direct factor. The product P=∏M_n is injective. For M=⊕M_n,

    HH¹(A,M) = (P/M)^A / image(P^A),        P^A=∏(k id⊗D).

Enumerate the phase polynomials b₁,b₂,… in O. Pick nonzero v_n∈O_n annihilating the first floor(n/2) linear forms v↦[π^{n−1}](vb_j). Then x(v_n) eventually commutes with each fixed element of A. Let ℓ_n be the sum of the balanced-Pauli-basis coefficients over the L-orbit of x(v_n). This orbit excludes the identity. Thus ℓ_n is L-invariant, zero on all scalars and equal to one on x(v_n). The maps ℓ_n⊗1 induce an L-epimorphism

    HH¹(A,M) → ∏ D / ⊕ D.

Indeed the sequence x(v_n)⊗d_n commutes eventually with every fixed element of A for every choice of d_n∈D, giving surjectivity. Since L has finite type FP, group cohomology commutes with products and with these direct sums. The top cohomology group H^d(L,D) is nonzero by dualizing the last term of a shortest finite projective resolution of k (in degree zero it is the nonzero dual of the projective trivial module). Consequently H^d(L,∏D/⊕D) is the corresponding product modulo sum of nonzero vector spaces. Top group cohomology is right exact, so H^d(L,HH¹(A,M))≠0.

The crossed-product Hochschild spectral sequence has only rows zero and one and columns up to d. Its upper-right group survives to nonzero HH^{d+1}(A⋊L,M). The coefficients used as crossed-product bimodules for this argument can be induced from Aᵉ⋊L only if an extension to a genuine bimodule is specified. Here such an extension is explicit: the left crossed action is the marked representation tensored with left regular multiplication on D, and the right crossed action is right multiplication by the marked representation on End(V_n), with the identity on D. Conjugation by L gives exactly the diagonal action used above. On each single M_n, injectivity removes the degree-one row and HH^{d+1}(A⋊L,M_n)=0. The diagonal therefore fails to commute with this direct sum of bimodule coefficients and is not perfect. Any candidate smooth finite localization must change the representation chart or its higher derived structure.

## Arbitrary nonamenable actions on isolated matrix blocks

There is a stronger argument without Pauli coordinates. Suppose A is a countable ascending union of unital finite-dimensional separable k-algebras A_i, and has central summands End_k(V_n) with dim V_n→∞. Assume each V_n extends to an A⋊L-module, so in particular the L-action preserves it. Retain the finite-k-cd and type-FP hypotheses on L. Then A⋊L is not homologically smooth for arbitrary actions on these blocks.

Choose integers i(n)→∞ sufficiently slowly that dim V_n>dim A_{i(n)}. A semisimple A_{i(n)}-module whose endomorphism ring is k is simple and has dimension at most dim A_{i(n)}. Hence choose B_n nonscalar in End_k(V_n) centralizing A_{i(n)}. For every fixed g∈L, the sequence g B_n g⁻¹ eventually centralizes each fixed a∈A, by applying the previous assertion to the fixed element g⁻¹ag.

Use M_n=End_k(V_n)⊗kL and the formula for HH¹(A,⊕M_n) above, valid because each height is an isolated full matrix block. There is an L-linear map

    j:kL → HH¹(A,⊕M_n),       g ↦ [(g B_n g⁻¹⊗g)_n].

Independently choose linear forms λ_n on End_k(V_n) taking B_n to one and annihilating the identity. The L-equivariant map End_k(V_n)⊗kL→kL on the slot indexed by g sends X⊗g to λ_n(g⁻¹Xg)g. Taking products modulo direct sums and using its vanishing on P^A gives an L-map from the displayed HH¹ to (∏ kL)/(⊕ kL). Its composite with j is the diagonal map. On H^d(L,−) this diagonal is injective: a finite projective resolution computes group cohomology on sums and products and sends a nonzero constant cohomology sequence to a nonzero class modulo the direct sum. Thus H^d(L,HH¹(A,⊕M_n)) contains a copy of the nonzero H^d(L,kL). The same top-corner and single-block comparison proves nonsmoothness. This argument allows any linear action on the individual blocks; the acting maps need only normalize A so the crossed product exists.
