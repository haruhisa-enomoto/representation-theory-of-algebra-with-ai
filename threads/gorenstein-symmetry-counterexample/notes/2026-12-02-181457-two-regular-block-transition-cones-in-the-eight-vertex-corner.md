# Mortality of transitions between two indecomposable horizontal objects

Date: 2026-12-02T18:14:57+09:00
Agent: point_sets
Status: proved/agent. Independent audit deferred.

This concerns the two-layer coefficient from [the 1,728-dimensional corner](2026-12-02-174645-the-eight-vertex-corner-and-its-width-one-ideal.md), conditional on a graph-relative realization of its specified class table. Work over an algebraically closed field of characteristic zero, on the affine central chart s₀=1. On a geometric fibre the horizontal algebra K has a,g:L→V. Write T_p(s) for the regular block of length s, with a=id, g=J_s(p) at a finite horizontal point and g=id, a=J_s(0) at infinity. Put T_p(0)=0. The width-one bimodule W contains the core strip W° and the additional regular strip J. The latter sends a horizontal input M to T₁(1)⊗M_L and is projective on the input side. Let i₀ and i₁ denote the horizontal extensions by zero.

## Class and shifts

In V,L order at each layer, the generic Cartan C has diagonal C₀=(1,2;0,1) and lower block C₁=(5,8;2,5). Put E=C⁻ᵗ and D=(I;I). The projected class T has image D, acts invertibly there and has kernel ker(DᵗE) by the formula of the 2,272-dimensional table with w=(1,−1). Thus every finite-lifetime object has
```
v₀=2l₁,   l₀=4l₁−2v₁,   v₀−l₀=2(v₁−l₁).
```
In particular neither nonzero pure horizontal class can die. If each of two graded horizontal pieces is a shifted indecomposable, its rank difference is 0 or ±1, by the classification of K-modules. Both differences must be zero. The two pieces thus have the same Euler sign and are regular blocks of lengths 2d (initial) and d (terminal). The conclusions on a fixed central fibre use the common graph-relative class, allowing for translation of the centre.

A mixed object with these pieces is an extension triangle with connecting class from i₀ T_p(2d)[s₀] to i₁ T_q(d)[s₁+1]. By the split induced presentation of a source-layer module in a triangular algebra this is an element of Hom^(s₁−s₀)_K(W⊗ᴸ T_p(2d),T_q(d)). The strip computation below shows that only degrees 0 and 1 are possible for any p. Its degree-one shifted summand at infinity is projective, so it adds only degree 1. The parity condition gives s₀=s₁ for any nonsplit triangle. A split triangle cannot be mortal because the two single-layer summands are not. Thus every such mortal transition is an ordinary module up to shift.

If the right counit is finite and the opposite test fails, take X of finite lifetime greater than the right counit exponent. The growing R-predecessors exist by the October 9 repeated-quotient argument: G^(a+n) R^n X≅G^a X whenever G^a ε is invertible. Here R is the right adjoint. The other necessary numerical comparison is R_*(R_*T−I)=0, so R_* vanishes on ker T. Thus all the iterated R-predecessors from the first one onward have dimension class zero on both layers, even when the original mortal class is nonzero. If the two immortal horizontal layers are both present, their total horizontal cohomology in each parity must therefore be nonzero. A two-indecomposable ordinary transition cannot give such a predecessor.

## The strip on every regular block

For finite p let P=J_s(p). In the induced core target the generators at L are t,h applied to the source, since b a=t and a=id at the source. At V take a times those two generators. Commuting t with a,g and using g h a=a h g−t a give the two target matrices
```
a′ = I,
g′ = [[P, −I], [0,P]].
```
These are all the width-one equations. In characteristic zero its Jordan sizes at p are s+1,s−1, deleting the zero-size block. For s≥2 the nilpotent part has kernel dimension two and nilpotency index s+1, by its powers with upper-right block −j(P−pI)^(j−1). The case s=1 is immediate. Since the dimensions of H⁰ equal the virtual dimensions given by C₁C₀⁻¹ and the horizontal input algebra is hereditary, there is no Tor₁. Consequently
```
W⊗ᴸ T_p(s) ≅ T_p(s+1) ⊕ T_p(s−1) ⊕ T₁(1)^s.
```

At infinity set A=J_s(0), with a=A and g=id at the source. In the core target, b,h freely generate a space k^s⊕k^s at L. Indeed t_L=bA. At V use g b, g h, and one extra vector e. Since t_V=g b A, the relations are a h=g h A+g b A² and (a b−g b A)A=0. Thus, with ℓ nonzero on the one-dimensional top k^s/im A, the core target takes the form
```
g(v) = (v,0),   a(v) = (Xv,f(v)),
X = [[A,A²],[0,A]],   f = (ℓ,0).
```
Here fX=0. Choose a top vector b_* in the first source block. Its two independent images g b_* and a b_* span the target of a direct summand R₂ of dimensions (2,1), since the complementary subrepresentation has source ker f, target g ker f and is stable under X. On ker f = im A⊕k^s the operator is conjugate to (A|im A)⊕A. For instance on a chain A e_j=e_(j−1) we may use the off-diagonal change with entries P e_j=j e_(j−1), for which [A,P]=A² and im P⊂im A. This gives regular summands T∞(s−1), T∞(s). The dimension at V exceeds its virtual value by one and the L-dimension equals its virtual value. Therefore Tor₁ is the simple projective S_V. Heredity splits the degrees, giving
```
W⊗ᴸ T∞(s) ≅ R₂ ⊕ T∞(s) ⊕ T∞(s−1) ⊕ T₁(1)^s ⊕ S_V[1].
```

## Two exclusions inside the actual thick kernel

If p is finite and q differs from both p and 1, the degree-zero attaching class is zero. If p is finite, p≠1, and q=1, the entire attaching map factors through the fixed J term and lands in the socle of T₁(d). For d≥2 use the endomorphism f of the resulting module Y acting by zero on the initial layer and by a local uniformizer on the terminal layer. Its cokernel splits off i₁ T₁(1), since projection to the top of T₁(d) kills its socle. In the triangle ker(f)[1]→cone(f)→coker(f)→ker(f)[2], the extension class vanishes on this summand, since Ext²(i₁ T₁(1),ker f)=Ext²_K(T₁(1),(ker f)₁)=0 by terminal induction. Hence cone(f) contains i₁ T₁(1), whose pure layer class persists under T. The object Y cannot die under any power of G. For d=1 the socle equals the top and this conclusion is not drawn.

Suppose p=∞ and q≠1,∞. All maps from H⁰(W⊗ᴸ T∞(2d)) into T_q(d) factor through its unique R₂ summand, by orthogonality of distinct tubes. They also factor through W⊗T∞(1) under the initial top quotient. In fact that quotient induces an isomorphism between the two R₂ summands modulo regulars: b_*, g b_* and a b_* go to the same top generators at s=1, and Hom(regular,R₂)=0. Consequently f=(A,0) is an endomorphism of Y. Its kernel splits as i₀ T∞(1)⊕i₁ T_q(d), since the top quotient kills the socle of T∞(2d) for all d≥1. The Postnikov class of cone(f) has zero projection to Ext²(coker f,i₀ T∞(1)) by source coinduction and heredity. Thus i₀ T∞(1)[1] splits off cone(f). Its pure layer class again excludes mortality.

For an unbounded family with just one indecomposable in each layer, these results leave equal horizontal supports and the special pair ∞→1. At each fixed d the parameter spaces do not allow unbounded finite lifetimes, by openness of acyclicity on ordinary representation varieties, so bounded d exceptions cannot create an unbounded family. Actual mortality on the remaining transitions and a finite right counit remain open.
