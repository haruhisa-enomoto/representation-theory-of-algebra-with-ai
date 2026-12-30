# Penultimate relations and the four-path bound on product images

Date: 2026-11-18T13:08:35+09:00
Agent: Codex /root
Status: proved/agent, without independent audit or owner check.

Let B≠0 be a right coefficient of projective dimension at most one in the [coupled triangular construction](2026-11-18-124512-coupling-the-entire-last-column-and-the-graded-kernel-at-the-two-roots.md). Suppose it has no quotient onto the right simple at four. For a nonzero first product, a finite right regular dimension requires the intermediate left simple T to die under the signed tensor Q, and the minimal right presentation of B must have a first relation at vertex one or two. Every row with its first relations confined to vertices three and four gives infinite right regular dimension even without a hypothesis on the orbit of T. The proof also constructs an active submodule with a genuine relation at three.

## Lower bounds on every product image

Let I be any nonzero left submodule of JP for a projective P and write i_j=dim e_jI. The [last-vertex argument](2026-11-18-130518-every-row-with-its-first-relations-at-the-last-vertex-has-a-field-return.md) gives i₃≥5i₄. We additionally have

    i₂≥2i₃,       i₁≥2i₃,       4i₀>i₃ if i₃>0.

For the first two bounds reflect the columns in JP to the right rows R_b=e_bJ. Through column three their presentations are free. At column one the available generators have word degree zero or one. Filter the word algebra E=Λ(W)⊕Λ(W)s by the number of s factors. Its associated graded is the exterior algebra on the five degree-one generators, by the normal form and sx+xs=d₀x. In the associated graded of the submodule at this column take distinct leading monomials using a term order on the generator copies and the exterior monomials. One may use a fixed order on generator copies followed by lexicographic order on subsets. Multiplying a leading monomial by disjoint generators gives the corresponding leading product, since the order is preserved on disjoint unions. Each degree-one monomial is contained in four pairs and six triples. Each pair contains at most two selected singletons and each triple at most three. Consequently both the pair shadow and the triple shadow have at least twice the initial dimension. For a degree-zero generator the respective shadows have sizes five and ten. The calculation applies separately to each free coefficient coordinate and gives the asserted bounds in the original submodule.

For the bound at zero, label the four exterior generators x₁,…,x₄ and let η_j be their exterior product with x_j omitted, with sign chosen so x_jη_j=ω. From reflected column one to four use the four right multiplications by η_j. They are jointly injective there. In R₀ write an element as Σx_j a_j+s b. At each η_j the coefficient of s is −η_j b. The [corrected quartic relation](2026-11-18-130258-the-quartic-row-relation-and-the-two-boundary-coefficients.md) has coefficient F(U); it contains no nonzero tensor η_j b because the contractions of F(u) span U for u≠0. Thus b=0 if one of the products vanishes, and each further vanishing gives a_j=0. In R₁ the element has the form w₁(Σx_j a_j+s b)+b₁c. Eliminate w₁ at the final vertex. At η_j containing z the s coefficient of the result is −δ(η_j)b, which forces b=0 since D_z=I. With b=0 the j-th result is F(a_j)+η_j c. Its vanishing forces a_j=c=0 by the same coefficient-line argument. In R₂ the starting element is w₂(a); a single η_j containing z gives δ(η_j)a and detects a. The higher rows have no starting space.

This proves i₃≤4i₀. If equality held with i₃>0, the four maps would carry I₃ isomorphically onto four copies of I₀. On the inverse image of a tuple with only coordinate j nonzero, the three other vanishing products force the starting element to have only x_j a_j in R₀ and w₁(x_j a_j) in R₁, with zero components in all R₂ copies. Indeed at least two of the three omitted products contain z. Therefore every element of I₀ would be pure volume in the R₀ coordinates and pure F(U) in the R₁ coordinates. Choose a nonzero such tuple and its preimage. Multiply instead by x_l x_m(s−2z) with j,l,m distinct and z among the three exterior letters. In any nonzero R₀ coordinate the coefficient of the normal generator is a nonzero z-divisible tensor and survives the quartic relation. In a nonzero R₁ coordinate its s coefficient after elimination is δ(x_j x_l x_m)a_j, nonzero by D_z=I. Either conclusion contradicts the description of I₀. This proves strictness.

## Relations at three and four

Use a minimal presentation of B. Write n_j for the number of generators at j and m_j for first relations there, with all m_j=0 for j<3 for this paragraph. The absence of a quotient at four gives n₄=0. Retain G,v,q,w,A and r=(dim B)ᵀG⁻¹ from the [determinant calculation](2026-11-18-130518-every-row-with-its-first-relations-at-the-last-vertex-has-a-field-return.md). For either finite regular side wᵀdim B=0, so rv=0. Eliminating n₃−m₃ gives

    r = Σ_{j=0}² n_j (e_jᵀ−(v_j/4)e₃ᵀ) + m₄(e₃ᵀ/4−e₄ᵀ),
    rq = (3n₀+8n₁+6n₂+m₄)/4 > 0.

Vanishing of the numerator would require a nonzero minimal presentation with equal numbers of generators and relations at three and no other terms. Such a presentation cannot be minimal. The argument with the two reciprocal roots in the preceding note now gives dim M′=ℓv and determinant one. In particular all iterated field coefficients for M′ have Euler characteristic zero.

If the product image I has i₃>0, its Euler characteristic against B is positive. This follows by pairing the displayed expression for r with dim I and applying all four inequalities above; the last summand uses i₃/4>i₄. The surjection M′→I is onto on ordinary tensors. Since B has projective dimension at most one, the first Tor map then has a nonzero kernel. If i₃=0 and some n_j>0 with j≤2, take the first ordinary J-power of I that reaches the smallest such j, using power zero if that vertex already occurs. All previous coefficient complexes for I vanish, and at that power it is ordinary and nonzero since both relation spaces are still out of support. As in the last-vertex argument, an earlier nonzero coefficient for M′ already returns, or its comparison at this first nonzero target has a positive-shift kernel. If all generators start at three then m₃=0 by minimality and the last-vertex argument applies directly. Thus the intermediate component of every input returns in a fixed positive shift after at most five signed tensors.

The five original and the intermediate regular cones have nonzero p components. For the originals, the four row vectors in the displayed expression for r pair strictly negatively with each old row dimension vector in the preceding note. At p the characteristic is 1−rGrᵀ. If S has those four row vectors in their displayed order, multiplying 16 S G Sᵀ gives

    [[−23,−76,−74,−21],[−36,−128,−136,−44],
     [−14,−56,−68,−26],[−1,−4,−6,−3]].

Hence rGrᵀ<0. All six right primitives have infinite injective dimension when the graded test permits finiteness.

## Why earlier relations require death of T

Allow relations at one or two and suppose one occurs at b≤2. In Ext¹(B,J) project the target of the Hom differential onto a copy of J e_b corresponding to such a relation, and take the resulting cokernel. It is a quotient of Ext¹(B,J). Only generators of index strictly below b can contribute to this copy, by minimality. Their Hom terms J e_a have highest possible vertex a+1≤b; the quotient therefore retains the two-dimensional row b+1 of J e_b. It has zero fourth row since b+1≤3. In particular it is a nonzero module that cannot be generated at vertex four.

On the other hand Ext¹(Hom(P,J),J) is a quotient of copies of J e₄ by the old right presentation, hence is generated at four. Its restriction along h cannot surject onto Ext¹(B,J). At some original vertex d the field map obtained by tensoring h with D(e_dJ) has a nonzero kernel on degree one. The [regular comparison](2026-11-18-125256-the-intermediate-simple-and-the-ordinary-extension-tests-for-every-balanced-partial-row.md) then splits a shift of T off that regular cone. Consequently finiteness requires eventual Q-death of T. A minimal first relation at zero is impossible.

## An embedded coefficient with a penultimate relation

Take γ=e+f, x=s+h and g=γx in E₂. Then x²=d₀h=−ef, so gx=0. The three-form γ d₀γ=−4efh is nonzero. If g(b+c s)=0 for b exterior and c a scalar, the coefficient of s gives b=ch+tγ for some scalar t. Multiplying now gives tγ d₀γ, hence t=0. Thus kx is the whole linear annihilator of g. The element x has zero right annihilator in degree one, since x(b+c s)=0 forces b=ch and then c d₀h=0.

In a fixed coefficient line of R₀ the word algebra is free through column four: the quartic relations have no nonzero decomposable coefficient. At four, g E₂=γ E₃. Its s coefficients from pure degree-two words are all γΛ²W, of dimension three. Its pure part contains (gγ)z, a nonzero volume, and γ E₃ itself has dimension four. At three g E₁ has dimension four and lies inside the six-dimensional γ E₂. Choose any one vector in γ E₂ outside g E₁. Define B at two by kg, at three by adjoining this vector to g E₁, and at four by γ E₃. All arrow products stay inside B. It is an actual right submodule of R₀ with vector (0,0,1,5,4). Its minimal presentation is

    0 → G₃ ⊕ G₄⁶ → G₂ ⊕ G₃ → B → 0.

The relation at three is x on the first generator. Its image is a free G₃ since x kills no degree-one word. The remaining kernel at four has dimension six after this image is removed and can be chosen as a vector-space complement, giving the asserted presentation. The row inclusion gives a nonzero triangular action for P=Γe₀. This example has an actual earlier relation even though its projective Euler row e₂ᵀ−6e₄ᵀ coincides with that of a presentation having relations only at four.

## Canonical implications

For an ordinary right row of projective dimension at most one with no quotient at four, passing the first-product test and absorbing all shifts of an immortal intermediate simple are incompatible. Any counterexample in this class must kill that simple and have a relation at one of the first two interior vertices. The inequalities on the old product image apply independently of the projective dimension of the row.
