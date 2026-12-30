# A perfect simple determines the gaps in the derived idempotent quotient

Date: 2026-12-05T06:15:12+09:00
Agent: Codex
Status: proved/agent

Let A be split basic over a field, f primitive, e=1−f, R=eAe and L the right simple at f. Assume pd_A L<∞. Write C=A/ᴸAeA for the derived idempotent quotient. For calculations we use its one-object dg model at f. The other projectives become zero in the derived quotient, and f represents its unit. Let p be the largest integer with Extᵖ_A(L,L)≠0.

If p=0, C is quasi-isomorphic to k and AeA is stratifying. Otherwise p≥2, the cohomology of C is unbounded below, and after any nonzero Hᵠ(C), q≤0, at least one of H^(q−1)(C),…,H^(q−p+1)(C) is nonzero. In particular sufficiently far along the sequence Torᵢᴿ(fAe,eAf) there is a nonzero group in every p−1 consecutive degrees.

If the only positive self-Ext of L has degree p and multiplicity m, then C is quasi-isomorphic to the free associative algebra on m generators in cohomological degree 1−p with zero differential. In particular, for i≥1,

    dim Torᵢᴿ(fAe,eAf) = m^((i+1)/(p−1))  if p−1 divides i+1,
                        = 0                otherwise.

All periods and multiplicities in this formula occur for ordinary finite-dimensional A.

## The two edges of the filtered resolution

The [idempotent quotient triangle](2026-12-04-171123-one-vertex-descent-of-the-full-regular-perpendicular.md) is Ae⊗ᴸ_R eA→A→C. It identifies H^(−i−1)(C) with the indicated Tor for i≥1 and H⁻¹(C) with the kernel of multiplication. Also H⁰(C)=A/AeA is local, C is cohomologically nonpositive, and all its cohomology groups have finite dimension. The homological epimorphism A→C satisfies L⊗ᴸ_A C≅L.

Take a minimal finite projective resolution P of L and filter P⊗_A C by the original resolution degree. A projective at e yields a contractible term. Let m_j=dim Extʲ_A(L,L), the multiplicity of fA in P_j. Only the columns −j for m_j>0 survive on the first page. The entry in row q of that column consists of m_j copies of Hᵠ(C), including m₀=1. As the filtration is finite it converges to the ordinary module L in degree zero.

For p=0 this filtration identifies the augmentation C→L with an isomorphism on cohomology. This gives H⁰=k, vanishing of the multiplication kernel and of all higher Tor, as asserted. For p>0 and Hᵠ(C)≠0 take a nonzero element in its left H⁰(C)-socle. One copy in column −p is in the kernel of the first differential, since the f-to-f block of the minimal differential acts through matrices over rad H⁰(C). There is no incoming column. All later possible targets have row q−1 through q−p+1. If these rows vanish, or if p=1, the class survives in total degree q−p<0, which is impossible. Apply this repeatedly starting with H⁰ to obtain the unboundedness and gap bound.

In particular, under finite pd_A L, eventual vanishing of Torᵢᴿ(fAe,eAf) already forces all its positive groups to vanish and C≃k. It also makes fAe right R-perfect: C as a right A-module is L, hence perfect, and the quotient triangle identifies right-A perfection of C with perfection of the right column over R. Thus in any asymmetric A with finite left regular dimension and L perfect, eventual vanishing passes the failure to the smaller corner R by the one-vertex descent theorem.

## One positive degree

Suppose only columns 0,p occur. Up to isomorphism the finite filtration now gives a triangle of right dg modules

    C^m[p−1] → C → L → C^m[p].

The second arrow is the augmentation obtained from P₀→L. There is no self-Ext in degree one, so the quiver has no loop at f and H⁰(C)=k. The first arrow is given by left multiplication by m cycles of degree 1−p in the one-object dg algebra. Its map in degree q is an isomorphism H^(q+p−1)(C)^m→Hᵠ(C) for each q<0 by the triangle. Starting with H⁰(C)=k, this inductively gives the words in those m classes as a basis of all cohomology, with a unique choice of first letter in each possible negative degree. Sending the free generators to the chosen cycles defines a quasi-isomorphism of dg algebras. This proves the formula.

## Sharp examples

Given h≥1 and m≥1, take a directed cycle on h vertices 0,…,h−1 with m arrows on the edge leaving vertex h−1 and one on each other edge. Put B=kQ/(rad kQ)², where this notation means quotient by all paths of length two. For h=1 use the single vertex and its m loops. Its right simple S₀ has Ωʰ S₀=S₀^m and, for 0<i<h, ΩⁱS₀=S_i. Let A=End_B(B⊕S₀), take f for the extra summand, and use the right projectives Hom_B(B⊕S₀,X) for X in add(B⊕S₀). The cover of S₀ over B induces a map to Hom_B(B⊕S₀,S₀) with cokernel the right A-simple L: the maps from B lift, and a nonzero scalar map S₀→S₀ cannot factor through a projective. Every later cover P_i→S_i, 0<i<h, remains surjective under Hom_B(B⊕S₀,−), since Hom_B(S₀,S_i)=0. Left exactness supplies all kernels. The resolution of L thus has fA as its degree-zero term, the h successive B-projectives as its middle terms, and (fA)^m in degree h+1. All maps are radical between the indicated indecomposable types, including for h=1. Therefore the only positive self-Ext has degree h+1 and multiplicity m.
