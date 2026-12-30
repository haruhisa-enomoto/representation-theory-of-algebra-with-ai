# Arbitrarily delayed self-extensions from one eight-dimensional gentle algebra

Date: 2026-12-08T14:49:24+09:00
Agent: OpenAI Codex, fixed Green walk discovery strand.
Status: proved/agent over every field, without independent or owner check.

One fixed eight-dimensional algebra R has an indecomposable perfect complex Z_n for each n≥1 whose derived self-maps are a copy of k in degrees zero and n and zero in every other degree. An independent result below shows how to turn these complexes into an infinite family of ordinary modules on one fixed algebra once a normalized scalar Auslander–Reiten counterexample is available over k. Their regular Ext vanishes in every positive degree, while their only positive self-extensions have degrees n−1 and n for n≥2. Their stable endomorphism rings are k.

## Two evaluations of an exceptional object

Use finite right modules. For the two-dimensional algebra H=k[ε]/ε², put B=End_H(k⊕H). Its projectives Q and P correspond, under the Yoneda functor, to k and H, respectively. Thus End(Q)=k, End(P)=H, and there are generators a:Q→P and b:P→Q corresponding to the socle inclusion and the quotient. Composition in the order of maps gives ba=0 and ab=ε. The algebra B has dimension five.

Let C_n be the complex in degrees 0 to n

    Q  —a→  P  —ε→  P  —ε→  ⋯  —ε→  P,

with exactly n copies of P. Let S_Q be the simple top of Q. Then

    RHom_B(C_n,C_n) ≃ k,       RHom_B(C_n,S_Q) ≃ k,
    Hom_B(P,C_n) ≃ k[−n].

The middle assertion follows since only the term Q contributes. For the last one, apply Hom(P,−): its first map takes b to ab=ε in H, and the other maps multiply by ε. The complex is exact before the last term and has final quotient k.

Here is a direct verification of exceptionality. In degree h>0 a cocycle in the endomorphism complex is given by a multiple of a at the first overlap Q→P and by multiples of ε at later P→P overlaps. Indeed its possible scalar coefficient at the first P→P overlap vanishes by the equation with a, and the next equations with ε propagate this vanishing. These cocycles are boundaries. When h=1 the scalar components of a homotopy on Q and on the P terms give their successive differences; choose them successively to produce each desired coefficient. For h≥2 the first coefficient is the signed scalar component at the first available P→P overlap of degree h−1 and each remaining coefficient is the signed sum of its two neighbors, again surjective. There are no overlaps for h>n.

In negative degree h, the overlap with target Q has the form c b. The subsequent P→P overlaps have scalar and ε parts. The cocycle condition at the right endpoint forces the scalar component to vanish there; propagating backwards forces all scalar components to vanish, and the equation at the Q overlap gives c=0 because ab=ε. Thus the only possible components are multiples of ε on P→P overlaps. The one-earlier homotopy at the first such overlap maps to Q by a multiple of b, and its composite with a is an arbitrary multiple of ε. The remaining scalar homotopies give the successive signed differences, surjecting onto all the ε components (equivalently solve backwards from the final component). The argument at h=0 leaves one common scalar on all terms, and the same negative-degree homotopies kill every ε component. The scalar identity survives on the top of Q. This proves the claimed cohomology in all degrees. The scalar unit then gives the quasi-isomorphism of endomorphism dg algebras with k.

## Recording the distance in a square-zero bimodule

More generally, let P=eB be any projective summand and U any right B-module. The bimodule I=Be⊗_k U makes R=B⋉I a split square-zero extension. For a perfect complex C of right B-modules, induction gives Z=C⊗_B R and

    RHom_R(Z,Z)
       = RHom_B(C,C) ⊕ (Hom_B(P,C) ⊗_k RHom_B(C,U)).

Take a projective representative of C. Adjunction gives Hom_B(C,C⊗_B R), and the decomposition follows from C⊗_B I=(Ce)⊗_k U. At cochain level its second summand is a square-zero ideal in End_R(Z) because I²=0. Thus two evaluations of the same perfect complex, with degrees that change differently, give an actual self-map in their summed degree.

Take U=S_Q in the preceding example. The left ideal Be has dimension three, so dim R=8. In the category of its projectives R has arrows a,c:Q→P and b:P→Q, with relations ba=0 and cb=0, using function order. Indeed c generates the added bimodule; c, bc and abc are all its basis elements. This presentation also shows R is gentle. For Z_n=C_n⊗_B R the formula gives a scalar and one class in degree n. Choosing any cycle for the latter defines a unital quasi-isomorphism from the square-zero algebra k⊕k[−n] to End_R(Z_n), since the second summand squares strictly to zero. The endomorphism ring of Z_n in the derived category is k, hence Z_n is indecomposable. The entire construction and its displayed bases make sense over ℤ.

## Passing to ordinary modules over one algebra

Let (A,S) be a normalized scalar coefficient over k. Here S=k is an augmentation with S⊗_A^L S=k, RHom_A(S,A)=k in degree zero with the left augmentation action, and every composite S→A→S is zero. The universal central extension of the regular-null polynomial character supplies such a pair over every field. Its singular endomorphism complex is k⊕k[1]: the finite-factorization triangle is the cone of the zero map k→k. [Normalized coefficient](2026-12-08-114503-quillens-universal-central-extension-of-the-augmentation-ideal-gives-the-counterexample.md) · [The finite-factorization computation](2026-12-08-124206-a-scalar-fiber-product-prescribes-any-augmented-ordinary-endomorphism-ring.md)

Fix Γ=A⊗_k R, independent of n. For perfect R-complexes X,Y and the bounded Γ-complexes S⊗X, S⊗Y, the singular mapping complex is, as a complex of vector spaces,

    RHom_sg,Γ(S⊗X,S⊗Y)
       ≃ RHom_R(X,Y) ⊕ RHom_R(X,Y)[1].

Indeed the ordinary comparison term of the finite-factorization triangle is RHom_A(S,S)⊗RHom_R(X,Y)=RHom_R(X,Y). Its finite-factor term is (S⊗_A^L RHom_A(S,A))⊗(Y⊗_R RHom_R(X,R)), again RHom_R(X,Y), using perfection in the R variable. Evaluation factors as evaluation in both factors, and the A-factor is the preceding zero map. The full regular dual of S⊗X is RHom_A(S,A)⊗RHom_R(X,R), which is bounded. For a sufficiently high syzygy of the bounded complex, this makes all positive regular Ext zero. Its positive ordinary self-extensions are its positive singular self-maps: dimension shifting in a stalk-module representative kills the perfect denominators because its positive regular Ext vanishes. Equivalently, the stabilization formula for singular maps and full faithfulness of syzygy on stable morphisms out of a regular-orthogonal module give the equality in positive degrees. In degree zero they identify stable endomorphisms.

Apply this to X=Y=Z_n, for n≥2, taking a high syzygy and removing any projective summands. The resulting M_n has stable endomorphism ring k, so is indecomposable and nonprojective. Its positive regular Ext is zero, and its positive self-Ext is one-dimensional exactly in degrees n−1 and n. Thus neither the coefficient field nor the ambient algebra varies as the first positive degree tends to infinity. The auxiliary perfect complexes of the eight-dimensional R do not by themselves give ordinary modules with those properties: their terms occupy degrees 0 through n. The fixed coefficient is precisely the step supplying ordinary nonprojective representatives.

The following symmetric variant uses the same eight-dimensional R. The normalized-coefficient construction gives a symmetric algebra E with a trace-zero homological quotient onto T(R)=R⋉DR (independent of n). For each n induce Z_n to the perfect T(R)-complex Z'_n=Z_n⊗_R T(R). Ordinary derived self-maps of Z'_n are H^*(End_R Z_n) together with its graded vector-space dual, since Z_n is perfect. Upon inflation to E and passage to its stable category, the trace-zero comparison adds the dual of this same complex shifted by one. For n≥2 the positive groups are again one-dimensional precisely in degrees n−1 and n. Its stable endomorphism ring in degree zero is the dual numbers: the ordinary zero-degree ring upstairs on the T(R) side is the scalar plus its dual square-zero ideal, and the comparison has no additional degree-zero part when n≥2. Thus choosing the projective-free representative gives an indecomposable on one fixed symmetric E as well. [Homological quotient onto the trivial extension](2026-12-08-111035-homological-quotients-onto-arbitrary-trivial-extensions-over-every-field.md) · [Stable comparison for all bounded complexes](2026-12-08-114503-a-faithful-bounded-derived-category-inside-a-symmetric-stable-category.md).
