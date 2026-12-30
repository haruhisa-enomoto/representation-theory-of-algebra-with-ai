# Over a finite field the cosyzygy DIMENSIONS decide GSC

Date: 2026-08-01T02:32:19+09:00 (OS clock)
Thread: gorenstein-symmetry-proof, stratum P-68
Status: §1 proved/agent, self-contained on top of claim 63(b),(c);
§2-§3 a closed computational stratum.

Claim 63(f) says that at `id(_AA) = n < ∞` the conjecture for `A` is
exactly the boundedness of the integer sequence `pd Σ^i(A_A)`, where
`Σ^i` are the cosyzygies of the RIGHT regular module. Over a finite
field — which by Theorem P67-1 is no restriction — the sequence of
PROJECTIVE DIMENSIONS can be replaced by the sequence of plain
`k`-DIMENSIONS, which is cheaper to compute and needs no resolution.

## 1. The dimension form

**Lemma P68-0.** Let `k` be a finite field and `A` finite-dimensional
over `k`. For every `D` there are finitely many isomorphism classes of
`A`-modules of `k`-dimension `≤ D`, and therefore

```text
sup { pd M  :  dim_k M ≤ D ,  pd M < ∞ }  <  ∞ .
```

*Proof.* A module structure of dimension `d` is a `k`-algebra map
`A → M_d(k)`, and there are finitely many maps between finite sets. The
supremum is over a finite set of finite values. ∎

**Proposition P68-1.** Let `k` be finite and `id(_AA) = n < ∞`. Then

```text
id(A_A) < ∞   ⟺   the dimensions dim_k Σ^i(A_A) are bounded .
```

*Proof.* (⟹) If `id(A_A) = m` then `Σ^i = 0` for `i > m`.
(⟸) Bounded dimensions give finitely many isomorphism classes among the
`Σ^i`. Each `pd Σ^i` is finite by claim 63(b), so `{pd Σ^i}` is a finite
set of integers, hence bounded, and claim 63(c) gives `id(A_A) < ∞`. ∎

**Corollary P68-2 (new certificate (C8), a pure EXCLUSION).** If the
cosyzygy sequence of the right regular module repeats a NONZERO module,
`Σ^i ≅ Σ^j ≠ 0` with `i < j`, then `id(_AA) = ∞` and `A` is not a
candidate at all.

*Proof.* A repeat makes the tail periodic, so the dimensions are
bounded. If `id(_AA)` were finite, Proposition P68-1 would give
`id(A_A) < ∞`, hence `Σ^i = 0` for large `i`, contradicting periodicity
with a nonzero term. ∎

**Corollary P68-3 (counterexample anatomy, dimension form).** Over a
finite field a GSC counterexample has

```text
dim_k Σ^i(A_A) → ∞ ,
```

with all `Σ^i` pairwise non-isomorphic. Together with claim 74(a) this
is a statement about the conjecture as a whole, not about a restricted
case.

Why this is worth having next to claim 63(f) and certificate (C7):

- it is CANONICAL — the sequence `Σ^i(A_A)` is attached to `A` itself,
  where (C7) needs a hypothetical semi-Gorenstein-projective witness;
- it is CHEAP — one injective envelope per step, no projective
  resolution, no `Ext`;
- it fires early — (C8) excludes a candidate before any of the
  certificates in the P-63 sheet is run, and the growth rule
  `pd Σ^{i+1} = pd Σ^i + 1` above level `n` (claim 63) says the
  dimensions must keep growing forever, not merely be unbounded.

## 2. The stratum: every `rad³ = 0` algebra on three non-local quivers

Claim 59 closes the monomial algebras and claim 73(b) closes the local
ones, so the frontier is NON-MONOMIAL and NON-LOCAL. With `rad³ = 0`
the admissible ideals on a fixed quiver are exactly `I = V + rad³` with
`V` any subspace of the degree-two span, and that span splits into
`(source, target)` blocks, so the stratum is the product of the subspace
lattices of the blocks — a finite list with an exact count, monomial and
non-monomial alike.

| quiver | arrows | degree-two blocks | subspace lattices | presentations |
| --- | --- | --- | --- | --- |
| `C2L` | `a:1→2`, `b:2→1`, `x:1→1` | `[ab,xx]`, `[xa]`, `[bx]`, `[ba]` | 5, 2, 2, 2 | 40 |
| `K2R` | `a,c:1→2`, `b:2→1` | `[ab,cb]`, `[ba,bc]` | 5, 5 | 25 |
| `L2A` | `x,y:1→1`, `a:1→2` | `[xx,xy,yx,yy]`, `[xa,ya]` | 67, 5 | 335 |

`400` presentations over `GF(2)`. They are searched up to change of
generators: modulo `rad³` a substitution `arrow ↦ arrow + degree ≥ 2`
fixes the degree-two span, so only the LINEAR part acts and the group is
the product of the `GL` of each parallel arrow class — trivial on `C2L`,
`GL_2(𝔽_2)` of order 6 on `K2R` and on `L2A`. That leaves `135` orbit
representatives (40 + 10 + 85), of which `78` have a coordinate subspace
as ideal — monomial, already covered by claim 59 — and `57` do not.

Two honest limits on the scope. First, the reduction merges only linear
changes of generators, so `135` may still contain isomorphic duplicates
and `57` is an upper bound on the genuinely new members. Second, the
coefficient field is `GF(2)` only: by claim 74(k) the quiver shape is
general but the coefficient field must range over all finite fields, so
this stratum closes the `𝔽_2` presentations of these three quivers, not
every algebra on them.

## 3. Results

**The `rad³ = 0` stratum.** 400 presentations in 135 orbits (78 with a
monomial ideal, 57 without). Four are decided — `id = 0/0` and `2/2` on
`C2L`, `2/2` twice on `K2R`, two of them non-monomial — and 131 have
neither side resolved within bound 10 / cap 400. ZERO presentations
have the counterexample shape, so the escalation path was never
entered. Runtime 858 s. Record:
[`p68-rad3-subspaces-gf2.md`](../../../results/gorenstein-symmetry-proof/p68-rad3-subspaces-gf2.md).

**Certificate (C8) measured.** On the closed 140-presentation stratum
of P-56/P-66 the cosyzygy walk terminates for 31 presentations — which
reproduces the finite-`id` counts 13 and 18 of P-59 and P-66 exactly —
and REPEATS for 26 of the remaining 109, proving `id(_AA) = ∞` for
those with no `Ext` and no module search. Every repeat occurs at step
2, 3 or 4. Raising the step budget from 8 to 12 does not find more
repeats: the presentations (C8) fails to kill are genuinely of the
growing kind, with cosyzygy dimensions reaching 1344 and 1680 inside
12 steps — precisely the shape Corollary P68-3 requires of a
counterexample. Record:
[`p68-c8-cosyzygy-repeat-gf2.md`](../../../results/gorenstein-symmetry-proof/p68-c8-cosyzygy-repeat-gf2.md).
