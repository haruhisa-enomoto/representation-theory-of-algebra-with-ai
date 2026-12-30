# The two short module families and their approximations

Date: 2026-12-20T06:32:10+09:00
Agent: Codex /root/rank
Status: proved/agent, without independent or owner review.

Assume both transported simple systems faithful modulo socle, and use the [two-term tilting construction](2026-12-20-063210-inverse-presentation-matrices-and-a-two-term-tilting-complex.md). Write P=A₀, I=rad B, P_X for the A₀-cover of X∈add(T⊕Q), and set

    𝒳 = add_A(A ⊕ Ω_A T ⊕ Ω_A Q)
    𝒴 = add_B(B ⊕ G₀ P ⊕ G₀ K).

Then the numbers of labels are n+m+r and m+n+h. Write C X = X/soc_A X, D Y = rad_B Y. These give functors

    G C : 𝒳 → 𝒴,             F D : 𝒴 → 𝒳.

Indeed C sends A to P and Ω_A(T⊕Q) into K-sums. D sends B to I and G₀(P⊕K) into the V-sums of the [two-term tilting construction](2026-12-20-063210-inverse-presentation-matrices-and-a-two-term-tilting-complex.md), where V=Ω_B G₀ Q.

### Two tests for a stable map

For projective-free X in 𝒳, Y in 𝒴, the stable equivalence identifies the following two spaces.

    { f∈stHom_A(X,F₀Y) : f kills soc X }
    { g∈stHom_B(G₀X,Y) : g has image in rad Y }

Both tests are defined stably. Write X=Ω_A X₀ for X₀∈add(T⊕Q), Y₀=F₀Y∈add(P⊕K). The first space is precisely Ext¹_{A₀}(X₀,Y₀) inside Ext¹_A(X₀,Y₀), by the presentation with kernel X/soc X. The exact sequence Y₀→T'→Q' of minimal left T-approximation computes this same subgroup via Hom(X₀,Q'), because Ext¹_{A₀}(X₀,T')=0. In the stable category, apply Ω_B G to these maps. Their compositions with the boundary become the maps G₀X→rad Y→Y, by the approximation description of the [two-term tilting construction](2026-12-20-063210-inverse-presentation-matrices-and-a-two-term-tilting-complex.md). Every such map arises since the stable equivalence is full. This proves the tests coincide.

In particular G₀X→G₀(CX) induced by the quotient on X vanishes on tops. The target lies in add G₀ K, and the map X→CX kills the socle, so this follows by the preceding test. If GX=G₀X⊕J_X with J_X projective, it follows that

    top_B(G C X) ≅ top_B J_X.

Indeed the map GX→G C X is onto, while maps G₀X→projectives vanish on tops. Moreover the kernel G soc X is projective-free, so has zero top map into J_X. The same formula holds directly for projective X. Dually if FY=F₀Y⊕L_Y with L_Y projective then soc_A(F D Y) ≅ soc_A L_Y. To verify the dual assertion, the inclusion DY→Y has image in the radical, so its image from F₀(DY) into F₀Y kills socles. The remaining argument uses that FY/F D Y = F top Y is projective-free.

### Numerical adjunction

Use s_A and t_B for the socle and top vectors. The two forms on the additive split groups,

    a(X,X') = dim Hom_A(X,X') − s_A(X)ᵗ s_A(X'),
    b(Y,Y') = dim Hom_B(Y,Y') − t_B(Y)ᵗ t_B(Y'),

satisfy b(G C X,Y)=a(X,F D Y). Indeed inside Hom_A(X,FY) the subspace of maps killing soc X has codimension equal to the rank of the stable socle test plus s_A(X)ᵗ s_A(L_Y), by injectivity of L_Y. In Hom_B(GX,Y) the codimension of maps landing in the radical is the rank of the stable top test plus t_B(J_X)ᵗ t_B(Y), by projectivity of J_X. Adjunction identifies the total dimensions, and the ranks of the two stable tests agree. The formulas for tops and socles give the assertion.

No nondegeneracy follows here. In fact both corrections are closely tied to simple exceptional collections.

### Exceptional collections

Each minimal approximation Pᵢ→T^{(Zᵗ)ᵢ}→Q(Pᵢ) induces an exact sequence over A

    0 → Sᵢ' → Ω_A T^{(Zᵗ)ᵢ} → Ω_A Q(Pᵢ) → 0,

where Sᵢ' is the simple socle of the A-projective with quotient Pᵢ. To see this, lift from the A-projective to the A-cover of the middle label, giving a split inclusion by the top calculation. Projecting away that summand gives a cover of Q(Pᵢ) and the snake lemma gives the sequence. On socles it remains exact, as the dimensions there are the top multiplicities of the covers up to Nakayama permutation. The first arrow is a left 𝒳-approximation of the simple. Indeed it is so into Ω_A T by the bases of top maps in the original approximation, hence also into Ω_A Q by the socle surjectivity, and into A by injectivity.

Consequently the complexes consisting of its last two terms in degrees 0,1 form a semisimple exceptional family of n reduced objects in Kᵇ(𝒳). Applying Hom from these complexes to an 𝒳-stalk gives only degree zero, namely Hom(Sᵢ',−), by the approximation property. Applying this to the two terms of another complex and using exactness on socles gives only k δᵢⱼ in degree zero. Their classes are the columns of (0,Zᵗ,−E)ᵗ in block notation, and each is killed by G C on the split group. They also lie in the left kernel of a, by exactness of the approximation and on socles. There is a dual construction on 𝒴 with m labels. The reduced exceptional objects do not exhaust the generator counts, and the numerical adjunction sees neither extra collection in its respective kernel.

## An ordinary exact adjunction

Use the same mutual faithfulness assumptions. Let 𝒞⊂B₀-mod consist of quotients of U-sums and 𝒟⊂A₀-mod of submodules of T-sums. On 𝒞 choose the short exact sequences exact under Hom_B(U,−), and on 𝒟 those exact under Hom_A(−,T). These are exact structures. Indeed on all modules the indicated conditions give relative exact structures (liftability out of U is preserved by pullback of epimorphisms, composition, and pushout of the corresponding monomorphisms, and dually for T). Each subcategory is extension-closed for its relative structure, by lifting generators or extending embeddings. Put

    ℋ Z = F Z / soc_A F Z,         𝒥 Y = rad_B G Y.

Then ℋ:𝒞→𝒟 is left adjoint to 𝒥:𝒟→𝒞. Both functors are exact for these structures. Indeed ℋ Z embeds in a sum of A₀-projectives using an injective hull of F Z. These are cogenerated by T by faithfulness. Dually 𝒥 Y is generated by rad B which in turn is generated by U by trace. In particular the two functors have the stated ranges even on arbitrary modules.

Under ordinary adjunction, Hom_A(ℋ Z,Y) and Hom_B(Z,𝒥 Y) identify with the same subspace. Let f:FZ→Y have adjoint g:Z→GY. The map f kills soc FZ exactly when for every simple Sᵢ and map b:Sᵢ→FZ the composite f b is zero. Equivalently g has image in rad GY. Here is a verification without a choice of adjunction normalization. Use stable representatives. All projective factors FZ→Y kill the socle since Y is projective-free, and all projective factors Z→GY have radical image since Z is projective-free. Thus both tests can be applied to their stable classes. On stable categories, identify F and G via the chosen adjunction equivalence. If f kills the socle, then g precomposed with any Uᵢ→Z is stably zero. Postcomposition with any GY→B-simple gives an actual zero after these precompositions, as maps from U to simples have no projective factors. Since U generates Z, all such composites Z→B-simple vanish. Conversely, if g has radical image then every postcomposition with GY→B-simple is zero. Thus every composite of f with a map Y→Tⱼ is stably zero. Precomposing further with an A-simple gives an actual zero since the Tⱼ are projective-free. As Y embeds in a T-sum this implies f kills the socle. Naturality follows from that of the ordinary adjunction.

Choose a conflation in 𝒞. The socles of its F-image form an exact sequence since Hom_A(S,F−)=Hom_B(U,−). Quotienting by them gives an exact sequence under ℋ. To verify relative exactness, observe

    top_B G ℋ Z ≅ top_B(Q_B ⊗_B Z),

where GF ≅ Id ⊕ (Q_B⊗_B−) as functors with Q_B enveloping-projective. The kernel of G F Z→G ℋ Z is G soc_A FZ, a U-sum, with zero top map to the projective error summand. Its projection onto Z is an epimorphism. Indeed each stable morphism Uᵢ→Z comes, under the chosen stable equivalence, from some Sᵢ→F Z and hence factors stably through this kernel. To make this argument with the projection of the displayed GF splitting, use the stable natural isomorphism induced by that projection, so no compatibility with a different adjunction is required. All remaining projective factors into Z have radical image. Generation by U therefore gives the epimorphism by Nakayama. This proves the top formula. It gives exactness on applying Hom_A(−,T) to the ℋ sequence by adjunction to Hom_B(G−,B_ss), since top of a projective-valued exact functor is exact. The argument dualizes for 𝒥, using that soc_A F 𝒥 Y is the socle of the projective error in F G Y.

In particular this is an ordinary adjunction between the finite additive categories

    𝒞₀=add_B(I⊕V),            𝒟₀=add_A(P⊕K).

In their ordered bases its nonnegative matrices are

      [ −Z  −H ]    [ c_B(U)ᵗ    Hom_B(U,V) ]       [ −Zᵗ  −L ]    [  *   *  ]
    ℋ=[  D   C ] +  [   0           0       ],    𝒥=[  E    R ] +  [  0   0  ].

Here the upper correction block of ℋ more invariantly records Hom_B(U,−) on (I,V), with the A labels ordered by the corresponding simple socles. If the Nakayama permutation is nontrivial, permute rows accordingly and use the analogous convention in the other block. The correction for 𝒥 is the multiplicity of the radical of the B-projective error, equivalently Hom_A(−,T) in the dual ordering. The formula follows because the top rows count projective summands before socle deletion (or before taking radical). The total socles of FZ and tops of GY are the indicated Hom vectors, and the nonprojective contributions are Z,H and Zᵗ,L. The last claim for H and L uses soc Ω_A Q=top Q up to permutation and the left approximation calculation of the [two-term tilting construction](2026-12-20-063210-inverse-presentation-matrices-and-a-two-term-tilting-complex.md). The signed summands are inverse by that note.

This supplies two exact adjoint functors on larger relative categories. On the displayed finite additive categories the two ranks already agree by n+h=m+r. Thus more than the adjunction at that level is required.

## The unit and the counit

Assume in addition that none of the simple images Tⱼ or Uᵢ is simple. Then ℋ and 𝒥 are faithful on morphisms. Indeed if ℋ f=0, the image of F f is semisimple. A nonzero im f has a simple submodule, forcing some Tⱼ to be semisimple by exactness, a contradiction. Dually 𝒥 g=0 implies G(im g) semisimple. Thus the unit and counit are respectively monic and epic as ordinary module maps. For the first assertion, if a nonzero simple maps to the kernel, this simple belongs to 𝒞 since U has every simple in its top. Its composition with the unit vanishes, contradicting faithfulness by adjunction. Use the dual argument in 𝒟.

Fix the adjoint splitting GF=Id⊕Q_B with the unit of G right adjoint to F as the inclusion into the first factor, writing Q_B Z for its projective-valued complement. This is possible by the unit-counit argument as in Claim 72. Then for Z in 𝒞, with h=(dim Hom_B(Uᵢ,Z))ᵢ,

    0 → Uʰ → Z ⊕ rad(Q_B Z) → 𝒥ℋ Z → 0

is exact. Indeed the injection is G applied to the socle inclusion of FZ. Its projection to the second factor is radical since its source has no projective summands, and its projection to Z is onto by generation as before. The projected map to rad(Q_B Z) is monic since the induced map from Z to 𝒥ℋ Z is precisely the unit (seen by taking adjoints of the socle quotient). Consequently the unit sequence

    0 → Z → 𝒥ℋ Z → N(Z) → 0

is the pushout of an injection Uʰ→rad(Q_B Z) along the projection to Z, up to sign. The middle object of that latter injection is injective over B₀. Therefore N(Z) is a sum of the B₀-cosyzygies of U and optional B₀-injectives, that is, in add(I⊕V). The sequence is a 𝒞 conflation because the unpushed sequence is Hom(U,−)-exact by rigidity. The dual argument for the counit gives a 𝒟 conflation with kernel in add(P⊕K). For that argument one can use a splitting FG=Id⊕Q_A with the counit as projection.

The unit splits at Z exactly when every map U→Z factors through an injective over B₀. In fact the pushout splits precisely when the given map Uʰ→Z extends over the B₀-injective middle term. The components of this map span all stable maps from U to Z by the construction and the stable equivalence. Projective factors through B itself already factor through rad B since U is projective-free. This proves necessity, and sufficiency follows from injectivity over B₀. The dual condition for the counit at Y is that every map Y→T factor through A₀-projectives.

Write 𝒞' and 𝒟' for these two splitting subcategories. They include 𝒞₀ and 𝒟₀ above. For example, maps U→V lift to I through the defining sequence by rigidity. The triangular identities imply all images of 𝒥 belong to 𝒞' and all images of ℋ to 𝒟'. It follows that

    𝒞'/[add(I⊕V)] ≃ 𝒟'/[add(P⊕K)]

via these same functors. Each indecomposable in 𝒟' outside the P labels has Loewy length at most LL(A)−2. Indeed it is a summand of ℋ𝒥Y, and the socle quotient of a projective-free A-module embeds into a radical of an A₀-projective, by taking the injective hull. The analogous bound LL(B)−2 holds on 𝒞' outside I. This result alone is not a recursive stable equivalence of algebras with smaller Loewy length.

## Hereditary exact structures and crossed labels

There is a smaller exact structure on 𝒞. Take the preceding conflations whose ℋ-images split, equivalently the conflations for which every map from the subobject to any object in 𝒞' extends across the middle object, by adjunction and the characterization of 𝒞' as summands of 𝒥-images. This gives an exact structure since the morphism-extension condition is the usual relative injectivity condition. Its conflations are precisely the short exact sequences in 𝒞 obtained by pushing out an ordinary extension of the quotient by a U-sum along a map to the desired subobject.

For one inclusion, an extension by a U-sum with quotient Z∈𝒞 is Hom(U,−)-exact by rigidity, and its middle lies in 𝒞. Each map from that U-sum to an object of 𝒞' extends since it factors through a B₀-injective. This persists under pushout. For the other inclusion, given a conflation with subobject Y, the unit Y→𝒥ℋY extends over the middle term, inducing a map from the quotient to N(Y). The given extension is then the pullback of the unit sequence along that map. Use the preceding expression of the unit as a pushout and compatibility of pullback and pushout.

It follows that the projectives of this structure are precisely

    𝒫(𝒞) = {Z in Fac U : Ext¹_{B₀}(Z,U)=0}.

Every object has a length-one resolution by such projectives. Indeed take the universal extension of Z by copies of U given by bases of Ext¹(Z,Uᵢ). Applying Hom(−,U) and using rigidity shows that the middle is projective in this structure. The starting subobject is also projective. The injectives are exactly 𝒞', by the defining condition and the unit coresolution. Every object has an injective coresolution with last term in add V: in the unit sequence one can remove the redundant injective summands of rad(Q_B Z) which have zero component of Uʰ in the pre-pushout sequence. In particular the structure is hereditary. Dually there is a 𝒥-split hereditary structure on 𝒟 with projectives 𝒟' and injectives {Y in Sub T : Ext¹_{A₀}(T,Y)=0}.

In this description the split injectives on one side admit a second characterization in terms of the original stable equivalence. For X projective-free over A put ΦX=Ω_B G₀X. Then

    ΦX ∈ Fac U            iff Ext¹_{A₀}(X,T)=0,
    ΦX ∈ 𝒞'               iff Ext¹_{A₀}(X,T)=0 and X∈Fac T.

For the first equivalence, Ext¹_{A₀}(X,T) consists exactly of the stable maps Ω_A X→T killing the socle. Under G, vanishing of this subgroup says that every map from ΦX to a simple which kills all images of U→ΦX is zero. Indeed taking stable composites detects ordinary maps from U to simples (no projective factors). This characterizes generation by U by Nakayama. For the second, X is generated by T exactly when every socle element of Ω_A X is obtained by maps Ω_A T→Ω_A X. This is because syzygy carries maps on tops to maps on these socles, with the fixed Nakayama relabeling, and every stable map lifts from a module map. Under G this says exactly that every stable map U→ΦX factors through I=Ω_B(B_ss). Ordinary projective factors out of U already factor through I, so this is the splitting condition.

In particular Φ induces an additive equivalence

    𝒫(Fac T)/[add T] ≃ 𝒞'/[add I],

where the left projectives are for the analogous hereditary structure on Fac T with the roles exchanged. For the left side the projective-factor maps already factor through T since every target is generated by T, and for the right they factor through I since every source is projective-free. This compares the indicated quotients, not the numbers of projectives outside them.
