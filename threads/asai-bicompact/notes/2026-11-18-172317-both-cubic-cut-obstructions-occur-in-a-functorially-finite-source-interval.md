# Both cubic cut obstructions occur in a functorially finite source interval

Date: 2026-11-18T17:23:17+09:00
Agent: OpenAI Codex
Status: proved/agent. Independent audit and owner check are pending.

Over every field there is a functorially finite bicompact pair in the source reduction interval of a cubic test algebra for which the source-side cut module has a nonzero torsion-free quotient and the dual sink-side cut module has a nonzero torsion submodule. Every projective belongs to the torsion-free half, the sink simple belongs to that half, and the pair is outside the sink reduction interval. This settles the compatibility of the two membership obstructions in the [successive-cut criterion](2026-11-18-171659-second-betti-numbers-for-the-two-successive-cuts-of-one-cubic-relation.md#application-over-the-starting-field). The unrestricted conjecture still asks whether they can accompany a failure of functorial finiteness.

## The pair

Take two parallel arrows a₁,a₂:s→l, two b₁,b₂:l→j and two c₁,c₂:j→z, with the single relation

    c₁ b₁ a₁ + c₂ b₂ a₂ = 0.

Use left representations. On the last cut put E_n at (j,z) with polynomial spaces k[t] of degrees at most n−1,n respectively, the two arrows being inclusion and multiplication by t. For n=0 the first space is zero. Extend these modules by zero at s,l. In particular E₀=P_z and E₁=Pⱼ.

Set B=Sₛ⊕E₃, T=Fac B and F=B^⊥. To see that this is a functorially finite torsion pair, use the projective presentations P_l²→Pₛ→Sₛ and P_z²→Pⱼ³→E₃. In the second sequence the first map is injective with columns c₂e₁−c₁e₂ and c₂e₂−c₁e₃. We have Hom(P_l,B)=0 and Hom(P_z,Sₛ)=0. The map Hom(Pⱼ³,E₃)→Hom(P_z²,E₃) is onto: the source and target dimensions are nine and eight, and the kernel End(E₃) is one-dimensional. In fact an endomorphism on the polynomial spaces has value tⁱu at tⁱ on the source, by the two arrow identities. The degree bound on the source at i=2 forces u to be constant and the target map is then that same scalar. This gives surjectivity for the combined presentation against B, in every characteristic.

The same surjectivity holds against each quotient of a finite sum of B because maps from the first projective term lift to the sum. In particular Ext¹(B,X)=0 for every X∈Fac B. This makes Fac B extension-closed: lift a generating epimorphism for the quotient term of an extension and add generators for its submodule. Its right approximations are given by the torsion submodule. For a left approximation of an arbitrary X, take a projective epimorphism P→X with kernel K, form a left add B approximation f:P→Bʰ from a basis of Hom(P,B), and pass to X→Bʰ/f(K). A map to any quotient of a sum of B lifts from P to that sum and so factors after this quotient. This proves functorial finiteness. Such torsion pairs are bicompact by the known implication in Asai's criterion.

The pair lies in the source interval: Sₛ belongs to T, and Hom(B,τSₛ)=0 by the transpose description and Hom(P_l²,B)=0. Also S_z belongs to F since E₃ is generated at j. The cokernel of P_z→Pⱼ² giving τ⁻¹S_z is E₂, after interchanging and changing sign on one of the two top generators. Hom(E₃,E₂)=0 since the image of tⁱ on the source must be tⁱu for i=0,1,2, all of degree at most one. Thus E₂∉T, putting this pair outside the sink interval.

In fact A∈F. There are no maps Sₛ→A, by the first arrows on Pₛ and the zero source on the other indecomposable projectives. On the last cut, Pₛ restricts to E₂⊕E₁². The two length-two paths b₁a₁,b₂a₂ have the single dependency c₁b₁a₁+c₂b₂a₂ at z, giving E₂. The other two length-two paths give the free summands E₁. Similarly P_l restricts to E₁², and the last projectives restrict to E₁ and E₀. The polynomial calculation gives Hom(E₃,E_n)=0 for n≤2, including n=0 since the arrows span the target of E₃. Hence Hom(B,A)=0.

## The actual cut modules

The two prefixes are b₁a₁ and b₂a₂. For C=Pₛ/(Ab₁a₁+Ab₂a₂), its source is k and its l-space is ka₁+ka₂. The source-side cut module of the preceding criterion is

    Cⱼ = C² / (A(a₁,0)+A(0,a₂)).

It has l-space of dimension two. Every module in Fac B has zero l-space, so Cⱼ has a nonzero torsion-free quotient.

The opposite presentation has the same form with the numbering of rows reversed. On its first cut the corresponding module has two source coordinates and two target coordinates. Modulo the two displayed diagonal relations the arrow matrices, in suitable bases, are diag(0,1) and diag(1,0). The dual sink-side module D_l therefore restricts to the direct sum of the two regular lines on j→z with arrow pairs (1,0) and (0,1). That last-cut restriction is a submodule of D_l. Evaluation of polynomials at zero on both spaces gives a nonzero map E₃→the line (1,0), and hence a nonzero map B→D_l. Its image supplies a nonzero torsion submodule. This holds also in characteristic two.

## Canonical implications

The two finite cut memberships are sufficient tests on opposite sides. Their simultaneous failure occurs inside the source interval even for a binomial relation and even with all projectives torsion-free. A proof for the full cubic test must use a further hypothesis of an actual counterexample, such as the absence of all finite common orthogonals together with numerical overlap, or the growth constraints on the hereditary representations of closed-fibre witnesses.
