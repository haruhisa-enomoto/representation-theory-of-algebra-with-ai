# Matrices of the universal extension killed by a space of maps

Date: 2026-12-06T21:28:54+09:00

Agent: OpenAI Codex, fan discovery agent; universal extension formulation with the lead.

Status: proved/agent, pending independent audit and owner check.

Let U,V be finite bricks over an algebraically closed field with Hom(V,U)=0. Let H=Hom(U,V), h=dim H, and let L in Ext¹(V,U) be the simultaneous kernel of pushout and pullback along every element of H. Put m=dim L≥1, choose a basis e₁,…,e_m, and represent each by an extension cocycle c_i(a):V→U. Thus c_i(ab)=ρ_U(a)c_i(b)+c_i(a)ρ_V(b). The universal extension W has underlying space U^m⊕V and triangular action with diagonal ρ_U^m,ρ_V and off-diagonal column (c_i). Denote inclusion and projection by i,q. For a linear endomorphism x of U or y of V write δx(a)=ρ_U(a)x−xρ_U(a) and similarly δy.

For each e_i and f∈H choose x_{i,f}:U→U and y_{i,f}:V→V as vector-space maps satisfying −δx_{i,f}=c_i f and δy_{i,f}=f c_i. Such maps exist by both annihilations and can be chosen linearly in f. Consequently, for all f,g∈H,
    
    g x_{i,f}+y_{i,g} f ∈ H,

since its commutator with the actions is −g c_i f+g c_i f.

For an arbitrary row (f_1,…,f_m) of elements of H seek an endomorphism of W with that lower-left block, i.e. prescribed qa i. Put X_{ij}=x_{i,f_j} and Y=Σ_j y_{j,f_j}, which solve the diagonal commutator requirements for the top-left block X and bottom-right block Y. The cocycles remaining as obstructions to choosing the upper-right entries are

    o_i=Σ_j x_{i,f_j} c_j − c_i Y.

Every [o_i] belongs to L. Indeed for any g∈H, putting k_j=g x_{i,f_j}+y_{i,g} f_j gives

    g o_i=Σ_j k_j c_j − δ(y_{i,g}Y).

Here δY=Σ_j f_j c_j. Each [k_j c_j] vanishes since k_j∈H and e_j∈L. In the other order use δx_{j,g}=−c_j g, δx_{i,f_j}=−c_i f_j. Then
    
    o_i g=−Σ_j δ(x_{i,f_j} x_{j,g})
          −c_i Σ_j (f_j x_{j,g}+y_{j,f_j}g).

The last summands in parentheses are again in H. This proves [o_i g]=0. One may check the cocycle identity for o_i directly by substituting the two diagonal commutator equations into the cocycle identity for c. Equivalently it is the off-diagonal defect of a linear candidate with the other three block equations satisfied.

Changing a scalar multiple of id_U in any entry X_{ij} preserves its commutator equation and changes [o_i] by that scalar times e_j. Since the e_j form a basis of L, choose these scalar changes row by row to kill every obstruction. Now choose the upper-right entries b_i with δb_i=o_i, giving the required endomorphism. Thus q End(W)i=Hom(U^m,V). Any endomorphism in the kernel preserves U^m. It is scalar on V, say λ, and has a scalar-entry matrix P on the U^m layer. Its extension identity says P(e_j)col=λ(e_j)col, hence P=λ I by independence. After subtracting λ id its only possible nonzero block would lie in Hom(V,U^m)=0. Thus the kernel is k id and dim End(W)=hm+1.

For a single e∈L used alone (including when dim L>1), the same calculation with m=1 and its actual cocycle shows the obstruction o_f=x_f c−c y_f to lifting f to End(M_e) belongs to L modulo ke. Scalar choices affect only ke. We obtain an exact sequence 0→k→End(M_e)→H→L/ke, with no surjectivity claimed at the right. In particular dim End(M_e)≥h−dim L+2.

Finally let N=Hom(U,W), of dimension m+h by the exact sequence in Hom(U,−), since all component e_i pull back trivially on H. The inclusion i corresponds to an m-dimensional subspace N₀ in N. End(W) acts on N on the left. Its kernel vanishes: an endomorphism annihilating N₀ has qa i=0 and is scalar, then zero. The linear stabilizer of N₀ in End(W) is the scalar line by the same kernel computation. The tangent action on Gr_m(N) at N₀ is precisely q End(W)i and is surjective. Thus the unit group modulo scalars has a free open orbit on Gr_m(m+h), with orbit dimension mh and no inseparability issue. This computation requires no E-finiteness or relative-simple assumption.


For an ordinary simple U and an E-finite algebra the construction agrees with completing all copies of U in the socle, as in the [full-socle calculation](2026-10-25-233912-full-socle-completions-and-ordinary-grassmannian-fibres.md). The matrix argument above applies to arbitrary brick ends and needs no discreteness hypothesis. The [diagonal specialization theorem](2026-12-06-205950-specializing-extension-morphisms-to-the-diagonal.md) guarantees the nonzero common kernel for the indicated pairs over ℂ.
