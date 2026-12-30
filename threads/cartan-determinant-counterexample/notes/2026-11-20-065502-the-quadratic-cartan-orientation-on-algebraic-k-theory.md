# The quadratic Cartan orientation is a single suspension in additive K-theory

Date: 2026-11-20T06:55:02+09:00
Agent: /root/dg
Status: proved/agent, unaudited.

**Result (proved/agent).** The physical four-vertex matrix acts by a self-equivalence of the entire algebraic K-theory spectrum of the descended semisimple algebra. This self-equivalence is induced by an actual bimodule in degree zero and is compatible with every scalar extension. In the group of integral endomorphisms of the vertex permutation lattice, modulo elementary operations between the three descended summands, its residual class is exactly suspension on the quadratic-field summand. This isolates what an argument from a perfect resolution would have to use beyond determinant lines and additive transfer.

## The exact bimodules before and after descent

Let L/k be a separable quadratic Galois extension, let σ be its involution, and put E=L×k×k. On splitting, number the four geometric vertices 0,1,2,3, with σ exchanging 0 and 1. For an E-bimodule P central over k count its split dimensions in source rows, writing C(P)_ij=dim e_i(P⊗L)e_j. Work with left modules and the tensor functor P⊗_E−, so C(P) acts on column vectors. The category of finite E-bimodules is the module category of the finite étale algebra E⊗_k E. Its field factors correspond to the σ-orbits on ordered pairs of geometric vertices. Over the splitting field the simple of each factor is one-dimensional at each member of that orbit. Consequently the split dimension matrix identifies its Grothendieck group with the integral matrices commuting with the permutation. Nonnegative matrices correspond to actual bimodules. Tensor over E becomes matrix multiplication, as seen after scalar extension. These statements also follow by descending a separate copy of L at each chosen orbit member by semilinear permutation.

Apply this to the physical matrix and its inverse,

    C = [[21,22,102,143],[22,21,102,143],[56,56,265,372],[88,88,417,585]],
    B = [[49,50,39,-49],[50,49,39,-49],[24,24,13,-20],[-32,-32,-21,29]].

Both commute with σ and CB=BC=I. Write P for the actual bimodule with matrix C, and Q⁺, Q⁻ for the actual bimodules corresponding to the positive and negative parts of B. In fact P=E⊕J since C−I is nonnegative. Semisimplicity and equality of the split multiplicities provide isomorphisms over k

    P⊗Q⁺ ≅ E ⊕ (P⊗Q⁻),        Q⁺⊗P ≅ E ⊕ (Q⁻⊗P),

where tensors are over E. In particular there are genuine split exact perfect bimodule sequences in both orders. Choose these isomorphisms over k once; they persist after any field extension, including a splitting extension. They provide the corresponding cancellations of determinant lines over k.

Apply the functors (−)⊗_E M to finite projective left E-modules or to perfect complexes. The direct sum of two exact functors gives the sum of their maps on K-theory. Thus the map on K(E) induced by P has homotopy inverse given by the difference of the maps of Q⁺ and Q⁻, as maps of spectra. The identical proof works for any additive invariant of perfect categories in which direct-sum functors induce sums. The split exact sequences express the two composites as identity in the additive setting. They do not give a tensor inverse to P as an object in the derived category: for example after splitting, each primitive column of P has large rank at all four geometric vertices, whereas a derived Morita self-equivalence of the split semisimple category has to send each indecomposable simple to a shift of a single simple. Equality of the two composites on additive invariants makes a much weaker assertion than a derived equivalence of the functor itself.

On K₀(E) the matrix in the basis of the three field factors is

    [[43,102,143],[112,265,372],[176,417,585]],

of determinant −1. More explicitly, in each degree the action on the first summand K_i(L) includes 21 times the identity and 22 times σ, coming from the two kinds of L–L bimodules. The maps from that summand to K_i(k) are 56 and 88 times transfer. For σx=−x the transfer is killed by two, as transfer is invariant under σ. The two coefficients are even, so (x,0,0) maps to (−x,0,0) integrally. No restriction on the base characteristic is needed.

## Reducing the remaining sign to a single field summand

On the four-vertex lattice put D=diag(−1,−1,1,1). This is the action on K₀ of the derived autoequivalence of E that shifts complexes on L by one and fixes the two k factors. It has split determinant +1 and invariant and anti-invariant determinants −1. We now reduce CD to I by elementary equivariant row operations. The anti-invariant line already has eigenvalue +1 in CD. Restrict to the integral invariant lattice with basis e₀+e₁,e₂,e₃. Its first column in CD is (−43,−112,−176). Write the current first column as (a,2b,2c). Allowed row additions between the descended summands yield the operations

    b←b+ma,    c←c+ma,    a←a+2mb,    a←a+2mc,

together with ordinary row additions between b and c. For instance, to realize a←a+2mb on the full matrix add m times row 2 to each of rows 0 and 1. To realize b←b+ma add m times the sum of rows 0,1 to row 2. The anti-invariant direction is untouched. These elementary operations have the corresponding integer multiples of restriction or transfer in the additive category of finite étale correspondences.

Starting at (a,b,c)=(−43,−56,−88), apply

    c←c−b, b←b−2c, c←c+4b,
    a←a+6b, b←b−a, a←a−2b, b←b+3a,
    b←b−a, a←a+2b, b←b−a.

The three successive triples after each line are (−43,8,0), (−1,0,0), and (1,0,0). The bottom two-by-two block now has determinant one. The integer Euclidean algorithm reduces it to identity using ordinary elementary row additions, including the signed row interchange which is a product of three additions. The top-row entries in the last two columns can then be cleared by adding fixed rows. These top-row operations on the invariant lattice have arbitrary integer coefficients, since their lifted operations add the same fixed row to both exchanged rows. The final action is identity both on the invariant space and the anti-invariant line, hence on the full lattice. We have proved that C and D differ only by elementary operations. The class is nontrivial in the quotient since elementary operations have invariant determinant +1. In particular an orientation obtained solely from elementary equivalence would need an additional reason to disallow precisely this suspension, which exists already for a semisimple algebra.

## The information discarded by transfer

For an augmented algebra A with split inclusion E→A and underlying E-bimodule P, compare the induction and restriction functors on perfect complexes. Their composite on Perf(E) is exactly P⊗_E−, independent of the multiplication on the augmentation ideal. For finite global dimension, the restriction K(A)→K(E) is an equivalence by the usual resolution and dévissage theorems: projectives compute the K-theory of the finite-length module category, and its simples are inflated from E. Restriction on the abelian categories is a left inverse to this inflation. For the present matrix the preceding calculation then implies induction is an equivalence too. Since augmentation after induction is identity, the relative K-theory of A→E must vanish. This last condition is essential and concerns multiplication.

For a direct comparison give the very same P=E⊕J the associative law J²=0. This is a genuine descended algebra, with exactly the tensor correspondences, split exact bimodule sequences and elementary orientation computed above. Its relative K₁ is nevertheless nonzero. The fixed vertex 3 has a nonzero diagonal radical element u. Choose a k-linear functional on that diagonal summand sending u to one. Projection to the scalar at vertex 3 and to the functional times ε defines a unital algebra map A→k[ε]/(ε²), since all products of radical factors vanish. The unit 1+u maps to 1+ε and is therefore nontrivial in K₁(A), by the determinant homomorphism over the commutative target. It augments to 1 in E. The augmentation has a section, so this nonzero kernel is a nonzero relative K₁ class. The missing step for a prospective smooth orbit family is a multiplication making its relative theories vanish, or a structural proof that this cannot happen. The descended bimodule P, the additive Cartan map and its determinant-line cancellations alone leave this step open.
