# The Euler barrier: why every dimension count in this thread is tautological

Date: 2026-08-01T00:40:14+09:00 (OS clock)
Thread: gorenstein-symmetry-proof, stratum P-61
Status: proved/agent. A method constraint, in the same catalogue as
claims 64(f) and 65(e), but of a different type: those two say a route
proves too much, this one says a whole family of routes proves nothing.

Standing hypothesis: `A` artin algebra, `id(_AA) = n < ∞`, `c` the
Euler vector of claim 68.

## 1. The observation

Call a short exact sequence of left modules **transparent** if all
three terms lie in `⊥A ∪ add({}_AA)` — equivalently, if applying
`Hom_A(−,A)` to it leaves it exact. Every sequence this thread has
dualized is transparent:

```text
0 → ΩG → P → G → 0          (G semi-GP)
0 → N → R → ℧N → 0          (N torsionless semi-GP, R ∈ add A)
0 → G/K → R → ℧G → 0        (G semi-GP, K = ker φ_G)
```

**Proposition P61-1.** Let `0 → X → Y → Z → 0` be transparent. Then

```text
dim X^* + dim Z^* = dim Y^* ,
⟨c, dim X⟩ + ⟨c, dim Z⟩ = ⟨c, dim Y⟩ ,
```

and the first identity is the second: on `⊥A ∪ add(A)`,
`dim (−)^* = ⟨c, dim −⟩` (claim 68(c), and `dim P^* = ⟨c, dim P⟩` for
projectives since projectives are semi-GP).

*Proof.* Transparency makes `Hom(−,A)` exact on the sequence, so
`dim (−)^*` is additive there; `⟨c,−⟩` is additive on all short exact
sequences; the two agree termwise. ∎

**Corollary P61-2 (the barrier).** Any identity between the numbers
`dim(−)` and `dim(−)^*` of modules in `⊥A ∪ add(A)`, derived by
splicing and dualizing transparent sequences, is a formal consequence
of additivity of the single linear functional `⟨c,−⟩`. In particular
such an argument can never produce a relation that is not already
implied by the dimension vectors.

## 2. What it rules out

`GSC(A)` in its sharpest form (claim 69(b)) asks: for `N` torsionless
and semi-Gorenstein-projective, is `coker φ_N = 0`? Now

```text
dim coker φ_N = dim N^{**} − dim N ,      N^{**} = Hom_{A^op}(N^*, A) .
```

`N^*` is a RIGHT module and `Hom_{A^op}(N^*, A)` is a `Hom` over `A^op`.
It is NOT one of the quantities the system of Proposition P61-1
computes: that system knows `dim(−)` and `dim(−)^*` for left modules in
`⊥A ∪ add(A)`, and `N^{**}` is a second dual — one step across the
side. So `dim coker φ_N` is invisible to it.

This is why every dimension count attempted in this thread closes into
a tautology. Two worked instances, both re-derived and both collapsing:

- Lemma P60-1 (`ker φ_G ≅ coker φ_{ΩG}`) fed back into the dimension
  count of `(S2)` returns `dim (ΩG)^{**} = dim ΩG + dim ker φ_G`, which
  IS Lemma P60-1. No new content.
- The `℧`-side count with `(℧N)^* ≅ Ω(N^*)` (claim 61(a)) returns
  `dim Ω(N^*) = dim R^* − dim N^*`, which is the definition of a
  syzygy. No new content.

Both were pursued to completion before the pattern was recognized;
they are recorded so the third attempt is not made.

## 3. What it demands

A proof must produce information about `Hom_{A^op}(N^*, A)` — or
equivalently about `Ext^*_{A^op}(N^*, A)` — that does not come from the
left-side Euler system. The thread already names the object: claim
61(c), "`(Ω^{e}S)^*` is semi-Gorenstein-projective over `A^op`". The
barrier explains WHY that formulation is the frontier rather than an
accident of bookkeeping: it is the first statement in the chain that
lives on the side where no Euler form is available, because an Euler
form there is `id(A_A) < ∞`, the conclusion.

Combine with the earlier constraints:

- claims 64(f), 65(e): a purely formal route proves too much (it would
  prove semi-GP ⟹ Gorenstein-projective over any algebra, refuted by
  `Λ(q)`). So a proof must USE `id(_AA) < ∞`.
- claim 68: the only place `id(_AA) < ∞` has been made to act so far
  is the Euler vector — and this note shows that action is confined to
  degree `0` on one side.
- Therefore `id(_AA) < ∞` must be used somewhere OTHER than through
  dimension counts of `Hom(−,A)` on `⊥A`.

The two candidates that survive all three constraints:

1. The Auslander condition (claim 67), which crosses sides by a
   symmetry theorem rather than by counting — but which claim 67
   shows lands on SNC and stops there.
2. Structure of the finite projective resolution `Q_•` of `D(_AA)_A`
   beyond its class in `K_0` — its differentials, not its
   multiplicities. Claim 68 consumed only `Σ(−1)^j [Q_j]`. Untouched.

Item 2 is the only untried thing left in the METHOD CONSTRAINT's
sense, and it is now sharply posed: use the maps of `Q_•`, not its
Euler characteristic.
