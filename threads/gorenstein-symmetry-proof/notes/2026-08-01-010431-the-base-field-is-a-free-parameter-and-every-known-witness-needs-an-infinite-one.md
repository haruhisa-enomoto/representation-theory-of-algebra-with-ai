# The base field is a free parameter, and every known witness needs an infinite one

Date: 2026-08-01T01:04:31+09:00 (OS clock)
Thread: gorenstein-symmetry-proof, stratum P-64
Status: proved/agent plus one closed computation. This note opens a
route that the census of claim 70 and note P-62 does not cover: those
eliminate FORMAL arguments, and a hypothesis on the base field is not
formal. The owner direction permits exactly such a hypothesis.

Standing notation as in the thread. `A` is a finite-dimensional algebra
over a field `k` (not merely an artin algebra — see §1's caveat).

## 1. Base change: `k` may be enlarged for free

**Lemma P64-1.** Let `K/k` be any field extension and `A_K = A ⊗_k K`.
Then

```text
id(_{A_K}A_K) = id(_AA) ,       id((A_K)_{A_K}) = id(A_A) ,
```

so `GSC(A)` over `k` holds if and only if `GSC(A_K)` holds over `K`.

*Proof.* For f.g. `A`-modules `M, N` and a projective resolution
`P_• → M`, the complex `P_• ⊗_k K` is a projective resolution of `M_K`
over `A_K` because `K` is flat over `k`, and
`Hom_{A_K}(P_i ⊗_k K, N ⊗_k K) ≅ Hom_A(P_i, N) ⊗_k K` for f.g.
projective `P_i`. Cohomology commutes with the flat base change, so

```text
Ext^i_{A_K}(M_K, N_K) ≅ Ext^i_A(M, N) ⊗_k K .
```

Hence `pd_{A_K} M_K ≤ pd_A M` from the resolution, and `≥` by taking
`N` with `Ext^{pd}_A(M,N) ≠ 0`. Finally `D_k(A) ⊗_k K ≅ D_K(A_K)` as
`A_K`-bimodules for finite-dimensional `A`, and `id(_AA) = pd(T_R)`
with `T_R = D(A)_A` (thread convention), so both displayed equalities
follow. ∎

**Corollary P64-2 (what the field freedom is worth).**

- (a) *Algebraically closed is free.* A proof of GSC for every
  finite-dimensional algebra over every algebraically closed field is a
  proof for every finite-dimensional algebra over every field: apply
  Lemma P64-1 with `K = k̄`.
- (b) *Quiver normal form is free.* Combining (a) with Morita
  invariance of `id(_AA)`, one may assume `A = kQ/I` with `k = k̄`, `Q`
  finite and connected, `I` admissible. Caveat: base change does NOT
  preserve basicness (`ℍ ⊗_ℝ ℂ = M_2(ℂ)`), so one first extends and
  then passes to the basic algebra of `A_K`.
- (c) *Finite is NOT free.* Base change only goes up. A proof of GSC
  for algebras over finite fields does not imply the general case, and
  a counterexample over an infinite field need not descend. So the two
  options named in the owner direction have genuinely different
  strengths: "algebraically closed" is a lossless normalisation,
  "finite" is a real restriction of the target.

Not previously recorded in this thread; every earlier statement was
made over an arbitrary field.

## 2. Over a finite field, bounded syzygies force Gorenstein-projectivity

**Lemma P64-3.** Let `A` be an artin algebra which is FINITE as a set
(equivalently, a finite-dimensional algebra over a finite field). Let
`M` be f.g. and let `Ω` denote the minimal syzygy. Then exactly one of

1. `dim Ω^j M → ∞`;
2. `Ω^a M ≅ Ω^b M` for some `a < b` — `M` is eventually `Ω`-periodic.

*Proof.* A `d`-dimensional module is a `k`-algebra map `A → M_d(k)`, a
finite set when `A` and `k` are finite, so there are finitely many
isoclasses in each dimension. If (1) fails, some bound `B` is met by
infinitely many `j`; among those `j` two syzygies are isomorphic. ∎

**Lemma P64-4.** Let `N` be semi-Gorenstein-projective with
`Ω^p N ≅ N` for some `p ≥ 1`. Then `N` is Gorenstein-projective.

*Proof.* Splice the minimal projective resolution of `N` with itself
periodically: the resulting doubly infinite complex of projectives is
acyclic with cycles the `Ω^j N`, `j` taken mod `p`. Applying
`Hom_A(−,A)` keeps it exact because `Ext^1(Ω^j N, A) = Ext^{j+1}(N,A)
= 0` for every `j`. So it is a complete resolution and `N`, a cycle, is
Gorenstein-projective. ∎ (For `p = 1` this is claim 55(a).)

**Proposition P64-5.** Let `A` be finite as a set and `G`
semi-Gorenstein-projective. If `dim Ω^j G` does not tend to `∞`, then
`G` is Gorenstein-projective — in particular torsionless and reflexive.

*Proof.* By Lemma P64-3, `N = Ω^a G ≅ Ω^b G` for some `a < b`. `N` is
semi-Gorenstein-projective, so Lemma P64-4 makes it
Gorenstein-projective. Then `Gpd G ≤ a < ∞`, and for modules of finite
Gorenstein-projective dimension `Gpd G = sup{i : Ext^i(G,A) ≠ 0}`
(Auslander--Bridger), which is `0` because `G ∈ ⊥A`. ∎

**Corollary P64-6 (counterexample anatomy over a finite field).** If
`A` is finite as a set, has `id(_AA) < ∞` and fails GSC, then the
semi-Gorenstein-projective non-torsionless left module `G` supplied by
claim 66 satisfies `dim Ω^j G → ∞`. No module in the literature audited
by this thread has that shape.

This refines claim 59 from the algebra to the module: claim 59 excludes
syzygy-finite algebras, Proposition P64-5 excludes a single module with
a bounded syzygy orbit.

**Corollary P64-7 (a decidable pruning rule).** Over a finite field, a
candidate `G` may be discarded as soon as an isomorphism
`Ω^a G ≅ Ω^b G` (`a < b`) is detected: `G` is then Gorenstein-projective
whenever it is semi-Gorenstein-projective. Both tests are finite
computations. Added to the certificate sheet of stratum P-63 as (C7).

## 2b. The pigeonhole descends: it holds over every locally finite field

Call `k` **locally finite** if it is algebraic over a finite field,
i.e. `k ⊆ 𝔽̄_p`. Such a `k` is infinite as soon as it is infinite over
`𝔽_p`, so Lemma P64-3 does not apply to it directly — but everything in
sight is defined over a finite subfield, and that is enough.

**Lemma P64-8.** Let `k` be locally finite, `A` finite-dimensional over
`k`, `M` f.g. Then there is a FINITE subfield `k_1 ⊆ k`, a
`k_1`-algebra `A_1` and an `A_1`-module `M_1` with
`A ≅ A_1 ⊗_{k_1} k` and `M ≅ M_1 ⊗_{k_1} k`, and

```text
Ω^j_A M ≅ (Ω^j_{A_1} M_1) ⊗_{k_1} k       for all j ≥ 0 .
```

*Proof.* Structure constants of `A` in some `k`-basis lie in a finite
subfield, and the matrices of the generators acting on `M` have
entries in a finite extension of it; take `k_1` to contain both. Finite
fields are perfect, so `k/k_1` is separable, so `(A_1/rad A_1) ⊗ k`
stays semisimple and `rad(A) = rad(A_1) ⊗ k`. If `P_1 → M_1` is a
projective cover then `P_1 ⊗ k → M` is projective with kernel
`(ker) ⊗ k ⊆ rad(P_1) ⊗ k = rad(P_1 ⊗ k)`, hence again a projective
cover. Induct. ∎

**Corollary P64-9.** Lemma P64-3, Proposition P64-5 and Corollary
P64-6 hold verbatim over every locally finite field: the dichotomy, the
"bounded syzygies ⟹ Gorenstein-projective" implication, and the
`dim Ω^j G → ∞` anatomy of a counterexample.

*Proof.* Apply Lemma P64-8, run the pigeonhole inside the finite field
`k_1`, and base change the resulting isomorphism `Ω^a M_1 ≅ Ω^b M_1`
back up. ∎

**Corollary P64-10 (the target class is bigger than it looked).** The
following are equivalent:

1. GSC holds for every finite-dimensional algebra over every finite
   field;
2. GSC holds for every finite-dimensional algebra over `𝔽̄_p`, for
   every prime `p`;
3. GSC holds for every finite-dimensional algebra over every locally
   finite field.

*Proof.* Every finite-dimensional algebra over a locally finite field
is `A_1 ⊗_{k_1} k` for a finite `k_1` (Lemma P64-8), and Lemma P64-1
says base change preserves both injective dimensions. ∎

So the finite-field target is not a small corner: it is the whole
algebraically closed characteristic-`p` case. What it excludes is
exactly the fields carrying an element of infinite multiplicative
order — `char 0`, and `char p` with a transcendental — which by §3 is
exactly where every known witness lives.

## 3. Every known witness needs an element of infinite order

`k^*` contains an element of infinite multiplicative order **iff** `k`
is not algebraic over a finite field. (If `char k = 0`, take `2`. If
`char k = p` and `k` is transcendental over `𝔽_p`, take a transcendental
element. If `k ⊆ 𝔽̄_p`, every element lies in some `𝔽_{p^m}` and is a
root of unity.)

- **Ringel--Zhang `Λ(q)`.** Their theorem is stated only for
  `o(q) = ∞`: arXiv:1808.01809v2, source line 211 ("If the
  multiplicative order of `q` is infinite, then the `Λ`-modules `M(q)`
  and `M(q)*` both are semi-Gorenstein-projective, but `M(q)` is not
  torsionless"), repeated at line 1157. The Addendum at line 221 gives
  the complementary half: for ANY `q`, the modules `M(α)` with
  `α ∈ k \ q^ℤ` are Gorenstein-projective. Verified.
- **Liu--Schulz, used by Marczinzik [M2] = arXiv:1709.01132.** The
  Liu--Schulz paper is *The existence of bounded infinite DTr-orbits*
  (Proc. AMS 122 (1994) 1003--1005). A bounded infinite orbit cannot
  exist over a finite field, by the pigeonhole of Lemma P64-3. So that
  input is unavailable over a finite field. Verified by mechanism, not
  by reading the source: the paper is not in `references/`.
- **Jorgensen--Şega** (commutative, dimension 8, 2006) — the FIRST
  semi-Gorenstein-projective non-Gorenstein-projective module, and the
  item that was open when this note was first written. Now verified,
  from the author's own seminar abstract: D. Jorgensen, *Some examples
  of bounded resolutions over rings with radical cube (or to the fourth
  power) zero*, Seminar Darstellungstheorie, Bielefeld, July 2009,
  `math.uni-bielefeld.de/~sek/sem/abs/jorgensen.pdf`, Example 3 (page
  2): "Let `0 ≠ α ∈ k` (`k` a field) be **of infinite multiplicative
  order**, and `A = A_α = k[X_1,…,X_4]/I_α`" with `I_α` generated by
  seven homogeneous quadrics; Hilbert polynomial `1 + 4t + 3t²`, so
  `dim_k A = 8` — the dimension Ringel--Zhang cite. The complex has
  constant rank `2` to the right and blows up exponentially to the
  left. Example 4 of the same abstract (Jorgensen--Şega's asymmetric
  complete resolution, a 14-dimensional selfinjective algebra) carries
  the same hypothesis verbatim.
- **Gasharov--Peeva** (the source of the mechanism, ~1990). Same
  abstract, Examples 1 and 1′: for `α ≠ 0` the resolution of constant
  Betti number `2` is "of period `o(α)` if `o(α) < ∞`, and aperiodic
  otherwise". This is Lemma P64-3 stated by hand for one family.

So the audit is complete: **every** known bounded aperiodic resolution
in this circle — Gasharov--Peeva, Liu--Schulz, Jorgensen--Şega
(twice), Ringel--Zhang — is built from a parameter of infinite
multiplicative order, and Lemma P64-3 says it has to be: over a
locally finite field, bounded and aperiodic cannot coexist.

## 4. What this opens

Over a locally finite field (`k ⊆ 𝔽̄_p`) every `q` is a root of unity,
so `Ω M(α) = M(qα)` closes into a finite orbit and the whole
Ringel--Zhang family collapses: §5 shows every member is either not
semi-Gorenstein-projective or Gorenstein-projective. By Corollary
P64-9 the pigeonhole is available there too, so the constraint of
Corollary P64-6 applies over all of `𝔽̄_p`, not only over finite fields.

**Target (field-restricted GSC).** Let `k` be locally finite —
equivalently, by Corollary P64-10, let `k` be finite. Is every
finite-dimensional `k`-algebra left weakly Gorenstein? By claim 48 a
positive answer proves GSC over every locally finite field, i.e. over
`𝔽̄_p` for every `p`.

Honest status: this is an opening, not a proof. Absence of the known
mechanism is not absence of the phenomenon, and Corollary P64-6 names
exactly what a counterexample would have to look like — a
semi-Gorenstein-projective module with syzygy dimensions tending to
infinity. No such module is known over ANY field. That is the reason to
take the target seriously and also the reason it is not yet closed.

Two limits of Corollary P64-6, so it is not over-read:

- It does not bound the SIZE of a witness, only the SHAPE of its
  syzygy orbit. On a counterexample algebra one can always manufacture
  a witness with unbounded syzygies from any witness `G`: take
  `G ⊕ Ω^n M` for any `M` whose syzygies grow, which exists because a
  counterexample is not syzygy-finite (claim 59). What the corollary
  really forbids is a REPEAT: no witness has `Ω^a G ≅ Ω^b G`. That is
  the decidable form, and it is (C7).
- Passing to an indecomposable summand keeps both properties
  (semi-Gorenstein-projective and non-torsionless are inherited by some
  summand), so a counterexample has an INDECOMPOSABLE witness, and it
  too has `dim Ω^j G → ∞`. Every witness in the literature is
  indecomposable with syzygies of constant dimension, which over a
  locally finite field is exactly the excluded shape.

## 5. Computation: the family over `GF(p)`

Script `experiments/gorenstein-symmetry-proof/p64-locally-finite-field-collapse.py`,
data `data/gorenstein-symmetry-proof/p64-locally-finite-collapse.json`.
Closed stratum: for `p ∈ {2,3,5,7,11}`, EVERY pair
`(q, α) ∈ GF(p)^* × GF(p)^*` — that is the complete parameter space of
the Ringel--Zhang family over these fields, `1 + 4 + 16 + 36 + 100 = 157`
cases.

For each pair the script follows the minimal syzygy orbit of `M(α)`
until it repeats, computes `Ext^1(Ω^j M(α), Λ)` along the orbit, and
computes `ker φ_{M(α)}`. When the orbit repeats, the `Ext^1` check
along one period decides semi-Gorenstein-projectivity in ALL degrees,
so these verdicts are complete, not prefixes.

| field | cases | witnesses | undetermined |
| --- | --- | --- | --- |
| `GF(2)` | 1 | 0 | 0 |
| `GF(3)` | 4 | 0 | 0 |
| `GF(5)` | 16 | 0 | 0 |
| `GF(7)` | 36 | 0 | 0 |
| `GF(11)` | 100 | 0 | 0 |
| total | 157 | 0 | 0 |

Split of the 157: `58` with `α ∉ ⟨q⟩`, all semi-Gorenstein-projective
with `ker φ = 0`, hence Gorenstein-projective; `99` with `α ∈ ⟨q⟩`, none
semi-Gorenstein-projective (`76` of them still torsionless, `23` not).
No case is left undecided. `91` orbits were stopped at the dimension cap
`48`, but every one of those had already produced a nonzero `Ext^1`,
which is conclusive on its own; the cap never decided a verdict.

The dichotomy is sharp and is visible in the data:

- `α ∉ ⟨q⟩`: the orbit stays three-dimensional and cycles with period
  `o(q)`, all `Ext^1` vanish, `ker φ = 0`. Gorenstein-projective —
  Ringel--Zhang's Addendum, now with the period exhibited.
- `α ∈ ⟨q⟩`: the orbit reaches the exceptional parameter `α = 1` after
  finitely many steps, where the shift rule `Ω M(α) = M(qα)` breaks;
  from there the dimensions grow `3, 9, 21, 45, 93, …` and `Ext^1`
  becomes nonzero. NOT semi-Gorenstein-projective.

Example rows (`GF(5)`): `q = 2` (order 4), `α = 2` gives dimensions
`3,3,3,3,3,9,21,45,93` with `Ext^1 = 0,0,0,2,…` — the witness fails at
the fourth step, exactly when the parameter returns to `1`. `q = 4`
(order 2), `α = 2` gives dimensions `3,3,3`, period `2`, all `Ext^1 = 0`,
`ker φ = 0` — Gorenstein-projective.

Over an infinite-order `q` neither branch occurs: `α = q` never returns
to `1`, and this is precisely where Ringel--Zhang's witness lives.

## 6. Consistency

- `Λ(q)` over `Q` with `q = 2` (thread `ringel-zhang-computation`,
  depth 12) has all syzygies three-dimensional, `Ext^1 = 0`, and
  `ker φ = 1`. ✓ Not contradicted: `o(2) = ∞` in `Q^*`, so §5's
  dichotomy does not apply.
- `GF(2)`, `q = 1`, `α = 1` is the exceptional parameter, and the
  computation gives `Ext^1(M(1), Λ) = 2 ≠ 0` with `ker φ = 1`: not
  semi-Gorenstein-projective, so not a witness. ✓
- Claim 55(a) (`Proj`-periodic + `Ext^1 = 0` ⟹ Gorenstein-projective)
  is the `p = 1` case of Lemma P64-4, and the `q = 1` rows of §5 have
  period `1`. ✓
- Lemma P64-1 with `K/k` finite does not conflict with §3: enlarging a
  finite field to `𝔽̄_p` keeps every element a root of unity, and
  enlarging `𝔽̄_p` further leaves `𝔽̄_p`-algebras behind. ✓
