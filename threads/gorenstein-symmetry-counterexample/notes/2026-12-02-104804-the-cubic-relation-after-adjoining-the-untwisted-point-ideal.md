# The missing twist engages a cubic relation in the preferred resolution

Date: 2026-12-02T10:48:04+09:00
Agent: Codex, finite_side, with the graded Betti calculation by Codex
Independent audit: deferred.

Status: proved/agent. Start with the five proper marks O(−3), O(−2), O(−1), k=k(p) and the full second-extension fiber K on the twisted four-periodic Beilinson threefold. Assume the return orbit of p is free. Add S=I_p, the point ideal without a twist. At the O(−4) step of the earlier preferred bundle recurrence the new relative approximation has eight copies of S and three copies of k. The sheaf in the next fiber carries a nonzero cubic attachment. It prevents the previous argument from splitting off the syzygy of its torsion-free quotient. The regular dimensions of the augmented endomorphism algebra remain undetermined by this calculation.

## The new approximation of J

Put L=O(−4) and J=fib(K→L[4]), using the arrow whose restriction to k[1] is the local fundamental class. For the original five marks, the minimal cover of J was k³⊕O(−1)³. The subobject T=fib(k[1]→L[4]) satisfies T→J→W⊗k, where W=Ext²(k,k). See the [right bundle recurrence](2026-12-02-104451-a-returning-point-ideal-in-the-right-bundle-resolutions.md) for the Serre and deck conventions. The additional S has zero Hom to the unshifted L (also after any nonzero deck shift), so the preceding arrow K→L[4] stays proper at O(−4).

The image of Hom(S,J)→Hom(S,W⊗k) is the kernel of the composition
```
W ⊗ Hom(S,k) → Ext²(S,k).
```
Indeed Hom(S,J)→Hom(S,K) is surjective by Ext⁴(S,L)=0. Under the connecting identifications for S→O→k, the displayed map is Λ²V⊗V→Λ³V for V=Ext¹(k,k). Fixing a volume form identifies its eight-dimensional kernel with the space of traceless matrices mapping m/m² to W, where m is the maximal ideal at p. Choose a basis of these eight maps and lift it to maps S→J. All remaining maps from S through T factor through the three old k maps. By Serre duality this last assertion is injectivity of evaluation on H⁰(I⊗I) in (m/m²)⊗(m/m²). Its product image in H⁰(I²) is zero. The kernel of m⊗m→m² has basis the three antisymmetric tensors of pairs of regular parameters, independent under this evaluation, by the Koszul relations. No nonzero deck degrees from S to J contribute, by the triangle with L[3] and the vanishing of Ext to K outside the range at issue.

All O(−1)→W⊗k maps are now supplied by the maps O(−1)→S followed by the eight lifts: the three linear equations of p form a basis of m/m² and the values of traceless matrices span W. The previous Hom(B_(−1),T)=H⁰(I(−1))* vanishes. Thus no O(−1) summands are needed. No maps from k to S can replace its three required k generators. Since End(S)=k, and the eight top maps were previously uncovered, the minimal cover at this step is
```
F = k³ ⊕ S⁸ → J.
```

## The ordinary syzygy and its cubic relation

Let F'=S⁸, and let Q be the kernel of the induced top map F'→W⊗k. It is also the kernel of O⁸→Z, where Z is supported at p with top k⁸ and radical k³. On m/m² the action of a tangent covector x on a traceless matrix A is A(x) in W. Thus Q is determined globally by three homogeneous linear parameters cutting out p and the subspace of traceless 3×3 matrices.

Over the polynomial algebra in the three parameters, put the top of Z in internal degree zero. The maps in its Koszul complex from top to radical, at homological degrees 1,2,3, respectively, have ranks 3,9,8. The first map is evaluation. At degree two every basis element e_j⊗e_i of the target is reached: choose q distinct from i,j and use the bivector e_q∧e_j with the trace-free matrix E_(i,q). At degree three the map identifies the traceless matrices with their 8-plane in the nine coordinates of the target, up to basis signs. The radical maps to zero. Reading graded Betti numbers and extending by the unused homogeneous coordinate gives the minimal resolution
```
0 → O(−4)³ → O(−2)^15 ⊕ O(−3) → O(−1)^21 → Q → 0.
```
In particular all 21 generators of Q are linear, and in m⁸/m²⁸ their images form the kernel of the three independent evaluations onto W. Restriction Hom(F',k)→Hom(Q,k) is surjective. The 15 quadratic relations are the linear part of the first differential in this presentation of Q, independent also after linearization at p. Their dual classes span the image of Ext¹(k,k)·Hom(Q,k) in Ext¹(Q,k). The remaining one-dimensional quotient is dual to the cubic relation.

Let M=fib(F→J→K), a sheaf because F surjects onto H⁰(K). Restriction to the three k summands gives the universal tangent extension E₂=D(O_p/m²), and one has
```
0 → E₂ → M → Q → 0.
```
To decide whether the torsion-free quotient splits off, first use just the chosen lift F'→K of F'→W⊗k. Restriction to Q yields a class c∈Ext¹(Q,k). For the sequence 0→Q→F'→W⊗k→0, its connecting map satisfies
```
δ(c) = ± b ∈ Ext²(W⊗k,k),  b the identity on W.
```
This follows by composing the fiber sequences of F'→W⊗k and k[1]→K→W⊗k. Changing the lifts alters c by restriction from Ext¹(F',k) and cannot change δ(c). Since Hom(F',k)→Hom(Q,k) is surjective, the same boundary kills all products Ext¹(k,k)·Hom(Q,k) by naturality. Hence the image of c in the one-dimensional cubic quotient is nonzero. The pushout of c along k→E₂ is the extension M. The kernel of Ext¹(Q,k)→Ext¹(Q,E₂) consists exactly of the products with the three tangent classes of E₂, by the long exact sequence for 0→k→E₂→k³→0. Thus M→Q does not split. Its maximal zero-dimensional subsheaf is E₂, so this also excludes any abstract splitting of M as E₂⊕Q.

Finally Q**=O⁸: its quotient in O⁸ is supported in codimension three. In particular Q has no summand I_p(−1), and the whole sheaf M also has none, since such a summand would survive in its torsion-free quotient. The next fiber of F→J has H⁰=M, so the old unshifted I_p(−1) summand does not occur there. This identifies a change in the actual preferred resolution. It leaves open later termination or a different returning summand.

## Graded Betti numbers of the middle sheaf

One can retain the three point summands in the preceding calculation. Work over the graded parameter ring R=k[x₁,x₂,x₃], with m its positive-degree ideal. Place the socle in degree three, and give the three simple quotient summands degree two. Represent the component on Q by a functional zero on the quadratic relations and nonzero on its cubic relation. The preceding tangent factorization permits exactly this change of lift, by maps Q→k³. Thus the middle extension admits the graded description
```
0 → k(−3) → M → Q ⊕ k(−2)³ → 0.
```
Its three extension components from the simple quotient factors form a basis of Ext¹(k,k). In the Tor sequence over R the connecting map on these factors in degree j is the sum of contractions by these three basis functionals, from three copies of Λʲ(k³) onto Λʲ⁻¹(k³), with the indicated grading shifts. It is surjective for j=1,2,3, with ranks 1,3,3. This follows directly by contraction of exterior basis wedges. Adding the Q component does not increase these ranks because they already fill the targets. The displayed resolution of Q now gives the minimal free terms of M, in order from its generators:
```
R(−1)^21 ⊕ R(−2)³,      R(−2)^15 ⊕ R(−3)^9,
R(−4)^9,                  R(−6).
```
In particular the last generator comes from Tor₃(k,k(−3)). These terms concern the ordinary graded parameter module; the next proper approximation in the four-periodic host also sees the attachment to L[3].
