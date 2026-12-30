# Direct filtered normalization of the indicator family

Date: 2026-10-03T22:36:59+09:00
Agent: Codex (GPT-6)
Status: proved/agent; complete direct arguments below, not independently audited or owner-checked. The manuscript and assembled proof are unchanged.

The last characteristic-two reconstruction can be simplified. Once the indicator cocycles span positive Hochschild two-cohomology, their associative family contains every positive filtered deformation up to a change of basis inducing the identity on the associated grading. The independent integral characters then rescale its nonzero parameters to one. This proves the needed binary-fibre conclusion directly on the algebra, without lifting the entire family to module categories or computing its nonlinear mesh parameter map.

The argument uses the manuscript's existing substantive inputs: the graded companion, the linear mesh calculation, integer characters, integral partial lifting, modulo-four coverage, and the associative indicator family. It uses no classical marked-form classification or other literature theorem as a replacement. The finite normalization lemma below is a standard deformation-theoretic mechanism proved here explicitly, with no novelty claim.

The discussion assumes familiarity with graded algebras and Hochschild cocycles. The general lemmas hold over any field. Their application concerns the existing basic representation-finite algebra over an algebraically closed field of characteristic two. Path products are read from left to right.

## 1. A finite normalization lemma

Let B=⊕_{d=0}^N B_d be a finite-dimensional nonnegatively graded algebra over a field k, with B₀=S a product of copies of k and with multiplication m. Use normalized S-relative cochains. A cochain has internal degree q if it sends inputs of total degree d to B_{d+q}. These cochains compute ordinary Hochschild cohomology because S is split separable; the relative normalization is the same one used in the manuscript.

Let μ₁,…,μ_s be homogeneous normalized two-cocycles, of positive internal degrees d₁,…,d_s. Assume:

1. Their classes span HH²(B)_{>0}, degree by degree.
2. The multiplication m_t=m+Σ_i t_i μ_i is associative over k[t₁,…,t_s].

**Lemma.** Every multiplication ⋆ on B with the same S-actions and unit, and with ⋆−m of strictly positive internal degree, is isomorphic to some m_λ=m+Σ_i λ_i μ_i by an S-bimodule change of basis that fixes S and induces the identity on the associated grading. Linear independence of the classes is not required.

**Proof.** For a multilinear map, “order at least q” means that every internal homogeneous part has degree at least q. For each q≥1, suppose changes of basis have already made ⋆ agree through order q−1 with an associative product m_λ, where only μ_i of degree less than q have been assigned coefficients. Initially λ=0 and q=1.

Let θ_q be the degree-q part of ⋆−m_λ. Subtract their associativity identities. Terms involving θ_q and the degree-zero product give precisely its Hochschild differential, up to the harmless overall sign convention. Every term involving both θ_q and an already retained positive correction has degree greater than q; terms involving two new errors also have greater degree. Therefore

```text
dθ_q=0.
```

By the spanning hypothesis, choose c_i for d_i=q and a normalized one-cochain f_q of degree q such that

```text
θ_q = Σ_{d_i=q} c_i μ_i + d f_q.
```

Add these c_i to the corresponding λ_i. The resulting comparison product is still associative by hypothesis (2). Pull ⋆ back by T_q=1−f_q. With the convention

```text
(df)(a,b)=a f(b)−f(ab)+f(a)b,
```

the degree-q change in the pulled-back product is −df_q. Hence the new difference has order at least q+1. The map T_q is invertible because f_q strictly raises degree on a finite graded vector space, and it fixes S by normalization.

Continue in increasing q. There are no nonzero positive cochains in sufficiently large internal degree, so the procedure terminates. The composite of the T_q is the required filtered isomorphism. No formal completion, convergence, parameter division, or nonlinear obstruction theorem is used. ∎

The proof also applies to a finite filtered algebra with specified associated grading B: lift its primitive idempotents and split the filtration corner by corner as an S-bimodule. This puts its multiplication in the displayed form. In the application, the original primitive idempotents already provide S.

The substantive integration hypothesis must remain visible. Spanning HH² alone does not produce an associative linear family. Here simultaneous associativity is separately established by vanishing of all mixed nested indicator insertions. Nor does the lemma classify when two parameter values give isomorphic algebras.

## 2. Independent characters give binary representatives directly

Suppose B also has a grading by a free abelian group L, compatible with the internal grading and with S in L-degree zero. Suppose μ_i raises L-degree by χ_i, and χ₁,…,χ_s form part of a basis of L.

For a homomorphism a:L→k*, define the graded algebra automorphism of (B,m)

```text
D_a(b)=a(ℓ)b     for b∈B_ℓ.
```

Transport m_λ along D_a. On a homogeneous pair of degrees ℓ₁,ℓ₂, the μ_i output has degree ℓ₁+ℓ₂+χ_i, so its coefficient is multiplied by a(χ_i). Thus D_a is an isomorphism

```text
(B,m_λ) → (B,m_{λ′}),       λ′_i=λ_i a(χ_i).
```

Prescribe a(χ_i)=λ_i^{-1} if λ_i≠0, and a(χ_i)=1 otherwise. Since the χ_i are part of a basis, these values extend to a homomorphism L→k*. The new λ′ has entries zero or one.

**Corollary.** Under the two hypotheses of Section 1 and these character hypotheses, every positive filtered deformation is isomorphic to a binary fibre of the linear family. Two points with the same zero coordinates give isomorphic algebras by a diagonal graded map. Neither assertion says that distinct supports must give nonisomorphic algebras.

This argument works over any field, without extracting roots. If the characters are only rationally independent, the same conclusion holds over an algebraically closed field: the generated subgroup is free, and its character extends to L by taking the finitely many roots given by Smith normal form. The integral basis hypothesis is the stronger one already available in the manuscript.

If every binary fibre has a multiplicative basis in the prescribed vector basis, its transport gives a multiplicative basis in every positive filtered deformation. Normedness and ray compatibility transfer whenever they have been established for those binary fibres.

## 3. Application to the current characteristic-two proof

Use B=A₀=kP with its categorical grading. This is the grading obtained by restricting the categorical radical filtration of ind(mod A) to the original projective objects. In particular the original algebra A is already a positive filtered deformation of A₀. Ordinary radical grading is neither substituted nor assumed.

The established coverage result gives an indicator with nonzero Hochschild class in each residual line. Choose one, μ_i, per line. The following are existing inputs:

- The linear Hochschild/mesh comparison identifies all positive HH² with the residual lines, so the [μ_i] span.
- The indicator-family proposition proves associativity of m+Σ_i t_i μ_i, including every mixed coefficient, over a polynomial ring.
- The integer-weight theorem makes their characters χ_i part of a basis of the ray-weight lattice L.
- Every binary fibre has the normed multiplicative ray basis, and every scalar fibre has ray category P.

Apply Section 1 to the multiplication of A, obtaining a fibre A_λ and an isomorphism with identity on the associated grading. Apply Section 2 to obtain a binary fibre A_ε, with ε_i=0 if λ_i=0 and ε_i=1 otherwise. Its displayed normed ray basis transports to A.

The composite isomorphism from A_ε to A has diagonal associated-graded map on the ray vectors: one factor has identity associated grading and the other rescales those homogeneous vectors. It therefore sends each displayed ray vector to the prescribed initial line, up to a nonzero scalar. The existing initial-form bijection identifies this with the corresponding ray of A. Since the scalar fibres have ray category P, the initial-form map preserves ray multiplication. Thus W(ray A)≅W(P), and the simultaneous dimension induction closes exactly as required. The smaller centralizer and cubic quotients used earlier in that induction are unchanged.

This verifies the two properties that a shorter basis-existence argument alone could otherwise overlook: the prescribed ray marking and the auxiliary scalar-group freeness. Nonbasic matrix enlargement then proceeds as before.

## 4. What can leave the basis proof's dependency chain

The direct replacement removes the need, at the final step, for:

1. A nonlinear mesh normal form for the original characteristic-two module category.
2. Polynomial lifts of the entire indicator family and all selected modules and morphisms.
3. The polynomial map F_i(t)=a_i t_i from indicator parameters to retained mesh parameters.
4. Comparing two nonlinear mesh presentations by their parameter supports.

These are useful results and should be retained as general theory or consequences, not deleted to shorten the paper. The change is that basis existence no longer has to pass through them. In particular, the explicit contour dictionary discussed in the [literature follow-up](2026-10-03-222556-targeted-comparisons-and-terminology.md) is also unnecessary for this proof.

There is a further precise dependency reduction. For basis existence, it is enough to have a weight-preserving injection

```text
HH²(A₀)_{>0} → ⊕_i k[p_i]
```

into the calculated residual mesh lines. It is not necessary at that stage to know that every abstract mesh correction is realized by an algebra deformation. Such an injection bounds every nonzero weight space of HH² by one and confines its weights to the independent χ_i. Choose indicators only for the nonzero spaces. Coverage and Sections 1–2 then apply verbatim.

The injection has a self-contained first-order proof. A cocycle over k[ε]/(ε²) defines an associative first-order algebra deformation. The existing positive Ext² vanishing lifts the selected modules; Ext¹ vanishing lifts their maps and identifies choices. Their Hom spaces are free by the usual two-layer reduction. Choose arrow lifts and take their mesh errors. Changing those arrows adds the mesh derivative. If the error class is zero, change the arrows to satisfy the original mesh relations. The map from the constant mesh category to the lifted Hom category is an isomorphism: it reduces to the identity, is surjective by nilpotent Nakayama, and has zero kernel because the target is free and reduction of the split kernel is zero. Restriction to the actual projective corner trivializes the original cocycle. All operations preserve weights.

This direction does not require flatness of arbitrary perturbed mesh presentations. In the modulo-four comparison, the same injection is already the only direction used. To prove the coefficient-inclusion map zero, its mesh comparison is multiplication by two into a cokernel annihilated by two; no inverse of the first-order comparison is needed. Consequently the general mesh-flatness and full positive module-deformation theorems can also be separated from this minimal basis route. First-order module lifting, the fixed modulo-four lifts, and their Ext input remain essential to the existing coverage proof.

This is a dependency reduction, not a retraction or weakening of the full Hochschild comparison or the realization theorems. The stronger results retain their own proofs. The character calculation uses residual paths as representatives of the *linear* correction cokernel; it does not need those paths to have already been integrated into nonlinear mesh normal forms.

## 5. A conceptual presentation of the remaining work

The characteristic-two route can be organized around the following statements:

```text
construct the graded ray algebra A₀
    → locate positive HH² by the linear mesh calculation
    → move its representatives onto zero products by integral lifting
    → integrate those representatives simultaneously as indicators
    → normalize A directly into that family and rescale to a binary fibre.
```

The two-table formulation from the [generality audit, G9](2026-10-03-204840-conceptual-paper-statement-generality-audit.md) explains the integration step succinctly: ray multiplication and stem multiplication are associative; their difference has no nested correction insertions; the remaining linear cocycle equations identify coefficients. This yields a general associative-family lemma, with the finite-type geometry confined to checking its hypotheses.

For support transfer, the same audit's G10 isolates two facts: the coefficient connecting map covers positive HH², and the nonzero-product Leibniz equations admit integral lifts. Their combination gives a zero-product representative by dividing the lifted defect by two. Natural-system terminology can explain the nonzero-product equations, but need not introduce an additional abstract cohomology chapter into the proof.

No further replacement of the centralizer/crown proof or the integral periodic calculation is established here. The nonconstant coefficient system can retain compatibility obstructions even when the ordinary scalar-weight group is free. Riedtmann's parity mechanism does not by itself supply all the integral cokernel and deletion-brick assertions needed for the modulo-four comparison. Those are substantive remaining costs, already distinguished in the [earlier simplification assessment](2026-09-20-092611-simplification-program-conclusions-and-remaining-barriers.md).

The characteristic-not-two branch can keep its earlier direct mesh-normalization finish, avoiding introduction of Hochschild cohomology there. The general lemma with HH²_{>0}=0 gives another conceptual rigidity statement, but moving it earlier solely for uniformity would add dependencies to that branch.

## Canonical implications

The general finite normalization and binary rescaling theorem is recorded as claim 69. Claim 46 gains a direct proof of its basis and fibre-exhaustiveness conclusions; its stronger mesh-marking and uniqueness assertions retain their earlier evidence. The ledger records the shorter route and its retained first-order and integral inputs. No live manuscript or assembled-proof edit is made, and no new literature theorem or computational certificate is used.
