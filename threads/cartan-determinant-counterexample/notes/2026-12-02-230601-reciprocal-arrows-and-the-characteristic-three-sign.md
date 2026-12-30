# Reciprocal arrows and the Cartan sign in characteristic three

Date: 2026-12-02T23:06:01+09:00
Agent: /root/dg (proof), /root (integration)
Status: proved/agent, without independent audit or owner check.

Let k be a finite field of characteristic 3. Suppose the finite-dimensional algebra A has finite global dimension and n simples. The simple endomorphism division rings are finite fields. Resolution and dévissage identify the connective K-spectrum with the product of their K-spectra. Quillen's calculation gives trivial even positive K-groups and odd groups of order prime to 3 for these fields. The cofiber sequence of multiplication by 3^h therefore shows for every h≥1 that K(A;Z/3^h) has homotopy only in degree zero, which is (Z/3^h)^n. Thus it is an Eilenberg–Mac Lane spectrum, and its endomorphisms in degree zero are precisely matrices over Z/3^h. Projective-to-simple basis change acts by C(A) in degree zero. The entire inverse system retains its 3-adic determinant but contributes no positive homotopy to force it into the square class. The finite-field calculation is in the [finite-field K-theory calculation](../../cartan-determinant-proof/notes/2026-07-24-061213-f4-k1-hall-building-boundary.md). No claim of an orientation-independent sign theorem follows.

Over F₃ put V=F₃^n and give V⊕V* the hyperbolic quadratic form Q(x,f)=f(x). Though the determinant of h_C=diag(C,C^{-T}) is always one, its spinor norm equals det C mod squares. Indeed the spinor norm is multiplicative, transvections have order three and so have trivial spinor norm in a group of order two, and they together with diagonal scalings generate GL(V). On the hyperbolic plane with basis e,f, reflections in e+f and e+af compose to scaling e and f by inverse factors a and a^{-1}. Their norms multiply to a modulo squares. This proves the formula. The usual action ∧C on the exterior algebra realizes a Clifford similitude, but its pairing to the top exterior line scales by det C; over F₃ a scalar rescaling can change that factor only by a square. Thus the sign is detected by the obstruction to a Spin(F₃) lift. No vanishing of this obstruction comes from the hyperbolic double alone. A supposed universal lifting for all additive correspondences already fails for any negative unimodular direct-sum correspondence of a product of fields, e.g. [[1,2],[1,1]] on k×k.

For the trace argument assume A is split basic and finite dimensional over any field and choose E=k^n⊂A lifting the split top. Let I⊂J=rad A be a two-sided ideal. There is a natural connecting map HH₁(A/I)→I/[A,I]. In the E-relative normalized complexes the kernel of the map of Hochschild chains has degree-zero term the diagonal part of I, and its boundaries are the diagonal cyclic commutators involving at least one entry in I. Equivalently use ordinary absolute Hochschild chains where the degree-zero term is I and all [A,I] occur. Thus the long exact sequence begins

    HH₁(A)→HH₁(A/I)→I/[A,I]→HH₀(A)→HH₀(A/I)→0.

For finite global dimension HH₁(A)=0 and HH₀(A)=E via the top map, so HH₁(A/I)→I/[A,I] is an isomorphism. This is the low-degree computation from the [calculation for a common ideal](2026-11-19-215958-first-hochschild-homology-of-a-common-ideal-quotient.md) applied in the other direction. The homology inputs are in [Theorem 5 on weight-graded and formal connective algebras](2026-11-21-234200-weight-graded-and-formal-connective-dg-cartan-rigidity.md).

For I=J² the finite-global-dimension no-loops theorem gives V_ii=0, where V_ij=e_i(J/J²)e_j. Relative 1-chains contributing to homology of A/J² are exactly cyclically matched pairs of arrows: boundary zero, and the 2-chain of one idempotent and two arrows identifies x[y] with −y[x]. Consequently the commutator map

    ⊕_{i<j} V_ij⊗V_ji → J²/[A,J²],      x⊗y ↦ [x̃,ỹ]

is an isomorphism, with arbitrary lifts of the indicated primitive arrows. Its restriction to any set U of vertices forces

    ∑_{i<j in U} (dim V_ij)(dim V_ji) ≤ ∑_{i in U} dim e_i J² e_i.

This is multiplication-sensitive and applies even when no individual reciprocal pair has both products zero. A failure provides an actual dependency among cyclic arrow products and obstruction to finite global dimension. The formula has no implication that every negative unimodular C violates one of its inequalities, and is independent of characteristic. At the characteristic-three field-wide level the Cartan sign remains open.
