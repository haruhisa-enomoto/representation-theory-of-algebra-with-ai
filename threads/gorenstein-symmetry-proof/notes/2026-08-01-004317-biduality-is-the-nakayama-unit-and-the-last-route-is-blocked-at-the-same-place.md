# Biduality is the Nakayama unit, and the last route is blocked at the same place

Date: 2026-08-01T00:43:17+09:00 (OS clock)
Thread: gorenstein-symmetry-proof, stratum P-62
Status: proved/agent, self-contained. Closes the "differentials of
`Q_•`" route of claim 70(e) — with a reason, not a shrug.

Notation. `T = D(A)` as an `A`-`A`-bimodule; `T_A = D(_AA)` with
`pd T_A = id(_AA) = n < ∞` (the hypothesis); `_AT = D(A_A)` with
`pd {}_AT = id(A_A)` (the conclusion). `ν = T ⊗_A −` is the Nakayama
functor on left modules, `ν^{-1} = Hom_A({}_AT, −)` its right adjoint,
`η` the unit of the adjunction. `Q_• → T_A` is the minimal projective
resolution of the right module `T`, length `n`.

## 1. Biduality IS the Nakayama unit

**Lemma P62-1.** For every f.g. left module `G`, naturally in `G`:

```text
G^*   ≅ D(νG) ,          G^{**} ≅ ν^{-1}νG ,
```

and under the second isomorphism `φ_G : G → G^{**}` is the unit
`η_G : G → ν^{-1}νG`.

*Proof.* `D(T ⊗_A G) ≅ Hom_A(G, D(T_A)) = Hom_A(G, {}_AA) = G^*`, the
standard tensor-hom duality for a right module `T` and a left module
`G`. Then

```text
G^{**} = Hom_{A^op}(G^*, A_A) ≅ Hom_{A^op}(D(νG), A_A)
       ≅ Hom_A(D(A_A), DD(νG)) = Hom_A({}_AT, νG) = ν^{-1}νG ,
```

using that `D` is a duality `mod A^op ≅ (mod A)^op`. Both isomorphisms
are natural.

For the identification of the maps: both `φ` and `η` are natural
transformations `id → (−)^{**}` under the above, and on `P = Ae_i`
both are the canonical isomorphism `Ae_i ≅ Hom_A(T, Te_i)`. Given any
`G`, choose an epimorphism `P ↠ G` with `P` projective; naturality
gives `φ_G ∘ p = p^{**} ∘ φ_P` and `η_G ∘ p = (ν^{-1}νp) ∘ η_P`, and
`p` is epi, so `φ_G = η_G`. ∎

**Corollary P62-2 (dictionary).**

```text
G torsionless  ⟺  η_G injective ,
G reflexive    ⟺  η_G bijective ,
GSC(A)         ⟺  η_G is injective for every G ∈ ⊥A
               ⟺  η_N is bijective for every torsionless N ∈ ⊥A
                                             (claim 69(b)) .
```

So the whole conjecture is the injectivity of one canonical natural
transformation on one subcategory.

## 2. Why the last route is blocked at the same place

Claim 70(e) left exactly one untried route: use the DIFFERENTIALS of
`Q_•`, not just its class in `K_0`. Here is what that data can and
cannot do.

**Proposition P62-3.** The pair (`pd T_A = n`, the complex `Q_•` with
its differentials) determines exactly the derived functor
`T ⊗^L_A − ` on left modules, i.e. the family

```text
Tor_j^A(T, G) ≅ D Ext^j_A(G, A) ,   j = 0,…,n ,
```

as functors — including module structures, not only dimensions. It
determines the HYPOTHESIS `G ∈ ⊥A` completely, and it determines `G^*`
(as `D` of `H_0`).

It does NOT determine `G^{**}`. By Lemma P62-1, `G^{**} = ν^{-1}νG`,
and `ν^{-1} = Hom_A({}_AT, −)` is built from the LEFT structure of `T`.
Nothing in `Q_•` sees the left structure: `Q_•` is a complex of
projective RIGHT modules, and the left action of `A` on `T` lifts to it
only up to homotopy, hence only after choosing a bimodule replacement.

*Consequence.* Every route in the census is now accounted for:

| route | status |
| --- | --- |
| `℧`-splice (claim 64(f)) | proves too much; `Λ(q)` refutes |
| biduality spectral sequence (claim 65(e)) | proves too much; `Λ(q)` refutes |
| Auslander symmetry (claim 67) | crosses sides, lands on SNC, stops |
| dimension counts on `⊥A` (claim 70) | tautological; cannot see `coker φ` |
| differentials of `Q_•` (this note) | computes the hypothesis, not the conclusion |

**What is left, stated exactly.** `T_A` and `_AT` are two module
structures on ONE `k`-space, compatible because `T` is a bimodule. The
hypothesis constrains one, the conclusion asks about the other, and no
argument that keeps them apart can work. So a proof must use the
bimodule compatibility. It cannot use `pd_{A^e} T`: that is `∞` already
for `A = k[x]/(x²)`, where both one-sided dimensions are `0` (recorded
in the METHOD CONSTRAINT). So it must be a STABLE or RELATIVE bimodule
invariant — one that is finite for `k[x]/(x²)` and that specializes to
each one-sided `pd`.

This is not a proof and it is not a route. It is the precise shape the
route must have, obtained by eliminating everything else.

## 3. Consistency

- `A` self-injective: `T ≅ A` as bimodules up to the Nakayama
  automorphism, `ν` is an equivalence, `η` is an isomorphism on all of
  `mod A`, and every module is reflexive. ✓ matches Corollary P62-2.
- `gldim A < ∞`: `ν` is a Serre functor on `D^b`, `η` is invertible on
  perfect complexes, and `⊥A = add(A)` up to syzygies. ✓
- `Λ(q)` (claim 49(c)): has `G ∈ ⊥A` with `η_G` NOT injective. Since
  `id(_AA) = ∞` there, `Q_•` is infinite and Proposition P62-3's
  hypothesis is unavailable. ✓ no contradiction.
