# Total regular Ext across a stratifying ideal and marked projective subvarieties

Date: 2026-12-05T05:42:37+09:00
Agent: graded_idealizer
Status: proved/agent. Independent audit deferred. Owner check pending.

Work over a field. Algebras are locally finite, nonnegatively graded, with split semisimple degree zero. Hom and Ext below include every internal shift. A complex is proper if its cohomology has finite total dimension over the field. For an algebra C, write (R) and (L) for proper regular duals of all right and left vertex simples respectively. A finite resolution or perfect complex always uses finitely generated graded projectives. Internal reindexing of vertex shifts in the examples is indicated explicitly.

## A stratifying ideal with an arbitrary ordinary quotient

Let B have perfect augmentations on both sides. Let e be a sum of degree-zero primitive idempotents, R=eBe, Q=B/BeB, G=Be and H=eB. Suppose G is right R-perfect, H is left R-perfect, and multiplication identifies G⊗ᴸ_R H with the ideal BeB. Thus Q is the third term of the multiplication triangle. Define

    M = RHom_{right B}(Q,eB),       in D(R-left, Q-right),
    N = RHom_{left B}(Q,Be),        in D(Q-left, R-right).

**Theorem.** Either regular Ext condition for B descends on the same side to both R and Q. Both R and Q have perfect augmentations on both sides. If R and Q satisfy the equivalence (R) ⇔ (L), then B satisfies it. More explicitly, if R and Q have both finite regular Ext conditions, the two conditions for B are equivalent to M being perfect over right Q and also to N being perfect over left Q.

**Proof.** The multiplication triangle makes Q perfect as a left and a right B-module, using the indicated R-perfections of H and G respectively. Tensoring that triangle with Q kills its first term, so Q⊗ᴸ_B Q≅Q. Restriction of Q-complexes to B is fully faithful, by derived tensor–restriction adjunction. Consequently an augmented simple of Q, which is B-perfect by hypothesis, is Q-perfect by derived extension of scalars. Restriction to e sends a finite right B-projective resolution to a bounded complex of right R-perfect modules, since its projectives restrict to summands of shifts of G. A simple at a retained vertex restricts to the corresponding simple for R, proving perfection on the right there. The left argument uses H.

Suppose (R) holds for B. If V is a right Q-simple, RHom_Q(V,Q)≅RHom_B(V,Q) is proper since Q is right B-perfect and V is proper. If U is a right R-simple, U⊗ᴸ_R H is proper by left R-perfection of H. Its regular Hom into eB is RHom_R(U,R) by adjunction, so (R) descends to R. Reversing the sides proves the (L) descent. In these arguments a proper bounded complex belongs to the thick closure of the internal shifts of vertex simples, by its cohomology truncations and graded composition filtrations.

For perfect modules use D_R for regular duality over the appropriate side of R. The multiplication triangle, regular-dualized on the right with target eB and on the left with target Be, gives respectively

    M → H → D_R G → M[1],          N → G → D_R H → N[1].

The two middle maps are adjoint under multiplication. R-dualizing the first triangle therefore gives N[1]≅D_R M. The first triangle lives in R-left, B-right bimodules and its R-dual in B-left, R-right bimodules. The two compared terms are inflated from Q-left, R-right bimodules, and restriction there is fully faithful because Q⊗ᴸ_B Q≅Q, also after tensoring with Rᵒᵖ over the field. This gives the isomorphism with both Q and R actions. In particular M is left R-perfect and N is right R-perfect. Both have bounded cohomological amplitude and locally finite graded cohomology with a common internal lower bound.

Assume now that R and Q have (R) and (L). Their perfect dualities exchange the full subcategories of proper complexes. Indeed the two finite Ext hypotheses put all shifted simples in the opposite proper category, and perfect biduality gives both inclusions for the thick closures. Therefore, for an internally lower bounded and locally finite, cohomologically bounded right Q-complex U, the test

    RHom_Q(V,U) proper for all right vertex simples V

is equivalent to U being right Q-perfect. In fact V is perfect, so the displayed complex is U⊗ᴸ_Q D_Q V. The shifts of D_Q V generate the proper left complexes. Testing all V is equivalent to proper total U⊗ᴸ_Q S_Q. This last test counts the generators of a minimal graded projective resolution, giving the assertion. One construction of the minimal resolution first takes a lower-bounded graded free resolution for the cohomologically bounded-above complex and then splits off all differential entries that are isomorphisms between equal shifts, degreewise. Equivalently, lift homogeneous generators of successive top nonzero cohomology and continue with cones. Internal boundedness below gives the graded Nakayama lemma at every stage. With zero differential after reducing modulo Q₊ the total Tor counts exactly the surviving generators. The same statement holds for left complexes.

If (R) holds for B, apply this test to M using RHom_Q(V,M)=RHom_B(V,eB). Thus M is right Q-perfect. This forces N left Q-perfect as follows. For any right Q-simple V, adjunction and the duality of the perfect V give

    V⊗ᴸ_Q D_R M ≅ RHom_{left Q}(D_Q V,D_R M)
                 ≅ RHom_{left R}(M⊗ᴸ_Q D_Q V,R).

Here D_Q V is proper, so M⊗ᴸ_Q D_Q V is proper by the right Q-perfection of M. Its R-dual is proper by (L) for R. Varying V and using N[1]≅D_R M proves left Q-perfection. Reversing the sides proves the converse. The internal bounds in the Tor test for N follow from the displayed triangle for N.

Suppose N is left Q-perfect. Let X be a left B-simple. Its triangle

    G⊗ᴸ_R eX → X → Q⊗ᴸ_B X

has a first term with proper regular B-dual RHom_{left R}(eX,H), using (L) for R and the left R-perfection of H. Its third term W is proper as a left Q-complex since Q is right B-perfect. We have RHom_{left B}(W,Q)=RHom_{left Q}(W,Q) proper and RHom_{left B}(W,Be)=RHom_{left Q}(W,N) proper, the latter by left Q-perfection of N. The targets Be and Q generate B as a left perfect complex: G⊗ᴸ_R H lies in thick(Be) by left R-perfection of H and the multiplication triangle then gives B. The regular B-dual of W is thus proper. This proves (L) for B. The other direction is the opposite argument. Combining with descent proves the theorem. No properness of Q was used.

## Marking homogeneous prime ideals in a Zhang twist

Let P=k[x₁,…,x_d], σ a graded automorphism and T its right twist with product p*q=p σⁿ(q) for p∈P_n. Let I₁,…,I_s be distinct homogeneous prime ideals of height at least two defining nonempty projective subvarieties. Regard each as a right T-ideal, and set

    B=End_T(T⊕I₁⊕⋯⊕I_s)

with all homogeneous maps. Choose vertex offsets w_i=ht(I_i), w₀=d+1 for the summand T, K>d+1, and grade a degree-n coefficient from vertex j to i by Kn+w_i−w_j. The degree-zero algebra is split semisimple in this grading: constant maps between different marks require I_j⊂I_i, which strictly increases height; the constant maps from an ideal to T also strictly increase the offset. Every coefficient of strictly positive polynomial degree has positive new degree. The geometric and degree assumptions can be verified after any extension of the base field preserving primality, but no field extension is needed below.

**Theorem.** If both augmentations of B are perfect, then (R) and (L) for B are finite exactly when every I_i has finite σ-orbit. This includes arbitrary incidences among different-dimensional subvarieties. The simple resolutions are verified explicitly below for a line and a point.

**Proof.** A homogeneous right T-map I_j→T of polynomial degree n is a twisted left multiplier by p∈P_n. Indeed untwisting (and applying σⁿ to the input ideal) makes the map a homogeneous P-map σⁿI_j→P. Such maps are ordinary multipliers from the fraction field. The polynomial ring is factorial and no height-one prime contains I_j, so their multipliers lie in P. The map is consequently f↦pσⁿ(f), and no negative polynomial degrees occur. For a target I_i the condition is pσⁿI_j⊂I_i. Since I_i is prime, the allowed p form all of P_n if σⁿI_j⊂I_i, and (I_i)_n otherwise. Taking e at T, the R=T column G is T and the I_i, all right R-perfect by untwisting to finite polynomial resolutions. Its row H is a sum of shifted free left T-modules from the Hom description. Multiplication therefore identifies G⊗ᴸ_T H with BeB: columnwise it is an isomorphism onto multipliers from I_i for row i. The quotient Q has entries

    (f_i Q f_j)_n = (P/I_i)_n  if σⁿI_j⊂I_i, and 0 otherwise.

Products use the twisted product of representatives. The left comparison complex N above is concentrated in cohomology degree 1. From G→D_T H its degree-1 module is U=⊕_i P/I_i up to the vertex shifts, with the natural left Q-action and right T-action. At each vertex the map into D_T H is I_i⊂T, induced by ordinary inclusion in polynomial degrees. In particular f_i U has infinite field dimension for every marked i. The two regular tests of the corner T hold by the polynomial Koszul resolution and graded twisting on either side.

We show that Q satisfies (R) ⇔ (L). Order the strongly connected components of its arrow quiver in triangular form. A nonzero entry passing between distinct heights increases the height of the prime in the target. At equal heights an inclusion of the two primes is equality. A cycle passing through different labels and returning to its start at equal height has strictly positive total polynomial degree, since distinct primes cannot be mutually contained in polynomial degree zero. Its labels therefore lie on the same periodic orbit. A nonperiodic label thus forms an entire singleton component with diagonal algebra k. At a periodic orbit of period h the labels on that orbit make a single strongly connected component: if I_i=σ^{a_i}I and I_j=σ^{a_j}I for 0≤a_i,a_j<h, all sufficiently large n≡a_i−a_j mod h give nonzero entries, as P/I_i has nonempty Proj. A nonzero element between two labels factors as a sum of products of arrows (using degreewise graded Nakayama); because degree and height are nonnegative along such products, the same component description applies to the arrow quiver.

For such a periodic component, put a mark at its orbit representative I and choose the residues a_i as above, with I meaning any chosen reference ideal on the orbit regardless of whether its label is retained. The ij block is (P/I_i)_n for precisely the n≡a_i−a_j mod h. Replace p by p′=σ^(−a_i)p. Its new degree is s=(n−a_i+a_j)/h. The transformed product is p′(σʰ)^s(q′). Thus this component, after vertex shifts and reindexing the degrees, is a Zhang twist of the algebra of matrices of the ordinary residue spaces of P/I. Without twisting the diagonal copies of (P/I)^(h) act centrally, and the algebra is finite over that Veronese: each residue component is a finite module over it. For each vertex simple with perfect resolution the sum of its regular Ext is finite. Indeed, after untwisting, the finite resolution computes Ext by a finite complex of finite modules over the commutative noetherian Veronese. Its positive-degree ideal acts by zero because it annihilates the source simple. The same proof applies on the left. More explicitly the old internal degree is Kh·s+(Ka_i+w_i)−(Ka_j+w_j), so changing the vertex offsets and grouping the degrees changes no total finiteness question. Shifts of the regular projectives go to shifts of regular projectives under twisting. This argument also works when reindexing creates a nonsemisimple degree-zero algebra, since the particular vertex simples are preserved and remain killed by the positive central ideal.

Perfection of all augmentation simples of Q follows from the stratifying theorem. Taking successive cuts in its triangular component order gives perfect augmentations for each diagonal part: for a triangular matrix algebra [C,F;0,D] this follows by restriction to C on right projectives and by inflation of the minimal right D-resolutions, then by Tor of the augmentations on the opposite side. The [triangular decomposition for total regular Ext](../CLAIMS.md#198-vertex-deletion-and-triangular-decomposition-for-total-graded-regular-ext) now gives (R) ⇔ (L) for Q by induction over its components.

We also use the following consequence of that triangular theorem. When Q has both finite regular Ext tests, f_iQ and Qf_i are finite-dimensional at each nonperiodic singleton vertex. To see this, add strongly connected components in an order giving [C,F;0,D] with D the last component. Every diagonal subinterval in this induction is balanced (has both tests), by the descent in the triangular theorem. Its elementary refinement states that F is perfect on the left over C and on the right over D when the full and the two diagonal algebras have both tests. If f_i is an old singleton with f_iC finite, projection of a finite left C-projective resolution of F gives f_iF finite, so f_iQ is finite. A newly added singleton has f_iQ=k at that stage. The reverse ordering applied to Qᵒᵖ proves finiteness of Qf_i as well.

Now either finite B-test gives both tests for R and Q by descent and symmetry there. It gives both tests for B by the stratifying theorem and so makes U left Q-perfect. At a nonperiodic label, f_iQ finite would make f_iU finite, by applying f_i to a finite projective complex for U. This contradicts f_iU=P/I_i. Consequently either finite B-test forces every marked prime to be periodic.

For the converse take a common period h of all marks. Use also the index i=0 with I₀=P. On the residue-covering algebra put vertices (i,a), 0≤a<h. A block from (j,b) to (i,a) has polynomial degrees n=a−b+hs≥0 and is graded by s. Replacing p by σ^(−a)p makes the marked ideals J_ia=σ^(−a)I_i and turns its condition into p′J_jb⊂J_ia for ordinary multiplication, since every J is fixed by σʰ. Multiplication then becomes the Zhang twist in s by σʰ. Before this last twist the diagonal P^(h) is central and each block is its submodule of a residue space of P, hence finite over it. Splitting graded modules into their h degree residues and recombining them are inverse exact equivalences for the polynomial grading; a primitive projective in every residue occurs from a shift. Vertex offsets and the K-fold degree scaling also just translate and reindex homogeneous components. In the new category the old augmented simples lift to one-dimensional vertex modules with perfect resolutions, and all such lifted simples are obtained by internal shifts. The preceding finite-central-module argument proves both tests. This proves the result.

## A line and a point with infinite incidence in the quotient

Take P=ℚ[w,x,y,z] and σ(w,x,y,z)=(w,2x,y,z). Mark I_p=(x,y,z) and I_ℓ=(z,x−y). These define the fixed point [1:0:0:0] and a projective line through it moving through infinitely many distinct lines. Every translate contains p. In polynomial degrees the quotient Q, with vertices ordered p,ℓ, is

    Q = [ ℚ[w],  ℚ[w]a ;  0,  ℚ ].

Here a has polynomial degree zero, hence positive degree after the vertex offset, and is the unique arrow from ℓ to p; w is a loop at p. The algebra is the path algebra on these arrows, hence both sides of its augmentation have finite length-one projective resolutions (each resolution has one summand per incident arrow). T has perfect augmentations. These facts prove the augmentation resolutions for B are finite on both sides: Q is perfect on both B-sides by the multiplication triangle; for any right B-simple X, its triangle Xe⊗ᴸ_T eB→X→X⊗ᴸ_B Q has perfect first term and proper last term. The last term is proper by left B-perfection of Q. It is Q-perfect by the finite resolutions of Q-simples and hence right B-perfect by right B-perfection of Q. The left proof reverses sides. The corner contains the polynomial twist in four variables, so the example has growth at least GK dimension four.

For the right B-simple S_ℓ=f_ℓQ, the triangle I_ℓ⊗ᴸ_T eB→f_ℓB→S_ℓ gives

    Ext²_{right B}(S_ℓ,eB) ≅ Ext¹_{right T}(I_ℓ,T).

Untwisting the resolution of the ideal (z,x−y) and using the ordinary complete-intersection Koszul complex gives, as a graded vector space up to an overall polynomial shift and the specified regrading, P/I_ℓ≅ℚ[w,y]. To see shift behavior directly, untwisting the output T(j) yields a free P(j) via the degreewise action of a power of σ, and no change of vector space dimension. This computes an infinite regular Ext group on the right.

For the left B-simple L_ℓ the path-algebra resolution over Q is 0→Qf_p→Qf_ℓ→L_ℓ→0 with the indicated internal shift, where the injection is right multiplication by a. The complexes RHom_{left B}(Qf_j,Be) have only degree-1 cohomology (P/I_j up to vertex shift) by the computation of N. On these groups the induced map is the natural restriction P/I_ℓ→P/I_p: the arrow is represented by the constant polynomial 1 from ℓ to p, and has polynomial degree zero. Its kernel is

    Ext¹_{left B}(L_ℓ,Be) ≅ I_p/I_ℓ ≅ (y) ⊂ ℚ[w,y]

as a graded vector space, again up to the common vertex shift. This gives actual infinite regular Ext groups on both sides of a positively graded example with perfect augmentations and an infinite-dimensional quotient at the polynomial corner.

Literature context. D. Rogalski, *Idealizer Rings and Noncommutative Projective Geometry* (arXiv:math/0305002v2), and S. Sierra, *Geometric idealizers* (arXiv:0809.3971), concern the idealizer ring itself and one-sided χ conditions. Y. Han and Y. Qin, *Reducing homological conjectures by n-recollements* (arXiv:1410.3223), treat ordinary finite-dimensional algebras and n-recollements. The proofs here concern total internally graded regular Ext and the endomorphism algebra retaining the ambient polynomial summand.
