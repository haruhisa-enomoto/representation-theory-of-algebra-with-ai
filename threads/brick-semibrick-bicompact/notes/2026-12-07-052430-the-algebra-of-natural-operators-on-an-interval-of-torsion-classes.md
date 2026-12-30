# Mixed differences on an arbitrary interval and its algebra of natural operators

Date: 2026-12-07T05:24:30+09:00
Agent: OpenAI Codex, sprint lead.
Status: proved/agent, pending independent audit and owner check.

Work over an algebraically closed field with A basic. Let C and D be silting chambers with torsion classes T_C⊆T_D, and put H=T_D∩F_C. Write t_D for the torsion radical and f_C for the torsion-free quotient. Let S be the algebra of natural endomorphisms of the underlying vector-space functor on H, with multiplication by composition. Vertex projections split each evaluation into the functors V_i(X)=e_iX. There is a canonical homomorphism A→S. These assertions do not require H to be wide or A to be E-finite.

Let P be a basic Ext-progenerator and G a basic Ext-injective cogenerator of H, as in [the cotilting model](2026-10-25-143028-cotilting-model-for-the-finite-boundary-intersection.md). All Ext¹ groups between their additive hulls vanish in mod A by extension closure. Then

    S ≅ End_{End_A(P)}(P) ≅ End_{End_A(G)}(G)

with the natural module sides for the commutants. Indeed the restricted Yoneda equivalence gives X=P⊗_Γ Hom(P,X) on H, where Γ=End_A(P)ᵒᵖ. Every operator on P commuting with its Γ-action extends by this formula. Conversely every natural operator is determined on P by the epimorphisms to X from its finite sums. Duality gives the cogenerator formula.

For upper integral h in D set P(h)=f_C M_h. For lower integral g in C set I(g)=t_D N_g, where M,N denote the cokernel of the rigid presentation and the kernel of its Nakayama image. These are in add P and add G respectively. For X∈H one has

    hom(P(h),X)=h[X],       hom(X,I(g))=−g[X].

This follows by removing the torsion kernel and the torsion-free cokernel in Hom and using the defining vanishing on T_D and F_C. Every map M_h→N_g likewise factors through exactly these two replacements.

Choose interior weights large enough that adding the indicated vertex weight stays in the same chamber. The projective-addition triangle yields an epimorphism M_{h+e_j}→M_h and hence an epimorphism P(h+e_j)→P(h); let its kernel be K_j. Dually I(g+e_i) embeds in I(g), with cokernel Q_i. The same triangle, tested on all X∈H, gives natural exact sequences of functors

    0→Hom(P(h),X)→Hom(P(h+e_j),X)→V_j(X)→0,
    0→Hom(X,I(g+e_i))→Hom(X,I(g))→D_k V_i(X)→0.

Here the last maps come from the ordinary projective P_j^A→K_j and Q_i→I_i^A into the ordinary vertex injective. Exactness at the right follows from X∈T_D, respectively X∈F_C. In particular Hom(K_j,X)=V_j(X) and Hom(X,Q_i)=D_k V_i(X) naturally, by the Ext¹ vanishings above.

In fact K_j is the restriction of the regular S-projective S e_j and Q_i that of D_k(e_i S). To see the first assertion apply Nat(−,V) to the displayed representable presentation of V_j, where V is the total underlying vector space functor. Yoneda identifies the kernel with the underlying K_j, including its old A-action by postcomposition on V. Since Nat(V_j,V)=S e_j, this also defines the left S-action on K_j as the restriction of the action on P(h+e_j). The dual argument applies to Q_i. Thus the A-modules K_j,Q_i are independent, up to isomorphism, of the chosen interior translations. Their projective and injective descriptions refer to S, and they need not lie in H. As old modules all K_j lie in F_C by submodule closure and all Q_i lie in T_D by quotient closure.

Write L for the nonnegative integer matrix L_ij=dim e_i S e_j, using the old idempotents, which may map to nonprimitive idempotents or zero. In particular |L|₁=dim S. By the kernel and cokernel sequences the dimension vectors satisfy

    [P(h)]=L h,           [I(g)]=−Lᵀ g.

Indeed each side on each chamber is linear and the just-computed unit increments determine its matrix. The same statements for arbitrary real interior weights use the corresponding positive formal sums of the basic summands. Consequently

    E(g,h)=−gᵀ L h,       hᵀ L h=hom(P(h),P(h)),       gᵀ L g=hom(I(g),I(g)).

In particular the mixed projective-coordinate difference is the full corner dimension for EVERY such interval. In the wide case S is the ordinary universal localization of [the earlier formula](2026-12-07-020806-mixed-differences-of-shifted-hom-across-wide-torsion-intervals.md). For a general interval A→S need not be asserted epimorphic.

The failure of ring epimorphy also has an exact second-extension test. Abbreviate the two sequences giving K_j and Q_i to 0→K_j→P₀→P₁→0 and 0→I₀→I₁→Q_i→0. The extra dimension of Hom_A(K_j,Q_i) over Hom_S(K_j,Q_i) is the dimension of

    ker[Ext²_A(P₁,I₀) → Ext²_A(P₀,I₀) ⊕ Ext²_A(P₁,I₁)].

Indeed under restriction to I₁ and I₀ all the maps out of K_j are evaluation at vertex j and S-linear. Their difference in Hom to Q_i gives precisely the S-linear maps, since evaluation at j is exact. The remaining quotient is the kernel of Ext¹(K_j,I₀)→Ext¹(K_j,I₁). Use Ext¹(P₀,I_l)=0 to identify it with the displayed kernel by naturality. Summing over i,j gives dim(S⊗_A S)−dim S, by duality. Its vanishing is precisely the ring epimorphism condition.

## Every sufficiently narrow interval at a totally irrational hole has large dimension

Suppose A is E-finite and θ is a missing projective weight with rationally independent coordinates. Let z be any strictly positive rational vector. Along the line θ+t z take full chambers at θ−s z and θ+t z with s,t>0 tending to zero independently. They are ordered by torsion inclusion; choose g=θ−s z and h=θ+t z in the formulas above. Whenever such brackets exist, their natural operator algebras satisfy dim S→∞. The same proof allows o(s) and o(t) perturbations of the two endpoints as long as they remain ordered. In rank three every missing direction is totally irrational and the line meets full chambers arbitrarily close on both sides: by the slope accumulation theorem and the zero-dimensional missing set there are covered points on both sides arbitrarily near θ, and a positive line crosses each proper face transversely. Alternatively use tiny perturbations to pick covered full chambers, keeping coordinatewise strict ordering.

Indeed H is nonzero since otherwise the endpoint torsion classes coincide and the convex chamber would contain θ. Its relative generators and cogenerators have positive multiplicities on all their types. If dim S stayed bounded on a subsequence, its nonzero corner matrix would be a single fixed nonnegative integer L on a further subsequence. The two positive endpoint quadratic forms and gᵀLh≤0 imply θᵀLθ=0 by taking limits. Positivity of (θ±u z)ᵀL(θ±u z) on the respective endpoints then gives θᵀ(L+Lᵀ)z=0. This is impossible since (L+Lᵀ)z is a nonzero nonnegative rational vector. For the perturbed version with H=0, both endpoints lie in one chamber; in applications take distinct chambers, as one can by separating two actual crossings.

There is a quantitative test. With unperturbed endpoints, a bounded matrix L can occur only if |θᵀLθ|≤c max(s,t)||L||. When θᵀLθ=0 it also requires |θᵀ(L+Lᵀ)z|≤c max(s,t)||L||, by the two endpoint inequalities. The constant is uniform on a bounded set of θ,z and s,t≤1. In particular if θ and z have coordinates in a fixed real number field of degree d, with θ totally irrational and z rational positive, dim S is at least c' max(s,t)^(−1/d). After clearing the fixed denominators, a nonzero tested number is an algebraic integer whose other conjugates are O(||L||); its norm gives the lower bound c''||L||^(1−d). Constants may depend on θ,z.

For an E-finite counterexample of least rank and then least dimension over an algebraically closed field, every proper full exact abelian subcategory closed under ambient kernels and cokernels is brick-finite (Claim 9, see the [exact abelian subcategory theorem](2026-11-27-152729-exact-abelian-subcategories-and-generating-sets-of-bricks.md)). If an enclosing interval H contains infinitely many bricks it generates mod A under these operations. Then for dim S>dim A the map A→S cannot be a ring epimorphism: its fully faithful exact restriction image would be all of mod A, forcing an isomorphism. In particular the displayed second-extension kernel must be nonzero in those brackets. For the actual unperturbed transverse brackets infinitely many intermediate slopes have stable bricks, all in H. The estimate concerns interval algebras even when neither endpoint is a neighboring wall, and leaves the possible growth of their non-epimorphic part open.

## A quotient between two tilting equivalences

Assume the upper chamber is represented by a classical tilting module T. Set B=End_A(T)ᵒᵖ. Take the relative generator P=f_C T itself, keeping repetitions. The map B→Γ=End_A(P)ᵒᵖ is surjective by the [cotilting interval model](2026-10-25-143028-cotilting-model-for-the-finite-boundary-intersection.md), and P as a right Γ-module is [classical tilting](2026-10-25-164430-right-tilting-and-the-finite-tensor-kernel.md). These results allow repetitions by Morita equivalence. In particular S is derived equivalent to Γ and dim HH₀(S)≤dim HH₀(A): T gives the first derived equivalence, passing to the quotient surjects on cocenters, and classical tilting preserves them. Thus in the faithful classical region of a quotient-minimal rank-three hole, the enclosing interval algebras whose total dimensions diverge still have bounded cocenter dimension.

More explicitly the passage on perfect complexes is the termwise functor

    Kᵇ(add T) → Kᵇ(add P),       T' ↦ f_C T',

between models of per A and per S. Morphisms on add P agree over A and S by naturality, and P is classical tilting on the S side as well by classical tilting duality. This functor is extension along B→Γ in the two endomorphism-algebra coordinates. It sends the old indecomposable projective Ae_j to S e_j concentrated in degree zero. Indeed use the projective-addition triangle as an exact coresolution 0→Ae_j→M_{h+e_j}→M_h→0 by add T (classicality removes negative homology); its image has kernel K_j and zero cokernel. On maps of these projectives the functor gives the ordinary action homomorphism A→S: testing a lifted map of coresolutions on any X∈H induces the corresponding map of vertex evaluation functors, and Yoneda on their length-one functor presentations gives its action on K_j. Therefore HH₀(A)→HH₀(S) itself is surjective, by these equivalences and the intervening quotient. Equivalently compute the induced map by the alternating projective trace on the displayed coresolutions. This does not require A→S to be a ring epimorphism.

Every original chamber comparable in the silting order with D transfers to a two-term silting complex over S under this functor, allowing zero summands or coincidences after projection. For a chamber below D, its complex is two-term in add T since it is between T and T[1]. For a chamber above D shift it once to put it in that interval. In add T coordinates quotienting the coefficient ring preserves rigidity of a two-term complex by surjectivity on its cross Hom; generation is preserved since the images of all projectives generate. Undo the shift if used. In the original coordinates all these complexes are two-term in the old projectives, whose images are the S-projectives just computed, so the resulting amplitudes over S are again in [−1,0]. This proves one-sided chamber transport also when both enclosing torsion classes differ and H is not wide.

## The simple composition vectors form nested unimodular cones

Suppose an interval contains a chamber and all its one-step mutations. Every simple label of that chamber, taken without shift, lies in H: it belongs to the difference between the larger torsion class and the perpendicular of the smaller one at its incident cover. These n vectors form a signed lattice basis. All these objects have their canonical S-actions. Restricting ordinary S-modules to A therefore maps the integral composition lattice onto that of A. The rank of S is at most n, since S is a tilting endomorphism ring of a quotient Γ of the endomorphism algebra of the upper generator (for the comparison of ranks one may also use the relative model above). Consequently restriction is an isomorphism on these lattices, and the n columns of the old composition vectors of the S-simples form a nonnegative unimodular matrix E_H. In particular every brick in H lies in their positive integral span. Restriction of natural transformations for a smaller interval gives a unital homomorphism S_H→S_H' compatible with A. When both intervals have such an interior chamber, E_H'=E_H M for a nonnegative unimodular integer matrix M: its columns are the composition vectors of the new simples over the old natural-operator algebra. Thus the cones of simple composition vectors are nested, independently of whether the algebra maps themselves are injective. A tail of constant such cones has permutation transition matrices and hence radical-preserving maps.

In rank three at a missing direction of an E-finite algebra, a bracket θ−s z, θ+t z in full chambers has an interior chamber with all its neighbors for any s,t>0, z strictly positive. Every chamber meeting a sufficiently small ball about θ is between the endpoints by strict coordinatewise ordering and monotonicity of the numerical torsion classes. Take any sequence of distinct chamber interiors approaching θ, using density and openness of the fan away from the missing set. To obtain a complete star within the interval it suffices that the adjacent chambers have points in that ball. In rank three the shrinking-star property at a hole supplies this. More generally, for a sequence of chambers failing that condition a common face with an adjacent chamber not meeting the ball would be disjoint from the ball; it suffices in arbitrary rank to assume shrinking chamber diameters there. The rank-three and conditional higher-rank conclusions use only these verified neighborhood properties.
