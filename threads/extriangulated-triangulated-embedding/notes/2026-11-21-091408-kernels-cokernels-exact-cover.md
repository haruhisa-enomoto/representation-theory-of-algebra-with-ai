# An exact cover from kernels of deflations and cokernels of inflations

Date: 2026-11-21T09:14:08+09:00
Agent: Codex (`/root`)
Status: `proved/agent`. Independent audit and owner checking are outstanding.

**Theorem.** Let (C,E,s) be an essentially small Krull–Schmidt extriangulated category. Suppose every deflation has a categorical kernel in C and every inflation has a categorical cokernel in C. Then C, with its specified extensions and conflations, is equivalent to a full extension-closed subcategory of an algebraic triangulated category. The exact cover constructed below is k-linear when the input is k-linear.

In particular the conclusion holds for every extriangulated structure on an essentially small Hom-finite k-linear preabelian category, over any field. Preabelian means that all morphisms have kernels and cokernels. Such a category has split idempotents, and finite-dimensional endomorphism algebras then give the Krull–Schmidt property. The theorem places no bound on E. Among its examples are the whole category of finite-dimensional modules over any finite-dimensional algebra and, by §5, the category of finite projectives over any finite-dimensional algebra of global dimension at most two.

Linckelmann proved that a triangle in an already embedded distinguished abelian subcategory decomposes into a short exact sequence and a triangle with zero middle term. His proof splits the weak kernel over the categorical kernel. We use that observation intrinsically and construct an ambient category from the resulting partial suspension and exact structure. See Proposition 6.1, versioned TeX lines 1755–1815. [Linckelmann, *On abelian subcategories of triangulated categories*](https://arxiv.org/abs/2008.03199v2)

## 1. The two ends of a conflation

Write I for the objects U admitting a conflation U → 0 → SU, and P for the objects occurring as SU. These are replete additive subcategories closed under summands. Write ω_U for the displayed extension. The two Hom–E sequences identify

    C(T,SU) ≅ E(T,U),       C(U,T) ≅ E(SU,T).

Under these identifications S is an additive equivalence I → P, with (Sf)*ω_V = f_*ω_U for f:U→V in I. We use two further consequences of the extriangulated axioms. Every f:U→T with U in I is an inflation. In a conflation U → T → Z starting at U, the second arrow is again an inflation by local rotation. The dual assertions hold for P. These facts precede any ambient construction. [Internal shifts, §§1–2](2026-09-16-034231-internal-shifts-and-triangulated-core.md) · [Inflations out of U](2026-09-16-040004-successor-cones-and-second-extensions.md#4-the-hom-functor-of-a-new-cone-is-an-extension-not-a-direct-sum)

Consider a conflation X —x→ M —p→ Y. As x is a weak kernel of p, it factors as a retraction X → ker p followed by the kernel inclusion. Indeed that inclusion factors back through x, and monicity makes the first factor a retraction. Dually p factors as the cokernel of x followed by a section coker x → Y. Thus x has a split kernel K in X, and p has a split cokernel D in Y.

In fact K belongs to I and D belongs to P. Composing the split inclusion K → X with x gives an inflation 0:K→M. Complete it to K → M —j→ Z. Since j is a weak cokernel of zero, it is a section. Write Z=M⊕Z₀ with j the inclusion. The extension class restricts to zero on M. Its realization is therefore the direct sum of 0 → M → M and a conflation K → M₀ —p₀→ Z₀. The resulting second arrow diag(1,p₀) is isomorphic over Z to j. Its component to Z₀ vanishes, so p₀=0, and it is monic, so M₀=0. This places K in I. The dual argument puts D in P.

For U in I and any f:U→T, choose a conflation U —f→ T —g→ Z. Both f and g are inflations. By the preceding factorization, f is a retraction onto ker g followed by its inclusion in T. As g is an inflation, this inclusion splits. Thus every map out of U is a retraction followed by a section. Dually, every map into an object of P has this form. Every nonzero map out of an indecomposable of I is consequently a section, and every nonzero map into an indecomposable of P is a retraction. Both subcategories are semisimple additive categories, allowing arbitrary division endomorphism rings.

In the abelian case every indecomposable in I is a simple injective. Indeed every subobject is the kernel of a quotient map and therefore splits, and every monomorphism from the object splits. Dually the indecomposables in P are simple projectives. These assertions concern the underlying abelian structure.

## 2. The exact structure and the remaining extensions

For any Y choose its sum of indecomposable P-summands and the projection q_Y:Y→QY onto this sum. A complement has no maps to P, since every nonzero map to an indecomposable of P is a retraction. Thus q_Y is universal for maps to P. This defines Q as a left adjoint to the inclusion of P. Dually the inclusion JX→X of the sum of the I-summands is universal for maps from I. Set

    L Y = S⁻¹ QY,              R X = S JX,

viewing their values as objects of C. Choose a quasi-inverse and use the equivalence isomorphisms throughout. The two universal properties give L ⊣ R. In particular L preserves existing cokernels and pushouts. For P₁ in P one has RLP₁ ≅ P₁, and the adjunction counit at an object of I is invertible. The universal properties give additive functors, k-linear in the k-linear case.

Let E₀(Y,X) consist of those δ for which u*δ=0 for every u:P₁→Y with P₁ in P. There is a natural direct sum of bifunctors

    E(Y,X) ≅ E₀(Y,X) ⊕ C(LY,X).                            (1)

The map from the second summand takes z:LY→X to q_Y*(z_*ω_LY), identifying SLY with QY. Naturality follows from the defining identity for S. To check the splitting choose Y=QY⊕Y′ and X=JX⊕X′. Then E(QY,X′)=C(LY,X′)=0 and E(Y′,JX)=C(Y′,SJX)=0. The summand E(QY,JX) is exactly the image of the displayed map, and restriction along a section of q_Y detects it. The other summand E(Y′,X′) is killed by pullback from P since E(P₁,X′)=0. This identifies the complement with the intrinsically defined E₀.

Every E₀-conflation is a kernel–cokernel pair. To see this, realize its E(Y′,X′) component on the complements. The split kernel of its first map would belong to I by §1, and X′ has no I-summand. Dually the split cokernel of its second map vanishes. Its first arrow is therefore monic and its second epic, so the weak kernel and weak cokernel are genuine. Reinstating the split conflations on the omitted summands preserves this property.

The E₀-deflations are exactly the old deflations p for which C(P₁,p) is surjective for all P₁ in P, by Hom–E exactness. These compose. The closed subfunctor criterion makes E₀ extriangulated, and monicity and epicity make it a Quillen exact structure B on the same additive category. Its Yoneda group Ext¹_B is canonically E₀. In particular a kernel–cokernel realization determines its E₀-class uniquely by (ET3) and epicity, and maps of extensions give the usual pushouts and pullbacks. Objects of P are projective in B and objects of I are injective in B by (1). See the closed subfunctor criterion, versioned TeX lines 1668–1678, and exact recognition, lines 1968–1975. [Iyama–Nakaoka–Palu](https://arxiv.org/abs/1805.03776v3) · [Nakaoka–Palu](https://arxiv.org/abs/1605.05607v4)

## 3. The exact cover

Form an additive category H of pairs (X,d) with X in B and d:LX→X satisfying d Ld=0. An arrow f:(X,d)→(Y,e) satisfies f d=e Lf. Give H the sequences which are conflations on forgetting the actions. These form an exact structure. Here are the details for an exact base:

- For an equivariant arrow with a kernel k in B, its action restricts uniquely to the kernel by monicity. For a cokernel p, the action descends uniquely since Lp is the cokernel of the image of the arrow under L. The square-zero identity follows by monicity in the first case and epimorphicity of L²p in the second. The universal properties hold for equivariant maps.
- Consequently an equivariant map over an admissible inflation or deflation is admissible in H, by taking its cokernel or kernel. Compositions are admissible since they are so in B.
- Pullbacks of deflations acquire their action by the pullback property in B. For pushouts of inflations use preservation of the pushout by L to induce the action. The square-zero equation follows from the pullback projections or from preservation of that same pushout by L². The resulting sequences are conflations on forgetting. Together with the split sequences these are the exact axioms.

Identify an old object X with (X,0). For P₁ in P put U₁=LP₁ and set

    F(P₁) = (P₁⊕U₁, d),       d on LP₁⊕LU₁ sends (u,v) to (0,u).

This object is projective-injective in H. A map F(P₁)→(X,e) is uniquely determined by its component b:P₁→X. Its other component must be e Lb, which works since e Le=0. A map (X,e)→F(P₁) is uniquely determined by its U₁-component a:X→U₁. Its P₁-component b is the adjoint of a e:LX→U₁ under P₁≅RU₁. The other required equation b e=0 follows by transposing a e Le=0. These two descriptions and the exact forgetful functor prove the assertion since P₁ is B-projective and U₁ is B-injective. They also show that a composite X → F(P₁) → Y between old objects vanishes. The first map lands in U₁ and the second kills U₁.

For old endpoints the extension groups are

    Ext¹_H(Y,X) ≅ Ext¹_B(Y,X) ⊕ C(LY,X).                    (2)

Given an underlying conflation X —i→ M —p→ Y, an action on M making both maps equivariant has the unique form d=i z Lp for z:LY→X. Indeed i is the kernel of p and Lp is the cokernel of Li. Conversely this formula satisfies d Ld=0 since pi=0. Equivalences of extensions with fixed endpoints preserve z, and every z occurs over every underlying extension class. In a map of extensions with endpoint maps a:X→X′ and c:Y→Y′, the action equation is a z=z′ Lc, by monicity of i′ and epicity of Lp. Thus (2) respects pullback and pushforward. Direct sums and the Baer sum give its additivity.

Let A be the full additive subcategory of H consisting, up to isomorphism, of sums of old objects and F(P₁)'s. It is extension-closed. Indeed, projectivity and injectivity remove any F(P₁)-summands at the endpoints. For old endpoints in (2), split z:LY→X as a retraction onto a summand followed by a section, using §1. Splitting q_Y as well gives decompositions Y=P₁⊕Y₁ and X=U₁⊕X₁ in which z identifies LP₁ with U₁ and vanishes on LY₁. This includes z=0. The B-extension has all its components on (Y₁,X₁), since P₁ is projective and U₁ injective. Its representative is therefore a direct sum of a split sequence on (P₁,U₁) and a B-conflation on (Y₁,X₁). The action i z Lp makes the first middle F(P₁) and gives the second middle the zero action. This proves extension closure, so A is exact and (2) also computes its extensions between old objects.

## 4. Recovering the prescribed conflations

Quotient A by the ideal of maps factoring through the F(P₁). The old objects give the entire quotient up to isomorphism, and their Hom groups are unchanged by the vanishing of composites in §3. The induced extensions are those in (2). Identify them with E by (1).

This identification respects the realizations as well as the extension labels. On Ext¹_B it takes an old kernel–cokernel pair to its zero-action lift. On the identity LP₁→U₁ it takes the chosen ω to the class of

    U₁ → F(P₁) → P₁,

whose middle becomes zero. For an arbitrary class use the decompositions of z at the end of §3. On the original side (1), naturality of ω and additivity give the same zero-middle conflation together with the ordinary conflation on (Y₁,X₁). Transport by the endpoint isomorphisms gives the specified realization of the original class. Thus A/[F(P)] is extriangulated equivalent to C. All the constructions take place on sets after passing to a small model. Chen's exact-cover characterization supplies the algebraic triangulated realization, versioned TeX lines 1975–1984. [Chen, *Exact dg categories II*](https://arxiv.org/abs/2406.11226v1)

For an abelian Krull–Schmidt base this description also runs in reverse. Start with any Quillen exact structure on it and an additive equivalence between the additive closures of a chosen family of simple injectives and a chosen family of simple projectives of the abelian category. Nonzero maps out of a chosen simple injective are sections and nonzero maps into a chosen simple projective are retractions. Thus the same adjoints exist, the necessary projectivity and injectivity hold in the chosen exact structure, and §§3–4 construct an extriangulated structure with precisely these ordinary extensions and this partial suspension. In particular, if the abelian category has no simple projectives or has no simple injectives, every extriangulated structure on it is Quillen exact.

## 5. A finite-type test

Suppose C is Hom-finite, idempotent-complete, and has an additive generator M. Set Γ=End_C(M), with multiplication given by composition. For a conflation X —i→ B —p→ Y let D be its contravariant defect coker C(−,p). The functor sequence

    0 → ker C(−,p) → C(−,B) → C(−,Y) → D → 0

identifies the kernel functor with a second syzygy of D. Evaluation at M identifies finitely presented contravariant functors with finite right Γ-modules. A categorical kernel of p exists precisely when that kernel functor is representable, equivalently projective since C is idempotent-complete. Dimension shifting therefore identifies the kernel hypothesis with pd D ≤ 2. Dually a cokernel for i exists precisely when the covariant defect coker C(i,−) has projective dimension at most two over Γᵒᵖ.

It suffices to test the simple objects in the two defect categories. They are Serre subcategories of finite-length functor categories, and extensions of modules of projective dimension at most two retain that bound. On the contravariant side the simples in question correspond to the non-E-projective indecomposables, and on the covariant side to the non-E-injectives. [Finite-type defect support, §§1–2](2026-09-15-210730-finite-type-defect-reduction.md#2-defect-support-is-exactly-the-nonprojective-support)

In particular every extriangulated structure on proj Γ is algebraic when Γ is a finite-dimensional algebra of global dimension at most two. The bound holds on both sides by finite-dimensional module duality. Hence an idempotent-complete finite-type counterexample over any field would require at least one of the indicated simple defects to have projective dimension at least three, possibly infinite.

## Canonical implications

The Hom-finite realization question has a positive answer over every field for preabelian input and, more generally, under the two kernel and cokernel hypotheses of the theorem. For finite type these hypotheses can be checked on simple defects. The Hom-finite case without these hypotheses remains open here.
