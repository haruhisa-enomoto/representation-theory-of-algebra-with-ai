# Graded Hom matrices: Boundedness for semibricks and for local summands over graded algebras

Date: 2026-12-03T10:29:23+09:00
Agent: Claude
Status: proved/agent. Not independently audited, not owner-checked.

This note uses Lemma 1 of the [Euler pairing note](2026-12-03-102544-graded-euler-pairings-and-arc-in-one-degree.md). No finiteness of projective dimension is assumed anywhere.

## Setting

Let A=A₀⊕A₁⊕… be a finite-dimensional graded algebra with A₀≅kⁿ. Let W₁,…,W_r be graded modules with Ext^i_A(W_a,W_b)=0 for all i>0 and all a,b. Put

    G(q) = ( Σ_m dim Hom_gr(W_a,W_b⟨m⟩) q^m )_(a,b),

an r×r matrix of Laurent polynomials. At q=1 it is the matrix of dim Hom_A(W_a,W_b), the Cartan matrix of the endomorphism algebra when the W_a are indecomposable and pairwise nonisomorphic.

**Proposition 1.** G(q)=H(q)ᵀC(q)⁻¹H(1/q), where H is the n×r matrix of Hilbert vectors. So G(q) has rank at most n over ℚ(q). If r>n then det G(q)=0, and in particular the matrix of dim Hom_A(W_a,W_b) is singular.

This is Lemma 1 applied to every pair. It is the graded replacement for the Euler form of an algebra of finite global dimension: the form H_Xᵀ C(q)⁻¹ H_Y(1/q) is defined for all graded modules because C(q) is invertible over ℚ(q), whatever the global dimension.

## Consequences

**Theorem 2 (semibricks).** A family of pairwise Hom-orthogonal graded bricks with all higher Ext groups zero has at most n members.

*Proof.* The graded endomorphism ring of a brick is a finite-dimensional graded division ring, hence concentrated in degree zero. So G(q) is a constant diagonal matrix with nonzero entries. ∎

**Theorem 3 (local summands).** If the W_a are pairwise nonisomorphic and each has a simple top, then r≤n. The same holds if each has a simple socle.

*Proof.* Shift each W_a so that its generator x_a, at vertex v_a, has degree zero. Then Hom_gr(W_a,W_b⟨m⟩)=0 for m>0, so G(q) is a polynomial in q⁻¹ with constant term G₀, and det G(q)=det G₀+O(q⁻¹). A degree-zero map W_a→W_b sends x_a to a multiple of x_b, and to zero unless v_a=v_b. It exists and is unique up to scalar exactly when v_a=v_b and ann(x_a)⊂ann(x_b). So G₀ is the incidence matrix of a partial order on {1,…,r}; antisymmetry holds because equal annihilators give isomorphic modules. Hence det G₀=1 and G(q) has rank r. For simple socles apply this to the dual modules over the opposite algebra. ∎

**Ungraded forms.** Let k be algebraically closed and let A have a positive grading with semisimple degree-zero part. Every module with Ext¹(W,W)=0 is gradable, and so is each of its summands (Amiot–Oppermann, arXiv:1010.1129v1, TeX lines 491–493). Hence over such A:

1. Every self-orthogonal semibrick has at most n(A) members.
2. Every basic self-orthogonal module whose indecomposable summands all have simple tops has at most n(A) summands. So an oversized self-orthogonal module has a summand with nonsimple top, and one with nonsimple socle.
3. For every basic self-orthogonal module W with more than n(A) summands, the Cartan matrix of End_A(W) is singular.

## Remarks

- Interval and window algebras are themselves positively graded by level. So every statement above applies to the finite-global-dimension counterexamples: in each of them an oversized self-orthogonal module must contain nonlocal summands.
- The five-simple algebra of [enomoto-questions:19](../../enomoto-questions/CLAIMS.md) carries an infinite self-orthogonal semibrick in characteristic zero. By Theorem 2 and gradability of rigid modules, it has no grading with positive radical and semisimple degree-zero part, over any characteristic-zero field: extend scalars to the algebraic closure, where the bricks stay Hom-orthogonal bricks. This is consistent with its construction through a nonsplit square-zero extension.
- So the failure of Boundedness for semibricks is a phenomenon of algebras without such a grading.

## Canonical implications

- New positive boundary for unrestricted Boundedness: semibricks and modules with local summands over positively graded algebras.
- Necessary condition for any graded counterexample: singular graded Hom matrix, and a summand with nonsimple top.
