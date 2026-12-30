# Durable claims: boundedness counterexample, claude campaign

This catalog records the strongest current statements of this parked
campaign. The [ledger](LEDGER.md) gives owner direction and the current map.
Proofs, witnesses and census counts are in the linked evidence. Claim
numbers are reading-order coordinates; the curation note linked from the
ledger maps the former numbers.

## Conventions

Modules are finitely generated right modules. Self-orthogonal means
`Ext^i(U,U)=0` for all `i>0`; rigid means `Ext^1(U,U)=0` unless stated
otherwise. `|U|` counts indecomposable summands of a basic representative and
`|A|` counts simple modules. An indecomposable module is exotic when its
endomorphism residue field is a proper extension of the base field.

Two-loop subspace hosts: for a two-dimensional subspace `R` of
`span{x^2,xy,yx,y^2}` over `GF(2)`, taken up to the swap `x<->y` (21
classes), and a cutoff `c`, put `Λ_(R,c)=GF(2)<x,y>/(R + all words of length c)`.
For such `Λ`, `Λ_4=Λ tensor GF(4)` and `σ` is the Frobenius twist. An exotic
`Ext^1`-rigid module means an indecomposable `Ext^1`-rigid `Λ_4`-module `X`
with `X≇X^σ` and `Ext^1(X,X^σ)=0`; by claim 9 these correspond to
`Ext^1`-rigid indecomposable `Λ`-modules with End-residue `GF(4)`.

Open three-generator hosts: the split local `GF(2)`-algebras
`GF(2)<x,y,z>/(K + rad^3)`, with `K` of codimension `b in {1,2}` in the span
of the nine quadratic words, up to `GL(3,2)` congruence, excluding the four
self-injective classes with `b=1`. There are 7 open classes with `b=1` and
322 with `b=2` (329 hosts; see section 3.17 of the
[GF(4) queue note](notes/2026-07-22-112222-gf4-queue-alternating-tower-verdict.md)).

## General reductions

### 1. Local algebras admit no finite-pd witness summands

Status: proved/agent

Statement: Let `A` be an Artin algebra and `M` a nonzero right module with
`pd M = d < infinity` and `Ext_A^d(M,M) = 0`. Then `Ext_A^d(M,S) = 0` for
every simple summand `S` of `top M`. Consequently, over a local Artin
algebra every self-orthogonal module of finite projective dimension is free,
and a Boundedness witness whose summands all have finite projective
dimension requires at least two simple modules.

Evidence:

- [`2026-07-21-230622-steering-lemmas-and-transfer-obstructions.md`](notes/2026-07-21-230622-steering-lemmas-and-transfer-obstructions.md), Lemma 1

Dependencies: none

### 2. Strongly connected radical-square-zero algebras satisfy BC

Status: proved/agent

Statement: Let `k` be a field and `A = kQ/J^2` with `Q` a finite strongly
connected quiver with at least one arrow. Every basic self-orthogonal right
`A`-module `U` either has all summands projective or has all summands
injective; in both cases `|U| <= |A|`. This holds at every module dimension
and over every field.

Evidence:

- [`2026-07-21-230622-steering-lemmas-and-transfer-obstructions.md`](notes/2026-07-21-230622-steering-lemmas-and-transfer-obstructions.md), Lemma 2

Dependencies: none

### 3. Gram identities for dependent finite-pd summand classes

Status: proved/agent

Statement: Let `U = U_1 ⊕ ... ⊕ U_m` be self-orthogonal with all `pd U_r`
finite and let `sum_r a_r [U_r] = 0` be a dependency in `K_0(K^b(proj A))`,
split as `[X] = [Y]` with `X, Y` the positive and negative parts (no common
summands). Then `dim End X = dim Hom(X,Y) = dim Hom(Y,X) = dim End Y`. In
particular two non-isomorphic summands with equal classes force
`dim End U_1 = dim Hom(U_1,U_2) = dim Hom(U_2,U_1) = dim End U_2`.

Evidence:

- [`2026-07-21-230622-steering-lemmas-and-transfer-obstructions.md`](notes/2026-07-21-230622-steering-lemmas-and-transfer-obstructions.md), Lemma 3

Dependencies: none

### 4. Corner and node-gluing transfer are equivalent to BC

Status: proved/agent

Statement: Let `A` be an Artin algebra with a sink `u` and `e = 1 - e_u`.
The Schur functor `(-)e` is an exact fully faithful functor, preserving all
Ext groups, from the category of modules whose minimal projective
resolutions lie in `add(eA)` to `mod eAe`; a self-orthogonal `U` with
`|U| = |A|` and resolution avoiding `P_u` is sent to a Boundedness witness
over `eAe`. (Essential surjectivity may fail: lifting an `eAe`-module
requires `Tor^{eAe}_{>0}(-, eA)` to vanish.) Gluing a sink of `A` to a source
of `B` at a node produces `C` with `|C| = |A| + |B| - 1`, over which
`U_A ⊕ (B-side projectives)` is self-orthogonal exactly when `U_A` is
self-orthogonal over `A` with the same resolution-avoidance condition. Hence
neither construction can produce a witness without input data already
violating the bound over a corner algebra. A tilting module can never
satisfy the resolution-avoidance condition.

Evidence:

- [`2026-07-21-230622-steering-lemmas-and-transfer-obstructions.md`](notes/2026-07-21-230622-steering-lemmas-and-transfer-obstructions.md), Section 4

Dependencies: none

### 5. Projective-injective summands are free for self-orthogonal modules

Status: proved/agent

Statement: Let `A` be an Artin algebra and `Q` an indecomposable
projective-injective module. For every basic self-orthogonal module `W` with
`Q ∉ add W`, the module `Q ⊕ W` is basic self-orthogonal with one more
summand. Hence over an algebra with `k` indecomposable
projective-injectives, the Boundedness Conjecture reduces to a
self-orthogonal module with `|A| + 1 - k` summands avoiding them; in
particular over a 2-simple algebra of dominant dimension at least 1 that is
not self-injective, any self-orthogonal pair of non-projective modules is a
witness.

Evidence:

- [`2026-07-22-001843-projective-injective-reduction-and-gendo-probes.md`](notes/2026-07-22-001843-projective-injective-reduction-and-gendo-probes.md)

Dependencies: none

### 6. ARC-hardness partition of Boundedness witnesses

Status: proved/agent

Statement: Let `A` be an Artin algebra with basic injective cogenerator
`I = D(_A A)`.

- (a) A basic self-orthogonal `U = A_basic ⊕ N` containing every
  indecomposable projective, with `N != 0` projective-free, exists if and
  only if `ARC_R(A)` fails, with `N` the ARC counterexample.
- (b) Dually, a basic self-orthogonal `U = I ⊕ N` containing every
  indecomposable injective, with `N != 0` injective-free, exists if and only
  if `ARC_R(A^op)` fails, with `D(N)` the opposite-side ARC counterexample.
- (c) Over a local algebra every BC witness either contains `A` (an
  `ARC_R(A)` refutation), contains `D(A)` (an `ARC_R(A^op)` refutation), or
  has all summands non-projective and non-injective; so a partner search for
  `D(A)` over a local `A` is exactly an `ARC_R(A^op)`-refutation search.
- (d) For self-injective local `A`: `BC_R(A) <=> ARC_R(A) <=> TC2(A)`.

Evidence:

- [`2026-07-22-100129-arc-hardness-partition-of-witnesses.md`](notes/2026-07-22-100129-arc-hardness-partition-of-witnesses.md)

Dependencies: none

### 7. Tensor-splitting reduction to exotic End-residues

Status: proved/agent

Statement: Let `k` be a perfect field and `A, A'` split finite-dimensional
`k`-algebras. If `U, U'` are basic self-orthogonal modules whose
indecomposable summands have commutative End-residue fields of degrees
`(e_r)` and `(e'_s)`, then `U ⊗_k U'` is self-orthogonal over `A ⊗_k A'`
with exactly `sum_{r,s} gcd(e_r, e'_s)` non-isomorphic indecomposable
summands, while `|A ⊗ A'| = |A| |A'|`. Hence the Boundedness Conjecture
fails as soon as some split algebra admits a self-orthogonal indecomposable
with End-residue degree `>= 2` (local case), a compatible self-orthogonal
pair with one exotic member (2-simple case), or a full-rank self-orthogonal
module with one exotic summand (general case). For tilting-like `U` the count
inflation cancels against the derived-invariant simple count, so only
non-tilting inputs can help.

Evidence:

- [`2026-07-21-233053-tensor-splitting-reduction.md`](notes/2026-07-21-233053-tensor-splitting-reduction.md)

Dependencies: none

### 8. Galois folding merges simples and is equivalent to the split-local pair problem

Status: proved/agent

Statement: Let `k` be a finite field of odd characteristic, `ℓ/k`
quadratic, `A_0` a split `k`-algebra with an order-2 automorphism `σ`, and
`B` the `ℓ/k`-twisted form of `A_0` along `σ`. Then `B` is an Artin algebra
whose simples are the `σ`-orbits of `A_0`-simples (`|B| = |A_0| - s` for `s`
swapped pairs); every `σ`-stable indecomposable `A_0`-module descends to an
indecomposable `B`-module, distinct modules stay distinct, and all Ext groups
correspond after scalar extension. Hence a basic self-orthogonal
`A_0`-module with all summands `σ`-stable descends with
`|U^B| - |B| = |U| - |A_0| + s`; over a 2-simple `A_0` with `σ` swapping the
simples, any `σ`-stable self-orthogonal pair yields a Boundedness
counterexample over `B`. By `A_0 ⋊ ⟨σ⟩ ≅ M_2(Λ')`, with `Λ'` the
plain-folded split local algebra, a `σ`-stable self-orthogonal module is
equivalent data to a self-orthogonal pair `{m, m ⊗ sign}` over `Λ'`. So the
reduction is an equivalence with the split-local pair problem: it translates
any split-local pair witness into a one-simple non-split witness and
conversely.

Evidence:

- [`2026-07-22-025247-galois-folding-reduction.md`](notes/2026-07-22-025247-galois-folding-reduction.md), including the correction section

Dependencies: none

## Exotic End-residues over two-loop local hosts

### 9. Galois-twist symmetry and prime-field coverage of conjugate-pair witnesses

Status: proved/agent

Statement:

- (a) Let `Λ` be any finite-dimensional `GF(2)`-algebra, `Λ_4 = Λ ⊗ GF(4)`,
  and `σ` the Frobenius twist. The twist functor is an exact self-equivalence
  of `mod Λ_4` preserving projectives, and `Ext^i(X^σ, Y^σ) ≅ Ext^i(X, Y)^σ`
  `σ`-semilinearly for all modules and all `i >= 0`. In particular
  `dim Ext^i(X, X^σ) = dim Ext^i(X^σ, X)`, so one-way all-degree
  Ext-vanishing between a module and its conjugate is automatically mutual.
- (b) Let `Λ` be split. For `X` with `X ≇ X^σ` and
  `M = res_{GF(4)/GF(2)} X`, `ind res X = X ⊕ X^σ` and, for every degree `i`,
  `dim_GF2 Ext^i_Λ(M, M) = 2·dim Ext^i(X, X) + 2·dim Ext^i(X, X^σ)`. Hence
  `M` is rigid over `GF(2)` iff `X` is rigid and the pair is
  cross-orthogonal: every Galois-conjugate-pair witness is visible to a
  `GF(2)` computation as a certified indecomposable with End-residue
  `GF(4)`.
- (c) Loewy-length-2 modules over 2-loop local algebras are never rigid (they
  inherit the Kronecker pencil family through `Λ/rad^2`), so an exotic rigid
  module over such an algebra needs Loewy length `>= 3` and
  `GF(2)`-dimension `>= 6`.

Evidence:

- [`2026-07-22-110658-galois-conjugate-pair-mechanism.md`](notes/2026-07-22-110658-galois-conjugate-pair-mechanism.md)
- [`2026-07-22-112222-gf4-queue-alternating-tower-verdict.md`](notes/2026-07-22-112222-gf4-queue-alternating-tower-verdict.md)
- [σ-lemma proof (former claim 18)](notes/2026-10-07-081022-three-generator-local-proofs-from-the-claim-catalog.md)

Dependencies: none

### 10. Simple-top and simple-socle exotic rigid modules are excluded at every dimension (cutoffs 4 and 5)

Status: proved/agent, with the cyclic census verified-computationally

Statement: For every two-loop subspace host `Λ_(R,c)` with `c=4` or `c=5`,
no exotic `Ext^1`-rigid `Λ_4`-module has simple top, and none has simple
socle, in any dimension. Consequently every exotic `Ext^1`-rigid module over
these 42 hosts has top and socle of dimension at least two.

Evidence:

- `data/boundedness-counterexample-claude/gf4-cyclic-sigma-cutoff4.json`
- `data/boundedness-counterexample-claude/gf4-cyclic-sigma-cutoff5.json`
- `experiments/boundedness-counterexample-claude/gf4-cyclic-sigma-scan-python-qpa.py`
- [`2026-07-22-112222-gf4-queue-alternating-tower-verdict.md`](notes/2026-07-22-112222-gf4-queue-alternating-tower-verdict.md), section 3.13

Dependencies: `boundedness-counterexample-claude:9`

### 11. No exotic rigid modules through GF(2)-dimension 12 over the cutoff-4 and cutoff-5 hosts

Status: verified-computationally, with proved/agent shape reductions and duality coverage

Statement: No two-loop subspace host `Λ_(R,c)` with `c=4` or `c=5` admits an
exotic `Ext^1`-rigid module of `GF(2)`-dimension at most 12. The first open
exotic-rigid dimension over these 42 hosts is 14.

Evidence:

- [`2026-07-22-112222-gf4-queue-alternating-tower-verdict.md`](notes/2026-07-22-112222-gf4-queue-alternating-tower-verdict.md), sections 3.5, 3.6, 3.10b, 3.15
- `data/boundedness-counterexample-claude/exotic-rigid-local-cutoff4-d6.json`
- `data/boundedness-counterexample-claude/gf4-shape-{121,1111,112}-ansatz-d8*.json`
- `data/boundedness-counterexample-claude/gf4-shape-{212,221,2111,1211}-ansatz-d10*.json`, `gf4-shape-11111-ansatz-d10-cutoff5.json`
- `data/boundedness-counterexample-claude/gf4-dim12-extension-cutoff{4,5}-{a,b}.json`
- `experiments/boundedness-counterexample-claude/gf4-shape-121-ansatz-python-qpa.py`
- `experiments/boundedness-counterexample-claude/gf4-dim12-extension-sweep-python-qpa.py`

Dependencies: `boundedness-counterexample-claude:9`,
`boundedness-counterexample-claude:10`

### 12. Noncommutative Jothilingam failure: Ext¹-rigid cyclic modules over split local algebras

Status: verified-computationally

Statement: Over split local finite-dimensional algebras, `Ext^1(Λ/I, Λ/I) = 0`
does not force `I = 0`. For
`Λ = GF(2)⟨x,y⟩/(yx, y^2 − xy, rad^3)`, of dimension 5 with basis
`{e, x, y, x^2, xy}`, the three-dimensional module `N = Λ/(x+y)Λ` has
`Ext^1(N,N) = 0` and `dim Ext^2(N,N) = 1`, `dim Ext^3(N,N) = 2`,
`dim Ext^4(N,N) = 3`. Over the two-loop subspace hosts with cutoffs 3, 4 and
5, the 2,265 proper cyclic quotients include 78 `Ext^1`-rigid ones, and none
of them is all-degree self-orthogonal.

Evidence:

- [`2026-07-22-112222-gf4-queue-alternating-tower-verdict.md`](notes/2026-07-22-112222-gf4-queue-alternating-tower-verdict.md), section 3.11
- `data/boundedness-counterexample-claude/cyclic-rigidity-cutoff{3,4,5}.json`
- `experiments/boundedness-counterexample-claude/cyclic-rigidity-scan-python-qpa.py`

Dependencies: none

## Split local radical-cube-zero hosts

### 13. High-socle protection for split local radical-cube-zero algebras

Status: proved/agent

Statement: Let `Λ` be a split local finite-dimensional algebra over a field
with `J = rad Λ`, `J^3 = 0`, `a = dim J/J^2`, `b = dim J^2`, and suppose
`a^2 < 4b`. Then (i) every module `M` with `Ext^i(M, M) = 0` for all `i > 0`
is projective or injective, and (ii) if `Λ` is not self-injective,
`Ext^i(DΛ, Λ) ≠ 0` for some `i > 0`. Consequently every basic
self-orthogonal `Λ`-module has at most one indecomposable summand, so
Boundedness holds for `Λ`. This applies to `k⟨x_1,...,x_n⟩/rad^3` and to
the full commutative truncations `k[x_1,...,x_n]/m^3` for every `n >= 1`.

Evidence:

- [Proof (former claim 20)](notes/2026-10-07-081022-three-generator-local-proofs-from-the-claim-catalog.md)
- [`2026-07-22-112222-gf4-queue-alternating-tower-verdict.md`](notes/2026-07-22-112222-gf4-queue-alternating-tower-verdict.md), sections 3.17–3.18
- `data/boundedness-counterexample-claude/three-loop-codim3-classes.json`

Dependencies: `boundedness-counterexample-claude:6` (self-injective local
case)

### 14. No rigid Loewy-length-two modules over three-generator radical-cube-zero local algebras

Status: proved/agent

Statement: Let `(Λ, J)` be a split local finite-dimensional algebra over a
field with `J^3 = 0`, `dim J/J^2 = 3` and `dim J^2 >= 1`. Every nonzero
module `M` with `rad^2 M = 0` has `Ext^1_Λ(M, M) ≠ 0`. Consequently every
nonzero rigid `Λ`-module, in particular every summand of a self-orthogonal
module, has Loewy length exactly 3.

Evidence:

- [Euler filter and proof (former claims 21 and 22)](notes/2026-10-07-081022-three-generator-local-proofs-from-the-claim-catalog.md)
- [`2026-07-22-112222-gf4-queue-alternating-tower-verdict.md`](notes/2026-07-22-112222-gf4-queue-alternating-tower-verdict.md), section 3.22
- `experiments/boundedness-counterexample-claude/three-loop-euler-filter-validation-python-qpa.py`
- `experiments/boundedness-counterexample-claude/three-loop-kronecker-tower-python-qpa.py`; `data/boundedness-counterexample-claude/three-loop-kronecker-tower.json`

Dependencies: none

### 15. The all-degree hom ladder for three-generator radical-cube-zero local algebras

Status: proved/agent

Statement: Let `(Λ, J)` be as in claim 14 with `b = dim J^2`. Let `M` be a
nonzero non-projective module with `Ext^i_Λ(M, M) = 0` for all `i >= 1`, and
put `d = dim M`, `s = dim soc M`, `T = dim top M`,
`t_n = dim top Ω^n M` (`t_0 = T`) and `h_n = dim Hom(Ω^n M, M)`. Then:

- (i) `h_(n+1) + h_n = t_n · d` for all `n >= 0`;
- (ii) `h_n >= t_n · s`;
- (iii) for every non-projective `Λ`-module, without rigidity,
  `t_(n+1) >= 3 t_n − b t_(n−1)` for `n >= 1` and `t_n >= 1` for all `n`;
- (iv) if `b = 1`, then `s · (1 + φ^2) <= d` with `φ^2 = (3+√5)/2`, that is
  `s <= d(5−√5)/10`;
- (v) if `b = 2`, either the `t_n` are bounded, and then over a finite field
  the syzygy tail is eventually `Ω`-periodic, or `t_n → ∞` and `3s <= d`;
- (vi) if `M` is also non-injective, `T` obeys the same bounds: for `b = 1`,
  `T <= d(5−√5)/10`; for `b = 2`, `T <= d/3` or the cosyzygy tail of `M` is
  eventually periodic;
- (vii) if `t_(n+1)/t_n → ρ > 1`, then `h_n / t_n → d/(1 + ρ)`.

Evidence:

- [Proof (former claim 23)](notes/2026-10-07-081022-three-generator-local-proofs-from-the-claim-catalog.md)
- [`2026-07-22-112222-gf4-queue-alternating-tower-verdict.md`](notes/2026-07-22-112222-gf4-queue-alternating-tower-verdict.md), sections 3.24–3.25
- `experiments/boundedness-counterexample-claude/three-loop-hom-ladder-validation-python-qpa.py`; `data/boundedness-counterexample-claude/three-loop-hom-ladder-validation.json`

Dependencies: `boundedness-counterexample-claude:14`

### 16. Small self-orthogonal modules over the 329 open three-generator hosts

Status: proved/agent for the escape criterion and shape reductions; verified-computationally for three exact strata

Statement:

- (a) Over every open three-generator host, no module `M` of dimension at
  most 5 satisfies `Ext^i(M,M) = 0` for all `i >= 1` except the projectives
  and the injective `DΛ`.
- (b) Hence every non-projective non-injective module `M` with
  `Ext^{>0}(M,M) = 0` over an open host has dimension at least 6; in
  dimension 6 its Loewy shape is `(2,3,1)` and the host has `b = 2`. Over the
  open hosts with `b = 1` such an `M` has dimension at least 8, and the first
  admissible Loewy shapes are `(2,5,1)` and `(2,4,2)`.
- (c) Periodic-escape criterion: if `b = 2` and a non-projective `M` with
  `T = dim top M` and `d = dim M` satisfies `2T >= d − 1` and `4T − d >= 2`,
  its syzygy tops are unbounded, so the periodic alternative of claim 15(v)
  does not occur; if `M` is all-degree self-orthogonal, the caps
  `T <= d/3` and `s <= d/3` of claim 15(v),(vi) then apply.

Evidence:

- [Proof and strata (former claim 24)](notes/2026-10-07-081022-three-generator-local-proofs-from-the-claim-catalog.md)
- [`2026-07-22-112222-gf4-queue-alternating-tower-verdict.md`](notes/2026-07-22-112222-gf4-queue-alternating-tower-verdict.md), sections 3.23–3.24
- `experiments/boundedness-counterexample-claude/three-loop-dim5-cyclic-stratum-python-qpa.py`; `data/boundedness-counterexample-claude/three-loop-dim5-cyclic-stratum.json`
- `experiments/boundedness-counterexample-claude/three-loop-dim4-cyclic-ext-profile-python-qpa.py`; `data/boundedness-counterexample-claude/three-loop-dim4-cyclic-ext-profile.json`

Dependencies: `boundedness-counterexample-claude:14`,
`boundedness-counterexample-claude:15`

### 17. No projective or injective summand and Tachikawa I in degrees at most two

Status: proved/agent

Statement: Let `(Λ, J)` be as in claim 14 (any `b >= 1`).

- (i) No non-projective module `M` satisfies
  `Ext^1(M,M) = Ext^1(M,Λ) = Ext^2(M,Λ) = 0`.
- (ii) Dually, no non-injective module `M` satisfies
  `Ext^1(M,M) = Ext^1(DΛ,M) = Ext^2(DΛ,M) = 0`.
- (iii) Hence a basic self-orthogonal `Λ`-module with at least two
  indecomposable summands has no projective and no injective summand.
- (iv) If `Λ` is not self-injective, `Ext^1(DΛ,Λ) ≠ 0` or
  `Ext^2(DΛ,Λ) ≠ 0`.

Evidence:

- [Proof (former claim 25)](notes/2026-10-07-081022-three-generator-local-proofs-from-the-claim-catalog.md)

Dependencies: `boundedness-counterexample-claude:14`
