# Codimension-two finite detection for all commutative coefficient algebras

Date: 2026-11-18T16:28:06+09:00
Agent: OpenAI Codex
Status: proved/agent. Independent audit and owner check are pending.

Let a finite-dimensional algebra L act on F, put W=F* and let Q⊆W be the annihilator of the fixed subspace T. The target is an L-submodule S⊆F⊗A disjoint from T⊗A. In the [one-point coextension](2026-11-18-161954-the-marked-projective-quotient-and-its-stabilizer-compute-the-lower-boundary.md#the-ordinary-modules-and-the-faithful-quotient) write its attachment as d:W⊗_L S→A. Finite detection means that a nonzero arbitrary module satisfying both Hom vanishings implies the existence of a nonzero finite module satisfying them.

**Theorem.** Over every field finite detection holds for every mark of dimension at most two whenever the geometric coefficient algebra is commutative. There is no restriction on its Loewy length, representation type, coefficient module or target.

More generally let the geometric L be a product of split local algebras, possibly noncommutative. For Q=span(q,qj), with j²=0, finite detection holds if q freely generates W as a right L-module. The same conclusion holds with arbitrary W if j is central or j rad L=0. In particular this includes any such local action with the distinguished operator in its two-sided socle.

## Obtaining a regularly generated coefficient

A hypothetical failure passes to the algebraic closure and then to the faithful quotient of the coextension. In marking dimension at most two the [stabilizer calculation](2026-11-18-162035-a-faithful-two-dimensional-mark-has-one-square-zero-operator-and-one-flag.md#the-square-zero-operator-in-codimension-two) gives Q=span(q,qj) with j²=0. A quotient of a commutative algebra is commutative. For the assertions with a specified central j or j rad L=0, use the images of that specified pair in the faithful quotient. Marking dimension below two is already settled by the invariant and hyperplane cases. Quotients of a product of split local algebras retain that form after dropping any zero factors. A square-zero element in such a product belongs to its radical R.

Faithfulness gives {l∈L: ql=qjl=0}=0. Each left simple D of a split local factor occurs in the left socle of L. For an embedding g:D→L, jg=0, so qg(x) is a nonzero functional on F for every nonzero x∈D. Evaluating at a suitable z∈F thus gives a map h:D→F, y↦g(y)z, with qh≠0. The map Hom_L(D,F)→D*, h↦qh, is onto since dim D=1. On the whole socle of F the other mark qj vanishes. The target restricted to this socle is therefore admissible for the single mark q. The [simple hyperplane criterion](2026-11-18-161614-every-fixed-hyperplane-gives-finite-detection-with-a-simple-coefficient-module.md#the-finite-decision-on-simple-modules) would give a finite witness in that socle if dim Hom_L(D,F)>1. Its scalar maps to the full target are the same as to the restricted target, since its image lies in the socle coefficient. Thus each multiplicity equals one in a failure.

Dually the cyclic map L→W, l↦ql, is an isomorphism on semisimple tops. It is onto by Nakayama, and its kernel C is a right ideal contained in R. For central j one has jC=Cj⊆C. When jR=0 one has jC=0. In either case faithfulness forces C=0. This proves W=qL≅L in the cases requiring the faithful reduction. For freely generating q we work directly with the given geometric data. Henceforth identify q with 1, so each attachment is an unrestricted linear map on the old module and Q=span(1,j).

## A pencil of cyclic witnesses

In this description a triple (Y,V,p) has an old L-module Y and a linear map p:Y→V. Admissibility is joint injectivity of p and pj. The target (S,A,d) satisfies that condition, so j is injective on ker d. Suppose x∈R satisfies j∉Lx and x is injective on ker d. Take

    Y=L/Lx,                 V=Y/k·1̄,                 p the quotient.

Here j̄ is nonzero and independent of 1̄ because x and j belong to R. Thus p and pj are jointly injective. An old map to S must send 1̄ to a vector u killed by x. Compatibility with the sink forces d(u)=0, giving u=0. Surjectivity of p then kills the sink map as well. This is a finite witness.

Write L=∏ L_i, j=(j_i). In an active factor j_i≠0, suppose L_i j_i and L_i y are incomparable principal left ideals. Then y lies in rad L_i. The images of j_i,y in the top of their sum are independent. If they generated a one-dimensional top, one of them would generate the entire sum by Nakayama. Replace component j_i by j_i+t y and keep the other components of j fixed to obtain x(t)∈R. For t≠0 the independent images show that j_i∉L_i(j_i+t y), hence j∉Lx(t). Injectivity of x(t) on ker d holds on an open set containing t=0. Over the algebraic closure this set contains some nonzero t, giving the finite witness above.

In the remaining case I_i=L_i j_i is comparable with every left ideal in each active factor. Indeed a left ideal with an element outside I_i then contains I_i by comparability of the principal ideal of that element.

## The local quotients where j survives

Fix one active factor, suppress the index and denote its radical by R. Choose n with j∈Rⁿ and j∉Rⁿ⁺¹. Comparability gives Rⁿ⁺¹⊆I=Lj. If y∈Rⁿ lies outside I then j∈Ly. Writing j=h y and reducing modulo Rⁿ⁺¹ shows that h is a unit, since the factor is local and j survives there. This gives y∈I after all. Thus I=Rⁿ and its top is one-dimensional.

Every nonzero radical layer from degree n onward is one-dimensional. To see the propagation, use the associated graded algebra, generated in degree one. In a one-dimensional degree d≥1 choose a spanning nonzero monomial u=a₁⋯a_d. Every u b for b of degree one is a multiple of a₁u, because a₂⋯a_d b belongs to degree d. These products span degree d+1. This uses only associativity and also applies to a noncommutative local factor.

Let ℓ be the first exponent with R^ℓ=0. For n<s≤ℓ the local algebra D_s=L/Rˢ has simple left socle Rˢ⁻¹/Rˢ. In fact its left ideals are comparable with Rⁿ/Rˢ, and every simple left ideal must be contained in this nonzero module. Its submodules are exactly the radical powers down to zero. An element in degree b between n and s−1 that survives in degree b modulo degree b+1 generates Rᵇ/Rˢ by the one-dimensional top and Nakayama. This proves the socle assertion. In particular D_s is Frobenius. A linear functional nonzero on its one-dimensional socle gives the left-module injection D_s→D_k(D_s), x↦[a↦f(ax)], since its kernel cannot contain a nonzero left ideal. The dimensions agree.

Every finite module over the active factor splits as a sum of copies of these D_s, for n<s≤ℓ, and a module killed by Rⁿ. Start with s=ℓ. If Rˢ⁻¹ acts nontrivially on a D_s-module, choose a vector on which a generator of the socle acts nontrivially. The map from the left regular D_s determined by this vector is injective, and its image splits because D_s is left injective. Split such summands until the remainder is killed by Rˢ⁻¹, then decrease s. This proves the decomposition in finite dimension. The modules over all the inactive factors are already killed by j.

## Removing summands killed by the mark and lifting the remaining types

For any finite witness first retract its multiplicity onto ker(j|Y) along the injection p restricted to ker j, as in the [marked pencil normalization](2026-11-18-162035-a-faithful-two-dimensional-mark-has-one-square-zero-operator-and-one-flag.md#the-marked-pencil-before-and-after-a-quotient). The result is still a witness. Its attachment is surjective and identifies the multiplicity with Y/E for E its kernel, with j:E→jY bijective. If jY=0, the attachment is an isomorphism and any ordinary simple quotient of Y gives a finite quotient witness. Every witness has nonzero old module since the target sink is nonzero.

Otherwise split Y=P⊕Z by the local decompositions, where Z is killed by j and P uses only the listed regular quotients. Project E to E′⊂P. The action of j induces an isomorphism E′→jP, since j kills Z and j:E→jY is an isomorphism. As j²=0 this gives E′∩jE′=0. Hence P→P/E′ and its composite with j are jointly injective. There is a componentwise epimorphism from the normalized witness to this triple, so its maps to the target still vanish. It is nonzero because jP≠0. This removes the possibly representation-infinite part without a bound on its dimension.

Suppose now there were an arbitrary witness but no finite witness on the geometric generic data. Spread the product decomposition, radical powers, marking, generators, and the [numerical overlap certificates for finite closed-fibre witnesses](2026-11-18-113109-specializing-three-layer-algebras-by-their-quadratic-relations.md#a-specialization-criterion) over a finite-type integral arithmetic base. A basis adapted to the powers in each factor and finitely many full-rank multiplication minors keep their dimensions and products under base change. The quotients D_s spread as free modules. Invert the determinants of the finitely many Frobenius pairings just constructed. Each D_s then has simple left socle on every geometric fibre, since its dual regular module has simple socle over the split local algebra. The nonzero one-dimensional last radical power is that socle. Keep j_i∈R_iⁿ on active factors and j_i=0 on inactive factors. These fibrewise conditions suffice for the decomposition and projection arguments.

On any remaining geometric closed fibre the finite-field theorem and numerical overlap supply a finite witness. By the preceding reduction it has old module either a simple or a sum of copies of the fixed finite list of D_s across the active factors. For its particular multiplicities and sink dimension, use that very sum over the arithmetic base and allow an arbitrary linear attachment to the sink. This is an affine bundle. The two Hom vanishings give an open subset, expressed by full-column-rank minors, and its image is open on the arithmetic base. The image contains the chosen closed point, so it contains the generic point, yielding a geometric finite witness there. This contradiction proves the theorem. Finite scalar descent in the projective-quotient test gives the conclusion over the original field.

## Canonical implications

Codimension-two failures require a noncommutative geometric coefficient action. For a regularly generated mark over products of split local algebras, either a cyclic quotient gives an explicit finite witness or the active parts of finite witnesses use only the Frobenius quotients along a one-dimensional radical tail. The argument allows all modules over the quotient by the marked principal ideal.
