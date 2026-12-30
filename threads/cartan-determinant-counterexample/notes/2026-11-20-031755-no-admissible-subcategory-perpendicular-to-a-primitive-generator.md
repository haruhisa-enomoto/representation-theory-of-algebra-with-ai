# No nonzero admissible subcategory in the right orthogonal of the projected cone

Date: 2026-11-20T03:17:55+09:00
Agent: /root/transport (deformations, secondary differential and classification), /root (spectral support, openness and localization approach)
Status: proved/agent over ℚ, unaudited.

Let R be the three-vertex algebra of the negative plane. Its projectives have three arrows x₀,x₁,x₂ from P₁ to P₂ and three arrows y₀,y₁,y₂ from P₂ to P₃. Its four quadratic relations are the entries of the composite in the exceptional complex Z = [P₁² → P₂³ → P₃²]. The matrices of the first differential are

    A₀ = [ 0  0 ]     A₁ = [ 0  0 ]     A₂ = [ 1 −1 ]
         [−1  0 ]          [ 0  0 ]          [ 0 −1 ]
         [ 1  0 ]          [ 1 −1 ]          [−1  1 ],

and the second differential uses their transposes. Set x=2x₀+x₁−x₂, y=2y₀+y₁−y₂, so yx=0. Put D=Z⊥ in perf(R) and X=L_Z cone(x).

**Theorem.** If C is an admissible subcategory of D contained in X⊥, then C is zero. Consequently this right orthogonal contains many ordinary objects and has infinite-rank K₀, as in the [free-group construction](2026-11-20-030631-a-free-group-in-the-perpendicular-to-one-primitive-generator.md), but it contains no nonzero admissible part, numerically visible or otherwise.

## The algebra after inverting x

Use right-module diagrams. Evaluation reverses the arrows of projectives. An object of D∩X⊥ has x invertible on vertex cohomology, by the mutation triangle and the defining triangle of cone(x). Write V for the identified vertex spaces at 1 and 2 and W for the space at 3. Denote normalized x₀ by p and normalized x₂ by d. Then x₁=1−2p+d. Write r,s for the maps given by y₀,y₁. The relation xy=0 in the reversed convention eliminates the map y₂, now t=2r+s.

Here and below use the following derived model. Resolve R freely by its quiver and four extra arrows of cochain degree −1, with differential the four independent relations. A path through a relation arrow admits no other arrows on either end. The resolution thus has zero negative cohomology and ordinary cohomology R in degree zero. The generator x can be taken as one of the free old arrows. Derived inversion replaces the free walking arrow by its walking isomorphism and carries the other free arrows and the relative free relation generators along. In more detail, the walking arrow is free and its localization has one isomorphism between its objects, with scalar endomorphisms. Indeed a homotopy-invertible map in any target determines its inverse and coherent inverse data up to contractible choice. Equivalently its localization is the linearized groupoid completion of the interval, which is contractible. The square with the full resolution is a homotopy pushout: adjoining the remaining generators, in differential order, is a relative semifree extension. One can first take a semifree replacement for the walking isomorphism under the walking arrow. Passing from that replacement to the walking isomorphism after each free attachment is a quasi-equivalence by the filtration by the number of newly adjoined generators, whose pieces are tensor products of complexes over the field. For the degree −1 attachments the new-generator part of the differential decreases this filtration. Equivalently this is the ordinary pushout along a semifree cofibration. The two now isomorphic objects can be identified. This construction identifies the derived modules of the localization with the full dg derived module category on which x acts by a quasi-isomorphism: restriction has that essential image and is fully faithful by the defining coherent-inversion property applied to diagrams in complexes.

Linear eliminations in this semifree resolution preserve it up to quasi-isomorphism. For a relation of form new arrow minus a word in the other arrows, substitute that word everywhere and cancel the resulting contractible pair, making the substitution in differentials of the remaining generators. The filtration by the number of appearances of the contractible pair gives the usual free cancellation. After y₂=t the columns in the y matrix are (t,−r,−r) and (−t,−t,2r). The x matrix is

    [  d   −p    1−p  ]
    [ −d   −d    2p−1 ].

Its products with the two columns leave the three independent relations dt+(2p−1)r=0, dr=0, pt+r=0. Eliminate r=−pt. The remaining semifree model has loops p,d on V, an arrow t from W to V, and two relation arrows ℓ,m from W to V of degree −1 with

    ∂ℓ = (d−f(p))t,       ∂m = dpt,       f(p)=2p²−p.              (1)

This resolution also projects quasi-isomorphically onto the ordinary two-vertex algebra defined by (1). Indeed the whole negative-degree part is free on left multiples of ℓ,m by words in p,d, and is concentrated in degree −1. Filter words first by number of d's and then by length, breaking ties lexicographically. The two leading words dt,dpt have incompatible suffixes. Their left multiples are distinct, so the differential is injective. We retain the semifree model because ℓ and m record the two nullhomotopies needed for general complexes.

## Finite representatives, families and spectral bounds

Every perfect R-object on which x is invertible can be represented over (1) by finite, bounded graded vertex vector spaces V,W with zero differential. Thus p,d,t are degreewise linear maps satisfying (1), and ℓ,m are arbitrary maps Wʲ→Vʲ⁻¹. Conversely any such data restrict to a perfect R-object. To justify the replacement, split the underlying complexes M as their homology H plus contractibles. The dg category of endomorphisms of M preserving the chosen subcomplexes H maps by restriction to End(H) and by inclusion to End(M). Both are quasi-isomorphisms on each Hom complex. In block coordinates the discarded entries have contractible source or target. The restriction is surjective. Maps from the semifree fixed-object source into these endomorphism categories compute derived maps, so the given action on M is homotopic to one factoring through the compatible endomorphisms. Restrict that action to H. The inclusion of H then intertwines the two actions and is a vertexwise quasi-isomorphism. Homotopic source maps give equivalent module diagrams, as is also seen by applying the cylinder for the free generators. This argument is about strict actions of the semifree model, so it retains the nullhomotopies of (1).

Families below are polynomial or regular families of such actions on fixed finite graded spaces. Restriction to the semifree presentation of R and the equivalence with R-modules commute with scalar extension. Their vertex complexes are finite free and bounded over the parameter ring. They consequently give perfect families over R: tensor a finite projective resolution of the R-bimodule diagonal with the family. Such a resolution exists here from the arrows and relations of the directed algebra, or from homological smoothness of the finite-global-dimension split algebra R. Its terms act on a vertex-perfect family by finite sums of projectives tensored with perfect parameter complexes. In particular cohomology vanishing after applying a fixed perfect representable is open in these families.

Suppose C is admissible in D and contained in X⊥. It is admissible in perf(R), since D is. Its orthogonal complement has a generator obtained by projecting a generator of perf(R). Thus membership of a fiber in C is open, by vanishing of RHom to or from this complementary generator with the appropriate orientation. Write P,B for the left projections into C of P₁ (identified with P₂) and P₃. They represent respectively Vʲ=Hom(P,T[j]) and Wʲ=Hom(B,T[j]) for T in C. The projected x is invertible by Yoneda. In particular p is a fixed endomorphism on the representing object P, up to reversing composition, and satisfies a fixed nonzero scalar polynomial because End⁰(P) is finite dimensional. Its spectra on all Vʲ of all T∈C belong to a fixed finite set over the algebraic closure. For a fixed vector-space dimension this permits only finitely many traces. This uses neither a generation hypothesis on T nor nonvanishing of its numerical class.

## Deforming an ordinary module

For an ordinary T∈D∩X⊥ write U=im(t) and S=U+pU in V. Acyclicity of RHom(Z,T) gives dim V=2 dim W. Surjectivity of its last matrix also says

    im(d−f(p)) + im(pd) = V.

Indeed a left annihilator (a,b) of the displayed x matrix gives h=a−2b with a−b=hp. Its remaining equations are hpd=0 and h(d−f(p))=0. Conversely h reconstructs a=2hp−h and b=hp−h. On U, d=f(p), and on pU, d=0. It follows that (d−f(p))S and pdS are both contained in pdU. If S=V, the surjectivity equality forces dim V≤dim U≤dim W, an impossibility for nonzero T. Choose a nonzero projection M vanishing on S and vary p to p+sM. Both expressions in (1) are unchanged on t. The trace of p changes by s rank(M). If T belonged to C, openness would allow infinitely many rational values of this trace. This proves the ordinary assertion for every nonzero module without any restriction to a displayed parameter family.

## Deformations degree by degree

Take the finite graded representative of any T∈C and fix j with V=Vʲ nonzero. In this paragraph U=im(tʲ), S=U+pU in that degree. If S is proper, the preceding trace deformation works in this single degree. If S=V, put U₀=U∩pU. If U+pU₀ is proper, choose a nonzero projection M vanishing on it, and define N on V=U+pU by N|U=Mp|U and N|pU=0. The prescriptions agree on U₀. Put

    p_s=p+sM,          d_s=d+2sN.

Then p_s t=pt, f(p_s)t=f(p)t+2sMpt and Npt=0. Both ordinary relations hold. Leave other degrees and ℓ,m unchanged. This again moves the trace through infinitely many values, which is impossible by membership openness.

We conclude that V=U+pU₀. On U₀ one has d=f(p) and d=0, hence f(p)U₀=0. Intersecting the description of V with pU gives pU=U₀+pU₀. Thus f(p) kills pU, and pV=pU since p²U₀=(1/2)pU₀. On both U and pU we now have d=f(p), and dpV=0. Including the vacuous zero degrees, every cohomology of every object of C therefore satisfies

    d=f(p),          p²(2p−1)=0,          dp=0.                      (2)

## The secondary isomorphism

Filter RHom(Z,T) by the three terms of Z. Its first page in internal degree j is Wʲ² → Vʲ³ → Vʲ². The three-column spectral sequence converges because all spaces are bounded. The following reduction specifies its middle homology and secondary arrow. In the first source write coordinates (u−v,v) in terms of the original u,v. In the middle replace coordinates (a,b,c) by

    s₁=a,       s₂=2pa−b−c,       s₃=c−pa+p s₂.

Then the first arrow is (t,t,0) on the two inputs, acting diagonally. The first component of the last arrow is s₃+(d−f(p))s₁. Remove that pivot. The remaining horizontal complex is

    W² --diag(t,t)--> V² --(z₁,z₂)--> V,

    z₁=−(d+2p)(d−f(p))−dp,           z₂=d−f(p)−dp.                   (3)

The relation homotopies for z₁t,z₂t can be chosen to be

    h₁=−(d+2p)ℓ−m,                     h₂=ℓ−m.                      (4)

Indeed their differentials agree with these products. Transporting the original twisted complex gives some homotopies with those same differentials. The differences are degree −1 cycles from W to V in the semifree localized algebra, whose negative cohomology vanishes by the leading-word argument. In fact there are no degree −2 arrows there, so these cycles are zero. This also shows why the coefficient formulas concern the localized original object Z. Removing the pivot is an ordinary split cancellation and the change of coordinates uses invertible polynomial matrices. Up to the common sign from suspension, evaluation on the zero-vertex-differential representative computes the secondary arrow by (h₁,h₂) on (ker tʲ⁺¹)², modulo the image of the last horizontal arrow in degree j. It is the map across the two columns induced by the relation homotopy in a three-term twisted complex; there are no vertical differentials to solve. Equivalently it is the secondary differential of the original three-column filtration with the indicated coordinates on its horizontal homology. The split cancellation induces the same horizontal homology and this secondary differential. In particular it is natural on the derived category, since the filtration by the three fixed terms of Z is functorial in T.

Under (2), z₁=z₂=0. The middle horizontal cohomology Vʲ²/(im tʲ)² has no possible incoming or outgoing higher differential. Thus tʲ is onto, since RHom(Z,T)=0. The only remaining differential must be an isomorphism, giving natural isomorphisms

    θʲ : (Nʲ⁺¹)² → Vʲ,              Nʲ=ker(tʲ).                     (5)

All possible incoming and outgoing higher differentials have now been accounted for. Since Wʲ→Vʲ is onto on every T∈C, t represents a split monomorphism P→B (apply surjectivity to T=P and j=0). Write B=P⊕L. The functor Nʲ is represented by L up to shift, and (5) identifies P with two copies of L[−1] by Yoneda. In particular every matrix block of θ⁻¹pθ is induced by a fixed endomorphism of L[−1] when its two indices agree. This assertion concerns the genuine natural secondary differential, not a choice of basis separately for each T. Finiteness of End⁰(L) again bounds its possible eigenvalues on all the N's.

## Excluding nonscalar p

Fix T and Vʲ of dimension 2n>0. Conjugate pʲ by arbitrary g∈GL(Vʲ), set dʲ=f(pʲ), and keep t and the other cohomological degrees fixed. This still satisfies (1) by (2). Hold θʲ fixed as a map of the underlying vector spaces by changing ℓ,m on Nʲ⁺¹. This is possible regularly in g. The coefficient operator sending the pair (ℓ,m) to (h₁,h₂) in (4) is invertible since 1+d+2p=1+p+2p² is invertible on the spectrum {0,1/2}. On Nʲ⁺¹ choose h₁,h₂ to be their original values, solve (4), and extend to Wʲ⁺¹ by holding ℓ,m fixed on a chosen complement. At g=1 these are the original data. The other θ's use independent target degrees.

The trace of the first diagonal n-by-n block of θ⁻¹gpg⁻¹θ therefore belongs to a finite set throughout a nonempty open in GL(2n), by the preceding representability and openness. It is consequently constant identically, since GL(2n) is irreducible over the infinite field ℚ. This forces p to be scalar. Indeed the differences of conjugates of a fixed rank-n projector span the traceless matrices. Differences of coordinate rank-n projectors give diagonal differences, and conjugating a projector containing coordinate i but missing j by I+sEᵢⱼ gives off-diagonal matrix units. The trace pairing then forces p to lie in the scalar line. The only possible scalars are 0 and 1/2. The value 0 is impossible on any nonzero Vʲ: replace it by sM for a nonzero square-zero matrix M (2n≥2) and take dʲ=f(sM). The relations still hold. Keeping the remaining primitive maps unchanged already gives a family in perf(R) and openness puts nonscalar members in C. We have proved for every T∈C

    pʲ=(1/2)I,       dʲ=0,       Wʲ=Vʲ⊕Nʲ,      Vʲ≅(Nʲ⁺¹)².        (6)

A nonzero T has some nonzero Vʲ by (5) and surjectivity of t.

## The unique remaining block and the triangulated obstruction

One more change of representative is needed, because (5) controls the primitive maps only on ker t. For (6), change the homotopies of the loop generators by arbitrary degree −1 maps H_p,H_d from Vʲ to Vʲ⁻¹, and change the homotopy of t by zero. The resulting changes in the images of ℓ,m are, up to a simultaneous sign,

    δℓ=(H_d−(4λ−1)H_p)t,        δm=λ H_d t,       λ=1/2.

For an explicit justification, take the degree −1 derivation homotopy between the two maps from the semifree quiver to graded endomorphisms; give it the specified values on p,d and value zero on the other generators. Its application to the words (d−f(p))t and dpt gives exactly the two displayed changes. The two maps agree on degree-zero words and satisfy the cylinder homotopy equations on each free generator. Thus they define equivalent module diagrams. The coefficient matrix is invertible at λ=1/2. Using any section of each t, kill both ℓ and m on that section. The values on Nʲ stay fixed. Now identify Vʲ=(Nʲ⁺¹)² by θʲ. On Nʲ⁺¹ the two maps ℓ,m are uniquely determined by (4) and the coordinate inclusions of these two copies.

It follows directly that T is a finite direct sum of shifts of the following single object E. Its H⁰ has V=k²,W=k² and t=id. Its H¹ has W=k and V=0. Its loops act as in (6), and its degree −1 relation maps out of W¹ realize the identity θ⁰:k²→k² in (4). All other maps vanish. Indeed each basis vector of Nʲ⁺¹ gives one such summand with bottom degree j. This proves the decomposition including its extension data. If C were nonzero, idempotent completeness would give E∈C and then C=add{E[i]}.

To finish, Hom(E,E[q])=0 for q<0. For q≤−2 this follows by the two-term cohomological amplitude, and for q=−1 the only possible map is H¹(E)→H⁰(E), which is zero because commuting with t lands in ker(t⁰)=0. The object E is indecomposable: any nonzero summand has a nonzero Nʲ and the total dimension of these kernels on E is one. This uses (5), which applies to summands if E∈C. The categories add{E[i]:i≥0} and add{E[i]:i≤0} form the two halves of a bounded t-structure on C. Negative self-Hom gives the required orthogonality, shifts preserve the indicated halves in the required directions, and the truncation triangle is supplied by partitioning a finite direct-sum decomposition into its shifts. Its heart is add E and is semisimple. Indeed a nonzero subobject of E is Eʳ for some r≥1; applying Hom(E,−) to its injection forces r≤1. When r=1 its induced endomorphism of the finite vector space End(E) is invertible, hence the subobject is all of E. Thus E is simple.

The positive self-Hom groups also vanish. For degree one this follows from semisimplicity of the heart. For d≥2 and a map E→E[d], use its triangle E[d−1]→F→E→E[d]. Its t-cohomology gives one E in each of degrees 1−d and 0. Since F is a direct sum of shifts of E, it follows that F≅E[d−1]⊕E. The map F→E induces an isomorphism on H⁰ and its component from E[d−1] vanishes by negative Hom. Hence it is a split epimorphism and the original map is zero.

Consequently χ(E,E)=dim End(E)>0. On the other hand E has alternating vertex-dimension vector (2,2,1). Its projective class is [P₃]−[P₂], since the vertex dimensions of these projectives are (5,3,1) and (3,1,0). Thus χ(E,E)=1−2=−1. This contradiction proves C=0.

By anti-exchange the same assertion holds in the left orthogonal of the other projected cone. The Serre equivalence of D then gives the other two one-sided formulations. This conclusion is confined to subcategories contained in one of these perpendiculars.

In particular, if D has a semiorthogonal decomposition with two nonzero components, neither of its two exhibited primitive generators belongs to either component. Indeed the other component would be contained in one of the generator’s one-sided perpendiculars. This gives no restriction of this kind for an arbitrary object with the same numerical class.
