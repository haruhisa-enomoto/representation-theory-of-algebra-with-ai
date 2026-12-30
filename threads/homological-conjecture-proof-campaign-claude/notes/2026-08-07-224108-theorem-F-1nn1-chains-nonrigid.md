# Theorem F: cyclic chain modules over (1,n,n,1) symmetric algebras are never Ext¹-rigid

Date: 2026-08-07T22:41:08+09:00
Agent: claude

The last Loewy-4 wall.  `Λ` symmetric local, `Λ/rad = k`, Loewy layers
`(1, n, n, 1)`, `d = 2n + 2`, `soc = rad³` one-dimensional.  This
profile family contains the Liu--Schulz algebras (`n = 3`) and the
char-2 quaternion algebra — the only noncommutative symmetric local
algebras of `d <= 8` with `rad⁴ = 0` (rounds 22–23).

## Standing structure (proved/agent)

- The pairing `V × rad²/rad³ → soc`, `(z, m) ↦ φ(zm)` is nondegenerate
  on both sides: `(rad²)^⊥` has dimension `d − (n+1) = n + 1` and
  contains `rad²` (dimension `n + 1`), so they are equal; by symmetry
  of `φ` the two one-sided kernels coincide.  Hence for every `v ∈ V`
  nonzero: `v·rad² = rad²·v = soc`.
- Every chain element has nonzero degree-1 part: if `u ∈ rad²` then
  `dim uΛ <= 2`, so `dim ann_r(u) >= d − 2 >= 2n`, while any principal
  right ideal has dimension `<= n + 2 < 2n` for `n >= 3` (and `n = 2`
  is commutative by Theorem C).  So `ann_r(u) = u′Λ` is impossible with
  `u ∈ rad²`, for `u` and for every chain successor.
- For `u = v + p` (`v ∈ V` nonzero, `p ∈ rad²`), with
  `r := rank μ(v, −) : V → rad²/rad³`:
  `uΛ = ku ⊕ (deg-2 span of dim r) ⊕ soc`, so `m = dim uΛ = 2 + r`;
  Frobenius equality `dim Λu = dim uΛ` gives `rank μ(−, v) = r` too.
  The chain forces `dim u′Λ = d − m`, i.e. `r(v′) = 2n − 2 − r`, and
  `r(v′) <= n` gives `r >= n − 2`, `r >= 1`.

## Theorem F (proved/agent, any characteristic)

Every cyclic chain module `M = Λ/uΛ` (i.e. `ann_r(u) = u′Λ`
principal) over such `Λ` has `Ext¹_Λ(M, M) ≠ 0`.

Proof.  By the transporter criterion and QF double annihilation
(`ann_l(u′) = Λu`), `dim Ext¹ = f(1) + f(0) − m` with
`f(0) = dim(Λu ∩ uΛ)`, `f(1) = dim(Λu′ ∩ uΛ)`.

Lower bounds by leading-degree counting.  Key lifting device: if two
elements of the four ideals share a degree-2 class, their difference
lies in `rad³ = soc`, and `soc` lies in ALL of `uΛ, Λu, u′Λ, Λu′`
(previous section), so the common class lifts into the intersection.

- `f(0)`: contains `u` (degree-1 leading), lifts of
  `μ(v,V) ∩ μ(V,v)` (dimension `>= (2r − n)⁺` inside the
  `n`-dimensional middle layer), and `soc`.  So
  `f(0) >= 2 + (2r − n)⁺`.
- `f(1)`: contains `soc` and lifts of `μ(v,V) ∩ μ(V,v′)` of dimension
  `>= r + r(v′) − n = n − 2`.  So `f(1) >= 1 + (n − 2)`.

Then `f(1) + f(0) >= n + 1 + (2r − n)⁺` and `m = 2 + r`:

- if `2r <= n`: `n + 1 > 2 + r` because `r <= n/2 < n − 1` (`n >= 3`);
- if `2r > n`: the bound is `2r + 1 > 2 + r` because `r >= 2`.

In all cases `f(1) + f(0) > m`, so `Ext¹(M, M) ≠ 0`.  ∎

Calibration: Liu--Schulz (`n = 3`, `u = x + y`) has `r = 2`, `m = 4`,
`f(0) = 3`, `f(1) = 2` — both bounds are attained exactly, and
`dim Ext¹ = 1`: the theorem is sharp, and `ed = 1` is OPTIMAL in this
class (no cyclic-chain `ed = 0` exists where Diveris--Purin found
`ed = 1`).

## Corollary (Loewy-4 exclusion, d <= 8 complete)

Combining Theorem F with rounds 21–23: over EVERY symmetric local
algebra of Loewy length `<= 4` and dimension `<= 8` (and over
`(1,n,n,1)` for every `n`, and every commutative Frobenius local
algebra), no cyclic chain module is Ext¹-rigid — in particular no
cyclic full-window `(W)`-counterexample and no cyclic bounded `ed = 0`
module `(W')` exists there.  The `d <= 8` program now stands on the
Loewy `>= 5` profiles alone: `(1,2,1,1,1)`; `(1,2,2,1,1)`,
`(1,2,1,1,1,1)`, `(1,3,1,1,1)`; and the `d = 8` length-5/6 analogues.

## Canonical implications

- Ledger: round 24; the sharpest theorem of the campaign so far — the
  Liu--Schulz profile family is closed against `ed = 0` cyclic chains,
  proving optimality of the known boundary and reducing `d <= 8` to
  thin Loewy `>= 5` profiles.
