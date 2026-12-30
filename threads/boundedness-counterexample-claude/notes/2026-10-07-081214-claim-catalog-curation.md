# Claim catalog curation (2026-10-07)

Date: 2026-10-07T08:12:14+09:00
Agent: claude (refactor helper)
Type: canonical record curation and citation crosswalk; no new mathematical evidence

The owner asked to refactor threads whose records had grown too long or
failed the catalog audit. This catalog had 25 entries with legacy
`Date:`/`Agent:`/`Type:` fields, full proofs inside entries, and
nonstandard statuses. The curated catalog has 17 entries. No mathematical
statement, evidence level or owner direction changes.

## Curation decisions

- Statuses written as `proved` are agent proofs that the owner has not
  checked; they are recorded literally as `proved/agent`. Mixed entries
  name the computational part as `verified-computationally`.
- Proofs written inside former claims 18 and 20–25 moved verbatim to
  [the proofs note](2026-10-07-081022-three-generator-local-proofs-from-the-claim-catalog.md),
  which is now their evidence.
- Former 18 (σ-lemma) merged into part (a) of current 9, which now states it
  for every finite-dimensional `GF(2)`-algebra.
- Former 14, 16 and 19 (exotic-rigid dimensions 8, 10, 12) merged into
  current 11; the measured counts stay in the cited note and data.
- Former 21 was removed: its conclusions (iii)–(vi) are subsumed by former 22
  (current 14), and its identity and filter are proof steps of current 14.
- Former 5 was removed: the algebras `B(p,q)` have two simples and global
  dimension two, so
  [`boundedness-counterexample:14`](../../boundedness-counterexample/CLAIMS.md#14-boundedness-in-rank-at-most-two-and-global-dimension-at-most-two)
  proves Boundedness for them in every module dimension.
- Former 7 was removed: a closed End-residue scan of the sixteen
  Kronecker-return masks. The structural remark (Kronecker point modules of
  degree `d` have `Ext^1(K_y,K_y)>=d`) stays in
  [the exotic-rigidity note](2026-07-21-234709-exotic-rigidity-frontier.md).
- Former 10 was removed: the module is the injective cogenerator `D(Γ)`, and
  every injective module is self-orthogonal; the entry records no new
  rigidity mechanism. Its certificate stays in
  `data/boundedness-counterexample-claude/local-self-orthogonal-gf3-certificate.json`.
- Former 12 was removed: a closed string-module scan of thirteen chosen
  algebras, recorded in
  `results/boundedness-counterexample-claude/string-module-hunt.md`; its band
  argument is covered by
  [`boundedness-counterexample:34`](../../boundedness-counterexample/CLAIMS.md#34-a-self-orthogonal-module-with-a-stable-twisted-return-is-projective).
- References to the sibling thread were renumbered to its curated catalog.

The pre-curation catalog is also at Git commit `f8b425910`.

## Former-to-current claim coordinates

| Former | Current | Where removed content lives |
|---|---|---|
| 1 | 1 | compacted |
| 2 | 2 | unchanged statement |
| 3 | 3 | unchanged statement |
| 4 | 4 | compacted |
| 5 | removed | subsumed by `boundedness-counterexample:14`; `results/boundedness-counterexample-claude/gldim2-full-kill-two-vertex.md`; verbatim below |
| 6 | 7 | unchanged statement |
| 7 | removed | `notes/2026-07-21-234709-exotic-rigidity-frontier.md`; data files named in the entry; verbatim below |
| 8 | 5 | compacted |
| 9 | 8 | correction integrated into the statement |
| 10 | removed | trivial (injectives are self-orthogonal); data certificate; verbatim below |
| 11 | 6 | compacted |
| 12 | removed | `results/boundedness-counterexample-claude/string-module-hunt.md`; band part covered by `boundedness-counterexample:34`; verbatim below |
| 13 | 9 | merged with former 18 |
| 14 | 11 | merged with former 16, 19 |
| 15 | 12 | compacted |
| 16 | 11 | merged with former 14, 19 |
| 17 | 10 | compacted |
| 18 | 9 | merged into part (a); proof verbatim in the proofs note |
| 19 | 11 | merged with former 14, 16 |
| 20 | 13 | proof verbatim in the proofs note |
| 21 | removed | subsumed by current 14; verbatim in the proofs note |
| 22 | 14 | proof verbatim in the proofs note |
| 23 | 15 | proof verbatim in the proofs note |
| 24 | 16 | proof verbatim in the proofs note |
| 25 | 17 | proof verbatim in the proofs note |

## Former claims 1–17 and 19, verbatim

Former claims 18 and 20–25 are reproduced verbatim in the proofs note.

````text
### 1. Local algebras admit no finite-pd witness summands

Status: proved/agent

Statement: Let `A` be an Artin algebra and `M` a nonzero right module with
`pd M = d < infinity` and `Ext_A^d(M,M) = 0`.  Then `Ext_A^d(M,S) = 0` for
every simple summand `S` of `top M`.  Consequently, over a local Artin
algebra every self-orthogonal module of finite projective dimension is free,
and a boundedness-conjecture witness whose summands all have finite
projective dimension requires at least two simple modules.

The statement is likely folklore; no exact literature match has been
recorded, so the status remains proved/agent.

Evidence:
- [`2026-07-21-230622-steering-lemmas-and-transfer-obstructions.md`](notes/2026-07-21-230622-steering-lemmas-and-transfer-obstructions.md), Lemma 1

Dependencies: none
Date: 2026-07-21T23:06:22+09:00
Agent: claude
Type: proof

### 2. Strongly connected radical-square-zero algebras satisfy BC

Status: proved/agent

Statement: Let `k` be a field and `A = kQ/J^2` with `Q` a finite strongly
connected quiver with at least one arrow.  Every basic self-orthogonal right
`A`-module `U` either has all summands projective or has all summands
injective; in both cases `|U| <= |A|`.  This holds at every module dimension
and over every field.

Evidence:
- [`2026-07-21-230622-steering-lemmas-and-transfer-obstructions.md`](notes/2026-07-21-230622-steering-lemmas-and-transfer-obstructions.md), Lemma 2

Dependencies: none
Date: 2026-07-21T23:06:22+09:00
Agent: claude
Type: proof

### 3. Gram identities for dependent finite-pd summand classes

Status: proved/agent

Statement: Let `U = U_1 ⊕ ... ⊕ U_m` be self-orthogonal with all `pd U_r`
finite and let `sum_r a_r [U_r] = 0` be a dependency in
`K_0(K^b(proj A))`, split as `[X] = [Y]` with `X, Y` the positive and
negative parts (no common summands).  Then

```text
dim End X = dim Hom(X,Y) = dim Hom(Y,X) = dim End Y.
```

In particular two non-isomorphic summands with equal classes force
`dim End U_1 = dim Hom(U_1,U_2) = dim Hom(U_2,U_1) = dim End U_2`.

Evidence:
- [`2026-07-21-230622-steering-lemmas-and-transfer-obstructions.md`](notes/2026-07-21-230622-steering-lemmas-and-transfer-obstructions.md), Lemma 3

Dependencies: none
Date: 2026-07-21T23:06:22+09:00
Agent: claude
Type: proof

### 4. Corner and node-gluing transfer are equivalent to BC

Status: proved/agent

Statement: Let `A` be an Artin algebra with a sink `u` and `e = 1 - e_u`.
The Schur functor `(-)e` is an exact fully faithful functor, preserving all
Ext groups, from the category of modules whose minimal projective
resolutions lie in `add(eA)` to `mod eAe`; a self-orthogonal `U` with
`|U| = |A|` and resolution avoiding `P_u` is sent to a boundedness witness
over `eAe`.  (Essential surjectivity may fail: lifting an `eAe`-module
requires `Tor^{eAe}_{>0}(-, eA)` to vanish.)  Gluing a sink of `A` to a
source of `B` at a node produces `C` with `|C| = |A| + |B| - 1`, over which
`U_A ⊕ (B-side projectives)` is self-orthogonal exactly when `U_A` is
self-orthogonal over `A` with the same resolution-avoidance condition.
Hence neither construction can produce a witness without input data already
violating the bound over a corner algebra; both are certificate-transfer
routes only.  A tilting module can never satisfy the resolution-avoidance
condition, since its classes form a basis of `K_0(proj A)`.

Evidence:
- [`2026-07-21-230622-steering-lemmas-and-transfer-obstructions.md`](notes/2026-07-21-230622-steering-lemmas-and-transfer-obstructions.md), Section 4

Dependencies: none
Date: 2026-07-21T23:06:22+09:00
Agent: claude
Type: proof

### 5. Global-dimension-two full-kill two-vertex exclusions over GF(2)

Status: verified-computationally

Statement: For `p,q >= 1` let `B(p,q) = GF(2)Q/I`, where `Q` has `p` arrows
`v1 -> v2` and `q` arrows `v2 -> v1` and `I` is generated by all `pq`
length-two paths `v1 -> v2 -> v1`.  Each `B(p,q)` has global dimension 2, so
every module has projective dimension at most 2 and all-degree
self-orthogonality is decided by `Ext^1` and `Ext^2`.  No basic
self-orthogonal right module with three or more indecomposable summands
exists in the following complete scopes: `B(2,1)` through summand total
dimension 7 (95 indecomposables, 6 self-orthogonal, 4 compatible pairs);
`B(2,2)` through dimension 6 (745, 4, 1); `B(3,2)` through dimension 5
(2659, 3, 0).  No syzygy closure was unresolved.

For `q = 1` these algebras are the full-kill masks inside
`boundedness-counterexample:6-7`; the new content is dimension 7 at
`B(2,1)` and the entire `q = 2` scope.

Evidence:
- [`gldim2-full-kill-two-vertex.md`](../../results/boundedness-counterexample-claude/gldim2-full-kill-two-vertex.md)
- machine-readable outputs under `data/boundedness-counterexample-claude/`

Dependencies: none
Date: 2026-07-21T23:13:17+09:00
Agent: claude
Type: computation

### 6. Tensor-splitting reduction to exotic End-residues

Status: proved/agent

Statement: Let `k` be a perfect field and `A, A'` split finite-dimensional
`k`-algebras.  If `U, U'` are basic self-orthogonal modules whose
indecomposable summands have commutative End-residue fields of degrees
`(e_r)` and `(e'_s)`, then `U ⊗_k U'` is self-orthogonal over `A ⊗_k A'`
with exactly `sum_{r,s} gcd(e_r, e'_s)` non-isomorphic indecomposable
summands, while `|A ⊗ A'| = |A| |A'|`.  Hence the boundedness conjecture
fails as soon as some split algebra admits: a self-orthogonal indecomposable
with End-residue degree `>= 2` (local case), a compatible self-orthogonal
pair with one exotic member (2-simple case), or a full-rank self-orthogonal
module with one exotic summand (general case).  For tilting-like `U` the
count inflation cancels against the derived-invariant simple count, so only
non-tilting inputs can help.

Evidence:
- [`2026-07-21-233053-tensor-splitting-reduction.md`](notes/2026-07-21-233053-tensor-splitting-reduction.md)

Dependencies: none
Date: 2026-07-21T23:30:53+09:00
Agent: claude
Type: proof and reduction

### 7. Trivial End-residues across the Kronecker-return mask scope

Status: verified-computationally

Statement: For each of the sixteen monomial Kronecker-return masks of
`boundedness-counterexample:6` over `GF(2)`, every basic self-orthogonal
right module all of whose indecomposable summands have total dimension at
most 6 has all endomorphism residue fields equal to `GF(2)`.  The scan
found in total 69 certified self-orthogonal indecomposable occurrences and
38 all-degree compatible pairs — matching the sibling thread's claim 6
exactly by an independent program — and no exotic residue, hence no
tensor-splitting witness pair in this scope.  Exotic indecomposables do
exist in the same scope (Kronecker point modules of degree-2 and degree-3
closed points, with `End = F_4` and `F_8`), but none is self-orthogonal;
their self-extension spaces contain the tangent of the point family, of
dimension at least the point degree, over every admissible quotient of the
quiver.

Evidence:
- [`2026-07-21-234709-exotic-rigidity-frontier.md`](notes/2026-07-21-234709-exotic-rigidity-frontier.md)
- `data/boundedness-counterexample-claude/end-residue-kronecker-return-masks-d6.json`
- `data/boundedness-counterexample-claude/norm-form-variants-d5.json`

Dependencies: boundedness-counterexample-claude:6; scope reference
boundedness-counterexample:6
Date: 2026-07-21T23:47:09+09:00
Agent: claude
Type: computation

### 8. Projective-injective summands are free for self-orthogonal modules

Status: proved/agent

Statement: Let `A` be an Artin algebra and `Q` an indecomposable
projective-injective module.  For every basic self-orthogonal module `W`
with `Q ∉ add W`, the module `Q ⊕ W` is basic self-orthogonal with one
more summand: `Ext^{>0}(Q,-)` vanishes by projectivity and
`Ext^{>0}(-,Q)` by injectivity.  Hence over an algebra with `k`
indecomposable projective-injectives, the boundedness conjecture reduces
to a self-orthogonal module with `|A| + 1 - k` summands avoiding them; in
particular over a 2-simple algebra of dominant dimension at least 1 that
is not self-injective, any self-orthogonal pair of non-projective modules
is a witness.  This shifts the search to endomorphism algebras of
generators (Morita-Tachikawa/gendo world) and makes pair data terminal
there.

Evidence:
- [`2026-07-22-001843-projective-injective-reduction-and-gendo-probes.md`](notes/2026-07-22-001843-projective-injective-reduction-and-gendo-probes.md)

Dependencies: none
Date: 2026-07-22T00:18:43+09:00
Agent: claude
Type: proof and reduction

### 9. Galois-folding reduction merges simples by twisted descent

Status: proved/agent

Statement: Let `k` be a finite field of odd characteristic, `ℓ/k`
quadratic, `A_0` a split `k`-algebra with an order-2 automorphism `σ`,
and `B` the `ℓ/k`-twisted form of `A_0` along `σ`.  Then `B` is an Artin
algebra whose simples are the `σ`-orbits of `A_0`-simples
(`|B| = |A_0| - s` for `s` swapped pairs); every `σ`-stable
indecomposable `A_0`-module descends to an indecomposable `B`-module
(the descent obstruction lies in cohomology of `Z/2` with coefficients
in a `p`-group, `p` odd, hence vanishes), distinct modules stay
distinct, and all Ext groups correspond after scalar extension.  Hence
a basic self-orthogonal `A_0`-module with all summands `σ`-stable
descends with `|U^B| - |B| = |U| - |A_0| + s`; over a 2-simple `A_0`
with `σ` swapping the simples, any `σ`-stable self-orthogonal pair
yields a boundedness-conjecture counterexample over `B`.  **Scope
correction (2026-07-22T03:57):** by the skew-group-algebra equivalence
`A_0 ⋊ ⟨σ⟩ ≅ M_2(Λ')` with `Λ'` the plain-folded split local algebra,
a `σ`-stable self-orthogonal module is equivalent data to a
self-orthogonal pair `{m, m ⊗ sign}` over `Λ'`; the reduction is an
equivalence with the split-local pair problem, not an escape from the
split-side walls, and it translates any split-local pair witness into a
one-simple non-split witness and conversely.

Evidence:
- [`2026-07-22-025247-galois-folding-reduction.md`](notes/2026-07-22-025247-galois-folding-reduction.md),
  including the correction section

Dependencies: none
Date: 2026-07-22T02:52:47+09:00; corrected 2026-07-22T03:57:44+09:00
Agent: claude
Type: proof, reduction, and equivalence

### 10. A self-orthogonal injective cogenerator over a local algebra

Status: verified-computationally

Statement: Over the five-dimensional split local algebra

```text
Γ = GF(3)<x,y> / (x^2 - y^2, xy, all words of length 4)
```

(radical-cube-zero with layer dimensions (1,2,2), not self-injective),
the injective cogenerator `M = D(Γ)` is a five-dimensional
indecomposable non-projective module with `Ext_Γ^i(M, M) = 0` for every
`i > 0`, certified by a finite syzygy closure with three indecomposable
types, re-verified at type bound 400 and dimension bound 200.  `M` has
top of dimension 2, simple socle, local endomorphism ring of dimension
5 with residue field `GF(3)`, and syzygy dimensions
`5, 10, 10, 20, 40, 40, ...`.

**Identification (2026-07-22T09:02, correcting the earlier framing):**
the machine confirms `M ≅ D(Γ)`, so the discovery reads: this `Γ` has
a self-orthogonal injective cogenerator while not being self-injective.
The same holds over `GF(2)` on the same plane and on exactly four of
the fourteen `GL_2`-orbit plane classes at `GF(3)`.  The module first
reported as the "canonical dual partner" is the free module `Γ` itself,
so the blocked pair was `(D(Γ), Γ)`, and its one-way block
`Ext^1(D(Γ), Γ) = 2` is precisely the first Tachikawa conjecture's
obstruction: full vanishing there at a non-self-injective base would
refute `TC1`.  That pair is therefore TC1-protected, and the witness
over `Γ` requires a second certified **non-projective** module.

This is the first certified self-orthogonal non-projective
indecomposable over a local algebra recorded in either boundedness
thread.  The machine-readable certificate (module and closure matrices)
is stored so that the standing verifier completes the witness check as
soon as a partner is appended.

Evidence:
- `data/boundedness-counterexample-claude/local-self-orthogonal-gf3-certificate.json`
- verifier run: algebra and module checks pass; the count check
  correctly reports one summand (not yet a witness)

Dependencies: none
Date: 2026-07-22T04:11:30+09:00; identified 2026-07-22T09:02:31+09:00
Agent: claude
Type: computation

### 11. ARC-hardness partition of boundedness witnesses

Status: proved/agent

Statement: Let `A` be an Artin algebra with basic injective cogenerator
`I = D(_A A)`.  (a) A basic self-orthogonal `U = A_basic ⊕ N` containing
every indecomposable projective, with `N != 0` projective-free, exists if
and only if `ARC_R(A)` fails, with `N` the ARC counterexample.  (b) Dually,
a basic self-orthogonal `U = I ⊕ N` containing every indecomposable
injective, with `N != 0` injective-free, exists if and only if
`ARC_R(A^op)` fails, with `D(N)` the opposite-side ARC counterexample.
(c) Over a local algebra every BC witness either contains `A` (an
`ARC_R(A)` refutation), contains `D(A)` (an `ARC_R(A^op)` refutation), or
has all summands non-projective and non-injective; partner hunts for the
claim-10 injective cogenerator are exactly `ARC_R(Γ^op)`-refutation hunts.
(d) For self-injective local `A`: `BC_R(A) <=> ARC_R(A) <=> TC2(A)`.

Evidence:
- [`2026-07-22-100129-arc-hardness-partition-of-witnesses.md`](notes/2026-07-22-100129-arc-hardness-partition-of-witnesses.md)

Dependencies: homological-implications:19 (context); claim 10 (re-scoped)
Date: 2026-07-22T10:01:29+09:00
Agent: claude
Type: proof and steering partition

### 12. String modules over deep string algebras certify only projectives and injectives

Status: verified-computationally

Statement: Over `GF(2)`, in the following complete scopes, every string
module certified all-degree self-orthogonal by finite syzygy closure is
projective or injective: the seven local alternating truncations
`GF(2)<a,b>/(a^2, b^2, W_a(m_a), W_b(m_b))` for
`(m_a,m_b) ∈ {(3,3),(3,4),(4,4),(4,5),(5,5),(5,6),(6,6)}` (dimensions 5
to 11) with all strings of length at most 10, and the six loop-plus-cycle
two-vertex string hosts (masks `{aa,dc}` and `{ac,da}`, cutoffs 5, 6, 7;
dimensions 14 to 20, four of them carrying a projective-injective) with
all strings of length at most 9.  All 122 non-projective non-injective
`Ext^1`-rigid strings in these scopes fail at a higher syzygy stage; no
closure was unresolved; there is no self-orthogonal string pair and no
witness.  Band modules are excluded by proof: an `Omega`-periodic module
is never self-orthogonal (`Ext^p(M,M) ⊇ stable-End(M) ∋ id`), and bands
over special biserial algebras are periodic.

Evidence:
- [`string-module-hunt.md`](../../results/boundedness-counterexample-claude/string-module-hunt.md)
- `data/boundedness-counterexample-claude/string-local-truncations-len10.json`
- `data/boundedness-counterexample-claude/string-two-vertex-hosts-len9.json`

Dependencies: claim 11 (shape discipline); claim 8 (host qualification)
Date: 2026-07-22T10:20:46+09:00
Agent: claude
Type: computation and closed stratum

### 13. Galois-twist symmetry and prime-field coverage of conjugate-pair witnesses

Status: proved

Statement: Let `Λ` be a split `GF(2)`-algebra, `Λ₄ = Λ ⊗ GF(4)`, `σ` the
Frobenius twist.  (a) The twist functor is exact and preserves
projectives, so `Ext^i(X^σ, Y^σ) ≅ Ext^i(X, Y)^σ` for all `i`; in
particular `Ext^i(X^σ, X) ≅ Ext^i(X, X^σ)^σ`, so one-way all-degree
Ext-vanishing between a module and its conjugate is automatically
mutual — no directed-Ext wall exists on the conjugate-pair stratum.
(b) For `X` with `X ≇ X^σ` and `M = res_{GF(4)/GF(2)} X`:
`ind res X = X ⊕ X^σ` and adjunction give, for every degree `i`,
`dim_GF2 Ext^i_Λ(M, M) = 2·dim Ext^i(X, X) + 2·dim Ext^i(X, X^σ)`.
Hence `M` is rigid over `GF(2)` iff `X` is rigid and the pair is
cross-orthogonal: every Galois-conjugate-pair witness is visible to the
`GF(2)` engine as a certified indecomposable with End-residue `GF(4)`.
Prime-field exotic hunts lose no coverage; `GF(4)` computation is
diagnostic only (δ/γ split).  (c) Loewy-length-2 modules over 2-loop
local algebras are never rigid (they inherit the Kronecker pencil
family through `Λ/rad²`), so an exotic rigid module needs Loewy length
≥ 3, `GF(2)`-dimension ≥ 6; at dimension exactly 6 the `GF(4)`-shape is
(1,2)/(2,1) (pencil-dead) or uniserial (1,1,1), leaving dimension ≥ 8
as the first open exotic-rigid dimension over such hosts.

Evidence:
- [`2026-07-22-110658-galois-conjugate-pair-mechanism.md`](notes/2026-07-22-110658-galois-conjugate-pair-mechanism.md)
- [`2026-07-22-112222-gf4-queue-alternating-tower-verdict.md`](notes/2026-07-22-112222-gf4-queue-alternating-tower-verdict.md)
- `data/boundedness-counterexample-claude/exotic-rigid-local-cutoff4-d6.json`
  (21 cutoff-4 subspace algebras, 85 exotic modules at dims ≤ 6, zero
  rigid — the dimension-6 exclusion measured exactly)

Dependencies: claim 6 (tensor-splitting makes one exotic decisive)
Date: 2026-07-22T13:55:00+09:00
Agent: claude
Type: proof with measured confirmation

### 14. Dimension-8 exotic-rigid modules are excluded over the cutoff-4 subspace family

Status: proved

Statement: No algebra among the 21 canonical cutoff-4 two-loop subspace
algebras (local split `GF(2)`-algebras) admits an exotic rigid module of
`GF(2)`-dimension 8.  By claim 13(b) such a module is `res` of a
`GF(4)`-structure of `GF(4)`-dimension 4, whose Loewy shape is a
composition of 4.  Loewy length 1 is impossible for a non-simple
indecomposable; Loewy-length-2 shapes die by the pencil lemma (claim
13(c)); and the Loewy-length-≥3 shapes were exhausted by complete
normalized parameterization, every candidate re-validated by the
engine's checked constructor:
- (1,2,1): 256 candidates per host, exactly one distinct indecomposable
  per host, never Ext¹-rigid — at cutoffs 3, 4, and 5.
- (1,1,1,1): 46 distinct uniserial towers family-wide, never
  Ext¹-rigid — at cutoffs 4 and 5 (the self-stacking law).
- (1,1,2): 39,936 orbit-reduced candidates across the family
  (right-`GL₂` orbit representatives), 8 distinct indecomposables,
  0 rigid.
- (2,1,1): by duality — `D` carries an exotic rigid (2,1,1)-module
  over a host to an exotic rigid (1,1,2)-module over its opposite, and
  `op` permutes the 21 canonical subspace classes.

With the measured dim-≤6 exclusion (claim 13 evidence), the first open
exotic-rigid dimension over these hosts is 10.  The claim-6
tensor-splitting route needs one exotic self-orthogonal indecomposable;
on this family it must now have dimension ≥ 10.

Evidence:
- [`2026-07-22-112222-gf4-queue-alternating-tower-verdict.md`](notes/2026-07-22-112222-gf4-queue-alternating-tower-verdict.md)
  (§3.5, §3.6 — parameterizations, duality argument, counts)
- `data/boundedness-counterexample-claude/gf4-shape-121-ansatz-d8.json`,
  `gf4-shape-121-ansatz-d8-cutoff3.json`, `gf4-shape-121-ansatz-d8-cutoff5.json`
- `data/boundedness-counterexample-claude/gf4-shape-1111-ansatz-d8.json`,
  `gf4-shape-1111-ansatz-d8-cutoff5.json`
- `data/boundedness-counterexample-claude/gf4-shape-112-ansatz-d8.json`
- `data/boundedness-counterexample-claude/exotic-rigid-local-cutoff4-d6.json`

Dependencies: claims 6, 13
Addendum (cutoff-5 completion, 2026-07-22T15:28:11+09:00): the
remaining shape, (1,1,2), is now also measured over the 21 cutoff-5
subspace algebras (the candidate list is host-cutoff-independent):
39,936 candidates, 0 constructor rejections, 8 distinct
indecomposables, 0 rigid
(`gf4-shape-112-ansatz-d8-cutoff5.json`); (2,1,1) follows by duality
as before.  With (1,2,1) at cutoffs 3/4/5 and (1,1,1,1) at 4/5
already in the main claim, the dim-8 exclusion holds over BOTH the
cutoff-4 and cutoff-5 families.

Date: 2026-07-22T14:13:00+09:00
Agent: claude
Type: proof by measured exhaustion + duality

### 15. Noncommutative Jothilingam failure: Ext¹-rigid cyclic modules over split local algebras

Status: proved (measured, with explicit witness)

Statement: Over split local f.d. algebras, Ext¹(Λ/I, Λ/I) = 0 does NOT
force I = 0 — the noncommutative analogue of Jothilingam's theorem
(commutative: Ext¹(R/I,R/I) = 0 ⟹ I generated by a regular sequence,
so I = 0 in the Artinian local case) is false.  Explicit witness:
`Λ = GF(2)⟨x,y⟩/(yx, y² − xy, rad³)`, dimension 5 with basis
`{e, x, y, x², xy}`, and `N = Λ/(x+y)Λ` of dimension 3 (the ideal
`(x+y)Λ = span{x+y, x²}` is principal).  Then `Ext¹(N,N) = 0` but
`Ext²(N,N) = 1`, `Ext³ = 2`, `Ext⁴ = 3` (syzygy dims 2, 3, 7 —
growing).  Full grid over the 21 canonical subspace algebras: 2,265
proper cyclic quotients at cutoffs 3/4/5 carry 78 Ext¹-rigid instances
(29 distinct, dims 3–5, all trivial residue, none injective) — and
every one of them fails all-degree self-orthogonality (syzygy closure
rejects each with an explicit higher self-extension).

Consequences: (a) the Ext¹-only pruning of top-layer-1 GF(4)-shapes is
unavailable; the live pruning conjecture is the all-degree version —
cyclic non-projective over split local ⟹ Ext^i(N,N) ≠ 0 for some
i > 0 — which holds throughout the measured scope (0 self-orthogonal
cyclics in 2,265).  (b) No certified orthogonal cyclic pair exists in
this scope, so no |U| = 2 > 1 = |A| local witness arises this way.

Evidence:
- [`2026-07-22-112222-gf4-queue-alternating-tower-verdict.md`](notes/2026-07-22-112222-gf4-queue-alternating-tower-verdict.md) (§3.11)
- `data/boundedness-counterexample-claude/cyclic-rigidity-cutoff3.json`,
  `cyclic-rigidity-cutoff4.json`, `cyclic-rigidity-cutoff5.json`
- `experiments/boundedness-counterexample-claude/cyclic-rigidity-scan-python-qpa.py`

Dependencies: none (standalone structural result; informs claim 14's
dim-10 continuation)
Date: 2026-07-22T14:31:48+09:00
Agent: claude
Type: measured disproof with explicit witness

### 16. Dimension-10 exotic-rigid modules are excluded over the cutoff-4 subspace family

Status: proved

Statement: over the 21 canonical cutoff-4 subspace algebras (2-loop
split local GF(2)-algebras with rad⁴ = 0), there is NO exotic
(End-residue GF(4)) Ext¹-self-orthogonal indecomposable module of
GF(2)-dimension 10.  Combined with claims 13/14, the first open
exotic-rigid GF(2)-dimension over cutoff-4 hosts is 12.

Proof structure (exact boundary, then exhaustive measurement):

1. A GF(2)-dim-10 exotic module is the restriction of a GF(4)-dim-5
   module over the GF(4)-structured host (claim 13(b)).  rad⁴ = 0
   bounds Loewy length by 4; the two-arrow layer-growth bound
   dim L_{i+1} ≤ 2·dim L_i kills (1,1,3) and (1,3,1); the pencil
   lemma kills Loewy-2; duality (D maps radical shapes to ascending
   socle shapes; middle-dead cases collapse) reduces the survivor
   list to exactly four radical shapes: (2,2,1), (2,1,2), (2,1,1,1),
   (1,2,1,1).
2. Each class was normalized (GL-orbit reduction per layer, skips
   coset-reduced mod the GF(2)-span of transvection shifts), relation
   conditions solved exactly, and every candidate rebuilt with the
   CHECKED constructor `module_from_integer_matrices`:
   - (2,1,2): rank-1 top + slope conditions; only hosts 0 and 16
     populated; 8,192 candidates, 26 indecomposables, 0 rigid.
   - (2,2,1): mechanical Kronecker classification of the top pair
     (union-find over GL₂(GF4)², 34 orbits, 27 admissible reps);
     7,878 candidates on all 21 hosts, 60 indecomposables, 0 rigid.
   - (2,1,1,1): 2,112 candidates, 0 rigid.
   - (1,2,1,1): 85 candidates (L0→L3 skip fully absorbed), 0 rigid.
   All sweeps: 0 constructor rejections.

Honest scope: cutoff-5 hosts at dim 10 (Loewy-5 towers (1,1,1,1,1)
and deeper-radical variants) are NOT covered; they form a separate
open sub-stratum.

Evidence:
- [`2026-07-22-112222-gf4-queue-alternating-tower-verdict.md`](notes/2026-07-22-112222-gf4-queue-alternating-tower-verdict.md) (§3.10b)
- `data/boundedness-counterexample-claude/gf4-shape-212-ansatz-d10.json`,
  `gf4-shape-221-ansatz-d10.json`, `gf4-shape-2111-ansatz-d10.json`,
  `gf4-shape-1211-ansatz-d10.json`
- `experiments/boundedness-counterexample-claude/gf4-shape-121-ansatz-python-qpa.py`
  (shapes 212, 221, 2111, 1211)

Dependencies: claim 13 (shape reduction), claim 14 (dim-8 exclusion,
method), claim 6 (tensor-splitting stakes)
Date: 2026-07-22T15:01:21+09:00
Agent: claude
Type: proof with measured confirmation

Addendum (cutoff-5 extension, 2026-07-22T15:12:42+09:00): the same
closure holds over the 21 cutoff-5 subspace algebras (rad⁵ = 0).  The
four Loewy-≤4 candidate lists are host-cutoff-independent (their
derivations use only the degree-2 relation subspace and the layer
structure; rad⁵ acts as zero automatically on Loewy-≤4 modules), so
re-measuring them over cutoff-5 hosts is complete: 18,267 candidates,
0 constructor rejections, 136 distinct indecomposables, 0 rigid
(`gf4-shape-{212,221,2111,1211}-ansatz-d10-cutoff5.json`).  The one
new cutoff-5 class, the Loewy-5 tower (1,1,1,1,1), is parameterized by
consecutive P¹ points with hierarchically solved and coset-reduced
skips (t, then u, then w; transvection shifts kept JOINTLY coupled):
346 candidates, 40 indecomposables, 0 rigid
(`gf4-shape-11111-ansatz-d10-cutoff5.json`).  The dual-reduction
boundary argument carries over verbatim (module-level Loewy
combinatorics plus op-closure of the family, no rad⁴ input).  First
open exotic-rigid dimension over BOTH cutoff families: 12.

### 17. Simple-top and simple-socle exotic rigid modules are excluded at every dimension (cutoffs 4 and 5)

Status: proved

Statement: Over every algebra of the 21-host canonical subspace family
at cutoff 4 or cutoff 5, base-changed to GF(4), no exotic Ext¹-rigid
module has simple top, and none has simple socle — at EVERY
GF(4)-dimension, not just a fixed frontier.  Consequently every open
exotic-rigid Loewy shape has top layer ≥ 2 AND socle ≥ 2, permanently,
for both cutoff families.

Proof structure:
(i) Simple top ⟹ cyclic: Λ₄ is local, so M/M·rad ≅ GF(4) gives a
single generator by Nakayama, M ≅ Λ₄/I for a right ideal I.
(ii) Complete cyclic census (measured — the Q5 scan): every proper
right ideal of the regular module of every host was enumerated and
every cyclic quotient tested for Ext¹-rigidity.  Cutoff 4: 2,082
proper ideals, 44 rigid quotients, 6 distinct — ALL σ-invariant.
Cutoff 5: 27,837 proper ideals, 156 rigid quotients, 12 distinct —
10 σ-invariant plus exactly one non-invariant σ-pair (host #20,
GF(4)-dim 5, the alternating-slope Jordan tower) with γ¹ = 1.  An
exotic Ext¹-rigid module needs X ≇ X^σ and γ¹ = 0 (claim 13(b));
no cyclic module satisfies both.
(iii) Simple socle ⟹ dual-cyclic: D(M) over Λ₄^op has simple top.
The subspace family is closed under op up to the x↔y swap (reversal
maps the degree-2 subspace vector (a,b,c,d) to (a,c,b,d), commutes
with the swap (a,b,c,d)↦(d,c,b,a), and fixes the rad^c cutoff), the
duality D preserves Ext¹ dimensions, and D commutes with the
Frobenius twist (σ acts entrywise, D is GF(4)-linear transpose
dualization), so D(M^σ) ≅ D(M)^σ and exoticness is preserved.  An
exotic rigid simple-socle module would therefore produce an exotic
rigid cyclic over a family member — contradicting (ii).

Honest scope: the exclusion is measured over the 21+21 canonical
hosts (all 35 degree-2 subspaces up to swap, cutoffs 4 and 5) and
proved for all dimensions over those hosts.  It says nothing about
other host families or other cutoffs.

Consequence for the dim-12 frontier: the parked 13-class skeleton
loses its four top-1 classes (1,2,3), (1,1,2,2), (1,2,1,2),
(1,2,2,1), and the four top-1 Loewy-5 cutoff-5 shapes die unborn;
the open list is nine cutoff-4 classes — Loewy 3: (2,2,2), (2,3,1),
(3,1,2), (3,2,1), (4,1,1); Loewy 4: (2,1,1,2), (2,1,2,1), (2,2,1,1),
(3,1,1,1) — plus the single cutoff-5 class (2,1,1,1,1).  Within
every class, candidates with simple socle may additionally be
discarded.

Evidence:
- `data/boundedness-counterexample-claude/gf4-cyclic-sigma-cutoff4.json`
- `data/boundedness-counterexample-claude/gf4-cyclic-sigma-cutoff5.json`
- `experiments/boundedness-counterexample-claude/gf4-cyclic-sigma-scan-python-qpa.py`
- note 2026-07-22-112222 §3.13 (Q5 verdict and host-20 profile)

Dependencies: claim 13(b) (exotic ⟺ X ≇ X^σ with γ = 0), claim 15
(the GF(2) rigid-cyclic landscape this extends), claim 14 (op-closure
duality precedent)
Date: 2026-07-22T18:26:39+09:00
Agent: claude
Type: proof with measured confirmation

### 19. Dimension-12 exotic rigid modules are excluded over both cutoff families

Status: proved (measured exhaustion + duality coverage)

Statement: No exotic Ext¹-rigid module of GF(2)-dimension 12 exists
over any algebra of the 21-host canonical subspace family at cutoff 4
or cutoff 5.  Equivalently (claim 13 coverage): over every such host
base-changed to GF(4), every Ext¹-rigid indecomposable of GF(4)-dim 6
is σ-invariant.  Combined with claims 14 and 16, the first open
exotic-rigid dimension over these families is now 14.

Method (the §3.15 extension framework, complete by claim 17): every
candidate X with top S^{L1}, L1 ≥ 2, is an extension of S^{L1} by
W = X·rad of dim m = 6 − L1 ∈ {2,3,4}; W ranges over all iso classes
of dim-m modules (direct sums from the closed dim ≤ 4 enumeration,
semisimple W excluded by the claim-13(c) pencil lemma); extensions
are parameterized exactly by Gr(L1, Ext¹(S, W)) via the coboundary
quotient, reduced by safe Aut(W)-subgroup orbits, filtered by
top-exactness, and validated by the engine's checked constructor
(returns None on relation violation — zero rejects measured).

Measured scope:
- Cutoff 4: all 21 hosts, 57,027 candidates, 0 constructor rejects,
  3 Ext¹-rigid indecomposables — hosts #9 (0010+1001+1011),
  #15 (0111+1011+1100), #17 (0101+1011+1110), all of Loewy shape
  (2,2,2) — every one σ-INVARIANT.  Zero exotic.
- Cutoff 5: all 21 hosts, 57,332 candidates, 0 constructor rejects,
  3 rigid indecomposables on the SAME three hosts with the same
  shape, all σ-invariant.  Zero exotic.
- Shape census (cutoff 4 candidates): (2,2,2) 26,506;
  (2,2,1,1) 14,612; (2,3,1) 6,031; (3,2,1) 3,492; (2,1,2,1) 3,360;
  (2,1,1,2) 2,688; (3,1,1,1) 170; (3,1,2) 168; (4,1,1) 0 — the
  (4,1,1) class admits no top-exact cocycle at all.
- Capped strata: per cutoff, exactly two (host #1 W = S²⊕V,
  host #14 W = S²⊕V'), both q = 7 — covered exactly by the
  capped-stratum duality lemma (note §3.15): q = 7 forces
  soc X = 3, so D(X) lies in the op-host's never-capped
  (m' = 3, L1' = 3) stratum, and the family is op-closed with D
  preserving rigidity and exoticness.  No holes.

Evidence:
- `data/boundedness-counterexample-claude/gf4-dim12-extension-cutoff4-{a,b}.json`
- `data/boundedness-counterexample-claude/gf4-dim12-extension-cutoff5-{a,b}.json`
- `experiments/boundedness-counterexample-claude/gf4-dim12-extension-sweep-python-qpa.py`
- note 2026-07-22-112222 §3.15 (framework, coboundary quotient,
  duality lemma, verdicts)

Dependencies: claim 17 (top ≥ 2), claim 13(b)(c) (σ-split coverage,
pencil lemma), claim 18 (one-directional γ¹ suffices), claims 14/16
(the ladder below), claim 11 (self-injective hosts protected)
Date: 2026-07-22T20:37:47+09:00
Agent: claude
Type: measured exhaustion with proved coverage lemmas

````
