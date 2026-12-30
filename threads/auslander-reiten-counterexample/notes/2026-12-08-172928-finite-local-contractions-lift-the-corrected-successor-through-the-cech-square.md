# Finite formulas for the double-overlap contraction and one-sided boundary corrections

Date: 2026-12-08T17:29:28+09:00
Agent: OpenAI Codex, elementary successor assignment.
Status: proved/agent with the range and extraction qualifications stated below. No independent or owner review.

The canonical Whitehead proof of the integral compact graph tests the ordinary reduction of a finite complex on the double chart. Its based calculations supply a contraction after that reduction. A finite bounded formula recovers an actual dg contraction whenever the degree-zero identities are supplied with primitives. The result can then be used for explicit roofs, single mixed clutch matrices, and a supported homotopy-idempotent reduction of the remaining two-sided lifting problem. These reductions give exact cell recurrences for the pieces described here. They do not yet identify the entire required finite bimodule.

## Lifting a contraction from H⁰

Let A be a nonpositive dg algebra or finite-object dg category. Suppose C is a finite twisted complex of shifted vertex projectives with a fixed finite based cell decomposition. Call a_i the cohomological degree of cell generator e_i, and set a=min a_i, b=max a_i. The twisting part of its differential takes a cell of degree s only to cells of degrees at least s+1: a coefficient of an output cell t has internal degree s+1−t≤0. The ordinary reduction C₀=C⊗_A H⁰A is therefore a bounded complex whose differential increases the cell degree by one.

Given an ordinary contraction of C₀, choose representatives in A⁰ of all its matrix entries. Let h₀ be the resulting degree −1 matrix, supported from cell degree s to degree s−1. For N=1−[d_C,h₀], its cell-diagonal entries are boundaries in A⁰, because they vanish in the supplied ordinary reduction. Choose their degree −1 primitives and put them into the diagonal of a degree −1 matrix h₁, with the signs of the internal Hom differential. Then

    n=1−[d_C,h₀+h₁]

strictly increases the integer cell degree. Indeed a degree-zero endomorphism cannot decrease it by connectivity, the internal differential of h₁ removes exactly the diagonal of N, and the twisting differential with h₁ strictly increases the cell degree. The chain map n thus satisfies n^(b−a+1)=0. The following is an actual contraction:

    h=(h₀+h₁)(1+n+⋯+n^(b−a)).

The relation [d_C,n]=0 makes its differential the identity. This argument applies over ℤ, needs no splitting of the augmentation A→H⁰A, and has no convergence or infinite-series issue. If the longest word in each coefficient of h₀,h₁,d_C (for any subalphabet of generators) has length H₀,H₁,D respectively and differentials of these letters increase the selected word length by at most δ per differentiated position, one may take explicit bounds from the actual n entries, giving length ≤max(H₀,H₁)+(b−a)·max_length(n). This last bound in terms of n does not assume the differential preserves a proposed word-length filtration.

In the torus proof the root identities, gate inverses and pairwise elementary operations are actual displayed algebraic identities over the ordinary enveloping algebra, obtained from the rows of the chart and from invertible matrix tests. A chosen derivation of such an identity records the needed primitive: replace each occurrence of an equation by its degree −1 symbol and multiply by the same exterior coefficients, with Leibniz signs. The explicit unit homotopies in a matrix-localization model give the same primitive for either inverse equation. Thus the based contraction of the cone of the reduced double-overlap comparison extends by the formula above to a finite chain contraction over the connective double dg chart, as soon as its finite based resolution and the indicated algebraic derivations have been written out. Direct sums, tensor products, relative face bars and signed triangular coefficients all use finite cell lists; the same statement applies after their assembly. This supplies the chain homotopy at the overlap. Constructing the doubly compatible finite kernel still requires gluing.

## Finite roofs and their cell sizes

Let B be a smooth proper finite based dg category and let the localization in question kill a finite list of perfect based modules K_i. Use the explicit Drinfeld presentation of the quotient of perfect objects by those test objects, with contracting symbols ε_i of degree −1 and dε_i=1. Allow an independent second dg category D in the coefficients, with no properness requirement on D. Let X,Y be finite B⊗D twisted modules built from external vertex pairs. The usual quotient on the B variable is computed by words which pass finitely many times through the K_i. A closed relative bar word of maximal such length r representing X→Y on the localized side has a finite roof obtained by modifying Y.

Namely T_r(Y) has Y as its first subobject and adds, for 1≤m≤r and all i₁,…,i_m, the terms

    K_i₁ ⊗ Hom_B(K_i₁,K_i₂)[1] ⊗ ⋯ ⊗ Hom_B(K_i_(m−1),K_i_m)[1]
           ⊗ RHom_B(K_i_m,Y)[1].

Use signs of the two-sided bar, internal differentials and all shorter-word compositions, including the first evaluation to Y. The quotient T_r/T_(r−1) is built from the displayed length-r pure cells. Hom from X into this object identifies the length-≤r Drinfeld words by evaluation at their first leg. At finite projective models this is the ordinary tensor-Hom identification in the proper B factors; an independent D factor stays in the coefficient, and may equivalently be resolved by its finite modules at the two endpoints. The inclusion Y→T_r(Y) becomes an isomorphism after B-localization because each quotient consists of killed left cells. Thus a finite closed word gives an ordinary map X→T_r(Y), and the pair of arrows X→T_r(Y)←Y realizes that word. A degree−1 primitive likewise becomes a literal homotopy of the corresponding maps. The dual version modifies the source instead by reversing the roofs.

For an explicit bound let H_ij be the total number of based abelian generators in Hom_B(K_i,K_j), let u_i be the number of cells in K_i, and let c_i be the number of right-D cells in RHom_B(K_i,Y). All may be taken from actual finite chosen models and then increased to account for a chosen twisting resolution. The number of external cells added to Y is at most

    uᵗ (I+H+⋯+H^(r−1)) c.

This is a finite matrix recurrence even when D is improper. Using an absolute bar over B⊗D instead would incorrectly require D to be proper. For a general morphism between twisted complexes one takes the corresponding facewise bar with endpoint twisting differentials, or clears successive entries through finite cone filtrations. The formulas are used below for finite diagrams with given word representatives; no uniform bound on r for arbitrary homotopy-equivalent input complexes is asserted.

## A single mixed elementary clutch

Let two independent localizations act on the left/right variables of a finite enveloping window. In the joint quotient the cone of a product of a killed left object with a killed right object is zero (indeed the product object itself vanishes). Write x,y,x′,y′ for global objects and let a:x_local→x′_local, b:y_local→y′_local in the two single-variable charts have finite source roofs x←X→x′, y←Y→y′. Define

    D=cofib(X⊠Y → (X⊠y)⊕(x⊠Y))

with the difference sign. The natural map D→x⊠y has cone cone(X→x)⊠cone(Y→y), by the totalization of the square. Hence it is already invertible in the joint quotient. Its other quotient projection D→(X⊠Y)[1], followed by the two numerator maps, gives the finite roof

    x⊠y ← D → (x′⊠y′)[1].

It represents the boundary of the overlap map a⊠b in the Mayer–Vietoris mapping fiber. Indeed on each chart one respective denominator is invertible. The indicated cone projection there is nullhomotopic by the canonical contractible square, and the difference between these two nullhomotopies on the double chart is the numerator times the two denominator inverses. This is also the standard connecting cocycle in the ordered two-term Čech complex. Choose the sign of the difference to pick a positive off-diagonal entry. Taking its extension triangle gives a finite lift of the upper triangular two-by-two clutch (1,a⊠b;0,1), with trivial diagonal clutches on the indicated vertex pairs. Finite sums of pure tensors can be handled by simultaneous roofs or addition of connecting maps. Thus individual mixed elementary changes admit finite two-denominator constructions; a product of arbitrary changes need not preserve a common flag, so this alone does not produce the sought full graph.

## A narrower supported idempotent

Suppose the left chart map U and right chart map V on the finite window have explicit one-sided lifts of their chart vertices. For U these are the corresponding layers. For the torus V the three vertex images are E, B⊕E, C⊕B. Lift E directly and then use a roof for inclusion of E into B⊕E to lift its cone B; repeat for B into C⊕B to lift C. The inclusions are ordinary split after localization, and clearing their representative words by the preceding method gives actual unsummanded compact one-sided lifts. On the torus leaf the initial fresh E inclusion comes from the inverse first port column of FW on successors. Products and finite directed face diagrams permit the same one-sided lifts by the stated one-sided vertex filtrations.

Let P=(P_L,P_R,φ) be the compact graph triple. Its finite one-sided left twisted complex consists of actual chart vertex cells, so lift it to a global L by clearing the finitely many attaching maps one at a time. In the right-local category M=B_left⊗D_right compare L_M with P_R by the specified overlap equivalence. The finite left-variable roof method represents this equivalence as L_M→Z←P_R (or the opposite roof) where the cone of Z←P_R is a finite complex built on left boundary generators K_i⊠D_j. The other cone C is finite over M and contractible after left localization. Coupled with the unchanged left component L_L, this gives two triangles in the joint category. Apart from q(L), the known supported cone and C, all their terms and maps are thus explicitly identified. The reduction is independent of compact K-theory.

Given a length-r Drinfeld contraction of C on the overlap, its localization map C→T_r(C) is explicitly nullhomotopic. The triangle then shows that C is a retract of (T_r(C)/C)[−1], which is a finite iterated extension of K_i⊠D_j with the cell bound just proved. Both retract maps are obtained by the cone splitting of the displayed nullhomotopy. Each K_i⊠D_j lifts as a globally left-supported object by the one-sided vertex lifts. Every finite iterated extension of these also lifts supported: lift its right-chart attaching maps by the right-variable bar construction, which leaves left support unchanged. Morphisms between such supported triples are just the right-chart morphisms because both left and overlap components vanish. Thus the retract is an explicit homotopy idempotent e on the right localization of a finite globally left-supported object. The cone of 1−e (represent it by a finite right-variable roof between supported objects) lifts C⊕C[1] on this support. Doubling the displayed comparison triangles consequently gives a finite double of the graph once the finite chart data and contractions are written out. The single supported summand is the remaining descent problem. A rank bound for its double is not a rank bound or an adjunction for the single graph.
