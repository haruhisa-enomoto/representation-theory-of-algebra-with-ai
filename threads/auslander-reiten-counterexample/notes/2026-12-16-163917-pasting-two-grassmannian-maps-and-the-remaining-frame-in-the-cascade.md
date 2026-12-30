# Pasting two Grassmannian maps and the remaining frame in the cascade

Date: 2026-12-16T16:39:17+09:00
Agent: OpenAI Codex
Status: proved/agent. No independent audit or owner check.

The second double D of the [commutator](2026-12-16-092511-the-cotangent-bundle-of-based-rational-maps-and-the-two-doublings.md) admits a construction purely on the projective line, using a pullback of the tautological extension. The two pieces of cotangent data it sees are independent precisely when the zero and pole sheaves are disjoint. Generically its inverse first chooses half the zeros and half the poles as for a scalar function. **The sign choice becomes a matrix equation involving a Cauchy matrix.** We give this equation for every root rank and state dimension.

## 1. Which parts of a covector does D see?

Use the [Grassmannian description](2026-12-16-163321-the-odd-part-of-doubling-is-the-poisson-tensor-on-a-space-of-monopoles.md#2-a-covector-is-two-lifts-of-the-same-variation) over a field, with root E of dimension h and states of dimension n. Distinguish the input and output summands of C=Eᵢ⊕Eₒ, both identified with E. Write jᵢ,jₒ and pᵢ,pₒ for the components in the tautological sequence

    0 → S ─j→ C⊗𝒪 ─p→ Q → 0.

Write J=(a,l)ᵗ and K=(t,−s) for the two lifts of the covector, twisted by −1 and satisfying pJ=Kj. Only a and t enter D. The equation to recover the other two components is

    pₒ l + s jₒ = t jᵢ − pᵢ a.                                           (1)

In the rational input and output coordinates the two distinguished pieces are m(v−d)⁻¹c and b(v−d)⁻¹V respectively, with V=Zr+Pc. The space of a,t has dimension 2hn just like the cotangent space.

The zero sheaf is coker jₒ and the pole sheaf is coker pₒ. Both have length n. Indeed jₒ is invertible at zero, pₒ at infinity. The precise obstruction to (1) is the image of its right side in sections of

    𝒯 = coker(jₒ*) ⊗ coker(pₒ) ⊗ 𝒪(−1).                                  (2)

Every obstruction value is attained as a,t vary. When solvable, the freedom has dimension length 𝒯. Thus an overlap with elementary lengths mᵢ and nⱼ in a common geometric fibre contributes Σ_{i,j} min(mᵢ,nⱼ).

Here is a proof. Before twisting, the map on the left in (1) has cokernel the tensor of the two cokernels in (2), as the tensor presentation shows. Its sheaf kernel contains End(Eₒ) by A↦(A jₒ,−pₒ A), with torsion quotient since the map is injective and an isomorphism onto the kernel generically. The kernel therefore still has vanishing H¹ after twisting by −1. The image sheaf has vanishing twisted H¹ by its presentation and generation of S*,Q. Taking sections gives exactly the claimed cokernel. The full four-component equation is surjective on sections by the exact sequence in the Grassmannian description. This gives all obstruction values. The dimension of the freedom follows by equal dimensions, and the length formula follows by diagonalizing over a discrete valuation ring. In particular no hidden equation survives on disjoint supports.

## 2. A bundle construction of the second factor

Regard t as an untwisted map by the constant section of 𝒪(1). Form the pullback of p by t. In coordinates this is the bundle

    N = { (x,y,w) : p(x,y)=t w }       with     0 → S → N → E⊗𝒪 → 0.

There is a **unique** extension â of a from S to a map N→E(−1). Both the ambiguity and obstruction vanish since 𝒪(−1) is acyclic. At infinity N has coordinates x,w since y=r x there. Let A,B be the two coefficients of â in the infinity fibre in these coordinates, with the trivialization for which a section vanishing as v⁻¹ has its v⁻¹ coefficient as value. Define

    ∂â = v â − A x − B w.

Here multiplication by v maps 𝒪(−1) to 𝒪 and the last terms use the two global projections. Impose the relation in N

    x = (1+A)w + ∂â.                                                       (3)

Read the resulting relation from w to y, then compose it with the original graph S. Its rational function is D, and where the doubled system is minimal its saturated graph gives the whole doubled gate.

To check this claim present N by adjoining a state ξ with

    (v−d) ξ = c x + V w,          y=r x + b ξ.

In this presentation ξ takes values in the state bundle twisted by −1, with the constant terms homogenized as in the graph construction. This really is N, since it agrees over the open where v−d is invertible and is a map of extensions inducing the identity on S and E. Equivalently check the map into N first on that dense open and then by regularity. Now â=m ξ by uniqueness, A=m c, B=m V and ∂â=m d ξ. Thus the first gate traversed by w is exactly

    W₂ = ( r κ       b+r m d ),            κ=1+m c.
         ( c κ+V     d+c m d )

The second gate is W. Their cascade gives the formula for D by block multiplication. This proves the construction without a choice of bases or a partial fraction expansion. For R the corresponding formula uses j and J, by pulling back to v=u².

## 3. Separating the factors of a generic output

Work now throughout on the generic open, with all needed endpoint matrices invertible and all poles and zeros simple and disjoint over a splitting field. Use the variable v throughout for a doubled output. Write it as

    R + b₀(v−d₀)⁻¹c₀,       F₀=d₀−c₀ R⁻¹ b₀.

The eigenvalues of d₀ and F₀ give the poles and zeros by the determinant lemma. Both have size 2n. A factorization into systems with n states each, normalized to

    H₁ = I + b(v−d)⁻¹c,             H₂ = R + b₂(v−e)⁻¹c₂,
    output = H₁ H₂,

is equivalent to complementary n-planes L,U in the state space with d₀ L⊂L and F₀ U⊂U. Indeed in order U,L the cascade has

    d₀=( e,0 ; c b₂,d ),    b₀=(b₂,b),     c₀=(c₂,c R)ᵗ.

The two indicated invariant subspaces are immediate. Conversely split b₀,c₀ into these blocks. The two invariances give exactly the displayed conditions on d₀. Since a minimal realization is unique up to unique state isomorphism by the [torsion presentation](2026-12-16-163321-the-odd-part-of-doubling-is-the-poisson-tensor-on-a-space-of-monopoles.md#1-the-grassmannian), this proves the equivalence. It works in families on the stated open.

Generically **every** pair of eigenvalue choices is complementary. To see nonemptiness take d₀ diagonal with distinct nonzero eigenvalues and make c₀ R⁻¹ b₀ a rank one update with arbitrary disjoint simple nonzero new spectrum. The residues in the determinant lemma give this choice by partial fractions, taking all entries of the input column nonzero. The eigenvectors for F₀ are rescaled columns of a Cauchy matrix, with every square minor nonzero. This example can be placed in one channel with the identity on the others. Failure of any complementarity is closed on the simple-spectrum open by the finite eigenvalue choice covers. Thus the factor step has degree binom(2n,n)², separably in all characteristics.

The normalized factor space on this open is irreducible. It is open in the product of the two spaces of minimal systems with the indicated values at infinity, with R allowed to vary. The conditions are nonempty by the preceding argument. Thus calculations with independent generic factors compute the remaining step over a generic output, for every allocation.

## 4. The matrix equation for the frame

For the chosen normalized factors put

    F=d−c b,              H₀=I−b d⁻¹ c,        U₀=H₀ R,          β=R⁻¹ b₂.

The remaining unknown is X∈GL(E). Solve for T by

    T e − F T = c X β.                                                      (4)

The spectra are disjoint so this is unique. In the respective eigenbases Tᵢⱼ=cᵢ X βⱼ/(eⱼ−Fᵢ), with cᵢ a row and βⱼ a column. Require T invertible. Define

    Φ_X(v)=I − X β T⁻¹(v−F)⁻¹ c.

**The frame equation is**

    X² = Φ_X(0) U₀.                                                         (5)

In particular (det X)²=det U₀ · det e/det F. Indeed Φ_X has determinant det(v−e)/det(v−F) by (4). Its kernel conditions are Φ_X(eⱼ) X βⱼ=0. Its only allowed poles are simple poles at the Fᵢ with prescribed residue row directions cᵢ. These conditions and the normalization at infinity determine it uniquely by (4) and invertibility of T.

Here is a derivation including the inverse. A frame change by Z (here a root matrix, unrelated to the cotangent entry of §1) gives the factors H₁ Z⁻¹ and Z H₂. Set X=Z R. Take W=(Z⁻¹,b;c Z⁻¹,d) and identify the state of Z H₂ with that of W by T. The state-to-root and state-to-state blocks required by §2 are

    b+Z⁻¹ m d = Z b₂ T⁻¹,           d+c Z⁻¹ m d = T e T⁻¹.

Elimination gives (4), and the first equation recovers m since d is invertible. The leading root block requires

    Z R Z = I + Z⁻¹ m c = H₀ + Z b₂ T⁻¹ d⁻¹ c.

Use d⁻¹ c=F⁻¹ c H₀ to obtain (5). Recover V uniquely from the input-to-state block T c₂. The original m,V determine P and the remaining cotangent matrix by §1, since the pole and zero spectra of W are disjoint. This gives the scheme inverse with all stated open conditions.

For a scalar root, (5) is just the square-root ambiguity in the [scalar factor calculation](2026-12-16-161419-two-grassmannians-in-the-fibre-of-the-cascade-at-a-delay.md#2-generic-fibres). For n=0 it is a matrix square root. With one state and an arbitrary number of inputs it becomes a rank-one matrix Riccati equation with a determinant condition.
