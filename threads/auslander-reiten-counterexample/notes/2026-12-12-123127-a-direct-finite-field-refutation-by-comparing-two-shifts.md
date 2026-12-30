# A direct finite-field refutation by comparing two shifts

Date: 2026-12-12T12:31:27+09:00
Agent: OpenAI Codex
Status: proved/agent. This proof has no independent audit or owner check.

**Theorem.** Over any field k, there is a finite-dimensional ordinary k-algebra Λ with a one-dimensional nonprojective left module S satisfying

    Extⁱ_Λ(S,S ⊕ Λ) = 0   for every i > 0.

Here is one proof from the matrices to the ordinary module. The increasing parameter is the length of a shift. Comparing two ways of doubling a shift distinguishes all lengths, including over the field of two elements. Reading two different faces of a square changes one positive self-extension into a negative self-map. Two parallel arrows suffice to realize the change of length and its adjoint by a single finite complex. The proof ends with a square-zero ideal followed by a new source vertex.

We give the argument backwards from the Ext test so it is clear what each construction has to deliver. All modules are left modules. Write H(X,Y) for the derived Hom complex, with a subscript for the ring when needed. Use cohomological degrees, so [1] moves a class one place to the left. Tensors and functors between derived categories are derived. We use basic dg module theory, in particular tensor–Hom adjunction, cones, compact projective generators and change of compact generator. We give the localization and finite lifting arguments.

## 1. Why an orbit gives the ordinary module

Let B be a finite directed dg algebra over k. This means that the vertices are ordered, the diagonal consists of copies of k and all other arrows go strictly forward. Every dg module of finite total cohomology (called proper below) is perfect. In increasing order, map a sum of shifted vertex projectives onto the cohomology at the current vertex and take the cone. This clears the vertex and preserves all earlier zeros. The same applies to bimodules by reversing the order in the second coordinate.

Suppose F is given by a finite perfect bimodule and Eₙ = FⁿE satisfy the following conditions.

* They are nonzero and perfect, with H(Eₙ,E) acyclic for n > 0.
* H(E,E) is nonpositive in cohomology with H⁰ = k.
* Applying F gives a quasi-isomorphism H(Eₙ,B) → H(Eₙ₊₁,FB) for every n ≥ 0.

Here the last condition concerns maps to the **ambient regular module**. If G is left adjoint to F, this follows when GF Eₙ → Eₙ is invertible for every n. In our application this stronger property holds, so the test holds with every perfect target in place of B.

Shift the vertex projectives by successively large negative shifts and take the opposite endomorphism algebra of their sum to arrange B nonpositive. Indeed the degree of an entry from vertex i to vertex j increases by the shift at j minus that at i. The comparison extends from B to its perfect closure. Transport all objects and the functor through this change of generators. Take a finite cell bimodule J for F. Shift E to be nonpositive and shift J sufficiently far left that it is nonpositive and

    sup H_B(E,J) ≤ −1.

This is possible by perfection. A common shift of F only shifts its iterates, so the hypotheses persist.

**The square-zero ideal.** Take Q = B ⋉ J and let I denote inflation. For any B-complex Y the ideal sequence gives

    I FY → Q ⊗_B Y → IY → I FY[1].                                    (1)

Thus H_Q(IE,IE) ≃ H_B(E,E). Indeed all the induced terms with Y = Eₙ, n ≥ 1, have zero maps to IE in every degree. Iterating identifies the remaining error in any given degree with maps from I Eₙ[n] up to a fixed shift. These vanish for large n by the standard t-structure, since all Eₙ are nonpositive and E is bounded below.

Here is a direct regular-target calculation. Put

    Aₙ = H_B(Eₙ,B),     Cₙ = H_B(Eₙ,J),     Lₙ = H_Q(I Eₙ,Q).

Applying Hom into Q in (1) gives the triangle

    Lₙ → Aₙ ⊕ Cₙ → Lₙ₊₁ → Lₙ[1].

The inclusion IJ → Q induces a section Cₙ → Lₙ of the projection to Cₙ by inflation of maps. The middle arrow kills Cₙ and on Aₙ equals application of F followed by this section at n+1. Indeed one restricts the induced map to the ideal, where terms already valued in J multiply to zero. One may compute this with free cell resolutions over B. Since Aₙ → Cₙ₊₁ is an isomorphism, the complements of the sections satisfy Lₙ/Cₙ ≃ (Lₙ₊₁/Cₙ₊₁)[−1]. Their cohomology is bounded below uniformly by the lower bound of Q, since all I Eₙ are nonpositive. Iteration gives

    H_Q(IE,Q) ≃ H_B(E,J).

Also IE is nonperfect. Applying B ⊗_Q − to (1) splits off Y from B ⊗_Q IY by the action back to Y. Iterating exhibits every Eₙ[n] as a summand of B ⊗_Q IE. These nonzero complexes are supported arbitrarily far left, impossible for a perfect object over the finite B.

**The new source.** Only now form the triangular extension of Q by IE. Its new projective p is an extension of the new vertex simple S by IE. More precisely p = (k,IE,id), S = (k,0), and there is a triangle iIE → p → S with i the inclusion of the old block. The new dg algebra T is nonpositive. We have H_T(S,S) = k, and S is nonperfect because IE is. Indeed i is fully faithful, sends Q to an old projective and reflects compactness by testing sums inside its image. The two regular tests are

    H_T(S,iQ) ≃ H_Q(IE,Q)[−1],
    H_T(S,p)  ≃ fib(k → H_Q(IE,IE)).

Both are nonpositive, the second because 1 maps to the identity. This step is the reason for the strict bound −1 above.

**From a dg algebra to an ordinary algebra.** We include the short scalar-vertex argument. For a proper nonpositive T of depth d > 0, so its lowest cohomology is in degree −d, adjoin one more source with coefficient DT, where D is k-duality. Denote the old and new projectives by u,v and put w = v[d−1]. Then H(w,u) = 0, H(w,w) = k and H(u,w) = DT[d−1] has degrees 1−d through 1 in cohomology. Form

    wᵐ → U → u → wᵐ[1]

using a basis of D H⁻ᵈ(T) for the last arrow. The generator U ⊕ w has endomorphisms in degrees 1−d through 0 in cohomology. Indeed the basis kills degree 1 of H(U,w), H(w,U) = kᵐ, and H(U,u) ≃ H(u,u). The only possible bottom class of H(U,U) in degree −d comes from H⁻ᵈ(u,u). Its boundary into H^(1−d)(U,w)ᵐ is injective. The functionals obtained by postcomposition evaluate at the unit as all the basis functionals on that class, and H^(1−d)(u,w) injects into H^(1−d)(U,w) by the triangle.

The included S has H(w,S) = 0 and H(U,S) ≃ S as complexes of vector spaces. Its maps to w form DS[d−1], which is nonpositive. Hence its maps to U are nonpositive too. The inclusion preserves its self-maps and reflects compactness as before. Passing to the opposite endomorphism algebra of this generator and truncating away acyclic positive degrees therefore preserves a one-dimensional heart object with both vanishings. After at most d steps the algebra is quasi-isomorphic to its ordinary H⁰. This proves the theorem once we supply the orbit.

## 2. How to get a finite adjoint pair

The shift of length will first be defined on a class of diagrams on which some matrices are invertible. Here is the passage to a finite bimodule. A localization of a finite directed dg algebra A at finitely many perfect tests K means that the local modules are exactly those X with H(K,X) = 0 for all the tests. For a matrix to be invertible on cohomology take its cone on projectives as test. We include categories with several vertices in the word algebra.

We use three facts about such localizations.

1. The reflector is obtained by repeatedly replacing Y by the cone of evaluation from the sum of K ⊗ₖ H(K,Y) over the tests. Take the homotopy colimit. All maps from shifts of a test die at the next step, so compactness gives locality, and mapping into a local object is unchanged. The kernel is generated by the tests under sums and triangles, as the same construction shows. The localized vertex projectives are compact generators there, since the local objects are closed under sums. Their dg category gives a model q:A → R with fully faithful restriction. One can use the functorial tower on resolutions to retain commuting actions. In particular the counit on the regular module gives R ⊗_A R ≃ R as bimodules. In the opposite variable the tests are the perfect duals. Indeed X on the right annihilates these duals exactly when DX on the left is local, since D(X ⊗_A K) ≃ H_A(K,DX). Also D of the right unit X → X ⊗_A R is the left coreflection map H_A(R,DX) → DX, invertible precisely for local DX. The k-dual detects isomorphisms.
2. These assertions hold in one variable with another variable as coefficients. One can localize each column by the same construction, with tests tensored by the other vertex projectives. The two localizations commute, including extension on one side with restriction on the other. For a localization of the original finite algebra or a finite product, a map between images of perfect objects is represented by a map to a finite stage of the target tower. This follows by compactness of the source. Each finite stage is perfect because A is proper. Thus the image of perfects is closed under cones of **all** maps between its members.
3. A localization of a finite directed algebra has perfect diagonal. Extend the finite diagonal on both sides and use R ⊗_A R ≃ R. Here and below a finite model for the original diagonal is the normalized bar over the vertices. Its strings of nonidentity entries strictly increase. This argument also applies to localizations described by a fully faithful restriction with exactly the specified local image.

Suppose we have two localizations of the same A with the same target R up to dg Morita equivalence. Denote their restrictions on left modules by u,v. Suppose there are R-modules Mₙ with

    vMₙ ≃ uMₙ₊₁,

whose restrictions are proper, nonzero, mutually orthogonal in every degree for distinct indices and have scalar degree-zero and no positive self-maps. Assume also that the vertex projectives coming from either localization are finite iterated cones of shifts and sums of those coming from the other, allowing isomorphisms. This condition will just use subtraction of a root summand.

**Claim.** After multiplying A by the two-vertex path algebra W with parallel arrows ℓ,z of degrees 0,2, the hypotheses of §1 hold.

For an A-bimodule use L for extension by the first localization on the left and R' for extension by the second on the right. Consider pairs P of bimodules on the two singly localized sides, with a specified identification on the double localization. Use the homotopy pullback, so maps are the fiber of the difference of the two maps to the overlap. Write j for sending a global bimodule to this pair of extensions.

There are two finiteness points. The right adjoint to j is the pullback of the two sides over the overlap, all restricted back to the original algebra. Applying either localization recovers that side by commutation and full faithfulness. The kernel of j is generated by the exterior products of the left and right tests. Indeed take the fiber of each localization unit with restriction back understood. Their commuting product fixes the joint kernel and preserves sums and triangles. On vertex pairs it gives the exterior product of the two separate fibers, each generated by its own tests. Since vertex pairs generate, this proves the assertion. Thus the tower argument of item 2 gives closure under cones for global perfect images under j.

A pair with perfect sides is compact by the fiber formula for maps. Such a pair is a retract of a global perfect image. Resolve its right adjoint image by free projective cells in successive integer stages. This resolution is the filtered union of its finite cell subcomplexes, since a cell differential uses finitely many earlier cells. Apply j and factor the identity by compactness. In particular P ⊕ P[1] lifts to a global perfect object, by taking the cone of the endomorphism of a containing image which is zero on P and identity on the complementary summand.

We can therefore count classes with triangle relations to decide a **sufficient** condition for lifting. Identify two perfect pairs when they become isomorphic after adding global perfect images on the two sides. These stable classes form an abelian group under sum by the preceding double, and a zero class lifts by taking the cone of the inclusion of the added image. For a triangle U → V → T → U[1] the class of V equals that of U ⊕ T. In fact the cone of U ⊕ T → U ⊕ U[1] given by identity and the connecting arrow is V[1]. If U ⊕ T lifts so does V. Adding an arbitrary auxiliary summand unchanged to T and V preserves this argument, in particular for the summand (U ⊕ T)[1]. This proves the triangle relation.

Use for P the diagonal of R restricted on its right by v on the left-local side and on its left by u on the right-local side. Its overlap is the diagonal in both cases, by the counits. Use these identifications as part of the pair. **Each side lifts separately.** On the still finite side resolve by its finite vertex bar. The remaining entries are vertex projectives or their duals on the localized side, from the other list of vertices. They lift by the hypothesis on the two lists, item 2 and perfect duality. The finite attachments lift by the same closure under cones.

Now in both localizations include the W factor and invert ℓ there. Write Pᵢ = W eᵢ, Qᵢ = eᵢ W with both arrows 0 → 1, and use ⊠ for the exterior product. The diagonal of W is the cone

    X ⊕ X[−2] → P₀ ⊠ Q₀ ⊕ P₁ ⊠ Q₁,         X = P₁ ⊠ Q₀,

with each arrow placed on the left minus on the right. This is the free quiver resolution by the two cuts of each arrow. Its class is the class of

    cone(ℓ:P₁ → P₀) ⊠ Q₀   ⊕   P₁ ⊠ cone(ℓ:Q₀ → Q₁).

Indeed the even shift does not change a class. Take the exterior product with the specified pair P and restrict W as appropriate on each side. The first summand now lifts by the separate lift on the right, because the left localization kills it and the overlap is zero. The second lifts by the separate lift on the left. By the triangle relation P times the diagonal of W therefore lifts. This proof requires no compatibility between the two separate lifts.

Let G be tensor by the lifted bimodule and F its right adjoint. Both are given by finite perfect bimodules over the finite directed algebra A ⊗ W, by duality on finite projective cells. On the product localizations, still denoted u,v, the two restrictions give Gv ≃ u and Fu ≃ v by associativity and adjunction. The counit GFu → u is invertible. Indeed its source lies in the image of u and F is fully faithful on this image, so testing the counit against that image gives the assertion by adjunction. Take the auxiliary mark k at both vertices, with ℓ = 1 and z = 0. It is local and its self-maps are k in degrees 0 and −1 by the same quiver resolution. Tensoring each Mₙ by this mark preserves the required properties by the exterior Hom formula. The resulting u-images give the orbit in §1.

## 3. Two readings of a square

Here is the full input needed from the length calculation. Let A₀ ⊂ A be finite directed nonpositive dg categories on the same vertices, with a distinguished root e. Let Pₙ be ordinary A-modules with value k and a chosen basis at e. Write H for their map complexes over A and H₀ for the complexes on restriction to A₀. We will arrange the table below. Entries list the degrees of the copies of k.

                         H(Pᵢ,Pⱼ)          H₀(Pᵢ,Pⱼ)
    i = j                    0                 0,1
    i ≠ j                    2                  —

There is also a shift of these modules on a localization. We give its exact requirements below.

**The square.** Put I = A₀ ⊗ A₀, L = A ⊗ A₀, R = A₀ ⊗ A. Use the finite category C whose modules are diagrams

    Z_L|_I  ←  Z_I  →  Z_R|_I.

Explicitly take the three blocks with extra morphisms from an I-vertex to an L- or R-vertex given by the morphisms in that block from the included vertex. This is finite directed. Use the marked diagram Nₙ obtained by restricting Pₙ ⊠ Pₙ, with identity transitions. Write h for restriction of a full square module in this way. The root of C is (e,e) in L.

For diagrams with invertible transitions the mapping complex is the homotopy pullback of the two face mapping complexes over that for I. Indeed resolve a diagram by the sum of the three induced vertex blocks, with kernel the sum of the two induced edge sources. Evaluation at the blocks gives the split exact sequences of underlying complexes. Applying Hom gives the fiber of the differences on the two edges, and one duplicate I-term cancels. The same proof works for transitions invertible in the derived category by using resolved diagrams.

For the marks the pullback is therefore

    (H ⊗ H₀)   ×ʰ_(H₀ ⊗ H₀)   (H₀ ⊗ H).

At unequal indices it is zero. At equality the two maps hit the unit in common and the two distinct degree-one lines. They miss the product of these lines in degree two, which contributes in degree three to the pullback. Thus each Nₙ has self-maps k in degrees 0,3 only.

**The two readings.** Set T = C ⊗ A and Yₙ = Nₙ ⊠ Pₙ. Define two restrictions r,s from T to C.

* For r evaluate the last coordinate at e.
* For s keep the L-face, set its second coordinate to e, retain the last coordinate and apply h to the resulting full square.

Both come from dg functors C → T. They agree at the root, and both take Yₙ to Nₙ with the same root identification. The Yₙ have the same mapping table as the Nₙ by the exterior Hom formula. On their cubic self-maps r induces an isomorphism and s induces zero. Indeed s factors through the full square Pₙ ⊠ Pₙ, which has no positive self-extension.

**One arrow between the two blocks.** On proper inputs X over C and Y over T let

    V(X,Y) = fib( H_C(X,rY) ⊕ H_C(X,sY) → D H_C(rY,X) ).

The map evaluates the difference at the common root and pairs by trace with the opposite root map. Use graded trace on perfect vector-space complexes. Form the finite directed triangular category on C,T whose modules are (X,Y,f), with f represented by a degree-zero cycle of V(X,Y). Here is its precise crossing bimodule. Denote by Δ the diagonal of C, by U the vertex pair C e_C ⊠ e_C C at its root, and by μ:U → Δ multiplication. Take the exchanged projective bimodule dual, denoted by !, so U! = U. Induction to T on the output variable along a reading a is denoted by a₊. Use the composite

    r₊ Δ! → r₊ U = s₊ U → r₊ Δ ⊕ s₊ Δ,

where the maps use μ! and (μ,−μ) respectively. Take its cone as crossing, using finite cell models. Indeed for crossing Q the arrow is Q ⊗_C X → Y. Testing an induced vertex pair gives the vector-space Hom at the specified vertices. Exchanging the dual interchanges these vertices and dualizes the reversed Hom by the trace pairing. Finite cones give the stated formula for V and the two evaluations. This also specifies the coefficient before taking any k-dual of a localized object.

Mark the arrow from Nₙ to Yₙ by the two identities and zero difference at the root. Maps of such diagrams are the fiber of the two endpoint maps to V by the same induced-block resolution. At unequal indices every term vanishes. At equality the three successive columns have the following cohomology and maps.

    degree   3       k² → k²      (a,b) ↦ (b−a,−a)
    degree   0       k² → k² → k  (a,b) ↦ (b−a,b−a),   (c,d) ↦ c−d
    degree  −3                  k in the third column.

The first row is invertible. The common identity survives in the second. The last class contributes in degree −3+2 = −1. Equivalently compute the two fibers in turn. This gives the marks for §2.

**Compatibility with localization.** We spell out what suffices so that shifting the length on both blocks shifts this arrow too. Suppose the two localizations of C and of T carry r,s to the same two readings under the shift equivalences, with the same common root evaluation. Require these identifications on dg modules with commuting outside actions. Localize the triangular category at the tests in its two blocks, induced to it. This just extends its crossing on the two variables. Indeed for local endpoints, the space of arrows is computed with the extended crossing by adjunction, and the mapping fibers agree as well.

The displayed cone has the same description after each localization. Extension of Δ gives the local diagonal by §2. It commutes with ! on perfect bimodules, as is seen on vertex pairs by transposing the two maps, then on finite complexes. The root multiplication becomes the evaluation of the localized root projective and its dual. Induction along a reading commutes with extension here because its right adjoint on the local modules is exactly the given restriction. Equivalently first check the induced projective at a vertex, where the assertion represents evaluation of the reading there, then use its naturality in that vertex with all outside actions. The equality of the two root columns uses precisely the common root identification. This proves compatibility of the two extended crossings, including the map between them. At the marks the degree-zero arrow line is characterized by the two equal scalar identities, so it is carried to the next one.

Consequently we need an equivalence from the first local diagrams onto the second ones taking the marks to their successors and commuting with the readings. It will fix a root and replace every state vertex by its sum with a root. The two vertex lists in §2 then generate one another by finite cones. On products this follows successively by the number of state coordinates, removing already available summands by their inclusions. Each face has its own occurrences of these vertices. The assertion passes to the triangular category by inducing each block projective, since it still represents evaluation on that block.

## 4. Finite diagrams for matrix equations

We specify the finite and localized categories together. Consider finitely many vertices, independent degree-zero letters, and polynomial matrix equations. Use a free symbol of degree −1 for each entry of an equation, with differential that entry. An entry here means a block from one vertex to another. Some disjoint matrices of free letters will be required to be invertible, with strict inverse adjoined. Call the resulting dg category the chart.

For two ordinary representations the Hom complex on the chart has three terms.

    vertex maps → letter variations → equation variations.               (2)

The first map is infinitesimal change of basis, the second the derivative. In a rectangular variation from X to Y, factors preceding the varied letter in a product on the left act on Y, and factors on its right act on X. Equivalently insert a rectangular block above the diagonal of the two representations. Inverse variations are forced by the product rule.

Indeed the kernel of multiplication on the tensor square over the vertices is the bimodule of differentials. It is graded free on the original letters and the equation symbols. A derivation is arbitrary there, since the derivative of a formal inverse is forced and respects the two inverse identities. The cone of inclusion of this kernel resolves the diagonal by free cells in vertex, letter and equation order. This proves (2), and gives the derivative comparison for any substitution by the chain rule. In general a generator of degree j gives a slot shifted to degree 1−j.

**The finite version.** Take layers 0 through m, where m ≥ 2 bounds all equation word lengths. Put one identity link per vertex type and one copy of each original letter across each adjacent pair. Use the free dg category on these arrows with degree −1 symbols for commuting a letter with a link across each two-step interval, and one symbol per original equation from layer 0 to m. Pad each word by links at the end. This is a finite directed dg category. Its map to the chart identifies the layers, sends links to identities and the commutation symbols to zero.

Restriction identifies chart modules with the localization inverting links and the specified matrices. For ordinary modules this is immediate on the level of actions. On maps use (2). The vertex slots modulo the constant ones map by consecutive differences onto all link slots. After removing them the letter slots modulo constant ones map by consecutive differences onto the commutation slots. These identifications hold for vector spaces of any dimension. What remains is exactly (2), with the specified inverses forced. With several tensor coordinates, take this comparison one coordinate at a time. The symbol diagonal in the other coordinates computes derived invariants there, and preserves the comparison since the operations are natural in commuting actions. One can equivalently tensor the diagonal resolutions, retaining arbitrary rectangular maps in every joint slot.

Here and for insertion below we use the following extension argument. For nonpositive dg categories, restriction on the underlying complexes by fixed finite sums of vertex evaluations preserves the standard truncations, sums and products. A map comparison in all degrees on arbitrary heart modules extends to all modules. First use finite triangles for bounded pairs. For a bounded source and bounded-below target truncate the target above in each fixed degree by t-structure orthogonality. Then take the colimit of bounded upper truncations of a bounded-below source. For a general source with bounded-below target discard the sufficiently negative tail in each fixed degree. Finally express a general target as the inverse limit of its bounded-below truncations. The indicated limits hold on vertex complexes. A fully faithful image containing the local heart modules then contains all local modules by the same truncation constructions, since locality here is tested on cohomology.

For C in §3 first take this localization on all its blocks and invert the transitions of the diagrams. The resulting modules can be computed as the span of chart modules with the two transition maps equivalences. Indeed before inverting transitions apply the blockwise restriction to diagrams. It gives the same mapping fibers by the edge resolution, and actions on the heart with invertible links and matrices lift by identifying the layers. The extension argument applies. The same holds with the further tensor factor for T. Each test mentioned so far is a cone of a finite matrix. Optional further matrices of paths with the formal inverses on a chart can also be tested on the finite diagram. Sums and products are compositions or sums of maps of projectives after localization. Lift their cones by the finite tower in §2, or clear each inverse by adjoining an invertible diagonal block and using its Schur complement. These tests still express invertibility on chart cohomology.

We will use a common chart and a full chart obtained by adjoining one relation g = 1 at the root, with no new degree-zero letter. Use the same m for both. On an ordinary localized diagram of the square with invertible transitions, **both** coordinates satisfy the full relation, since each occurs on a full face. Thus when verifying insertion it suffices to compare (2) on full ordinary actions, both with and without the extra relation slot. The comparison on products then follows by the diagonal argument above and on the square by taking the mapping fiber. Recovery of ordinary actions by a functorial inverse commuting with other actions similarly works on the whole square. The extension argument now handles general complexes. It is unnecessary to identify the image of insertion on unrestricted common modules.

## 5. The matrices and the length calculation

Use a root E and a state space B. Write column vectors and compose from right to left. The independent letters are the entries of the invertible matrices W, g, J, and three further letters Z,m,P.

    W = (r,b;c,d) on E ⊕ B,         j = g ⊕ J on U = E ⊕ B₁ ⊕ B₂,
    Z : E → B,           m : B → E,           P : B → B.

Here the semicolon separates block rows, B₁ and B₂ denote copies of B, and g acts on E. Write p,p* for root inclusion and projection, iₐ,πₐ for the two state inclusions and projections, and Wₐ for W acting on the root and state a. Use the abbreviations

    V = Zr + Pc,        w = rm + bP,
    C = W₂W₁,           D = C + Cp m π₁ C + i₁ V p*,
    R(e,s,t) = (r(e+ms) + bt − ws, c(e+ms) + dt, s).

Impose the two matrix equations

    dP − Pd = Zb − cm,                  jR = Dj.                        (3)

This is the common version. In the full version add g = 1. The letters in this section are local to the matrix calculation. The finite versions in §4 may use seven layers (word length at most six), with the initial root as distinguished vertex. For substitution on the charts it is convenient to use the normalized defect

    A = R⁻¹ j⁻¹ D j − 1

for the second relation. This is an invertible change of the free relation symbols. Indeed, with bars denoting blocks of W⁻¹,

    R⁻¹(e,s,t) = (r̄(e+wt) + b̄s − mt, t, c̄(e+wt) + d̄s).

**Marks.** Take E = k, B = kⁿ for n ≥ 0. Let W be the cycle on 0,1,…,n with 0 the root and W = 1 at n = 0. Put Z,m,P equal to zero. Then R and D are cycles on 2n states and the root. R visits the two registers alternately, D consecutively. Take j to carry one order to the other fixing the root. These are the Pₙ of §3 after restriction.

**Comparison of two lengths.** Let x be the source length and y the target length. First replace m,P by independent coordinates w,Q with (w,Q)ᵗ = W(m,P)ᵗ. The first equation becomes

    Q = Zb + (c̄w + d̄Q)d.                                               (4)

In the variation complex this eliminates Q by nilpotence. The effects on V,m of one nonzero entry of Z or w are as follows. A dash means zero.

    input       condition        V position        m position
    Zⱼ             j > x              j−x                —
                   j ≤ x               —               x−j+1
    wⱼ             j ≤ y             y−j+1               —
                   j > y               —                j−y

Indeed the Z term gives Q = Σ d̄ⁱ Z b dⁱ and the w term gives P = Σ d̄ⁱ c̄ w dⁱ. Read V = Zr + Pc and m = r̄w + b̄Q along the two lines. This includes zero lengths.

For a matrix W the series

    H(z) = r + zb(1−zd)⁻¹c

records the first return to the root, counting the number of state positions. It is zⁿ on our marks. Its derivative at a rectangular variation M is

    (1, zb_y(1−zd_y)⁻¹) M (1, z(1−zd_x)⁻¹c_x)ᵗ.

This produces all polynomials through degree x+y. The root row gives powers 0,…,x, the root column 0,…,y, and the first target state against source position l gives y+l when y > 0. The kernel consists precisely of state changes of basis. They act trivially on the series and inject into the variations since the state is reached from the root, and the dimensions agree.

Apply the same fact on the doubled lines. The variation of J eliminates the state changes in the second comparison, after identifying the marked orders by j. For W alone the two series are H(z²) and H(z)², by alternation and concatenation. Set a = y−x and write eᵣ for the coefficient position z^(2y−r), with −2x ≤ r ≤ 2y. The W variations z^(y−h) give, up to sign, the columns

    e_(2h) − e_h − e_(h+a),                 −x ≤ h ≤ y.                 (5)

The remaining root gauge is the difference of the h = 0,a inputs up to sign. In the common calculation δg gives e₀ − e_(2a) up to sign, by the difference of the two marked root returns. In the full calculation δg cancels the extra relation slot.

For clarity, take the sign Dj − jR for the other columns. A V in position h adds e_(h−1), as the first register has 2y−h+1 state positions still to visit. An m in position l adds e_(1−l) − e_(1−2l). The just-updated first register is read at time l−1, the alternating one at time 2l−1, each followed by the full target delay. The direct w in position j adds e_(2y−2j+1). Substituting the table gives

    e_(2h−1) + e_(h−1)          max(a,0) < h ≤ y,
    −e_(1−2l) + e_(1−l)         max(−a,0) < l ≤ x,
    e₀,…,e_(a−1)                if a > 0,
    e₀,…,e_(a+1) descending     if a < 0.                                (6)

In the last line the two odd terms cancel. Outside the interval between 0 and 2a, the even positions pivot by (5), the odd by (6). Work from outside in, since all secondary terms in those columns are closer to the interval. For a > 0, remove 0,…,a−1 by (6). For h = 0,…,a−1 the largest index in (5) is then h+a with coefficient −1. The column h = a duplicates h = 0, accounting exactly for the root gauge. Position 2a remains for δg. Reflect the indices for a < 0. At a = 0 the central column is −e₀ and both the root gauge and the common δg column are zero. This proves exactly the table of §3. All pivots are units even in characteristic two.

## 6. Adding and removing one state

To finish, we must move the marks while retaining the ambient comparison of §1. We give a substitution on the charts, recover its ordinary image and check the derivative at all inserted ordinary actions.

**Insertion.** In B′ = B ⊕ E write i,τ for the inclusions and π,ρ for the projections. Use the frame

    U₊ = (d,b)ᵗ,      c₊ = (c,r)ᵗ,      U₋ = (d̄,c̄),      c₋ = (b̄,r̄).

The rows U₋,c₋ invert the columns U₊,c₊ in that order. Set

    W′(e,s,u) = (u, c₊e + U₊s),
    Z′ = U₊ Z,         m′ = mπ,        P′ = iPπ + iZρ + τwU₋.

Then w′ = wU₋, V′ = iV, and the first defect of (3) becomes i times the old defect times π, by multiplication.

Write the enlarged comparison space in the order (e,s,t,u,v), with the two new states last. For a matrix H on the old U let H⁺ have output

    (v, state outputs of H, root output of H, u).

Two changes of state coordinates transform R′ and D′ into R⁺ and D⁺ respectively.

    T_R(e,s,t,u,v) = (e,s,t,u−wt,v−wU₋(s,u)ᵗ),
    T_C(e,s,t,u,v) = (e,s,cu+dt,ru+bt,v).

The first is triangular, the second uses W. For the first change, the last two outputs after applying T_R are r(e+ms)+bt−ws and u−wt. For the second, the W change moves the first extra state past the second register, sending C′ to C⁺. It fixes the old first state row, so the correction using that row and the added V column have precisely the same two final delays. Thus set

    g′ = g,       j′ = T_C⁻¹(j ⊕ g ⊕ g)T_R.

The normalized defect becomes T_R⁻¹(A ⊕ 0 ⊕ 0)T_R because the two added delays cancel. These identities hold before imposing the equations, hence the same linear rules on the free relation symbols, fixing the g−1 symbol, give a dg substitution. It preserves the root, commutes with restriction from full to common, and adds one state to the marked cycles.

**Ordinary recovery.** Use full actions of any dimension. Put

    K = 1 + mc,        γ = K(1 + b̄V) − mV.

D is invertible by (3). In C⁻¹D = 1 + pn + l p*, where n = mπ₁C and l = C⁻¹i₁V, the state block is the identity. Since np = mc, p*l = b̄V and nl = mV, its Schur complement γ is invertible and

    p*D⁻¹ = γ⁻¹(Kp*C⁻¹ − mπ₁).

Comparing the root entries of the two matrices in (3) and of their inverses therefore gives

    r = r² K,                 r̄ = γ⁻¹ K r̄².

The two additional tests for the image are invertibility of 1−rK and γ−K r̄. These force r = r̄ = 0 and hold on every inserted full action.

Call such a given action primed. Since b′c̄′ = 1 the state splits as ker b′ and im c̄′. In those coordinates W′ has the insertion form for a unique old W, by the inverse identity W′(0,c̄′u) = (u,0). Write

    Z′ = U₊ Z + c₊ α,         w′ = wU₋ + βc₋.

Using d′ = U₊π and d̄′ = iU₋, equation (4) becomes

    Q′ = Z′ρ + τ w π + i Q π,        Q = U₋Q′U₊.

Apply U₋ and U₊ to obtain the old (4). Recovering m,P by W⁻¹ gives

    m′ = mπ + αρ,       P′ = iPπ + iZρ + τw′,       V′ = iV + τβ.

The root entries of R′² and R′⁻² are −β and −α respectively. Both corresponding D′ entries vanish. In the forward direction p*D′ = p*C′ and p*C′i₁′ = 0 since r′ = 0. In the reverse direction D′⁻¹p = C′⁻¹p since r̄′ = 0. Use the inverse row formula and π₁′C′⁻¹p = 0. The root entries of C′² and C′⁻² vanish by the two added states. Hence α = β = 0.

After the two changes of coordinates the given comparison now intertwines R⁺ and D⁺ and fixes the root and its covector. The first two inverse powers on the root and forward powers on the covector identify both added coordinates and their covectors. The remaining comparison is exactly the old j. Recovery is natural on maps, including for commuting outside actions.

**Derived recovery.** We verify (2) on arbitrary pairs of inserted full actions. This step ensures that the shift works on the localized derived categories. Use upper triangular blocks to differentiate all preceding identities. Pass to the quotient by the old cochain complex using the two changes of comparison coordinates. The old slots split off as graded vector spaces. For W′ one projects to the frame, for Z′,w′ to the old frame components and for Q′ to the old upper-left block after subtracting the other inputs. For the comparison and both defects one projects to the old block in the displayed coordinates.

* The old W variations fill the new state outputs from the old inputs. The extra state gauge iaρ + τbπ + τcρ has root outputs −b,−c from the old and new state and U₊ component −a on the new state input. Cancel these three slots. What remains on W′ is δr′ and δr̄′, the latter minus c₋ on that last state output by differentiation of the inverse.
* At fixed W′ use the coordinates Z′,w′,Q′. Beyond the old slots we have α,β and the entries of Q′ outside i(−)π. Those entries cancel by identity against (4) since d̄′Q′d′ lies in i(−)π. The formulas for m′,V′ above now hold on the extra components. In the common calculation the identical old δg has already been removed, including its effect on the two added coordinates.
* Let R₀ = R⁺ and let L be the variation of the normalized defect in these coordinates. Write u,v also for inclusions of the two added states. The four root differences of powers 1,−1,2,−2 have derivatives

      v*Lp,      −p*Lv,      u*Lp + v*LR₀p,      −p*Lu − p*R₀⁻¹Lv.

  Indeed the difference of the conjugated D and the first matrix has derivative R₀L. The product and inverse rules give the four expressions. They replace the four root-to-new and new-to-root slots by a triangular change up to signs, since R₀p and p*R₀⁻¹ have zero root component. The ordinary root formulas give pivots −δr′,−δr̄′, then β,α. The first two are taken before fixing W′ in the preceding elimination. With them zero the second-power computation only uses the extra entries of (4), so these four pivots are valid in the quotient.
* Only comparison state entries and their defect slots outside the old block remain. Write the comparison variation as the target comparison times a state matrix φ. Up to sign the remaining map is

      φ ↦ φ − state((R₀ at target)⁻¹) φ state(R₀ at source),

  where state deletes the root row and column. In the second term each added row or column moves from v to u to old, and old positions stay old. This term is nilpotent modulo the old block. The map is invertible.

Thus the quotient is acyclic, with or without the g−1 slot. The tests and the compatibility required in §4 now hold. Each coordinate substitution uses only its own matrices and leaves the root literally unchanged. In particular it commutes with both readings and with the root agreement of §3. Inserting in all coordinates therefore supplies the two localizations in §2. Sections 2 and 1 finish the proof.

## Scope and sources of the construction

The input calculation is the [single commutator](2026-12-12-111932-one-commutator-compares-the-lengths-over-every-field.md). The proof uses the [diagram description of the faces](2026-12-08-093449-independent-proof-of-the-finite-window-step-for-the-arc-counterexample.md), the [two readings](2026-12-08-212103-two-restrictions-of-the-punctured-cube-give-the-signed-orbit.md), the [two-arrow lift](2026-12-08-204451-two-separate-lifts-and-the-kronecker-diagonal-give-a-finite-successor.md) and the [cone proof of compact approximation](2026-12-12-120644-an-eleven-vertex-auxiliary-removes-class-tests-from-the-returning-lift.md). The last passage combines the [ideal triangle](2026-12-08-201352-two-triangles-from-a-successor-to-an-ordinary-auslander-reiten-witness.md) with the [scalar-vertex argument](2026-12-05-030726-ordinary-arc-witnesses-from-connective-dg-algebras.md). Here the regular test splits directly by inflation and the source is attached **after** the ideal. The finite layer construction uses only the three-term calculation on hearts.

This is a fieldwise existence proof. It applies over the starting field, including 𝔽₂. It gives no small bound on the finite stage needed for the lifted bimodule, and does not settle ARC-Q08.
