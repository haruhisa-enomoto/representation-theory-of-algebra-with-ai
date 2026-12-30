# Every rad³ = 0 algebra on three non-local GF(2) quivers

Date: 2026-08-01
Thread: gorenstein-symmetry-proof (stratum P-68, claim 76)
Status: verified-computationally, closed scope; 400 presentations in
135 orbits, 4 decided, 0 of the counterexample shape

## What was computed

With `rad³ = 0` the admissible ideals on a fixed quiver are exactly
`I = V + rad³` for `V` a subspace of the degree-two span, and that span
splits into `(source, target)` blocks. The stratum is therefore the full
product of the subspace lattices of the blocks — monomial and
non-monomial alike — reduced by the change-of-generators action, which
modulo `rad³` is the product of the `GL` of each parallel arrow class.

For each orbit representative: `id(_AA)` and `id(A_A)` through the
thread's standard test, bound 10, dimension cap 400. A case with one
side finite and the other not — the counterexample shape — is re-run on
the unresolved side at bound 24, cap 6000 before being reported.

## Exact scope

| quiver | arrows | degree-two blocks | lattice sizes | presentations | symmetry | orbits |
| --- | --- | --- | --- | --- | --- | --- |
| `C2L` | `a:1→2`, `b:2→1`, `x:1→1` | `[ab,xx]`,`[xa]`,`[bx]`,`[ba]` | 5,2,2,2 | 40 | 1 | 40 |
| `K2R` | `a,c:1→2`, `b:2→1` | `[ab,cb]`,`[ba,bc]` | 5,5 | 25 | 6 | 10 |
| `L2A` | `x,y:1→1`, `a:1→2` | `[xx,xy,yx,yy]`,`[xa,ya]` | 67,5 | 335 | 6 | 85 |
| total | | | | **400** | | **135** |

Of the 135 representatives, `78` have a monomial ideal — already covered
by claim 59 — and `57` do not, so the non-monomial half is the new part.
Runtime 858 s.

## Outcome

| verdict | count |
| --- | --- |
| both `id` finite, and equal | 4 |
| neither side resolved within bound 10 / cap 400 | 131 |
| **one side finite, the other not (counterexample shape)** | **0** |

- **No counterexample shape anywhere in the stratum.** The escalation
  path was never entered, because no presentation had a finite `id` on
  one side without a finite `id` on the other.
- The four decided cases are `id = 0/0` and `2/2` on `C2L` and `2/2`
  twice on `K2R`; two of the four are NON-monomial, so the check does
  bite outside claim 59.
- The 131 undecided cases split as `86` where both sides ran past the
  dimension cap and `43` where both sides exhausted the bound with
  syzygies still non-projective. Both are the `id = ∞` shape on both
  sides, which satisfies GSC, but neither is a proof.

## Honest limits

- `neither resolved` is not a proof that both sides are infinite. The
  residual risk is a presentation with `id(_AA)` finite but larger than
  `10` and `id(A_A) = ∞`. For algebras of dimension `≤ 11` that is
  implausible, and it is not excluded here.
- `GF(2)` only. By claim 74(k) the quiver shape is general, but the
  coefficient field has to range over all finite fields; the same three
  quivers over `GF(4)` are untouched, and the engine runs about two
  orders of magnitude slower there.
- The symmetry reduction uses only the LINEAR part of a change of
  generators. That is exact for `rad³ = 0` (a substitution
  `arrow ↦ arrow + degree ≥ 2` acts trivially on the degree-two span),
  but orbits under isomorphisms not of this form are not merged, so
  `135` may still contain isomorphic duplicates.

## Reproduce

```text
uv run python experiments/gorenstein-symmetry-proof/p68-radical-cube-zero-subspace-stratum.py \
  --quivers C2L,K2R,L2A --field-degree 1 --bound 10 --dimension-cap 400 \
  --escalate-bound 24 --escalate-cap 6000 \
  --out data/gorenstein-symmetry-proof/p68-rad3-subspaces-gf2.json
```

Engine: the Rust QPA port through its Python binding (`qpa-rust`).
