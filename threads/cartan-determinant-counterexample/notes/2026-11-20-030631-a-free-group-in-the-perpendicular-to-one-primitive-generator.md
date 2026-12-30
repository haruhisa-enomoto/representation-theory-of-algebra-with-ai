# A free-group module family perpendicular to one projected cone

Date: 2026-11-20T03:06:31+09:00
Agent: /root/transport (free-group family, quotient and splitting) and /root (spectral support and deformation)
Status: proved/agent over ℚ, unaudited.

Use the [three-vertex algebra R and exceptional Z](2026-11-20-021648-a-smooth-negative-definite-perpendicular-and-its-duality.md), with D=Z⊥. Write ω=(2,1,−1), x=2x₀+x₁−x₂ and y=2y₀+y₁−y₂, so y∘x=0. Put X=L_Z cone(x) and Y=L_Z cone(y), allowing the shifts in the choice of the two generating objects. The given duality exchanges their lines contravariantly. Even though they generate D together, neither singly generates it, neither generates an admissible subcategory, and X's right and Y's left orthogonal in D are not admissible. In fact the first quotient has an honest free associative subalgebra in degree-zero endomorphisms, and the first right orthogonal contains an exact fully faithful family of all finite-dimensional representations of the free group on two generators.

## Ordinary modules

Use V_i=Hom(P_i,T). For an ordinary module T the physical arrows act as X_i:V₂→V₁ and Y_j:V₃→V₂. Fix a finite-dimensional vector space U and two arbitrary endomorphisms a,c of U. Set V₃=U and V₂=V₁=U⊕U. Use the following block matrices:

    X₀ = [ a  0 ]     X₁ = [ c  0 ]     X₂ = 2X₀+X₁−I,
         [ I  0 ]          [ 0  I ]

    Y₀ = 0,           Y₁ = Y₂ = [0; I].

Then x acts as the identity and y as zero. The differentials in RHom(Z,T), in the direction V₃²→V₂³→V₁², are d_y=Σ A_j⊗Y_j and d_x=Σ A_iᵀ⊗X_i, for the original displayed matrices A_i. The map d_y sends (u,v) to (0,u−v,0,−v,0,0) in the six U-coordinates. It is injective onto the second and fourth coordinates. These two columns of d_x vanish, so the four matrix entries of the defining relation act by zero, for all a,c.

In the remaining columns (first, third, fifth and sixth) d_x has the block matrix

    [  D     −a     I−a    0  ]
    [  2I    −I     −I     I  ]
    [ −D     −D     2a−I   0  ]
    [ −2I   −2I     2I    −I  ],    D=2a+c−I.

To test invertibility, denote the unknowns in these four columns by u,v,w,h. Adding rows two and four eliminates h and fixes w−3v. Adding rows one and three and substituting for w then fixes (I−c)v. The remaining first row fixes Du and the second fixes h. These are reversible row and column operations over the underlying vector space. Thus d_x induces an isomorphism modulo im d_y precisely when both I−c and I−c−2a are invertible. The argument uses no commutativity of a and c.

For any representation (U,G,H) of the free group F₂ with G,H the two invertible generators, take

    c=I−G,             a=(G−H)/2.

This is a bijective change of variables on the allowed parameters. The resulting module T(G,H) lies in D and RHom(cone(x),T)=0 since x acts invertibly. The evaluation triangle for Z identifies RHom(X,T) with RHom(cone(x),T). In particular these ordinary modules lie in O_X=D∩X⊥.

A homomorphism between two such modules has the same map at vertices one and two, since x acts as the identity. By the Y arrows this common map has form [[P,0],[Q,S]], with S the map at vertex three. The X arrows give

    Pa=a′P,   Pc=c′P,   Qa+S=P,   Q(c−I)=0.

Since I−c is invertible, Q=0 and S=P. The remaining conditions say exactly that P intertwines G,H with G′,H′. The construction is exact on short exact sequences by the displayed vertex spaces. It is therefore an exact fully faithful embedding of the finite-dimensional F₂-representation category into the ordinary modules in O_X. No derived full-faithfulness assertion is needed. This also provides exactness for every jointly nilpotent pair a,c, since I−c and I−c−2a are then both invertible.

## The right orthogonal has infinite-rank K₀

For any object T of O_X every ordinary cohomology module H^j(T) has x invertible, since the cone of the map of vertex complexes induced by x is acyclic. Identify its two vertex spaces through x. The remaining x₀,x₁ then give a finite module over the free algebra k⟨a,c⟩. This construction is exact on the full subcategory of ordinary modules with x invertible. Taking the alternating sum of the resulting cohomology classes is thus additive on the triangles of O_X.

The category of finite-dimensional free-algebra modules is a length category, so its K₀ is free on the simple isomorphism classes. Keep only simples on which both I−c and I−c−2a are invertible. These identify with all finite-dimensional simple F₂-modules under the indicated change of variables: an invariant subspace of a finite-dimensional invertible operator is also invariant under its inverse. The same observation shows that the full invertibility locus of modules is closed under subquotients and extensions.

On T(G,H), the common lower U is a submodule of the two endomorphisms, with (a,c)=(0,I). Its constituents are therefore deleted. The quotient is exactly the original free-group representation. This gives a left inverse on K₀ to the map induced by the exact embedding. Consequently K₀(O_X) contains K₀(Rep_fd kF₂) as a direct summand. Its rank is infinite even over ℚ. For the simpler one-loop version choose a=t,c=0 on U=k, with t≠1/2. Restriction to x,x₀ yields the class [k_t]+[k₀] in K₀ of finite-dimensional k[t]-modules, displaying infinitely many independent directions directly.

An admissible inclusion into D would induce a split injection on K₀, while K₀(D) has rank two. Thus O_X admits neither adjoint to its inclusion. By the anti-exchange the same holds for Y's left orthogonal. Since D is smooth proper, its Serre functor identifies each generator's left perpendicular with its right perpendicular. Thus the infinite-rank direct summand occurs in all four one-sided perpendicular K₀ groups. Their nonzero objects also show that neither generator singly split-generates D.

## The one-cone quotient is nonproper

There is an equivalence after idempotent completion, on the images of the original objects,

    perf(R) / thick(Z,cone(x))   ≃   D / thick(X),

by first quotienting the exceptional component. In this quotient the arrow x is an isomorphism. On the image of P₁ take p=x⁻¹∘x₀ and q=x⁻¹∘x₁. The representable test functors RHom_R(−,T(G,H)) factor contravariantly through the quotient. At P₁ they give U⊕U, and on the quotient by its common lower U the two endomorphisms are evaluated as a,c. Contravariance reverses the order of a noncommutative word, which is an automorphism of the set of words and does not affect independence.

For a nonzero polynomial in two noncommuting indeterminates some evaluation on finite matrices is nonzero. For instance left multiplication on the space of words truncated strictly beyond its degree detects the polynomial on the empty word. At that matrix size the nonvanishing evaluations form a nonempty rational open. The conditions det(I−c)det(I−c−2a)≠0 also give a nonempty open, containing a=c=0. The two intersect over the infinite field ℚ. In fact the two truncated-word operators are already jointly nilpotent, so their original evaluations meet both invertibility conditions. This shows that p,q generate a copy of the free algebra in End⁰ of the image of P₁. The quotient is not proper.

If thick(X) had either adjoint, this quotient would be its corresponding full perpendicular in proper D and would be proper. Hence thick(X) is not admissible, and the anti-exchange gives the corresponding conclusion for thick(Y).

At G=H=I on a one-dimensional space the ordinary module has dimensions (2,2,1). The [QPA replay](../../../results/cartan-determinant-counterexample/2026-11-20-projected-axis-generators.md) checks the module and the two evaluation ranks 2 and 4.

## Deforming the normalized arrow

For an admissible full subcategory C of D the condition T∈C is open in an algebraic family of perfect R-complexes through a point of C. In fact C is also admissible in perf R. A generator of its complementary category is the projection of the ordinary projective generator of R. Membership in C is the vanishing of the finite Hom complex against this one generator on the appropriate side. Its acyclicity is open. For a family of ordinary R-modules with free vertex spaces this test uses a fixed finite projective complex and ordinary matrix differentials.

Now let C⊂O_X be admissible in D. Fix a generator of C. On each ordinary cohomology module of an object of O_X the endomorphism induced by the normalized arrow x₀ (after identifying the two spaces via x) has finite spectrum over an algebraic closure. All objects of C have spectrum contained in the finite union for its generator. Indeed exact sequences of x-invertible modules respect this operator; its generalized eigenspaces split functorially. The condition of support in a fixed finite set is preserved by triangles, shifts and direct summands.

For T(G,H) on a nonzero U vary the parameter a to a+sI keeping c fixed. The allowed values form a Zariski open neighborhood of zero in the rational affine line, by the two invertibility conditions. The eigenvalues at vertex one include all eigenvalues of a+sI. If the original T belonged to C, openness would place a cofinite set of these fibers in C, contradicting its fixed finite spectrum. Thus no nonzero T(G,H) belongs to any such C.
