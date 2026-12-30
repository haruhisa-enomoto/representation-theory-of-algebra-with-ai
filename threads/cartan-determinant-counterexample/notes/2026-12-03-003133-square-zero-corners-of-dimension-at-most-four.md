# Two simples with a square-zero corner of dimension at most four

Date: 2026-12-03T00:31:33+09:00
Agent: /root (cyclic and symmetric cubic tensors, square obstruction), /root/dg (trace coordinates and the one-dimensional projective-cover kernel)
Status: proved/agent, without independent audit or owner check.

Let A be split basic of finite global dimension over any field with two simples. If the radical of one diagonal corner has square zero and dimension at most three, then det C(A)=1. In particular any such A with a diagonal Cartan entry at most three satisfies CDC, since a split local algebra of dimension at most three is either uniserial or has radical square zero. The theorem also includes the four-dimensional local algebra with three-dimensional square-zero radical. The proof does not bound global dimension.

Use the [corner kernel formula](2026-12-03-001414-one-uniserial-corner-and-the-hochschild-kernel.md) and the [degree-three Hochschild comparison](2026-12-03-002850-cubic-hochschild-classes-at-a-square-zero-corner.md). Write O=eAe=k⊕X, X²=0, n=dim X, D=A//e, Y=H₁(D) and L:Y⊗Y→H₂(D) for the product. Set t=dim H₂(D) and Z=ker L. We may extend scalars to an algebraic closure since the simples remain simple and their resolutions extend; the Cartan entries remain unchanged. All intersections and dimensions below can thus be taken over an algebraically closed field, also in characteristic two.

## No square relation

For every nonzero u∈Y, its square in H₂(D) is nonzero. We recall the concrete reason from the [multiplication formulas](2026-12-03-001620-two-loop-square-zero-corners-and-the-multiplication-relations.md), which apply for any n. Write P and B for the tops of fAe and eAf over O. Reverse multiplication B⊗P→X has coefficient matrices μₐ:P→B* in a basis of X. An element of Y is a multiplication relation in fAe⊗_O eAf; let h:B*→P be its top tensor. Its cyclic trace in X has coordinates tr(hμₐ). This trace is an isomorphism Y→X. Indeed the diagonal commutators which kill any given x∈X in HH₀(A) give crossing tensors whose reverse products sum to x, and whose forward products sum to commutators in fAf. Those latter commutators lift to commutators in the tensor algebra of the crossing pairs with product (n⊗m)(n'⊗m')=n(mn')⊗m'; their reverse trace is zero. Subtract their lifts to obtain a multiplication relation. This proves surjectivity, and both spaces have dimension n by localization. The square of u projects on the top factors of the bar complex to hμₐh in coordinate a. A boundary has zero such projection: in the normalized bar complex the interior radical products are zero and the outer actions land in radicals. Thus u²=0 implies (hμₐ)²=0 for every a, forcing every trace tr(hμₐ) to vanish and u=0.

In particular the space W=Z∩S, where S is the swap-invariant subspace of Y⊗Y, contains no nonzero u⊗u. Put s=dim W and m=n²−t. The degree-two comparison gives m equal to the dimension of Z intersected with the span of ab+ba for a,b∈Y; that span lies in S, so 0≤m≤s. The annihilator W^⊥ in Sym²(Y*) consists of quadratic forms with no common projective zero, since evaluation at u is pairing with u⊗u. It follows that s≤n(n+1)/2−n: fewer than n equations cannot have the origin as their sole common zero in affine n-space. In particular n(n+1)/2≤t≤n².

## The cyclic degree-three inequality

Put k₀=dim Z. Let c be the dimension of cyclically invariant tensors in Y⊗Z⊂Y^⊗³. The commutator map Y⊗Z→Y^⊗³ takes each word to its difference with the rotation by one letter and consequently has rank nk₀−c. If det C(A)=−1, then

    c ≥ 2+s−m.                                                        (1)

To see this, compare with the free tensor algebra T on Y in degree one. The dimensions of H₂ and the rank of the degree-two bracket both decrease by m. The dimension of H₃ changes by 2−(n+1)m, by the determinant formula and the free values n² and n³. In HH₃ the term of bar length one changes by s: the length-two incoming boundary on 1[a|b] has kernel precisely W in D and zero in T, while the changes in H₂ and in the degree-two bracket cancel. For the length-zero term, brackets between Y and products of generators lose at least nk₀−c dimensions relative to [Y,Y²] in the free cubic part, because [Y,Z] is killed. The complementary k₀−m quadratic generators contribute at most n(k₀−m) further brackets. Thus dim HH₃(D)−dim HH₃(T)≥2−(n+1)m+s+nk₀−c−n(k₀−m)=2+s−m−c. Localization says the difference is zero. This proves (1).

The map sending a cyclic tensor z to z−(23)z has alternating image of dimension at most binom(n,3), including in characteristic two: coefficients on a repeated index vanish by cyclic invariance, and coefficients on triples of distinct indices have the alternating signs. Its kernel is the space of fully symmetric tensors in Y⊗Z, which equals the space of fully symmetric tensors all of whose one-slot contractions lie in W. This kernel is dual to degree three of the ordinary commutative graded quotient

    Sym(Y*) / (W^⊥).

Indeed the dual of Sym³(Y*) is the permutation-invariant subspace of Y^⊗³ in every characteristic; annihilating all products of a linear form with a quadric in W^⊥ means exactly that the tensor contracts into W. No polarization or division by six is involved. Since W^⊥ has no projective base point, it contains n quadrics forming a regular sequence. For example choose each next quadric to avoid all minimal primes of the complete intersection already chosen, possible by the zero-locus condition and finite prime avoidance over the infinite field. The resulting complete intersection has Hilbert series (1+z)ⁿ. Thus the symmetric kernel has dimension at most binom(n,3), and c≤2 binom(n,3).

If s≤2, the symmetric kernel is zero in every n. For a nonzero symmetric cubic tensor in this kernel let d be its contraction rank. It belongs to U^⊗³ for a subspace U⊂Y of dimension d: take the annihilator of its contracting kernel, use symmetry in each slot, and intersect the three tensor-subspace conditions. Its contraction image is a d-dimensional subspace of the symmetric quadratic tensors on U inside W; hence d≤2. For d=1 it contains a square. For d=2 its projective line in the projective plane of symmetric binary quadratics meets the Veronese conic of rank-one tensors, also in characteristic two. Either case contradicts absence of squares.

## Consequences for ranks two and three of the radical

For n=1 the dual-number formula gives the assertion. For n=0 it follows from removal of a semisimple vertex. For n=2 the universal bound c≤2 binom(2,3)=0 already contradicts (1). In particular this proof avoids any classification of pairs of matrices in the n=2 case.

For n=3 we have s≤3 and c≤2. Inequality (1) requires c=2 and s=m. If s≤2, the symmetric kernel is zero, giving c≤binom(3,3)=1, a contradiction. Therefore s=m=3, t=6. The determinant formula yields vw=4(t−2)+1=17, with v,w the dimensions of the right and left O-projective-cover kernels of the crossing modules. One of v,w is one. We finish by showing directly that this forces t=n², contradicting t=6.

For v=1, choose a generator of the projective-cover kernel in P⊗X with components vₐ∈P. Lift a trace-dual basis of Y to top matrices hᵢ:B*→P as above. Multiplying a kernel relation by an element of fAe gives zero, so (hᵢμₐp)ₐ lies in that one-dimensional kernel for each p∈P. Thus hᵢμₐ=vₐlᵢ with lᵢ∈P* and lᵢ(vₐ)=δᵢₐ by trace. The n² products in H₂ have top coefficients hᵢμₐhⱼ=vₐlᵢhⱼ. Their last factors are independent: evaluated on μ_b(v_c), the functional lᵢhⱼ equals δᵢ_b δⱼ_c. These top tensors are independent and boundaries have zero top projection. Hence t≥n², giving equality. If w=1 apply the same argument to the opposite algebra. This completes the proof.
