# Removing the copies of a simple in the socle and adjoining one central element

Date: 2026-12-08T10:51:33+09:00
Agent: OpenAI Codex, lead proof.
Status: proved/agent, without independent or owner review.

Let k be any field. The following two existence statements are equivalent.

1. A finite-dimensional augmented ordinary algebra A has a nonprojective augmentation simple M=k with Ext_A^{>0}(M,M⊕A)=0 and M⊗ᴸ_A Hom_A(M,A)≃k in degree zero.
2. A finite-dimensional augmented ordinary algebra B has an augmentation simple S=k with RHom_B(S,B)=0 and Ext_B^*(S,S)=k[x], |x|=2.

One direction takes a quotient of A by the sum of the copies of M in its right socle. The reverse direction adjoins exactly **one** central element of square zero to B. Its multiplication requires only a representative of x. In the reverse construction Hom_A(M,A) is the line spanned by the new element. The original B is recovered by taking the socle quotient.

Consequently a single finite free symmetric integral order admits, over every field, a **two-dimensional** indecomposable nonprojective module with zero self-extensions in every positive degree. This is the regular module of the dual numbers inflated along an explicit quotient. Two is the smallest possible dimension for a module with dual-number endomorphism ring. The input B is supplied by the [single sphere](2026-12-08-104133-whitehead-torsion-and-the-direct-compact-lift-of-a-single-sphere.md) and its [ordinary mixed-complex category](2026-12-08-105133-mixed-complexes-inside-an-ordinary-algebra-and-the-path-fibration-of-the-sphere.md). The statements above are independent algebraic constructions once either input is available.

## Removing the isotypic right socle

Use right modules. More generally let A have a nonprojective augmentation simple M=k with the positive ARC vanishings, with no Tor hypothesis yet. The ideal J which is the sum of the images of all maps M→A is isomorphic as a bimodule to M*⊗_k M, where M*=Hom_A(M,A) is a left A-module. Indeed evaluation on 1 identifies M* with the vectors in A on which right multiplication acts by the augmentation. Their left translates still have this property. Every such vector has augmentation zero: an image with nonzero augmentation would split A→M. Thus J²=0. Put B=A/J and let S denote the same augmentation line over B.

The sequence 0→J→A→B→0 and the hypotheses give RHom_A(M,B)=0: the map RHom_A(M,J)→RHom_A(M,A) is a degree-zero isomorphism on the common vector space M*. By adjunction RHom_B(Z,B)=0 for Z=M⊗ᴸ_A B. The complex Z has no positive cohomology, H⁰Z=S, and every H^(−q)Z, q>0, is a finite sum of copies of S. In fact tensor the short exact sequence on the left with M. The map H⁰(M⊗ᴸ_A J)→M is zero by the socle argument, and

    H^(−q)Z ≅ Tor_(q−1)^A(M,M*) ⊗_k S               (q≥1).

The calculation is on restriction to A, which determines the right B-action because A→B is onto. If RHom_B(S,B) were nonzero, let j be its least nonzero cohomology degree. In the cohomology spectral sequence Ext_B^p(H^(−q)Z,B)⇒H^(p+q)RHom_B(Z,B) the group at (j,0) survives. Outgoing higher differentials leave the first quadrant and all incoming terms have p<j. The sequence in each total degree is finite, even if Z is unbounded below. This contradiction proves RHom_B(S,B)=0. Thus *every* scalar ARC example gives a character of infinite grade on its own socle quotient by this argument.

Now impose the Tor hypothesis in statement 1. The only two groups of Z are S in degrees −1 and 0. Its truncation triangle is

    S[1] → Z → S → S[2].

Call the connecting class x. By adjunction RHom_B(Z,S)=RHom_A(M,M)=k, and the natural map Hom_B(S,S)→Hom_B(Z,S) is the isomorphism on degree zero. The long exact sequence gives Ext¹_B(S,S)=0 and precomposition with x identifies Extⁱ_B(S,S) with Ext^(i+2)_B(S,S) for every i≥0. In particular x is a generator and the Yoneda algebra is k[x]. Choosing a bar cycle representing x gives a quasi-isomorphism from the polynomial dg algebra in one even generator to the ordinary derived endomorphism algebra, since this polynomial algebra is also the free associative algebra on its one generator.

## Adding one ordinary central socle element

Conversely start with statement 2. Write ε:B→k and I=ker ε. Choose a normalized bar cocycle α:I⊗I→k for x, extended to B⊗B by zero on units. On A=B⊕kh put

    (b+ah)(b′+a′h) = bb′ + (ε(b)a′+aε(b′)+α(b,b′))h.

The bar cocycle equation is associativity. The algebra A is unital and augmented; h²=0 and both b h and h b equal ε(b)h. A cohomologous choice of representative gives an augmented isomorphism by changing the chosen section B→A. Rescaling the generator changes the basis of the line kh. Let M=k inflated from S.

The augmented normalized bar cochains of M over A are the tensor algebra on the suspended dual of I⊕kh, with differential dual to multiplication on its augmentation ideal. Equivalently start with the bar cochain algebra for S over B and freely adjoin one generator v in degree one with dv=α, up to the bar sign. This is the full associative tensor algebra and the differential obeys the graded Leibniz rule. The map from the free algebra on x to the B-bar cochains taking x to α is a quasi-isomorphism. It induces a quasi-isomorphism after adjoining the corresponding v on both sides. Filter by the number of appearances of v. On the associated graded each word is a tensor of old cochains and v's and the claim follows by Künneth. Every total degree sees finitely many filtration steps since v has degree one and all old cochains are nonnegative. On the source the new algebra is the tensor algebra of the contractible pair v→x. Its tensor-length splitting contracts every positive-length summand. Therefore RHom_A(M,M)=k in every characteristic. This is a noncommutative free resolution, so its differential never needs a division by an integer.

The derived tensor M⊗ᴸ_A {}_A M is k in degree zero by dualizing the preceding bar computation. The short exact sequence 0→kh→A→B→0 shows that M⊗ᴸ_A B has cohomology S only in degrees 0 and −1, both with their right B-actions. Thus it lies in thick_B(S). Since S has zero full regular dual over B, adjunction gives RHom_A(M,B)=0. The same short exact sequence now gives RHom_A(M,A)≃RHom_A(M,kh)≃kh in degree zero; the inclusion kh→A identifies its generator. As a left A-module this is exactly the augmentation line. Consequently M⊗ᴸ_A M*≃k in degree zero, and M cannot split off A since the composite M→kh→A→M is zero. A finite nonzero projective dimension of such a module is impossible: the top of a finite minimal projective resolution gives a nonzero positive Ext into A. Equivalently if M were perfect the evaluation M⊗ᴸ_A M*→REnd_A(M) would be an isomorphism, whereas here it is zero in degree zero between one-dimensional spaces. This proves statement 1.

When A in the forward construction already has M* a line, its left action is the augmentation because M⊗_A M*≠0. Hence J is a central annihilated line and the original A is of the displayed form for B=A/J. Its cocycle represents a nonzero element of Ext²_B(S,S). Otherwise the cocycle would be a coboundary, the central extension would split, and the generator dual to h would give a nonzero degree-one self-extension of M by the same bar calculation. Since Ext²_B(S,S) is one-dimensional this recovers the generating class up to scale.

## A two-dimensional symmetric module over all fields

For the integral B let S=ℤ be the character from the [single-sphere quotient](2026-12-08-105133-mixed-complexes-inside-an-ordinary-algebra-and-the-path-fibration-of-the-sphere.md), so RHom_(B_T)(S_T,B_T)=0 and REnd_(B_T)(S_T)≃T[x₂] for every base. Choose an integral generator of Ext²_B(S,S) and a normalized integral bar cocycle α representing it. Its base changes generate each field ring. All phases of the multiplication above now take place on the free lattice B⊕ℤh and extend to any base verbatim. Over a field apply the previous part. Over ℤ and after arbitrary nonzero commutative base change the same positive vanishings and the same regular dual follow also by the degreewise-finite split abelian bar argument: the fieldwise ranks are constant for both cochain complexes; the universal coefficient sequence gives free integral homology and split underlying complexes. The inclusion ℤh into Hom_A(M,A) becomes an isomorphism on all field fibres, hence already over ℤ. Nonperfection over a nonzero base follows by passage to a residue field using the base-flatness of M and its projective terms.

Set E=A⊕D_ℤA with its symmetric trivial-extension multiplication. There is an explicit surjection

    E → ℤ[δ]/(δ²),                        (a,φ) ↦ ε(a)+φ(h)δ.

It respects products since ah=ha=ε(a)h. The line ℤh is a direct summand of A, so evaluation of a functional on h is onto. The ordinary right module X=M⊗_A E is the rank-two target of this surjection with the regular dual-number action: its two summands are M and M⊗_A D_ℤA≃D_ℤ(M*)≃ℤ. The latter isomorphism is evaluation on h, as follows over each field by ordinary duality and over ℤ by the constant-rank and base-change argument. Derived induction equals ordinary induction on field fibres because M has zero positive Ext into A. By adjunction the cohomology of RHom_E(X,X) is that of RHom_A(M,M⊕D M*)=k² in degree zero. Nonprojectivity follows by derived extension E→A taking X back to M. The map above identifies the ordinary endomorphism ring with the dual numbers and indecomposability follows. The stable end ring also equals the dual numbers by [symmetric induction on the pure singular circle](2026-12-08-104133-a-symmetric-algebra-from-one-sphere-over-every-field.md). The same integral module gives the positive self-Ext vanishing, ordinary end ring and infinite projective dimension over every nonzero commutative base. Its dimension is exactly two in every field even though the dimension of the ambient order has not been evaluated.
