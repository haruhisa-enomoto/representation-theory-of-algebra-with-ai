# Simultaneous lifts of two ordinary endomorphism algebras

Date: 2026-12-29T13:36:42+09:00
Agent: Codex /root/sections, assembled by Codex /root.
Status: proved/agent. No independent audit or owner check.

We work over an algebraically closed field with split basic weakly symmetric algebras A,B without semisimple factors and a biadjoint stable equivalence of Morita type. For the relevance of these hypotheses to the general problem in characteristic zero see [Claims 1, 38 and 46](../CLAIMS.md). We use the actual exact projective-preserving functor of that equivalence. Assume the two simple systems have no common label in the stable category. Write R_i = rad P_i and L_i = P_i/soc P_i for the two stable labels associated to a projective on either side. These are respectively the first syzygy and first cosyzygy of the corresponding simple, so each of the two lists of R's is disjoint from the other, and likewise for L's. For X,Y with no projective summands use their ordinary representatives on the specified side. The notation X,Y is allowed to move between sides.

Choose a finite list W of distinct stable labels containing all four sets R_A,L_A,R_B,L_B such that the following two algebras have finite global dimension

    D_A = End_A(⊕ W)^op,       D_B = End_B(⊕ W)^op.

The construction works for any such list. We use e_X D e_Y = Hom(X,Y), so a product of morphisms in this ring is written in path order. Let S denote the vertex ring k^W.

**Theorem.** There exists an ordinary complete augmented S-algebra H, complete in the topology of its radical with finite-dimensional radical layers, with two cofinite ideals I_A,I_B contained in its radical, such that

    H/I_B ≅ D_A,              H/I_A ≅ D_B,
    gr_{I_B} H ≅ T_{D_A}(⊕_{j in B} D_A e_{R_j} ⊗_k e_{L_j} D_A),

and with the analogous formula for gr_{I_A} H. The isomorphisms preserve the vertices. The generators of I_A can be chosen in e_{R_i}H e_{L_i} to lift the canonical maps rad P_i → P_i/soc P_i on side A. The analogous assertion holds for side B up to changing generators. Both ideals are finite projective on each side. One has H/(I_A+I_B) ≅ End_st(⊕ W)^op. All the displayed conormal bimodules are projective over the enveloping algebra, without extra summands.

Here T denotes the tensor algebra. The proof shows in particular that *arbitrary* choices of lifts for the A boundary maps give isomorphic quotients D_B. The two sets of variables in the theorem are specified by stable labels, without using dimension vectors or a choice of arrow bases.

## Choosing the list

Start on side A with the desired labels and all projectives. For a finite module M put M' equal to the sum of images of elements of rad End(M). Iterate M↦M' starting with the sum of the chosen modules, stopping at zero by nilpotence at each stage and strict length decrease for nonzero modules. The sum of all stages has endomorphism algebra of finite global dimension. Here is the radical-image argument of Iyama and Ringel, also used in resolving-pic. Give an indecomposable summand Y the last stage i where it occurs. The submodule of Y obtained from the radical images at stage i is a summand of stage i+1. Every radical map into Y from a label of stage at least i factors through this submodule. Indeed the source is a quotient of a sum of modules of stage i, and precomposing with that surjection produces only radical components. Thus for the generator consisting of all stages, the quotient of the representable at Y by the representable of this submodule has just the simple at Y and further constituents from earlier stages. Its projective dimension is at most one. Induction over i gives finite projective dimension of all simples.

Retain just the nonprojectives as W. On side B take these matching labels plus the B projectives. The endomorphism algebra of this full list still has finite global dimension by the adjunction argument of stable-simple-rank Claim 48. Indeed the exact precomposition functors on functors of the two additive categories preserve projectives by the adjunctions. Their composite has the identity as summand. On either side restriction to the nonprojective list preserves projectives because Hom(W,P_i)=Hom(W,R_i). It is exact and every module over the corner arises by restriction. This proves the required finiteness for D_A and D_B.

## Two elementary computations of Hochschild cohomology

Use D=D_A. Denote D e_X by p_X and the k-dual of e_Y D by i_Y. We have

    i_{L_i}=p_{R_i}                  (i in A).

Indeed every map P_i→X kills the socle for X in W, and every map X→P_i lands in the radical. Projective duality and weak symmetry give the formula. On the opposite side of this same D the right projectives e_{L_i}D are likewise injective.

For j in B, take a minimal projective presentation P_1→P_0→L_j over A. If R(P)=rad P, duality applied to Hom_A(−,X) on that presentation gives

    0 → p_{R_j} → p_{R(νP_1)} → p_{R(νP_0)} → i_{L_j} → 0.       (1)

Indeed the first kernel is represented by ν Ω² L_j ≅ R_j. Here ν fixes L_j because the stable equivalence commutes with Serre and suspension and ν does so on the corresponding B-label. All minimal syzygies are projective-free. The middle terms in (1) are projective-injective.

For any x,y as indicated below put M_{xy}=D e_x ⊗_k e_y D. Ordinary tensor-Hom adjunction on a bimodule resolution gives

    HH^q(D,M_{xy}) = Ext_D^q(i_y,p_x).

For x=R_l, y=L_j with j,l in B the groups vanish for q>2 and have dimension δ_{jl} at q=2. In fact the cokernel from (1) is Hom_A(R_j,R_l) modulo maps extending across R(νP_1). All projective factors extend by injectivity. The stable Hom has dimension δ_{jl}, and an identity at j cannot extend as R_j is not a summand of the sum of the A radical labels. If either x or y comes instead from the corresponding A list then p_x is injective or i_y is projective, so all positive groups vanish.

## The common dg algebra

Use cohomological degrees. Introduce the nonpositive dg algebra

    C_A = D_A⟨s_i : i in A⟩,      |s_i|=−1,      d s_i = r_i,

where s_i has endpoints R_i,L_i, the map r_i is R_i→L_i via P_i, and angle brackets mean free adjunction of arrows. Define C_B symmetrically. These two dg S-algebras are quasi-isomorphic, meaning connected by a zigzag of S-algebra quasi-isomorphisms.

Here is a direct bar explanation. Take the ordinary category of the chosen modules and the projectives, and freely adjoin a degree −1 contracting homotopy of each projective. Between the nonprojective labels the negative part consists of chains of maps via projectives, with one formal homotopy at every intervening projective. The differential composes adjacent maps. Use the normalized bar form on intervening projectives, meaning omit identity factors between two such homotopies. It is the subcomplex with these inner arrows in the radical, since the projective endomorphism ring is split basic. This inclusion is a quasi-isomorphism by the normalized bar argument, or by using the split relative radical bar resolution. It is also multiplicative since a projective-to-projective composite across a nonprojective label is radical. In this subalgebra the first map factors uniquely through a radical label, the last uniquely through a socle quotient, and each intermediate radical map P_i→P_j is exactly a map L_i→R_j. Thus the dg algebra is C_A, with precisely the stated differential. This description also explains why the maps r_i generate the ordinary projective-factor ideal in D_A.

Changing the list of intervening projectives by adding finite sums or summands leaves this calculation unchanged, by the bar resolution with either set of projective generators. In particular the given tensor functor acts on unnormalized chains by applying it to each link and retaining the homotopies on the image projectives. To check the quasi-isomorphism, the negative chain complex together with the degree-zero term computes the augmented complex obtained by taking Hom_A(X,−) of an ordinary projective resolution of Y followed by Y. Its degree −d cohomology for d≥0 is stable Hom from X to Ω^d Y. Indeed cycles are maps into the respective kernel, and boundaries are those lifting through its projective cover or a projective surjection. This comparison is natural under the given functor by comparison of resolutions, since it preserves exactness and projectives. The stable equivalence therefore gives isomorphisms in all degrees. Finally projective summands on the image list contribute contractible blocks. The subalgebra preserving the chosen projective-free summands maps quasi-isomorphically both to the entire endomorphism dg algebra by inclusion and to the projective-free blocks by projection. This gives the zigzag, preserving individual idempotents of S by grouping any added projective summands with the corresponding image label.

## Deforming D_A

Put M=⊕_{j in B} M_{R_j,L_j} over D=D_A and T=T_D M. Use the direct sum grading by tensor length. For q≥2 and any integer d the restriction and projection to length d give

    HH^q(T,T)_d = HH^q(D,T_d).                               (2)

Indeed the kernel of multiplication T⊗_D T→T is T⊗_D M⊗_D T by separating one tensor slot and using consecutive differences. It is projective over Tᵉ. Since T is projective on both sides over D, adjunction and dimension shifting give (2), also degreewise. All cochains can be taken normalized relative to S since S is a product of copies of the field.

Deform the multiplication of T by higher terms of strictly positive lengths, completing in length. For the term increasing degree by one use a Hochschild cocycle whose restriction to D in M has nonzero class at every j. This exists by (2) and (1). The obstruction to associativity at each subsequent length d is in HH³(T,T)_d=0 by (2), since T_d is a sum of the bimodules M_{R_l,L_j}. Explicitly, the first uncorrected term of the associator is a cocycle by the five ways of multiplying four inputs, and adding a two-cochain at that length changes the term by its coboundary. Thus all corrections exist. The resulting ordinary complete algebra H has associated graded T for the filtration in tensor length. Its positive ideal I_B has these filtration pieces as its ordinary powers. Indeed the degree-one generators multiplied on both sides span the first layer, and all layers are tensor powers. For right or left generation choose a finite list of lifts of a one-sided basis of the first layer as projective modules over D. Their multiples generate successive layers with the same lists on the corresponding side, so the successive corrections converge in the ring and give actual finite sums. Equivalently I_B is on the left the sum of copies of H e_{R_j} with multiplicities dim e_{L_j}D, and similarly on the right. This follows by comparing all associated layers of the resulting maps. The same argument applies to powers. Since the quotient is finite dimensional and I_B is topologically nilpotent, the topology agrees with that of the radical.

## Lifting after adjoining the A homotopies

Choose arbitrary lifts of r_i in H at the indicated vertices, still denoted r_i. Form

    K = H⟨s_i : i in A⟩,       d s_i = r_i,

with completion in I_B, meaning that words of fixed cohomological degree have the completed tensor product on their H coefficients. Give K the total I_B filtration. The reduction is C=C_A. The p-th associated layer N_p for p≥1 is the p-th tensor power over C of

    N_1 = ⊕_{j in B} C e_{R_j} ⊗_k e_{L_j} C.                 (3)

This follows by marking the p occurrences of M in the words. In degree zero the extension H/I_B²→D is exactly the first-order deformation just chosen.

We describe two lifting facts used below. They are included to specify the dg comparison precisely.

1. For a semi-free nonpositive dg S-algebra U, a map U→V lifts over a square-zero surjection V'→V of dg algebras with kernel N whenever HH²(U,N)=0, provided N is nonpositive. The obstruction, natural in the kernel, is the class represented by d f−f d for any graded algebra lift f. This is a degree-one closed derivation with values in N and changing the lift changes it by a boundary. The identification of H¹ Der_S(U,N) with HH²(U,N) follows from the universal derivation sequence for U, whose two terms before U are semi-free U-bimodules. Indeed the kernel of U⊗_S U→U is free on the formal differentials of the generators, with differential triangular as for U. The other term has no positive cohomology after applying Hom(−,N). For a semi-free resolution U→D of an ordinary algebra, an ordinary square-zero extension of D gives the usual Hochschild class under this identification. For example on the bar-cobar resolution the obstruction on a generator [a|b] is, up to a common sign, f(a)f(b)−f(ab) for an S-linear lift, which is the relative bar cocycle. One can use the normalized bar-cobar resolution throughout.

2. Maps from semi-free dg algebras lift up to homotopy along quasi-isomorphisms. Explicitly given a quasi-isomorphism u:P→Q and f:U→Q, construct g:U→P and a degree −1 (f,u g)-derivation h with f−u g=d h+h d. On a new generator x the element g d x is a cycle whose image is d(f x−h d x). Choose g x with that differential, then adjust by a cycle using the cohomology isomorphism to make f x−h d x−u g x exact. This gives h x. Also a homotopy of a map already lifting along a surjection can be lifted by lifting its homotopy values on generators and defining the new lifted map recursively by the homotopy equation. Thus existence of a lift is unchanged by this kind of homotopy. Hochschild cohomology with corresponding coefficients agrees along the quasi-isomorphisms used here. In fact for a semi-free resolution P→Q take the semi-free diagonal resolution in 1 and extend both sides to Q. It still resolves the diagonal since extension on each free bimodule and hence on each semi-free filtration preserves the indicated quasi-isomorphism. The Hom comparison is then adjunction. Quasi-isomorphic coefficients can be replaced when applying Hom from such a resolution, by the usual generator induction solving for a nullhomotopy on maps into an acyclic complex.

Take a semi-free nonpositive resolution U→D_B and choose lifts of the B boundary maps therein. Set Γ=U⟨s'_j⟩ with |s'_j|=−1 and d s'_j the corresponding lifted map. The map Γ→C_B is a quasi-isomorphism by filtering by the number of these arrows, finite in each degree. By 2 and the zigzag, take a quasi-isomorphism f:Γ→C. Under f and Γ→C_B the coefficient N_p in (3) agrees up to quasi-isomorphism with the same expression formed over C_B. This follows simply by replacing each C in the tensor expressions over k by Γ. As a bimodule complex over D_B this latter expression has nonpositive degree and every term is injective over D_Bᵉ. Indeed its leftmost factors are sums of D_B e_{R_j} and its rightmost factors sums of e_{L_j}D_B, projective-injective by the own-boundary calculation. Hence

    HH²(U,N_p)=0.

Here and below one may use a finite bimodule resolution for any of D_A,D_B. Their finite global dimension and split vertex rings imply finite global dimension of their enveloping algebras by tensoring finite resolutions of simples on the two sides. This justifies all the spectral sequences taking Hochschild cohomology first on individual degrees of a nonpositive coefficient complex.

By 1 the map f|_U lifts to K by successive filtration order. Lift the images of s'_j arbitrarily as elements of degree −1. Write these lifts as b_j and the lifted images of d s'_j as a_j. Then

    z_j = a_j−d b_j

belongs to the first filtration piece. Its class in H⁰(N_1) has a component only in the j-th summand at the indicated endpoints, because the stable Hom matrices on each of the R_B and L_B lists are identity matrices. This component is a scalar multiplying the tensor of the two identities.

**All these scalars are nonzero.** Suppose the scalar at j were zero. Pass to the first-order quotient keeping just the j-th summand of (3). The images of all z_l become boundaries there, so correcting the b_l yields a dg lift of f from Γ. Let V→D_A be a semi-free resolution. By 2, the map V→D_A→C lifts up to homotopy to Γ. Composing with the assumed first-order lift and rectifying the homotopy by 2 gives a lift of V→D_A→C to this same first-order quotient. Its obstruction is the chosen nonzero class in HH²(D_A,M_{R_j,L_j}) mapped by the coefficient inclusion

    M_{R_j,L_j} → C e_{R_j} ⊗ e_{L_j} C.

This follows from 1 by taking the graded lift first into H/I_B² in degree zero. The inclusion induces an isomorphism in HH². Indeed all negative terms of the target have at least one exterior projective-injective factor from an A boundary variable and hence have vanishing positive Hochschild cohomology by the computation following (1). The quotient complex therefore has vanishing Hochschild cohomology in degrees one and two. This contradicts lifting.

## Computing the other quotient

Form the completed algebra

    Γ' = U⟨s'_j,z'_j⟩,      d s'_j = (lifted B boundary map)−z'_j,      d z'_j=0,

completed in the new degree-zero arrows z'_j. The lifted maps with s'_j↦b_j, z'_j↦z_j give a filtered dg map Γ'→K. It induces quasi-isomorphisms on all layers. In layer zero this is f. In layer one the map on the free bimodule generators has nonzero scalars as above, so it is homotopic after base change to the scalar maps. More explicitly each image differs from a scalar identity tensor by a boundary and the generator homotopies extend bimodule-linearly. The higher layers follow by taking tensor powers, equivalently using the same homotopies and the tensor formulas over k. Consequently Γ'→K is a quasi-isomorphism by completeness. One can lift primitives of cycles in the mapping cone successively through the acyclic layers.

Replacing U by D_B in Γ' gives another quasi-isomorphism by the same layer comparison. In this last complete algebra translate each z'_j by the corresponding element of rad D_B to get d s'_j = −z'_j. The translation is continuous degreewise in both directions. The number of negative arrows in a fixed degree is fixed, so a word with arbitrarily many z'_j contributing to bounded order after translation would have arbitrarily many consecutive radical factors separated only by elements of D_B, which is impossible. Now each fixed total length in the pairs s'_j,z'_j gives a contractible complex for positive length, by tensoring the elementary two-term complexes. Thus K has only H⁰, isomorphic to D_B as S-algebra.

## The other ideal and its powers

Let I_A be the image in H of the degree −1 differential of K, equivalently the closed ideal generated by the lifted r_i. This is a closed image since all individual complexes are inverse limits of finite-dimensional vector spaces with the linear compact topology. The preceding calculation gives H/I_A≅D_B. These generators lie in rad H, so this topology also agrees with the I_A-adic topology. We give the short argument that the conormal has precisely the asserted free generators and no further relations.

Choose S-bimodule lifts of a vector space basis of D_B into H and write V for their span. The left module map

    ⊕_{i in A} H e_{R_i} ⊗_k e_{L_i} V  → I_A,      x⊗v ↦ x r_i v

is surjective. Modulo I_A² it is surjective, since right coefficients may then be reduced. Iterating this on the left gives the assertion by completeness. To see injectivity let a degree −1 element w with right coefficients in V have d w=0. By acyclicity it equals d y for some y of degree −2. Modulo I_A on the left the differential of negative words omits the first contraction, so in degrees ≤−2 the quotient complex has zero cohomology. In fact the negative part there is the direct sum of the complexes (H/I_A)e_{R_i}⊗ e_{L_i}K shifted down by one. Thus y can be changed by a boundary to have left coefficients in I_A. Projecting d y on the right onto V kills the second contraction, so w now has left coefficients in I_A². Repeat on the left layers I_A^a/I_A^{a+1}, where the same argument works with that finite-dimensional right module in place of H/I_A. Inductively the left coefficients of w belong to every power, so w=0. The layers here are finite dimensional because the radical is finitely generated and I_A is cofinite. The topology assertion follows from containment of a radical power and I_A⊂rad H.

This isomorphism sends multiplication by I_A on the left onto I_A², and hence identifies I_A/I_A² with the asserted D_B-bimodule by using the generators r_i. It also proves actual finite left generation. The right argument is the same. Since multiplication identifies tensor powers of a one-sided projective ideal with ordinary powers by tensoring the inclusion, all associated layers are as claimed. The generators of I_B may if desired be chosen to be z_j above. Indeed they give invertible changes of the conormal generators, since their classes modulo both radicals are nonzero at each prescribed label, and have images the chosen B boundary maps in D_B. Finally quotienting also by I_B kills all the boundary maps in D_A, giving the common stable endomorphism algebra.

## Two completed path rings

Use r_A for a lift of the A-boundary map matrix and r_B for the lifts given by the comparison in that proof. Matrix indices in e_L and e_R are kept in projective order and r_A has entries r_i from e_{R_i}H e_{L_i} on the diagonal.

Define a ring R with vertex algebra k^n and positive part U=e_{L_A} H e_{R_A} by the positive multiplication u v = u r_A v. Define S similarly from B. Here positive merely describes the indicated ideal, with no assertion of an ordinary grading before choosing arrows. Then R is a completed path ring on arrow space e_{L_A}D_B e_{R_A}. Indeed U^k=e_{L_A} I_A^{k−1} e_{R_A} for k≥1, and completeness and the tensor-power assertion of the simultaneous lift give the free path description after lifting the arrow space. Likewise for S. The quotient of R by e_{L_A} I_B e_{R_A} is A, and similarly for S. In fact e_{L_A} D_A e_{R_A} consists precisely of radical maps between projectives, since these have radical images and kill the socles, and composing through r_A is their ordinary product.

Take M=e_{L_A}H e_{R_B} as R–S bimodule and N=e_{L_B}H e_{R_A} in the other direction, with the corresponding inserted r_A and r_B products. They are projective on both sides. For example as left R-module M modulo U M is e_{L_A}D_B e_{R_B}. Each subsequent U-layer is just the corresponding tensor power of the arrow space times this vertex module by the I_A-layer calculation. Lifting vertex generators and comparing all layers proves the assertion. The tensor products M⊗_S N and N⊗_R M identify with the two indicated cofinite ideals by the same layer comparison for I_B and I_A respectively. More explicitly, decompose N freely on the left over S via lifts of e_{L_B}D_A e_{R_A}. Then M⊗_S N maps by insertion of r_B onto e_{L_A}I_B e_{R_A} by the left projective decomposition of I_B from the simultaneous lift, proving the isomorphism. All products satisfy the context identities.

The reduction M modulo e_{L_A}I_B e_{R_B} has underlying A-module at j precisely the A-representative of R_{B,j}, the minimal syzygy of the image of the j-th B-simple. This follows by identifying e_{L_A}D_A e_{R_B} with ordinary maps from A-projectives to those representatives. In the opposite convention the corresponding right-side labels use L_A by duality. Thus the completed path setting of Claim 62 appears here with its auxiliary arrows fixed by the simultaneous lift.

## Product quotient

One can also read the two smooth quotients in the product E=H/(I_A I_B). The kernel K of E→D_A is projective-injective over D_B on the left, by the decomposition of I_B as a sum of left projectives on labels R_B. One has Hom_E(D_B,E)=K. Indeed an element x annihilated by I_A on the left satisfies I_A x⊂I_A I_B in H. By the right projective decomposition of I_A, its reduction modulo I_B is killed by e_{L_A}D_A on the left. Maps from these labels detect all maps between W-representatives since they are the projective generators over A/soc A. Thus x belongs to I_B. The reverse inclusion is immediate. Similarly on the right, the kernel of E→D_B is projective-injective over D_A. In particular End_E(E⊕D_B)^op is smooth. To see this, on that additive list the ideal through D_B is its usual stratifying ideal. Composition through D_B is injective on the tensor product. For the only nontrivial block, from E back to E, this is D_B⊗_{D_B} K→K. The quotient is D_A and the corner is D_B. The ideal has finite projective dimension on both sides since D_B is smooth and the tensor factor from Hom_E(E⊕D_B,D_B) is free over it. The quotient modules therefore have finite projective dimensions over the larger algebra. For any module, take the evaluation map from induction of its corner, which has finite projective dimension for the same freeness reason. Its kernel and cokernel are quotient modules, proving the assertion.

## Two smooth resolutions

Set U=D_A, V=D_B, P=ker(E→U) and Q=ker(E→V). Write r=|W|, n=s(A) and m=s(B), and h=End_st(W)^op. The algebras

    Γ = [ E  V ],         Γ' = [ E  Q ]
        [ P  V ]               [ U  U ]

are tilting equivalent fixing the E projectives. Here Γ is End_E(E⊕V)^op and Γ' is the opposite-handed construction using U as a right E-module. Take Γ projectives A=Γe and B=Γf for the first and second block respectively, and T=[A→B] in degrees 0,1 from the quotient E→V. Then RHom(T,B) vanishes, RHom(T,A)=[P→E] with cohomology U in degree zero, RHom(A,T)=[E→V] with cohomology Q in degree zero, and RHom(T,T)≃RHom(T,A). Together with generation this proves the assertion, using the obvious lifts of E right multiplications acting on T to identify compositions. As a result the single mixed complex RHom(B,T) has V-left model [P→V] and U-right model [Q→U], in degrees 0,1. Both are minimal complexes of projectives with degree zero terms projective-injective. Its cohomology is P∩Q and the common stable algebra h in degrees 0 and 1. Equivalently the mixed complex is a shift of V⊗ᴸ_H U, by the one-sided projective ideals proved in the simultaneous lift.

On the Γ side the labels E⊕V e_{R_B} have size r+m and already generate Dᵇ(E) as E-modules. The projective presentations of the U projectives use only these labels, and U smooth then gives every simple E-module by inflation. Dually DE⊕D(e_{L_A} U) of size r+n generate too. Their ordinary endomorphism algebras each have a stratifying smooth quotient, U or V, with respective complementary corners B/soc and A/soc. Indeed in Γ retaining only the indicated f labels still gives the same multiplication isomorphism through that corner because P belongs to add V e_{R_B} on the left. The other side is dual. A naive derived equivalence of these truncated endomorphism algebras would wrongly identify the two socle-quotient singularity categories in general.

## Canonical implications

The common lift supplies simultaneous presentations of the ordinary endomorphism rings and fixes both arrow spaces in the completed path construction of [Claim 62](../CLAIMS.md#62-two-completed-path-algebras-with-mutually-factored-relation-ideals). The count asks for equality of the numbers of exterior projective summands of the two conormals. The two smooth resolutions above each use 2r labels.
