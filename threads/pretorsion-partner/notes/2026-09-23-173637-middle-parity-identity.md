Date: 2026-09-23T17:36:37+09:00
Agent: Claude Opus 5.5
Type: proof and computation
Status: Lemma 2, Theorems 1--2 and Corollary 3 proved/agent (Theorem 1 uses
pretorsion-partner:58--59); Section 6 verified-computationally at its stated
scope; the question in Section 7 is open

# The middle-parity identity for pretorsion theories

## Outcome

For a representation-finite algebra `A` put

```text
H_A(q) = sum over (T,F) in PT(A) of q^{|T ∩ F|},
```

where `|C|` is the number of indecomposable isomorphism classes in `C`.
Thus `H_A(0) = |tors A|` and `H_A(1) = |PT(A)|`; for the linear quiver
`H_{A_n} = B_{n+1}(1,q)`, the first-kind `q`-Gandhi polynomial.

1. Restriction of pretorsion theories to `mod(A/I)` is always defined, and
   along `A/AeA` it has two canonical sections (Lemma 2).
2. Deleting a vertex whose simple module is injective (or projective)
   changes `H` by `(1+q)` times a polynomial with nonnegative coefficients
   (Theorem 1).
3. Factoring out the socle of an indecomposable projective-injective `P`
   gives the exact identity `H_A = H_{A'} + (1+q) N_11` (Theorem 2).
4. Hence `H_A(q) = 1 + (1+q) G_A(q)` with `G_A` in `N[q]` for every algebra
   reducible to zero by these moves, in particular every representation-finite
   triangular algebra and every Nakayama algebra. So pretorsion theories with
   even middle outnumber those with odd middle by exactly one, and `|PT(A)|`
   is odd; for `A_n` this is the oddness of the Genocchi numbers.
5. The identity is not universal: the radical-square-zero algebra of the
   doubled `A_3` quiver and the preprojective algebra `Π(A_3)` have
   `H(-1) = 0`, and some radical-square-zero algebras on three vertices have
   `H(-1) = -6, -7, -8`.

A first test, recorded here as a negative, is also settled: the numbers of
pretorsion theories with `|T| = i` and with `|F| = i` need not agree. For the
fork `A_3` over `GF(2)` the two sequences are
`1,6,16,30,42,44,24` and `1,6,16,32,40,44,24`. So no marginal version of the
quotient--submodule equidistribution conjecture holds on `PT(A)`; claim 26
already excluded the joint version.

## Conventions and tools

`t = t_T` is the trace and `r = r_F` the reject. Facts used:

- **Theorem A** (Paper A, claim 1). `(T,F) ∈ L_Q × L_S` is pretorsion iff
  `rX = r(tX)` and `t(X/rX) = tX/rX` for all `X`. Both sides are additive,
  so indecomposable `X` suffice.
- **Reconstruction.** If `(T,F)` is pretorsion with middle `Z`, then
  `F = {X : tX ∈ Z}`: if `tX ∈ F`, Theorem A gives `rX = r(tX) = 0`.
  Dually `T = {X : X/rX ∈ Z}`.
- **Quotient lemma** (claim 58 note, Lemma 3.1). If `(T,F)` is pretorsion
  and `N ⊆ rX`, then `r(X/N) = rX/N` and `t(X/N) = tX/N`.
- **τ-classification** (claims 58--59). Let `T = Gen M` with `M` the sum of
  the split projectives of `T`. The partners of `T` are exactly
  `F_Z = {X : tX ∈ Z}` for `Z ⊆ T` with `Z = T ∩ Sub Z` and
  `T ∩ Cogen(τM) ⊆ Z`.

## 1. Restriction

Let `C ⊆ mod A` be closed under submodules and quotients, for example
`C = mod(A/I)`. For `X ∈ C`, the trace of `T` and the reject of `F` lie in
`C` and coincide with those of `T ∩ C` and `F ∩ C`. So Theorem A passes to
`C`, and `ρ(T,F) = (T ∩ C, F ∩ C)` is a map `PT(A) → PT(C)` with
`Z(ρ p) = Z(p) ∩ C`. Hence

```text
H_A(q) = sum over p' in PT(C) of q^{|Z(p')|} Φ_{p'}(q),
Φ_{p'}(q) = sum over p in ρ^{-1}(p') of q^{|Z(p) \ C|}.
```

## 2. Lemma (canonical lifts along an idempotent)

Let `C = mod(A/AeA)` and `(T',F') ∈ PT(C)` with middle `Z'`. Then
`(T', F^A)` with `F^A = {X ∈ mod A : t_{T'}X ∈ Z'}` is a pretorsion theory
of `A` restricting to `(T',F')`. Dually so is `(T^A, F')` with
`T^A = {X : X/r_{F'}X ∈ Z'}`.

*Proof.* `C` is closed under quotients and extensions, hence a torsion
class; write `X_C` for the torsion part. Since `T' ⊆ C`,
`tX = t'(X_C)`. `F^A` is submodule-closed because `t(Y) ⊆ t(X)` for
`Y ⊆ X`. For `K ⊆ X_C` one has `(X/K)_C = X_C/K`: the quotient
`(X/K)_C/(X_C/K)` is torsion and embeds in the torsion-free `X/X_C`. Put
`K = r'(X_C)`. By Theorem A in `C`,
`t(X/K) = t'(X_C/K) = t'(X_C)/K ∈ Z'`, so `rX ⊆ K`. Conversely
`X_C/(X_C ∩ rX)` embeds in `X/rX ∈ F^A` and lies in `C`, hence in `F'`,
so `K ⊆ rX`. Thus `rX = r'(X_C)`, and
`r(tX) = r'(t'X_C) = r'(X_C) = rX` and
`t(X/rX) = t'(X_C)/K = tX/rX`. Restriction gives `(T',F')` because
`F^A ∩ C = F'` by reconstruction in `C`. □

## 3. Theorem 1 (simple injective or simple projective vertex)

Let `S = S_v` be simple injective and `C = mod(A/Ae_vA)`. Then for every
`p' ∈ PT(C)`,

```text
Φ_{p'}(q) = 1 + (1+q) G_{p'}(q),   G_{p'} ∈ N[q].
```

The same holds when `S_v` is simple projective.

*Proof.* The indecomposables outside `C` are those with `[X:S] ≠ 0`.
Since `S` is injective, these are exactly those with `Hom(X,S) ≠ 0`, so each
has `S` as a quotient.

(a) Lifts with `S ∉ T`. Then `T` contains no module outside `C`, so
`T = T'` and `Z = Z'`, and `F` is fixed by reconstruction. Lemma 2 gives
existence. This is one lift, of weight `q^0`.

(b) Lifts with `S ∈ T`. `S` is split injective in `T`, because an
injective submodule is a summand. Also `S ∉ T ∩ Cogen(τM)`: a nonzero map
`S → τM` would make `S` a summand of `τM`, which has no nonzero injective
summand. Toggle `Z ↦ Z △ {S}` with `T` fixed.

- `Z \ {S}` is `T`-submodule-closed, since `S` is a submodule of no other
  indecomposable of `T`.
- `Z ∪ {S}` is `T`-submodule-closed: an indecomposable `U ∈ T` with
  `U ⊆ Z'' ⊕ S^m` and `U ≇ S` meets `S^m` in zero (`S` is not a submodule
  of `U`), so `U` embeds in `Z''`.

Both contain `T ∩ Cogen(τM)`, so both are middles of partners of `T` by the
τ-classification. The toggle does not change `F ∩ C`: for `X ∈ C`, `tX ∈ C`
has no summand `S`. So the lifts in (b) fall into pairs of weights
`q^j, q^{j+1}`.

The projective case follows by the duality `D`, which maps `PT(A)` to
`PT(A^op)`, preserves middle sizes, and turns simple projectives into simple
injectives. □

## 4. Theorem 2 (projective-injective removal)

Let `P` be an indecomposable projective-injective module, `S'` its simple
socle, `Q = P/S'`, `R = rad P`, and `C = add(ind A \ {P})`, which is
`mod(A/A S')` and is closed under submodules and quotients. Then

```text
H_A(q) = H_C(q) + (1+q) N_11,
N_11 = #{(T',F') ∈ PT(C) : Q ∈ T' and R ∈ F'}.
```

*Proof.* For `X ∈ C`, a map `P → X` is not injective (else `P` is a summand
of `X`) and so factors through `Q`. A map `X → P` is not surjective and so
lands in `R`. Therefore:

- `T' ∪ {P}` is quotient-closed iff `Q ∈ T'` (call this α);
- `F' ∪ {P}` is submodule-closed iff `R ∈ F'` (call this β);
- adding `P` to either half changes no trace or reject of an object of `C`.

So only the Theorem A conditions at `X = P` need checking, for four
candidate lifts:

- `(T'+P, F'+P)`: valid iff α and β. Its middle gains `P`.
- `(T', F'+P)`: valid iff β, because then `t'P ⊆ R ∈ F'`.
- `(T'+P, F')`: valid iff α, dually.
- `(T', F')`:
  - If α and `P/r'P ≠ 0`, then `t'(P/r'P) = P/r'P`, forcing `t'P = P`.
    If `r'P = P`, then `r'(t'P) ⊆ t'P ⊊ P`. Either way the lift is invalid.
    Dually it is invalid if β.
  - If neither α nor β holds, then `t'Q ⊆ rad Q = R/S'` and `r'R ⊇ S'`
    (simple top and simple socle).
  - Theorem A at `R` gives `S' ⊆ r'R ⊆ t'R`. The quotient lemma then gives
    `t'(R/S') = t'R/S'`, and `t'Q = t'(R/S')`.
  - Theorem A at `Q` and at `R/S'` gives
    `r'Q = r'(t'Q) = r'(t'(R/S')) = r'(R/S') = r'R/S'`.
  - Since `t'P = t'R` and `r'P` is the preimage of `r'Q`, which is `r'R`,
    Theorem A holds at `P`. The lift is valid.

So `Φ = 1` unless α and β both hold, and then `Φ = 2 + q`. □

## 5. Corollary 3 and the class 𝔄

Let 𝔄 be the class of representation-finite algebras that reach the zero
algebra by repeatedly (i) deleting a vertex whose simple module is projective
or injective, or (ii) factoring out the socle of an indecomposable
projective-injective. For `A ∈ 𝔄`,

```text
H_A(q) = 1 + (1+q) G_A(q),  G_A ∈ N[q].
```

In particular `sum (-1)^{|T ∩ F|} = 1` and `|PT(A)|` is odd. 𝔄 contains:

- every representation-finite triangular algebra (quiver without oriented
  cycles), since there is always a simple projective and `A/AeA` stays
  triangular;
- every Nakayama algebra, since a projective of maximal length is injective
  and removing it gives a smaller Nakayama algebra;
- hence `k[x]/(x^n)`, and every algebra that reduces to one of these.

The unmatched pretorsion theory is `(0, mod A)`: each step lifts the
unmatched element through the canonical lift of Lemma 2, starting from the
zero algebra.

## 6. Computations

All computations are over `GF(2)`. The durable program is
`experiments/pretorsion-partner/pretorsion_middle_parity.py`. It uses the
Python QPA engine with the τ-classification. The results summary is
`results/pretorsion-partner/pretorsion_middle_parity.md`.

- **GAP census, Theorem A criterion.** `H(-1) = 1` in 14 stored cases: `A_2`;
  `A_3` in three versions (linear, fork, linear with `rad^2 = 0`); the three
  `A_4` orientations; `A_5`; the commutative square; the lollipop; and all
  four `D_4` orientations.
- **Cyclic Nakayama.** `H(-1) = 1` in 14 uniform cyclic Nakayama algebras
  (existing model validated against QPA) and in 3 non-uniform ones by GAP.
- **Fibre checks.** Every fibre sum in Sections 3 and 4 is 1 at every vertex
  with a simple projective or injective and at every projective-injective in
  all these cases. The identity of Theorem 2 holds exactly in the 10 checks
  made.
- **Cross-check of the counterexamples.** The radical-square-zero doubled
  `A_3` algebra gives 652 pretorsion theories with
  `H = [20,64,110,137,134,101,56,23,6,1]` and `H(-1) = 0`. `Π(A_3)` gives
  1842 with `H(-1) = 0`. Both agree between the GAP Theorem A census and
  the Python QPA τ enumeration; these differ in engine and in criterion.
  `Π(A_3)` has 24 torsion pairs, matching `|S_4|`.
- **Radical-square-zero stratum.** The stratum is every connected `kQ/rad^2`
  with `Q` a simple digraph (loops allowed) on at most 3 vertices whose
  separated graph is ADE Dynkin, up to isomorphism: 56 classes. The 48
  classes with at most 18 indecomposables are closed; the 8 classes with 33
  indecomposables are not computed.
  - All 30 reducible classes give `H(-1) = 1`.
  - The 18 non-reducible classes give 0 (12 cases), `-7` (4), `-8` (1)
    and `-6` (1).
  - The `-6` and `-8` values also agree with a dual count over second halves.

## 7. Open question

In every computed case, `H_A(-1) = 1` holds exactly when `A ∈ 𝔄`. The
guess that every non-reducible algebra has `H_A(-1) = 0` is refuted by the
stratum: the values `-6, -7, -8` occur. Two questions remain open:

- Is `H_A(-1) ≠ 1` for every representation-finite `A ∉ 𝔄`?
- What representation-theoretic invariant computes `H_A(-1)` for an
  algebra with no simple projective, no simple injective and no
  projective-injective module?

For the doubled `A_3` algebra the cover graph of `PT(A)` has a perfect
matching. It is not realized by simple toggles alone (128 pairs remain
unmatched) or by non-simple toggles alone (12 remain).

## Canonical implications

- Add claim 127 (Theorems 1--2 and Corollary 3, proved/agent) and claim 128
  (the doubled-`A_3` and `Π(A_3)` counterexamples to universality, together
  with the recorded computational scope, verified-computationally).
- Extend claim 26 with the failure of marginal equidistribution.
- Record the question of Section 7 as a ledger opportunity.
