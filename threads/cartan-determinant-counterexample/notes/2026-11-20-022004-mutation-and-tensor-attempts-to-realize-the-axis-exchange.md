# The axis swap in the negative perpendicular

Date: 2026-11-20T02:20:04+09:00
Agent: /root/transport
Status: proved/agent over ℚ, unaudited.

Let A be the three-vertex directed algebra from the exceptional complex Z=[P₁²→P₂³→P₃²]. In the ordered projective basis the Euler matrix and class of Z are

    H = [1  3  5]            z=(2,−3,2)ᵀ.
        [0  1  3]
        [0  0  1]

The four quadratic relations of the complex give the five-dimensional length-two quotient; the transpose choice of matrices supplies the given reversal-duality. Write D=Zᵖᵉʳᵖ for the right perpendicular in perf A. Its numerical lattice is χ(z,−)=0. The vectors u=(0,1,−1) and v=(3,−4,2) are an integral basis, with Euler matrix −I₂. Reversal and duality, together with the identification of left and right perpendiculars, interchange the axes contravariantly. An ordinary semilinear descent needs a covariant action.

## The required ambient reflection and the mutation obstruction

Put k=v−u=(3,−5,3). It generates the radical of H−Hᵀ; χ(k,k)=−2 and χ(k,z)=χ(z,k)=0. The covariant ambient isometry which fixes z and swaps u and v is uniquely

    r_k(x)=x+χ(k,x)k.

Indeed it interchanges those two basis elements and fixes z, and z,u,v form a basis since χ(z,z)=1. Also χ(u,z)=χ(v,z)=1. Consequently an ambient symmetry preserving the exceptional summand and exchanging u,v must fix z. A common sign on both exchanged classes changes the corresponding sign on z as well.

Suppose now that an ambient covariant identification is obtained by successive adjacent mutations of the directed full exceptional triple, shifts, and identification of the resulting ordered triple with the original directed presentation. It cannot restrict to a determinant-negative symmetry of D if it preserves ⟨Z⟩.

To see this, use the mutation convention (x,y)↦(y,p y−x), where p=χ(x,y), with its inverse for mutation in the other direction. This differs from other cone conventions only by a sign on a new basis element. It has determinant one on the ordered lattice. Write p,q for the two successive pairings of the triple and r for its long pairing. A mutation permutes the three entries after replacing one, say r, by pq−r. Throughout the orbit

    p²+q²+r²−pqr=−2.

Thus pq−r=(p²+q²+2)/r>0 whenever p,q,r>0. The original triple (3,3,5) has this property, so every normalized mutation and its inverse retain it. Arbitrary shifts inserted along the way merely change the signs of the chosen representatives: mutating signed classes sx,ty gives the same normalized mutated pair with signs t,s. In any returning ordered triple whose three pairings are positive, all final shift parities therefore agree.

Set B=(H+Hᵀ)/2. Its signature is (1,2), as follows from its successive principal minors 1, −5/4, 3/2. The three initial unit-norm projective roots lie in one component of {x:B(x,x)>0}, since every two have positive pairing. In a normalized mutation, B(y,p y−x)=p/2>0 and the new root again has norm one. The corresponding argument for the inverse mutation retains the other shared root. Thus every normalized returning matrix preserves this component. If it sends ⟨z⟩ to itself it has to fix z: B(z,z)=1 and z and −z belong to different components. Its full determinant equals one, so its restriction to χ(z,−)=0 has determinant one. A common odd shift acts by −I on the two-dimensional perpendicular with determinant one as well. A relabelling of the directed endomorphism algebra contributes no additional permutation, since its ordered three-vertex total order is unique.

This also excludes a second duality obtained by composing the supplied duality with these returning mutations and shifts, as a means to obtain the covariant swap. Serre twists give no numerical swap intrinsic to D because its Euler pairing is symmetric and nondegenerate. A usual spherical twist with a nonzero numerical object class is impossible in D: its object's self-Euler would be 0 or 2, whereas every nonzero class has negative norm.

## No old two-term presilting object in D

For every nonzero indecomposable two-term presilting complex T over this three-vertex directed host, χ(T,T)>0. In particular D contains no such complex or shift of one.

Represent T minimally by P→Q. Every component of the differential is radical. If P and Q contained the same projective label, the map P→Q which is an identity between copies of that label and zero on the other copies would give a nonzero element of Hom(T,T[1]). All homotopy boundaries are sums of maps factoring through the differential and have zero residue on that component. Thus the label sets of P and Q are disjoint. If both are nonempty, one set has only one label, since there are only three labels altogether. Every label actually used is incident to a nonzero differential component; an unused direct summand would split off. Directedness then puts every label in P strictly below every label in Q. Hence Hom(Q,P)=0 and Hom(T,T[−1])=0. The positive self-extensions vanish by presilting. It follows that χ(T,T)=dim End(T)>0. The stalk case has the same conclusion. Fullness of D identifies its self-extensions with those in the ambient category, and its Euler form is negative definite. The argument applies to each direct summand of a presilting candidate.

## Converting the duality by tensoring with opposite categories

A covariant equivalence T:Dᵒᵖ→D encodes the given duality. One can use it to interchange a factor D and a factor Dᵒᵖ covariantly, applying T in one direction and T⁻¹ in the other. In any tensor product of copies of D and Dᵒᵖ with an action generated by factor permutations and these conversions, identify each opposite factor with D by T. On the numerical tensor lattices every group element now just permutes the positions. The same conclusion holds if a double application introduces an autoequivalence acting identically on the numerical lattice. This includes Serre factors. Thus the involution on D⊗Dᵒᵖ is conjugate numerically to the usual factor interchange.

For n factors the tensor word basis has binary labels (u or v at each position) and Euler matrix (−1)ⁿI. For even n it restricts positively to every nonzero invariant subspace. For odd n simultaneous exchange of u and v pairs every orbit of words under any subgroup H with a distinct orbit. Indeed factor permutations preserve Hamming weight, and the complementary weight n−w differs from w. The invariant negative-definite space therefore has even dimension, so its Euler determinant is positive.

A further tensor factor can carry an arbitrary H-invariant Euler form. In the odd case the same pairing works for its invariant tensors: the summand for a word-orbit O is represented by the auxiliary space fixed by the stabilizer of a representative word. Its invariant Euler form is the auxiliary restricted form times −|O| on orbit sums. The complementary orbit has the same stabilizer and size. The resulting determinant is a square, positive whenever nonzero. For even n the block sign reduces to that of the auxiliary restricted form. This proof concerns the tensor numerical summand; for the present D it is the entire numerical space in tensor powers. Indeed D is an admissible summand of the three-exceptional host, whose tensor powers have exterior-product exceptional bases. Tensoring the splitting projectors makes the image on K₀ exactly the tensor product of their images. The same argument identifies the tensor summand after adjoining an auxiliary category, since the ambient exceptional host tensored with that category splits K₀ into three copies of its K₀.

These arguments exclude finite tensor/opposite conversions built solely from the single duality and ordinary permutations, and the indicated ambient exceptional-mutation constructions. They do not decide whether D itself has another finite-order covariant symmetry or admits a longer presilting generator.
