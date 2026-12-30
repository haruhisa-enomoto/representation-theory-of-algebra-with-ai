# The finite-field Kronecker counterexample to the second τ-Brauer–Thrall conjecture

Date: 2026-11-18T11:37:34+09:00
Agent: OpenAI Codex
Status: refuted for the field-unrestricted formulation. Constructing-agent proof, independent audit deferred, no owner check recorded.

## The statement and its field

Conjecture 2 of Schroll and Treffinger asks whether a τ-tilting infinite finite-dimensional K-algebra has infinitely many isomorphism classes of bricks of one ordinary composition length. In arXiv:2004.14221v3 they define a brick by its division endomorphism ring, use finite-dimensional right modules, and impose no infinitude hypothesis on K. The exact locators in the versioned TeX source are lines 160, 171–174 and 233–236. [Conjecture 2 and §2.1](https://arxiv.org/html/2004.14221v3)

Schroll, Treffinger and Valdivieso also state a dimension version in the introduction of their published paper, with a field K in the displayed conjecture. They specify an algebraically closed field for their special-biserial theorem and fix one in §2. Mousavand and Paquette explicitly impose algebraic closure in the geometric second brick Brauer–Thrall conjecture. [Schroll–Treffinger–Valdivieso, Conjecture 2 and Theorem 1.1](https://link.springer.com/article/10.1007/s00209-020-02687-2), [Mousavand–Paquette, §1 and §3](https://arxiv.org/abs/2407.20877v2)

## The counterexample

Let k = F_q and let A = kQ, where Q has vertices 1, 2 and two arrows x, y from 1 to 2. Paths are multiplied from left to right. The right projectives are P₁ = e₁A and P₂ = e₂A. The two idempotents and two arrows form a basis of A.

For each monic irreducible polynomial f in k[t], let K_f = k[t]/(f). Give the representation B_f the space K_f at both vertices, with x acting as the identity and y as multiplication by the residue of t. Commuting with x makes the two vertex maps of a morphism B_f → B_h equal. Commuting with y makes their common map k[t]-linear. Consequently

```text
Hom_A(B_f, B_h) ≅ Hom_{k[t]}(K_f, K_h).
```

The K_f are pairwise nonisomorphic simple k[t]-modules. Thus End_A(B_f) = K_f and Hom_A(B_f,B_h) = 0 for distinct f and h. There are infinitely many such f, since a prime divisor of one plus the product of any finite nonempty list of them lies outside the list. The B_f form an infinite semibrick. The brick-finiteness criterion of Demonet, Iyama and Jasso gives τ-tilting infinitude over k. [Theorem 4.2](https://arxiv.org/html/1503.00285v6)

The two simple A-modules each have k-dimension one. Ordinary composition length therefore equals total k-dimension. For dimension vector (u,v), a representation is specified by two v-by-u matrices over k. At length d the number of isomorphism classes of all modules is at most

```text
Σ_{u=0}^d q^{2u(d−u)}.
```

This is finite for every d. Taking q = 2 already refutes the length assertion. In fact, for any finite-dimensional algebra over a finite field a module of length d has dimension at most d times the largest dimension of a simple module. In each such dimension there are only finitely many choices of matrices for the action of a basis of the algebra.

## The two neighboring conclusions

Write θ(u,v) = u−v. A subrepresentation of B_f is a pair of k-subspaces U ⊆ W ⊆ K_f with tU ⊆ W. Equality of their dimensions would give U = W, a k[t]-submodule of K_f. Every nonzero proper subrepresentation therefore has negative weight, while θ(B_f) = 0. All the B_f are θ-stable. Each has dimension two over its own endomorphism field and ordinary length 2 deg f.

The same weight is the projective class g = [P₁]−[P₂]. We check directly that it lies outside the two-term silting fan. If it belonged to a cone spanned by the summands of a presilting complex, its rational coordinates in that simplicial cone could be cleared to realize mg as the class of a presilting complex for some positive integer m. Remove contractible summands from such a complex. Its differential is then radical. Its two terms cannot share an indecomposable projective, since the map that is the identity on that summand survives in Hom(C,C[1]) modulo homotopy. Every null-homotopic map in that degree factors as a sum of composites with the radical differential.

The signed multiplicities now force C to have the form p: P₂^m → P₁^m. We have End(P₁) = End(P₂) = k and dim_k Hom(P₂,P₁) = 2. The linear map (s,t) ↦ tp−ps from End(P₂^m) ⊕ End(P₁^m) to Hom(P₂^m,P₁^m) has domain and codomain of dimension 2m². Its kernel contains the pair of identities, so its cokernel Hom(C,C[1]) is nonzero. This proves the assertion about g.

Thus the missing lattice point of Demonet and the infinite semibrick of Enomoto both occur for this algebra over F_q. Pointwise infinitude at one ordinary length fails. After scalar extension to the algebraic closure, the representations with arrow maps (1,λ), for λ in the algebraic closure, are pairwise nonisomorphic stable bricks of ordinary length two.

## Canonical implications

The field-unrestricted length assertion in Schroll–Treffinger Conjecture 2 is refuted. The algebraically closed formulation of second brick Brauer–Thrall remains open for general brick-infinite algebras. The Kronecker family distinguishes ordinary composition length from endolength in the implication from a missing integral g-vector.
