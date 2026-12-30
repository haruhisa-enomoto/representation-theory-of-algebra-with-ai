# No local algebra is a counterexample, and every classical witness is local

Date: 2026-08-01T01:19:11+09:00 (OS clock)
Thread: gorenstein-symmetry-proof, stratum P-65
Status: proved/agent, self-contained. Part 1 is classical folklore;
the proof is included because it is three lines and the consequence is
load-bearing for the hunt.

## 1. A local artin algebra has finitistic dimension zero

**Lemma P65-1.** Let `A` be a local artin algebra (`A/rad A` a division
ring). Then every f.g. module of finite projective dimension is
projective.

*Proof.* If `rad A = 0` then `A` is a division ring and there is
nothing to prove. Otherwise let `M` have `pd M = m ≥ 1` and take the
minimal projective resolution; its tail is an injection
`f : P_m ↪ P_{m-1}` with image inside `rad P_{m-1}`. `A` is local, so
`P_m = A^r` and `P_{m-1} = A^s` are free, and `f` is right
multiplication by a matrix `C ∈ M_{r×s}(A)` whose entries lie in
`rad A` by minimality. Pick `0 ≠ t ∈ soc(A_A)`, the RIGHT socle, so
`t · rad A = 0`. Then

```text
f(t, 0, …, 0) = (t C_{1,1}, …, t C_{1,s}) = 0 ,
```

while `(t,0,…,0) ≠ 0`. So `f` is not injective — a contradiction. ∎

The right socle is nonzero for every nonzero artin algebra, and
locality is exactly what makes every projective free, so that a single
`t` kills a whole row.

## 2. Consequence for GSC

**Theorem P65-2.** A local artin algebra with `id(_AA) < ∞` is
self-injective. In particular every local artin algebra satisfies GSC,
and a GSC counterexample has at least two simple modules.

*Proof.* `id(_AA) = pd(T_R)` with `T_R = D(_AA)_A` (thread
convention), so `pd(T_R) < ∞`. `A^op` is local too, so Lemma P65-1
applies to right modules and `T_R` is projective. Then
`_AA = D(T_R)` is an injective left module, i.e. `A` is left
self-injective, hence self-injective. ∎

Second proof, from the thread: `A^op` local gives `findim(A^op) = 0`
by Lemma P65-1, and claim 63(d) turns `findim(A^op) < ∞` into "`A` is
Gorenstein with `id(A_A) ≤ findim(A^op)`", here `= 0`. The two agree.

## 3. Why this matters for the hunt

Every classical witness for `semi-Gorenstein-projective ≠
Gorenstein-projective` is LOCAL:

| witness | shape |
| --- | --- |
| Gasharov--Peeva `B_α`, `A_α` | graded local, `rad³ = 0` / `rad⁴ = 0` |
| Liu--Schulz | local |
| Jorgensen--Şega Example 3 | commutative local, `dim_k = 8` |
| Ringel--Zhang `Λ(q)` | local, `dim_k = 6` |

By Theorem P65-2 not one of them can ever be pushed to finite
`id(_AA)` while staying local: locality alone forces `id(_AA) = ∞`
there, with no reference to the base field. Combined with claim 72,
the known examples fail to be counterexamples for TWO independent
reasons:

- they are local, so finite `id(_AA)` would make them self-injective
  and the witness would disappear (this note);
- their parameter must have infinite multiplicative order, so they do
  not exist over a locally finite field at all (claim 72).

**Correction to the hunt shape stated in stratum P-63.** "Deform
`Λ(q)` to gain finite `id` without losing the module" is only
achievable OUTSIDE the local world: any such deformation must add a
second simple. That is a real narrowing — the entire `rad³ = 0` local
stratum over any field, in which every known witness lives, is closed.

## 4. The same proof without locality: a socle criterion

Locality was used only to make every projective free, so that one
socle element kills a whole row. Keeping track of the vertex gives the
general statement. `A` is basic, `e_1,…,e_r` a complete set of
primitive orthogonal idempotents, `S_i` the simple left module at `i`.

**Lemma P65-3.** Let `N` be a f.g. RIGHT module with `pd N = m ≥ 1`,
and let `Q_m` be the last term of its minimal projective resolution.
Then no indecomposable summand `e_iA` of `Q_m` has `S_i ↪ {}_AA`.

*Proof.* A homomorphism of right modules `e_iA → e_jA` is left
multiplication by an element of `e_j A e_i`, and minimality puts it in
`e_j (rad A) e_i`. Suppose `e_iA` is a summand of `Q_m` with
`S_i ↪ {}_AA`; that embedding produces `0 ≠ t ∈ e_iA` with
`(rad A) t = 0` (take `t` spanning the image; `e_i t = t` because the
image is `S_i`). The component of the tail map on that summand is left
multiplication by elements of `(rad A) e_i`, so it kills `t`. The tail
map is injective — contradiction. ∎

**Theorem P65-4.** If every simple left module embeds in `{}_AA` —
equivalently `e_i soc({}_AA) ≠ 0` for every `i`, i.e. `{}_AA` is a
cogenerator — then `findim(A^op) = 0`. If in addition `id(_AA) < ∞`
then `T_R = D(_AA)_A` is projective and `A` is self-injective.

*Proof.* Lemma P65-3 leaves no admissible `Q_m`, so `m = 0` for every
right module of finite projective dimension. Then `pd T_R = id(_AA)`
is finite, hence `0`, and `_AA = D(T_R)` is injective. ∎

Theorem P65-2 is the case `r = 1`: a local algebra has one simple and
a nonzero socle, so the hypothesis is automatic. The mirrored
statement holds with the sides exchanged: if every simple right module
embeds in `A_A` then `findim(A) = 0`.

**Name.** "Every simple left module embeds in `{}_AA`" is the classical
LEFT KASCH condition (equivalently every maximal left ideal is an
annihilator; equivalently `soc({}_AA)` contains every simple). So
Theorem P65-4 reads: *a left Kasch artin algebra has
`findim(A^op) = 0`, hence is self-injective as soon as
`id(_AA) < ∞`.* Local algebras are Kasch, which is Theorem P65-2.
Possibly folklore; the proof above is self-contained either way.

**Reformulation in the thread's grade language.** For `N` a right
module with minimal resolution and `pd N = m ≥ 1`, the image of
`Hom(Q_{m-1},A) → Hom(Q_m,A) = ⊕_i Ae_i` lies in `⊕_i (rad A)e_i`, so

```text
top Ext^m_{A^op}(N, A) = ⊕_{i ∈ supp Q_m} S_i .
```

Lemma P65-3 therefore says exactly:

> **(P65-3′)** If `1 ≤ pd N < ∞` then every simple in the top of
> `Ext^{pd N}_{A^op}(N, A)` has grade `≥ 1`.

This is unconditional — no Auslander condition, no hypothesis on `id`.
It is the degree-`0` shadow of the grade machinery of claim 65(h), and
it is what makes the Kasch case collapse: Kasch says every simple has
grade `0`, and then no `N` with `1 ≤ pd N < ∞` can exist at all.
Conversely it links GSC to the Nakayama circle from the opposite end
from claim 67: the generalized Nakayama conjecture asks that every
simple have `Ext^i(S,A) ≠ 0` for SOME `i`, and Kasch is the extreme
case where `i = 0` works for all of them.

**Corollary P65-5 (new pruning row).** A GSC counterexample has a
simple left module that does NOT embed in `{}_AA`: its left socle
misses a simple. Otherwise `findim(A^op) = 0`, contradicting
`findim(A^op) = ∞` (claim 63(e)). The test is one socle computation
per algebra, cheaper than every certificate in the P-63 sheet.

**The sharp form.** The proof of Lemma P65-3 only needs the tail
`Q_m ↪ rad Q_{m-1}`, so it proves the exact criterion:

**Proposition P65-6.** `findim(A^op) = 0` **iff** no indecomposable
projective right module embeds into the radical of a projective right
module.

*Proof.* (⟸) If `pd N = m ≥ 1`, the tail of the minimal resolution
embeds `Q_m` into `rad Q_{m-1}`; restrict to an indecomposable
summand. (⟹) If `e_iA ↪ rad P`, put `N = P/e_iA`. The presentation
`0 → e_iA → P → N → 0` is minimal, so `pd N ≤ 1`, and `N` is not
projective: a splitting would exhibit `e_iA` as a summand of `P`
contained in `rad P`, forcing `e_iA ⊆ rad(e_iA)` and `e_iA = 0` by
Nakayama. So `pd N = 1`. ∎

Kasch is the cheap sufficient condition for the left-hand side: an
`e_iA` with `e_i soc({}_AA) ≠ 0` carries an element killed by
`rad A`, and every map into `rad P` is left multiplication by radical
elements, so no such `e_iA` embeds in a radical. Proposition P65-6 is
presumably folklore; it is recorded because it makes the pruning row
exact rather than sufficient.

## 5. Consistency

- `Λ(q)` has `id(_AA) = ∞` (claim 49(c), from Ringel--Zhang). ✓
  Theorem P65-2 predicts exactly this, since `Λ(q)` is local and not
  self-injective (`dim soc = 2` against a simple top).
- `k[x]/(x²)` is local with `id(_AA) = 0`: self-injective. ✓ The
  theorem's conclusion, not a contradiction.
- Claim 51(c) already required `A/J³` representation-infinite for a
  counterexample; a local algebra with `rad³ = 0` has one simple, so
  the two constraints point the same way. ✓
- The proof of Lemma P65-1 uses the RIGHT socle to kill a row of a
  matrix acting on the right. Over a non-local algebra the same
  element must lie in `Ae_i ∩ soc(A_A)` for the relevant `i`, which
  can vanish; that is where the argument stops, correctly, since
  `findim > 0` is common. ✓
