# Two crossing modules over a radical-square-zero corner of dimension three

Date: 2026-12-03T00:16:20+09:00
Agent: /root/dg (proof), /root (integration)
Status: proved/agent, without independent audit or owner check.

Let A be split basic of finite global dimension, with two vertices e,f, and let O=eAe=k⊕X with dim X=2 and X²=0. Put N=fAe, M=eAf. The derived quotient D=A//e has H₀D=k, H₁D=K=ker(N⊗_O M→fAf), and H_iD=Tor^O_{i−1}(N,M) for i≥2. Explicitly, in a normalized model for the derived quotient, the piece of degree i≥1 on the surviving vertex is N⊗X^{⊗(i−1)}⊗M, with bar differential given by multiplication (including the two end actions). The product concatenates two such words and replaces the intermediate M⊗N by its product in X. This model follows by adjoining a degree-one contracting homotopy for e and taking the normalized relative bar model of the inserted O strings. One can also begin with the unnormalized strings N⊗O^{⊗(i−1)}⊗M and mod out the degenerate tensors containing an inserted identity in an interior O position. The idempotent triangle and Hochschild vanishing for A identify HH_j(D) with HH_{j−1}(O) for j≥2; the [corner kernel formula](2026-12-03-001414-one-uniserial-corner-and-the-hochschild-kernel.md) gives dim K=2.

Write P=N/NX, B=M/XM, p=dim P, q=dim B, r=dim NX, s=dim XM. For a basis x₁,x₂ of X put

    V=ker(P⊗X→NX), W=ker(X⊗B→XM), v=dim V=2p−r, w=dim W=2q−s.

The multiplication maps in these definitions are canonical since X²=0. Write t=dim Tor₁^O(N,M). The presentation of N with kernel V (semisimple) shows

    Tor₁^O(N,M)=(V⊗B)∩(P⊗W) in P⊗X⊗B.                              (1)

Indeed after choosing a vector-space section of P, the O-projective cover P⊗O→N has kernel V⊂P⊗X, and V⊗_O M=V⊗B. For j≥2 one obtains Tor_j=V⊗X^{⊗(j−2)}⊗W, by continuing the simple syzygies over O. For clarity, in the displayed normalized complex the projection onto top factors P and B identifies these spaces for j≥1 with the corresponding subspaces in P⊗X^{⊗j}⊗B: boundaries at the ends have radical outer factors, and X²=0 internally. The indicated subspaces lift to cycles by any fixed linear sections of P and B (their two end differentials vanish separately). Their dimensions agree with the projective-resolution dimensions, proving the identification.

There is also a direct Kronecker interpretation of (1). Write V→P⊗X via components v_a:V→P and W→X⊗B via u_a:W→B. Then t is the dimension of the Hom space from (B* ⇉ W*, with arrows u_a*) to (V ⇉ P, with arrows v_a). A homomorphism is a pair L:B*→V, R:W*→P with v_a L=R u_a* for each a; by the injectivity of the original kernels its middle tensor gives the intersection in (1).

Let l=dim(P⊗X⊗B)/(V⊗B+P⊗W). The tensor N⊗_O M has dimension pq+l by the balanced presentation: its radical-on-both-sides component vanishes and its once-radical component is exactly the stated quotient. Hence t=vq+pw−2pq+l. The ordinary quotient by e is k, so dim fAf=1+pq+l−2. Substituting into the Cartan determinant gives

    det C(A)=3t−3−vw.                                                  (2)

**Low Hochschild degrees.** For a connective augmented dg algebra D with H₀=k and H₁ of dimension two, the normalized Hochschild complex gives

    dim HH₂(D)=2+dim H₂D−rank([−,−]:H₁D⊗H₁D→H₂D),

where the bracket is the graded commutator. For instance transfer to a strictly unital minimal A∞ model on H(D): in degrees two and three the only contributions hitting H₂ are commutators of degree-one inputs, and the suspended H₁ has zero scalar-commutator differential. The symmetric graded commutators span at most three dimensions if char k≠2 and at most one if char k=2. For O, HH₁(O) has dimension 3 off characteristic two and 5 in characteristic two. This is immediate on the normalized chains O⊗X^{⊗j}: the only differential is the cyclic (signed) difference from the scalar component to the radical component one degree below. Thus localization gives t≤4 in all characteristics; t≥3 in characteristic two. A negative determinant in (2) implies

    vw=3t−2 ∈ {1,4,7,10}.                                              (3)

**Trace and composition of the two relations.** The reverse multiplication gives µ:B⊗P→X, because either radical factor produces a product in X². The cyclic trace map N⊗_O M→X takes n⊗m to mn, and its restriction to K is an isomorphism. Here is the trace-surjectivity argument if only dim K=2 is assumed. Give N⊗_O M the product (n⊗m)(n'⊗m')=n(mn')⊗m'. Its image fAeAf spans rad fAf and its commutators map to zero under this cyclic trace since O is commutative. For every x∈X, the radical trace theorem gives diag(x,0) as a sum of commutators in A. Taking the two diagonal components leaves commutators inside fAf plus matched diagonal pairs from the crossing factors; the e-corner commutators vanish. Lift any fAf commutators from the tensor algebra just described (scalar parts do not contribute), and subtract them from the crossing tensor. One gets an element of the multiplication kernel with cyclic trace x. Now use dim K=dim X.

Write the coefficients of µ as matrices µ_a:P→B*. Choose a basis of K whose trace gives x₁,x₂ and let h_i:B*→P be their top tensors. They satisfy tr(h_i µ_a)=δ_ia. Multiplying a kernel relation by an element of N gives zero. The resulting tensor prior to forming NX has components (h_iµ_1 n, h_iµ_2 n) and thus belongs to V for every n∈P. Corrections to h_i with radical outer factors do not contribute, since they act via X². Likewise, multiplying by M on the other side gives ((µ_1 h_i)^* b,(µ_2 h_i)^* b) in W for every b∈B.

Suppose v=1 and write V=span((v_1,v_2)) inside P⊗X. For certain linear forms ℓ_i on P the two component equations are

    h_i µ_a=v_a ℓ_i,        ℓ_i(v_a)=δ_ia.

The latter identity is the trace. The four z_ab=µ_a(v_b) are linearly independent in B* since h_i(z_ab)=δ_ib v_a and v₁,v₂ are independent. Restricting the two components of W to their span gives

    (b µ_a h_i)(z_cd)=δ_id b(z_ac).

For each i the four independent coefficients b(z_ac) range freely. As the two i values have disjoint d support, this proves w≥8. By (3) the only negative possibility is now w=10,t=4.

The products of the two degree-one classes have top coefficients h_i µ_a h_j=v_a ℓ_i h_j. The four functionals ℓ_i h_j on B* are independent because their values on z_cd are δ_ic δ_jd. By (1) the four products are independent in H₂D, hence a basis when t=4. Similarly the eight triple products have top coefficients

    h_i µ_a h_j µ_b h_k=δ_ib v_a ℓ_j h_k.

They are independent in H₃D by the Tor₂ identification and independence of the two middle X coordinates and the four functionals. This computation uses only outer top coefficients: terms in a chosen representative with an inner radical outer factor give zero in the intermediate reverse product, and a radical at either outer end disappears on projection to tops.

Map the free associative dg algebra T=k⟨u₁,u₂⟩ on degree-one generators with zero differential to D by choosing two cycles for the relations. It is an isomorphism on H₀,H₁,H₂ and injective on H₃ with codimension two (dim H₃D=vw=10). Consequently HH₃(D) has dimension dim HH₃(T)+2. For an explicit low-degree justification use the spectral sequence of Hochschild length, its first page the normalized chains of the graded homology. The graded Hochschild differential is the only differential relevant to targets of total degree three (a length-two source of total degree four could only be 1[a|b] with a,b of degree one, whose possible ternary product is zero by strict unitality). Equivalently use the strictly unital minimal A∞ complex. With its terms and differential into degrees ≤3, T and D differ only by the two extra unsuspended H₃ classes. A length-one incoming chain involving such classes has scalar initial factor and zero boundary. All one-bar boundaries landing in H₃ are brackets of degrees one and two, hence lie in the free cubic subspace. This gives the claimed dimension comparison independently of the higher operations.

Finally HH₃(T) and HH₂(O) both have dimension 5 off characteristic two and 7 in characteristic two. Indeed the bimodule resolution of the tensor algebra uses T⊗T and T⊗span(u₁,u₂)⊗T only, with differential the signed multiplication difference and the latter term shifted one homological degree. In total degree three the cokernel in length three has dimension the number of binary necklaces of length three, which is four (all cyclic signs are positive). The suspended length-two kernel has dimension one off characteristic two and three in characteristic two: this is the kernel of 1+swap on the four two-letter words. The normalized O calculation gives the same two terms by its signed cyclic-difference differential. The forced two-dimensional excess in HH₃(D) contradicts localization. Thus v=1 is impossible for a negative determinant, as is w=1 by opposition.

It follows that the two positive kernel dimensions of any negative example with this corner must be (2,2), (2,5) or (5,2); characteristic two allows only the last two. The two remaining products would require t=2 and t=4 respectively. The unrestricted modules may have arbitrary O-free summands; these dimension bounds concern their semisimple projective-cover kernels. The next section excludes (2,2); the [cubic Hochschild comparison](2026-12-03-002850-cubic-hochschild-classes-at-a-square-zero-corner.md) excludes the other pairs.

## Exclusion of the pair (2,2)

We can extend scalars to an algebraic closure. Finite global dimension persists for a split basic finite-dimensional algebra: the base-changed simples are still all the simples, and their original finite projective resolutions extend. Thus assume k algebraically closed. The pair (2,2) requires t=2 and has already been excluded in characteristic two. Outside characteristic two, HH₂ gives

    rank([−,−]:H₁D⊗H₁D→H₂D)=1.                                      (4)

Retain R=(V⇉P) and S=(B*⇉W*) from (1), so Hom(S,R) has dimension two. Put P₀=im v₁+im v₂⊂P and B₀=B*/(ker u₁*∩ker u₂*). The restricted target R₀=(V⇉P₀) and induced source S₀=(B₀⇉W*) give the same Hom. Indeed R differs by sink simples, which receive no maps from S since its arrows span W*, and S differs by source simples, which map trivially to R since the two arrows out of V are jointly injective. Write F⊂B* for the kernel of the quotient to B₀. By the two kernel-action conditions,

    h_i µ_a(P) ⊂ P₀,       µ_a h_i(F)=0                            (5)

for each i,a. The second follows by transposing the condition on W, since every element of F annihilates both coordinate projections of W.

First neither dim P₀ nor dim B₀ can be one. Suppose B₀ has dimension one. Choose z∈B* mapping to its basis vector, and let λ_a:P→k be the z-coordinate of µ_a modulo F. Put g_i=h_i z. Since µ_a h_i kills F, its trace is λ_a(g_i)=δ_ia. For each n∈P, h_i µ_a(n)≡g_i λ_a(n) modulo the common kernel of the two µ's by (5). Therefore projection of V to k²⊗X by (λ₁,λ₂) contains the pairs (e_i λ₁(n),e_i λ₂(n)). Both λ's are independent and i ranges over two indices; the pairs span four dimensions, impossible for dim V=2. Opposition gives dim P₀≠1. These spaces cannot vanish by the trace identities.

We use the ordinary Kronecker classification over the algebraic closure. In source-to-target dimensions write P_j=(j,j+1), I_j=(j+1,j), and R_{λ,j}=(j,j). These are the preprojective, preinjective and regular indecomposables respectively. The explicit blocks are in Csaba Szántó and István Szöllősi, arXiv:1309.4710v1, §2, local TeX lines 294–367. There are no Hom from regular or preinjective to preprojective, nor from preinjective to regular. Between regular blocks the Hom dimension is zero for different eigenlines and min(j,l) for a shared eigenline; the latter follows by identifying a tube with nilpotent Jordan blocks.

The trimmed representations have no source or sink simple summands by construction and joint injectivity/surjectivity. Since dim V=2, the only possible preinjective summand in R₀ is I₁, occupying the entire input. It would give dim P₀=1, already excluded. Likewise the only possible preprojective in S₀ is P₁, which would give dim B₀=1. Thus all of Hom(S₀,R₀) comes from the regular summands of the two pencils. If either side has only one unit of regular dimension, its sole regular is a simple R_{λ,1}. Hom dimension two then requires the other side to be R_{λ,1}⊕R_{λ,1}, using up its entire two-dimensional budget. Its two coordinate arrows would be proportional, which contradicts the trace identities: if for example the two component maps of V are proportional then h_iµ₁,h_iµ₂ are proportional with the same coefficient for both i (including the case one coordinate vanishes). Their two trace columns could not be independent. On S use the transposed conditions. Both sides therefore have regular dimension two and no other trimmed summands. In particular P₀ and B₀ both have dimension two. After a generic change of the coordinates of X (change the trace-dual basis of the h_i at the same time), both pencils have invertible first arrow. Thus V consists of the graph (p,Bp), p∈P₀, for an operator B on P₀. The image of W, viewed in X⊗B₀*, is a graph too; write C for the induced second operator on the dual B₀ (all its coordinate functionals annihilate F). The action conditions become

    h_i µ₂ = B h_i µ₁,       µ₂ h_i v = µ₁ h_i v'                   (6)

where v' is any lift of C applied to the image of v∈B* in B₀. Identity (5) ensures that the second formula is independent of the lift. These are equalities before projecting further.

The following reduction makes sure free O-summands do not affect the matrix argument. Put P'=P₀/(P₀∩ker µ₁∩ker µ₂) and B'=span(projections of µ₁(P₀),µ₂(P₀) in B₀). The maps µ_a give µ'_a:P'→B'. To define h'_i:B'→P', lift a vector to a combination of µ_a(p) for p∈P₀ and apply h_i. By (5) the result is in P₀ and changing the lift by an element of F changes it only by a vector killed by both µ's. Moreover tr(h'_i µ'_a)=δ_ia since h_i µ_a has image in P₀ and kills its indicated subspace. The two projected action-pair subspaces still have dimensions at most two: on the left use inputs in P₀ and project their output onto P'; on the right restrict the arguments of functionals to the chosen lifts of B' and use functionals on B₀ extended along B*→B₀.

Consequently dim P'=dim B'=2. For if dim P'=1, choose its basis p. Then z_a=µ'_a(p) satisfy h'_i(z_a)=δ_ia p, and so are independent in B'. Evaluate the two projected W components of bµ_a h'_i on the z_c. Their values δ_ic b(z_a) span four dimensions as i,b vary, contrary to dim W=2. If dim B'=1, the transpose argument using the projected V excludes it. Vanishing of either space violates the trace condition. This proves P'=P₀ and B'=B₀. The core h'_i,µ'_a are thus two-by-two matrices satisfying exactly (6), namely

    h'_i µ'₂=B h'_i µ'₁,        µ'₂ h'_i=µ'₁ h'_i C.

For the latter identity lift arguments using combinations of µ_a(P₀) as above. For the former the quotient of P₀ removed no space. Drop primes in the next paragraph, which only concerns these four square core matrices.

Both matrix pencils span a plane and contain an invertible matrix. Linear independence follows from tr(h_iµ_a)=δ_ia. A plane of singular 2×2 matrices has common image or common kernel: take two independent rank-one generators, and if both outer factors were independent in both positions their sum would have rank two. If h_i=u l_i have the same image, then applying the V-action pair to n=u gives (δ_i1 u,δ_i2 u) in the graph V, impossible for i=2. If they have common kernel, the transposed argument on W applies. If µ_a=u l_a have common image, then l₁,l₂ are independent. For n with l₁(n)=0 and l₂(n)=1 the pair (0,h_i u) would belong to the graph V and h_i u≠0 for a suitable i by trace. The common-kernel case follows by transposing.

We may choose the first X coordinate so that µ₁ and the first maps of both regular pencils are simultaneously invertible. This can be done among the previously constructed matrices: the invertible locus is open in the projective parameter line for each of the three pencils, their intersection is nonempty, and the core spaces and maps were defined using the entire pencils. Change the trace basis accordingly. Identify P₀,B₀ via µ₁=I, put J=µ₂, and take h₀ an invertible member of the h-plane. Then h_i J=B h_i, J h_i=h_i C imply

    span(h₁,h₂) = h₀ Z(J) = Z(J) h₀,

where Z(J) is the matrix centralizer. Indeed h₀⁻¹h_i and h_i h₀⁻¹ commute with J. Its centralizer has dimension two since J is nonscalar, so both containments are equalities. Consequently h₀ normalizes Z(J). If J has one eigenvalue, the centralizer is the Jordan-block algebra, whose radical has a unique image line; the normalizer preserves this line, and every h_i is upper triangular in the Jordan basis. This forces tr(h_i J)=λ tr(h_i) for the sole eigenvalue λ, contradicting independence of the trace columns. If J has distinct eigenvalues the normalizer permutes its two eigenspaces. An antidiagonal h₀ would make the entire h-plane antidiagonal with zero trace. Hence the plane consists of all diagonal matrices in the J basis.

Take new kernel relations whose core h matrices are the two diagonal matrix units. Their squares in H₂D have independent top tensors: the coefficient in the first X coordinate on the core is respectively h₁µ₁h₁ and h₂µ₁h₂, which are the two original matrix units. More explicitly, restrict a representative's top tensor to a linear section B₀→B* landing in the span of µ_a(P₀). There h_i takes values in P₀. Applying the next full µ₁ and then h_i gives precisely the computed core products, as vectors in P₀. Formula (1) detects independence in Tor₁. Both squares are graded commutators up to the invertible scalar two, contradicting (4).

This eliminates (2,2). Together with the all-characteristic low-degree Hochschild exclusion of (2,5) in the [cubic comparison](2026-12-03-002850-cubic-hochschild-classes-at-a-square-zero-corner.md), it gives positive Cartan determinant whenever a split basic two-simple finite-global-dimension algebra has one diagonal corner k⊕X, X²=0, dim X=2.
