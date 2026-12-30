# Three-generator local proofs moved from the claim catalog

Date: 2026-10-07T08:10:22+09:00
Agent: claude (refactor helper)
Type: proof record moved verbatim from CLAIMS.md; no new mathematics

The proofs of the σ-lemma and of the split local radical-cube-zero results
of this thread were written directly inside the former claim catalog
(former claims 18 and 20–25, dated 2026-07-22 and 2026-07-23, agent claude).
The catalog curation of 2026-10-07 moved them here so that the catalog keeps
only statements. The text below is the former catalog text, verbatim, as of
commit `f8b425910`. It is the evidence for the current claims listed here;
claim numbers inside the quoted text are former coordinates.

| Former claim | Current claim |
|---|---|
| 18 (σ-lemma) | part (a) of [claim 9](../CLAIMS.md#9-galois-twist-symmetry-and-prime-field-coverage-of-conjugate-pair-witnesses) |
| 20 | [claim 13](../CLAIMS.md#13-high-socle-protection-for-split-local-radical-cube-zero-algebras) |
| 21 | proof step of [claim 14](../CLAIMS.md#14-no-rigid-loewy-length-two-modules-over-three-generator-radical-cube-zero-local-algebras) |
| 22 | [claim 14](../CLAIMS.md#14-no-rigid-loewy-length-two-modules-over-three-generator-radical-cube-zero-local-algebras) |
| 23 | [claim 15](../CLAIMS.md#15-the-all-degree-hom-ladder-for-three-generator-radical-cube-zero-local-algebras) |
| 24 | [claim 16](../CLAIMS.md#16-small-self-orthogonal-modules-over-the-329-open-three-generator-hosts) |
| 25 | [claim 17](../CLAIMS.md#17-no-projective-or-injective-summand-and-tachikawa-i-in-degrees-at-most-two) |

Further derivations and measured strata are in
[the GF(4) queue note](2026-07-22-112222-gf4-queue-alternating-tower-verdict.md),
sections 3.17–3.25.

## Former claims 18 and 20–25, verbatim

````text
### 18. The σ-lemma is a theorem: γ is always symmetric

Status: proved

Statement: Let Λ be any finite-dimensional GF(2)-algebra and
Λ₄ = Λ ⊗ GF(4) with Frobenius twist σ (the ring automorphism acting
as the field Frobenius on scalars and fixing the GF(2)-form).  Then
for all Λ₄-modules M, N and all i ≥ 0,

  dim Ext^i_{Λ₄}(M, N) = dim Ext^i_{Λ₄}(M^σ, N^σ).

In particular, taking (M, N) = (X, X^σ) and using σ² = id:

  dim Ext^i(X, X^σ) = dim Ext^i(X^σ, X)   for all i ≥ 0.

Question Q4 (the σ-lemma battery) is resolved affirmatively in full
generality — no battery needed.

Proof: σ: Λ₄ → Λ₄ is a ring automorphism, so restriction along σ,
F = (−)^σ, is an exact self-equivalence of mod Λ₄ (inverse:
restriction along σ⁻¹ = σ) which preserves projectives.  On Hom
spaces F is the identity on underlying maps: f(m ·_σ a) =
f(m·σ(a)) = f(m)·σ(a) = f(m) ·_σ a, so Hom(M, N) = Hom(M^σ, N^σ)
as sets.  The GF(4)-structures differ by σ — (f ·_σ λ) = f·σ(λ) —
so the identity map is a σ-semilinear isomorphism.  Take a
projective resolution P_• → M; then P_•^σ → M^σ is a projective
resolution, and Hom(P_•, N) → Hom(P_•^σ, N^σ) is a termwise
σ-semilinear isomorphism of complexes, inducing σ-semilinear
isomorphisms on cohomology.  Semilinear isomorphisms preserve
GF(4)-dimension.  ∎

Consequences:
- The claim-13(b) split needs only ONE of the two mixed Ext
  directions; γ_i is intrinsically direction-free.
- Q3's guard is now a theorem: any measured asymmetry
  Ext^i(X, X^σ) ≠ Ext^i(X^σ, X) is an engine bug, full stop.
- Every scan that filters on γ¹ = Ext¹(X, X^σ) automatically
  covers Ext¹(X^σ, X); no second computation is ever needed.
- The two measured instances (section-1 tower, host-20 σ-pair,
  degrees 1–6) are confirmations, not evidence.

Dependencies: claim 13 (the δ/γ split this symmetrizes).  The proof
is field-generic: it works for any finite field extension with
cyclic Galois group, not just GF(4)/GF(2).
Date: 2026-07-22T19:14:10+09:00
Agent: claude
Type: proof

### 20. High-socle protection theorem: split local, J³ = 0, a² < 4b
    admits no boundedness counterexample

Status: proved

Statement: Let Λ be a split local artin algebra over a field k with
J = rad Λ, J³ = 0, a = dim_k J/J², b = dim_k J², and suppose

  a² < 4b.

Then:
(i)  every module M with Ext^i(M, M) = 0 for all i > 0 is projective
     or injective;
(ii) if Λ is not self-injective, then Ext^i(DΛ, Λ) ≠ 0 for some
     i > 0 (Tachikawa's first condition holds for Λ).
Consequently no basic module U over Λ satisfies Ext^i(U, U) = 0 for
all i > 0 with |U| > 1 = |Λ|: the boundedness conjecture cannot be
refuted over any such host.

Proof.
Throughout, resolutions are minimal, V = J/J² (dim a), W = J²
(dim b), and μ: V ⊗ V → W is the multiplication pairing (exact on
classes because J·J² = J²·J ⊆ J³ = 0).  Note b ≥ 1, so LL(Λ) = 3
and no nonzero projective embeds in a module of Loewy length ≤ 2;
in particular every syzygy Ω^i M (i ≥ 1) sits in JP, has LL ≤ 2,
and carries no projective summand, so a non-projective module has
infinite projective dimension and t_i := dim top Ω^i M ≥ 1 for all
i ≥ 1.

Step 1 (splitting).  A module X with LL(X) ≤ 2 and soc X ⊋ JX has
a simple direct summand: pick x ∈ soc X \ JX; kx ≅ S (split), and
a complement T of k·x̄ in top X pulls back to X'' with
X = X'' ⊕ kx.  Conversely a simple summand makes soc ⊋ J·.  Call X
socle-tight when soc X = JX.

Step 2 (simple-witness lemma).  If M is non-injective and some
Ω^i M (i ≥ 1) has a simple summand, then Ext^{i+1}(M, M) ≠ 0.
Indeed Ext^{i+1}(M, M) ≅ Ext¹(Ω^i M, M) by dimension shift, this
contains the summand Ext¹(S, M), and Ext¹(S, M) = 0 for the unique
simple S iff M is injective.

So if M is rigid (all degrees), non-projective and non-injective,
every Ω^i M (i ≥ 1) is socle-tight.  We show this is impossible
when a² < 4b.

Step 3 (syzygies are preimage modules).  Let N have LL(N) ≤ 2 with
minimal cover P^t → N, K = ΩN.  Since J²N = 0, J²P^t ⊆ K, so K is
the full preimage of the subspace U = K/J²P^t ⊆ (J/J²)^t = V^t.
For x ∈ K with class x̄ ∈ V^t and λ ∈ J: xλ = μ^t(x̄ ⊗ λ̄) exactly.
Hence JK = U·V ⊆ W^t and soc K = J²P^t ⊕ (lifts of U ∩ V₀^t),
where V₀ = {v ∈ V : μ(v, V) = 0}.  Therefore K is socle-tight iff
  (a) U ∩ V₀^t = 0  and  (b) U·V = W^t.
When (b) holds, JK = J²P^t, so dim top K = dim U.

Step 4 (the dynamics and the recurrence).  Keep K = preimage of
U ⊆ V^t with (b), u = dim U = dim top K.  Minimal generators of K
are lifts x_1, …, x_u of a basis of U, giving the cover P^u → K.
An element (λ_j) of ΩK lies in JP^u (minimality), and
Σ_j x_j λ_j = Σ_j μ^t(x̄_j ⊗ λ̄_j), so
  ΩK = full preimage of U' = ker Φ_U ⊆ V^u,
  Φ_U: V^u → W^t,  (λ̄_j) ↦ Σ_j μ^t(x̄_j ⊗ λ̄_j).
The image of Φ_U is U·V = W^t by (b), so
  dim U' = u·a − t·b.
Applying this along the syzygy tail of the rigid M of Step 2: with
t_i = dim top Ω^i M, socle-tightness at every level gives, for all
i ≥ 2,
  t_{i+1} = a·t_i − b·t_{i-1}.

Step 5 (complex roots kill positivity).  The characteristic
polynomial x² − ax + b has complex roots precisely when a² < 4b,
and then every nonzero real solution has the form
t_i = C·b^{i/2} cos(iθ + φ) with 0 < θ < π, which is negative for
infinitely many i (an arc of length π cannot be stepped over by
increments θ < π).  This contradicts t_i ≥ 1.  The zero solution
contradicts t_i ≥ 1 too.  So the socle-tight tail breaks: some
Ω^i M has a simple summand, and Step 2 gives Ext^{i+1}(M, M) ≠ 0.
This proves (i).

Step 6 (Tachikawa).  Let Λ be non-self-injective and apply Steps
3–5 to M = DΛ, the unique indecomposable injective (indecomposable
because Λ is local, non-projective because Λ is not self-injective).
Its socle-tight tail breaks as well: some Ω^i DΛ (i ≥ 1) has a
simple summand S, so
  Ext^{i+1}(DΛ, Λ) ≅ Ext¹(Ω^i DΛ, Λ) ⊇ Ext¹(S, Λ) ≠ 0,
the last nonvanishing because Λ is not injective as a module over
itself.  This proves (ii).

Step 7 (no counterexample).  If Ext^i(U, U) = 0 for all i > 0 then
every indecomposable summand of U is self-orthogonal, hence
projective or injective by (i), hence isomorphic to Λ or DΛ (local
algebra).  If Λ is self-injective, |U| = 1.  Otherwise
U = Λ ⊕ DΛ requires Ext^i(DΛ, Λ) = 0 for all i > 0, contradicting
(ii).  So |U| ≤ 1 = |Λ| always.  ∎

Consequences:
- 3-loop family (a = 3): every codim k ≥ 3 host has b = k ≥ 3, so
  a² = 9 < 4b — the ENTIRE codim-3..9 program is closed by proof.
  The 4,998 codim-3 classes (and all higher codims) never need
  scanning.  Only codim 1 (b = 1) and codim 2 (b = 2) have real
  characteristic roots and stay open to search.
- Codim 2 sits exactly on the critical line a = b + 1, where
  constant-top socle-tight tails (t_i ≡ t, any t) are dimensionally
  admissible: the right search object there is a periodic orbit of
  the subspace dynamics U ↦ ker Φ_U satisfying (a) and (b) — a
  finite pure-linear-algebra hunt, no engine required, and any
  cycle found names an explicit candidate module (the preimage
  module) for full closure testing.
- n-loop free truncations k⟨x_1..x_n⟩/rad³ (b = n²) and full
  commutative truncations (b = n(n+1)/2) always satisfy a² < 4b:
  protected for every n ≥ 1.
- The recurrence t_{i+1} = a·t_i − b·t_{i-1} echoes the
  Hilbert-series denominator 1 − at + bt² governing Betti numbers
  over commutative short local rings (Avramov–Iyengar–Şega
  circle); the statement proved here (noncommutative split local,
  all-degree rigidity ⟹ projective or injective, plus TC1) was
  derived independently in this campaign and should be checked
  against that literature before any external use.

Evidence:
- Measured confirmations: codim-3 pilot (classes #0-#2, 254/198/170
  indecs at module-dim ≤ 4, 0 rigid non-proj-inj — consistent with
  (i)); codim-1 wall diagnostic (both rigid modules rejected at
  position 0 with witness dim 1 = the simple-witness mechanism of
  Step 2, Ext² ≠ 0).
- `data/boundedness-counterexample-claude/three-loop-codim3-classes.json`
  (the stratum this theorem closes without scanning)
- note 2026-07-22-112222 §3.17-§3.18

Dependencies: claim 11 (self-injective local protection, used for
the |U| = 1 branch of Step 7); complements HSV (commutative m³ = 0)
which covers the commutative cases with a² ≥ 4b as well.
Date: 2026-07-22T21:35:45+09:00
Agent: claude
Type: proof (with measured confirmations)

### 21. Euler filter: no rigid Loewy-length-2 modules at codim 2; codim-1 candidates confined to the Kronecker tower

Status: proved (with exact numeric validation of every identity used)

Setting: (Λ, J) split local artin k-algebra, J³ = 0, a = dim J/J² = 3,
b = dim J² ≥ 1 (V = J/J², W = J²).  M a nonzero f.g. right module with
rad² M = 0 (LL ≤ 2), T = dim top M, r = dim rad M, so M = P^T/K with
K = preimage of U ⊆ V^T, u = dim U = 3T − r, and ΩM = K.  Write
u′ = dim top ΩM = u + bT − w with w = dim(U·V) (the span of the
μ-values of U under the three generators), and for LL ≤ 2 modules
X, Y let S(X, Y) = {(f₀ : top X → top Y, f₁ : rad X → rad Y) :
f₁ λ^X_g = λ^Y_g f₀ for all g} — which is exactly Hom of the
underlying 3-Kronecker representations, since LL ≤ 2 Λ-modules are
precisely modules over Λ/J² ≅ k⟨x,y,z⟩/(x,y,z)².

Statement.
(i) [Refined Euler identity]
    dim Ext¹_Λ(M, M) = u′·r + dim S(ΩM, M) + dim S(M, M) − T².
(ii) [Filter] If M is rigid (Ext¹(M,M) = 0) then
    u′·r ≤ T² − 1, and dually u′_D·T ≤ r² − 1 where u′_D is the
    syzygy-top of DM over Λ^op (an algebra of the same shape).
    Moreover rigid M has no simple summands, so T ≤ 3r, r ≤ 3T,
    u ≥ 1, u_D = 3r − T ≥ 1, and soc M = rad M.
(iii) [b ≥ 2: empty] For b ≥ 2 there is NO rigid LL ≤ 2 module at
    all — any T, r, any host.  In particular every rigid module over
    every 3-loop codim-2 host has Loewy length exactly 3.
(iv) [b = 1: Kronecker tower] For b = 1, every indecomposable summand
    of a rigid LL ≤ 2 module is the UNIQUE indecomposable 3-Kronecker
    representation Q(T,r) at a real Schur root with slope r/T (or its
    dual) in the window [(−5+√33)/2, (3−√5)/2] ≈ [0.3723, 0.38197]:
    the slots with T, r ≤ 40 are exactly (8,3), (3,8) [dim 11],
    (16,6) = 2·(8,3), (8,21), (21,8) [dim 29], (24,9), (9,24)
    [dim 33], (29,11), (11,29) [dim 40], (32,12), (12,32) [dim 44],
    (37,14), (14,37) [dim 51].  Because T² − (3T−r)r = q_{K3}(T,r) = 1
    at a real root, rigidity of Q(T,r) over a given host is
    equivalent to: U_Q socle-tight (w = T) AND S(ΩQ, Q) = 0.
(v) [Measured tower verdict] Over all 7 open codim-1 hosts and all
    7 op-hosts, the roots (8,3) and (21,8) are socle-tight but have
    dim S(ΩQ, Q) ∈ {8, 16} resp. {42, 105} — never 0.  Hence no
    rigid LL ≤ 2 module over any open codim-1 host has an
    indecomposable summand with dim ≤ 29 + its dual side; the first
    formally open tower root is (55,21) (dim 76).
(vi) [Concrete-dimension corollary] Over every a = 3, J³ = 0 split
    local host (any b ≥ 1): no rigid LL ≤ 2 module of dimension
    ≤ 10 exists at all — at b = 1 the first slot is dim 11, and at
    b ≥ 2 there are no slots.
    Every rigid module of dim ≤ 4 has LL 3 (confirmed by census:
    all 210 known rigid dim-4 modules across codims 1-2 have
    Loewy structure (1, 2, 1) — top 1, LL 3).

Proof.
(1) Apply Hom(−, M) to 0 → ΩM → P^T → M → 0: since Hom(P, M) = M
    (P = Λ local) and Ext¹(P^T, M) = 0,
    ext¹(M,M) = hom(ΩM, M) − T·dim M + end(M).
(2) For X, Y LL ≤ 2 (rad Y·J = 0, rad² X = 0), a linear map f is a
    module map iff its components satisfy: top-to-rad component free,
    rad-to-top component zero, and (f₀, f₁) compatible; hence
    hom(X, Y) = (top X)(rad Y) + dim S(X, Y).  ΩM ⊆ rad P^T is
    LL ≤ 2 because rad²(rad P^T) ⊆ J³ P^T = 0; its top has dim
    u′ = (u + bT) − w since rad ΩM = K·J = U·V.  Substituting both
    counts and dim M = T + r, hom(P^T, M) = T(T + r) into (1) gives
    (i): the T·r terms cancel and −T² remains.
(3) S(M, M) contains the identity, so rigidity forces
    u′r ≤ T² − 1.  A simple summand k of M would give
    Ext¹(M,M) ⊇ Ext¹(k,k) = Hom(J/J², k) = k³ ≠ 0, so rigid M has
    no simple summand: the joint kernel of the three action maps
    λ_g : top → rad is 0 (T ≤ 3r), and any v ∈ soc M \ rad M would
    split off a simple (claim 20 Step 1), so soc M = rad M.  Then
    DM over Λ^op is again LL ≤ 2 with top r and rad T, and
    Ext¹_{Λ^op}(DM, DM) ≅ Ext¹_Λ(M, M) = 0, giving the dual filter.
(4) w ≤ min(3u, bT) always, so u′ ≥ u + max(0, bT − 3u); the same
    bound holds on the dual side with (u_D, r) in place of (u, T).
(5) b ≥ 2 emptiness.  WLOG r ≤ T (else swap M for DM).  Rigidity
    with u′ ≥ u = 3T − r forces (3T − r)r ≤ T² − 1 < T².  The
    quadratic (3T − x)x − T² is ≥ 0 exactly for
    x ∈ [((3−√5)/2)T, ((3+√5)/2)T] ∋ T, so r < ((3−√5)/2)T.  On the
    dual side u_D = 3r − T ≥ 1 (if T = 3r then U_D = 0 and
    u′_D = br, giving 3br² ≤ r² − 1, impossible).  Since
    r < 0.382T < (3/7)T·(7/3)... in this range 3u_D = 9r − 3T ≤ br
    ⟺ (9−b)r ≤ 3T, which holds for b ≥ 2 because r < 0.382T ≤
    (3/(9−b))T ⟺ (9−b)·0.382 < 3 for b ≥ 2 (7·0.382 = 2.674 < 3).
    Hence u′_D ≥ u_D + br − 3u_D = (b−6)r + 2T and rigidity needs
    ((b−6)r + 2T)·T ≤ r² − 1, i.e. r² − (b−6)rT − 2T² ≥ 1, i.e.
    r ≥ ((√((b−6)²+8) + (b−6))/2)·T ≥ (√6 − 2)T ≈ 0.449T for b = 2
    (larger for larger b), contradicting r < 0.382T.  (At any
    r ≤ ((3−√5)/2)T the left side r² + 4rT − 2T² ≤
    ((30 − 14√5)/4)T² < 0 < 1, so the contradiction has slack; no
    integer edge cases.)
(6) b = 1 window.  The same computation with b = 1 splits at
    3u_D vs r: for r ≥ (3/8)T the min is r, u′_D ≥ u_D, and the
    dual bound reads (3r−T)T ≤ r² − 1 ⟺ q(T,r) = T² − 3rT + r² ≥ 1,
    i.e. r ≤ T/φ²-ish; for r < (3/8)T the boost gives
    u′_D ≥ 2T − 5r and r ≥ ((−5+√33)/2)T.  Intersecting with the
    primal bound r < ((3−√5)/2)T yields the window in (iv); a scan
    of all T, r ≤ 40 lists the slots.  Each slot vector is a
    non-negative combination of the 3-Kronecker preinjective (resp.
    preprojective) real Schur roots (1,0), (3,1), (8,3), (21,8), …
    (resp. duals), and any indecomposable summand of a rigid module
    is itself rigid with no simple summands, hence sits in a slot
    that is a real Schur root; at such a root the indecomposable is
    unique (preinjective/preprojective) and a brick, so
    S(Q,Q) = k.  With u′ = u + T − w and q(T,r) = 1, identity (i)
    reads ext¹(Q,Q) = (T − w)·r + dim S(ΩQ, Q), so
    ext¹(Q,Q) = 0 ⟺ w = T (socle-tight) and S(ΩQ, Q) = 0.
(7) The measured verdict (v) is the direct computation of w and
    S(ΩQ, Q) for Q(8,3) and Q(21,8) over all 14 host instances
    (script below), with the qpa ext¹ agreeing with (i) in every
    case.  Sums die with their summands:
    Ext¹(⊕M_i, ⊕M_i) ⊇ ⊕Ext¹(M_i, M_i).

Evidence:
- `experiments/boundedness-counterexample-claude/three-loop-euler-filter-validation-python-qpa.py`:
  identity (i) holds EXACTLY on 120 sampled modules (5 hosts ×
  (T,u) ∈ {(1,1),(1,2),(2,2),(2,3),(2,4),(3,5),(3,6),(3,8)} × 3
  states), including end(M) ≥ 1 + Tr, hom(ΩM,M) ≥ u′r, the
  syzygy-top formula u′ = u + bT − w, and 0 rigid outside the
  permitted (3,8)-slot samples.  EULER FILTER VALIDATION PASSED, 0.2 s.
- `experiments/boundedness-counterexample-claude/three-loop-kronecker-tower-python-qpa.py`
  + `data/boundedness-counterexample-claude/three-loop-kronecker-tower.json`:
  BGP-reflection construction of Q(8,3), Q(21,8) (brick, joint
  kernel 0, joint image full — all asserted), 28 host tests, exact
  match ext1_pred = ext1_qpa in all 28, 0 rigid, 23.3 s.
- Loewy census of all known rigid dim-4 modules (scratchpad run,
  1183 s): census {(dim 4, LL 3, top 1): 210}, i.e. all 210 rigid
  modules across codim 1-2 are cyclic LL-3 — zero LL ≤ 2 rigid
  modules, exactly as (iii)+(iv) demand.
- `data/boundedness-counterexample-claude/three-loop-socle-tight-sieve-census.json`:
  full T ≤ 2 sieve census, 329 hosts, 27 s (fast bitmask kernel,
  max-steps 6, dim-cap 40 — survivor counts verified identical to
  10/900 on pilot hosts): codim-1 all 7 × 564 states die; codim-2
  95,817 surviving states across 322 hosts, every one covered by
  (iii) (label euler-nonrigid), no qpa needed.
- Cross-check of interpretation: the (T,r)-slot arithmetic
  reproduces measured history — the d4 sweeps' rigid population
  (dim 4 only) and the wall diagnostic's uniform failure.

Consequences for the campaign:
- Codim-2 is now an LL-3-ONLY hunt: every rigid module (a fortiori
  every all-degree self-orthogonal non-proj-inj module) over every
  b = 2 host has Loewy length exactly 3.  All LL ≤ 2 strata
  (t3u5, t3u6, every planned dimension slice) are closed by proof;
  the planned T = 3 subspace slices are unnecessary.
- Codim-1: LL ≤ 2 candidates live only in the Kronecker tower;
  measured dead through dim 29 both sides (first open root (55,21),
  dim 76, being probed).  The S(ΩQ,Q) values (8/16 and 42/105,
  never 0) suggest a uniform positivity lemma that would kill the
  whole tower — flagged as the natural next derivation.
- Combined with claim 20 (a² < 4b hosts fully protected), the open
  region of the split-local J³ = 0 landscape is: LL-3 modules over
  codim-1/2 hosts, plus the codim-1 tower roots ≥ (55,21).
- Rigid-module structure over these hosts is now tightly
  characterized: dim ≤ 4 rigid ⟹ cyclic LL-3 (measured: exactly
  the 210); dims 5-10 rigid ⟹ LL 3; the smallest possible LL-2
  rigid module anywhere in the family is dim 11 (b = 1 only), and
  none exists over the open hosts up to dim 29.
- Literature flag: LL ≤ 2 modules = Λ/J²-modules = 3-Kronecker
  representations; the filter intertwines the Tits form of K3 with
  the socle-tightness of the host.  Check against the literature on
  rigid modules over radical-square-zero algebras and generalized
  Kronecker quivers before external use.

Dependencies: claim 20 (Step-1 simple-summand splitting; the
socle-tight (a)/(b) framework and syzygy structure); the d4 sweep
and wall-diagnostic data (for the dim-4 census); qpa engine.
Date: 2026-07-23T01:06:24+09:00
Agent: claude
Type: proof (with exact numeric validation)

### 22. No rigid Loewy-length-2 module exists over any 3-generator J³ = 0 split local algebra

Status: proved

Statement.  Let (Λ, J) be a split local artin k-algebra with J³ = 0,
a = dim J/J² = 3 and b = dim J² ≥ 1.  Then EVERY nonzero module M
with rad² M = 0 has Ext¹_Λ(M, M) ≠ 0.  Consequently every rigid
Λ-module — in particular every summand of an all-degree
self-orthogonal module — has Loewy length exactly 3 (projectives and
injectives included, which are LL 3 anyway).  This closes the LL ≤ 2
sector of the boundedness campaign over the whole a = 3 family,
codims 1 and 2 included, with no computation left open.

Proof.  By claim 21 the case b ≥ 2 is empty and for b = 1 any rigid
LL ≤ 2 module is a finite direct sum of copies of the unique
indecomposable 3-Kronecker representations Q(T, r) at real Schur
roots (T, r) in the slope window (preinjective series (8,3), (21,8),
(55,21), … or its preprojective dual series): indecomposable
summands of rigid modules are rigid bricks without simple summands,
their slots lie in the window, the window has q(T,r) := T² − 3Tr
+ r² > 0, dimension vectors with q > 1 admit no indecomposables
(Kac), and at a real root (q = 1) the indecomposable is unique.
It remains to kill each root Q = Q(T, r) over each b = 1 host.

Write u = 3T − r, w = dim(U_Q·V) ≤ bT = T.  By the refined Euler
identity (claim 21(i)) with S(Q,Q) = k (brick) and q(T,r) = 1:

    ext¹(Q,Q) = (T − w)·r + dim S(ΩQ, Q).

If w < T the first term is ≥ r > 0 and Q is not rigid.  If w = T
(socle-tight) then ΩQ is an LL ≤ 2 module with top dim u and rad
dim T, i.e. a 3-Kronecker representation with dimension vector
(3T − r, T), and S(ΩQ, Q) = Hom_{K3}(ΩQ, Q).  The path algebra of
the 3-Kronecker quiver is hereditary, so for any representations
X, Y: dim Hom(X,Y) − dim Ext¹(X,Y) = ⟨dim X, dim Y⟩ with
⟨(α₁,α₂),(β₁,β₂)⟩ = α₁β₁ + α₂β₂ − 3α₁β₂.  Hence

    dim S(ΩQ, Q) ≥ ⟨(3T−r, T), (T, r)⟩
                 = 3T² − rT + Tr − 3(3T−r)r
                 = 3(T² − 3Tr + r²) = 3·q(T,r) = 3 > 0,

independently of the host form.  So ext¹(Q,Q) ≥ 3 in the
socle-tight case and ≥ r otherwise: every root dies over every
b = 1 host.  A direct sum ⊕ mᵢQᵢ then has
Ext¹ ⊇ ⊕ mᵢ² Ext¹(Qᵢ, Qᵢ) ≠ 0.  ∎

Remarks.
- The measured tower values (claim 21(v)): S(ΩQ,Q) = 8/16 at (8,3)
  and 42/105 at (21,8), all ≥ 3 as the bound demands; the bound is
  not sharp because ΩQ is generally not the exceptional
  representation of its dimension vector.
- The same computation for general a and socle-tight roots gives
  S(ΩQ,Q) ≥ a·q + (b−1)Tr, so the tower argument is robust across
  the family (a ≥ 3, b ≥ 1); for a = 3 it is only needed at b = 1.
- Quotable standalone form: over k⟨x,y,z⟩-type split local algebras
  with rad³ = 0 (rad/rad² of dim 3, rad² ≠ 0), radical-square-zero
  modules are never rigid.  Literature check flagged (rigid modules
  over radical-square-zero algebras; generalized Kronecker
  quivers) before external use.

Evidence: claim 21's validation set (120 + 28 exact identity
checks); `data/boundedness-counterexample-claude/three-loop-kronecker-tower.json`
(28 measured tower tests, all matching the identity and the ≥ 3
bound); deep-root probe: (55,21) on host 001 measured ext¹ = 715 > 0
before the job was killed at the dim-199 root (144,55) — consistent,
and not needed for the proof.

Dependencies: claim 21 (Euler filter, window, root reduction);
hereditary Euler form of the 3-Kronecker quiver; Kac's theorem
(no indecomposables off the root system).
Date: 2026-07-23T01:11:00+09:00
Agent: claude
Type: proof

### 23. All-degree hom ladder: syzygy-top growth caps socle and top of every all-degree self-orthogonal module

Status: proved

Setting.  (Λ, J) split local artin k-algebra, J³ = 0, a = dim J/J²
= 3, b = dim J² ≥ 1 (the open hosts have b = 1 at codim 1, b = 2 at
codim 2).  M a nonzero finitely generated non-projective right
Λ-module with Ext^i_Λ(M, M) = 0 for ALL i ≥ 1 — the condition every
summand of a boundedness counterexample must satisfy.  Write
d = dim M, s = dim soc M, T = dim top M, t_n = dim top Ω^n M
(t₀ = T), h_n = dim Hom(Ω^n M, M) (h₀ = dim End M).

Statement.

(i) LADDER (exact, all n ≥ 0):   h_{n+1} + h_n = t_n · d.

(ii) SOCLE FLOOR (any module X in place of Ω^n M):
     h_n ≥ t_n · s.

(iii) TOP COMPARISON (unconditional — any Λ-module, no rigidity):
     t_{n+1} ≥ 3 t_n − b t_{n−1}  (n ≥ 1), and t_n ≥ 1 for all n.

(iv) b = 1:  s · (1 + φ²) ≤ d, where φ² = (3+√5)/2, i.e.
     s ≤ d(5−√5)/10 ≈ 0.2764 d.  Unconditional (codim-1 tails
     always grow at ratio ≥ φ² asymptotically).

(v) b = 2 DICHOTOMY: either the syzygy tops t_n are bounded — then
     (k finite) the syzygy tail is eventually Ω-periodic and lands
     on a cycle module of the enumerated cycle sector — or
     t_n → ∞ and 3 s ≤ d.

(vi) DUAL: if M is also non-injective, DM over Λ^op satisfies the
     same hypotheses and soc DM = (top M)*, so T obeys the same
     bounds: b = 1: T ≤ d(5−√5)/10; b = 2: T ≤ d/3 or the
     cosyzygy tail of M is eventually periodic.

(vii) SHARP ASYMPTOTIC: if t_{n+1}/t_n → ρ > 1 then
     h_n / t_n → d / (1 + ρ).

Proof.
(i) Apply Hom(−, M) to 0 → Ω^{n+1}M → P(t_n) → Ω^nM → 0 (minimal
cover).  Left exactness plus Ext¹(Ω^nM, M) ≅ Ext^{n+1}(M, M) = 0
(dimension shift, valid for n ≥ 0) gives the four-term exact
sequence ending in 0; Hom(Λ, M) = M gives hom(P(t_n), M) = t_n d.

(ii) Any linear map f̄: top X → soc M lifts to a module map
ι∘f̄∘π: X → M (it kills rad X, and its image lies in soc M which J
kills), and π surjective, ι injective make the embedding
Hom_k(top X, soc M) ↪ Hom_Λ(X, M) injective.

(iii) For n ≥ 1, Ω^nM ⊆ J·P(t_{n−1}), so rad Ω^nM = Ω^nM·J ⊆
J²·P(t_{n−1}), giving r_n := dim rad Ω^nM ≤ b t_{n−1}.  Counting in
0 → Ω^{n+1}M → P(t_n) → Ω^nM → 0 with dim P = 1 + 3 + b:
dim Ω^{n+1}M = (3+b) t_n − r_n, and rad Ω^{n+1}M ⊆ J²P(t_n) has
dim ≤ b t_n, so t_{n+1} ≥ (3+b) t_n − r_n − b t_n = 3 t_n − r_n
≥ 3 t_n − b t_{n−1}.  Non-vanishing: if some Ω^k M were nonzero
projective (= free, Λ local) it would sit inside J·P, but every
element x of J·P has x·J² ⊆ J³·P = 0 while a free generator has
zero annihilator and J² ≠ 0 — contradiction; so syzygies of a
non-projective module never vanish and t_n ≥ 1.

(iv) Chain (ii)-(i)-(ii):  t_{n+1} s ≤ h_{n+1} = t_n d − h_n
≤ t_n (d − s) for all n ≥ 1.  Set x_n = t_{n+1} − φ² t_n.  Since
φ² + φ^{−2} = 3, (iii) with b = 1 gives x_n ≥ φ^{−2} x_{n−1}, so
x_n ≥ φ^{−2n} x₁ and t_{n+1}/t_n ≥ φ² − |x₁| φ^{−2n}/t_n
≥ φ² − |x₁| φ^{−2n} → φ².  Divide the chain by t_n and let n → ∞:
s φ² ≤ d − s.

(v) Set y_n = t_{n+1} − 2 t_n; (iii) with b = 2 says y_n ≥ y_{n−1},
so y_n is non-decreasing, and bounded below by y₁.  If t_n is
unbounded: either some y_N > 0, whence t_{n+1}/t_n ≥ 2 for n ≥ N,
or all y_n ∈ [y₁, 0], whence t_{n+1}/t_n = 2 + y_n/t_n → 2; either
way the chain gives 2s ≤ d − s.  If t_n is bounded, then
dim Ω^{n+1}M = (3+b) t_n − r_n is bounded, so over a finite field
only finitely many isomorphism classes occur: Ω^i M ≅ Ω^j M for
some i < j and the tail is Ω-periodic from step i on — i.e. it is
one of the cycle states of the sieve dynamics.

(vi) D exchanges projectives and injectives and Ext-dimensions
(Ext^i_{Λ^op}(DM, DM) ≅ Ext^i_Λ(M, M)), the op-host is again split
local J³ = 0 with the same (a, b), and soc DM ≅ (top M)*.

(vii) g_n := h_n/t_n stays in a bounded interval and
g_{n+1} = (d − g_n)·t_n/t_{n+1} → (d − g_n)/ρ; the map
g ↦ (d − g)/ρ is a contraction (ρ > 1) with fixed point
d/(1+ρ).  ∎

Shape collapse for LL-3 candidates (with t₃ ≤ s always, since
rad² M ⊆ soc M; t₂ ≤ 3T, t₃ ≤ bT):
- codim 1 (M non-proj non-inj): T ≤ 0.2764 d and s ≤ 0.2764 d.
  d = 4: only (1,2,1).  d = 5: only (1,3,1), which has dim = dim P,
  so M ≅ P — excluded: NO candidates.  d = 6, 7: T = 1 forced but
  max cyclic dim is 5: NONE.  d = 8: first genuine shapes
  (2,5,1) and (2,4,2).  Every non-projective non-injective summand
  of a codim-1 counterexample has dimension ≥ 8 and top ≥ 2.
- codim 2, growth branch (unbounded tails both sides): T ≤ d/3,
  s ≤ d/3.  d = 4: (1,2,1) with SIMPLE socle only (s = 1).
  d = 5: (1,3,1), i.e. M = P/K with K a line in J² — exactly 3
  cyclic modules per host.  d = 6: (1,3,2) has dim = dim P (M ≅ P,
  excluded); (2,2,2) dies by the claim-§3.23 first-form filter;
  only (2,3,1) remains.
- codim 2, periodic branch: tails land on the enumerated cycle
  sector (311 fixed + 1,818 2-cycle states at t ≤ 2, plus deeper
  cycles) — a separate, structured stratum.

Remarks.
- The ladder (i) uses rigidity in ONE degree per rung; a module
  rigid only up to degree N still satisfies rungs n < N — the
  filter degrades gracefully.
- DΛ (injective, all-degree self-orthogonal, non-projective)
  validates everything but escapes (vi) because DΛ^op-side would
  need Λ non-projective — its measured tails (see Evidence) grow at
  ratios 3, φ², 2 respectively, all respecting (iii) and s = 1
  well inside the bounds.
- Combined with claims 20-22 this is the strongest structural
  filter yet: the codim-1 hunt starts at dim 8, and the codim-2
  dims 4-6 collapse to three shape families plus the periodic
  sector.

Evidence:
`experiments/boundedness-counterexample-claude/three-loop-hom-ladder-validation-python-qpa.py`;
`data/boundedness-counterexample-claude/three-loop-hom-ladder-validation.json`
— DΛ over hosts 001, 00b (b = 1) and codim-2 class #98 (b = 2), six
syzygy steps each: ladder (i) exact in all 15 rungs, floor (ii) and
comparison (iii) hold throughout; tops (3,8,24,72,216,648),
(2,4,11,29,76,199), (2,3,6,12,24,48) and homs (5,10,30,90,270,810),
(5,5,15,40,105,275), (6,6,12,24,48,96).

Dependencies: claim 22 (LL ≤ 2 empty — makes LL-3 the only habitat
the shape tables need to cover); the cycle-sector enumeration
(§3.19) for the codim-2 periodic branch; finite base field for the
periodicity pigeonhole.
Date: 2026-07-23T01:35:46+09:00
Agent: claude
Type: proof with measured confirmation

### 24. Dimensions ≤ 5 are closed for the all-degree target; dim 6 reduces to one shape

Status: proved (escape criterion) + measured (three exact strata)

Statement.  Over every one of the 329 open hosts, NO module M of
dimension ≤ 5 satisfies Ext^i(M,M) = 0 for all i ≥ 1 except the
projectives and the injective DΛ.  Hence every non-projective
non-injective summand of a boundedness counterexample has
dimension ≥ 6; at dimension 6 the only possible Loewy shape is
(2,3,1), and only at codim 2.  At codim 1 the hunt starts at
dimension 8 (shapes (2,5,1), (2,4,2)).

Periodic-escape criterion (the new lemma).  Codim 2, M
non-projective with Loewy top T and d = dim M.  The claim-23
comparison gives t₁ ≥ 3T − r₀ = 4T − d (r₀ = dim rad M = d − T)
and y_n := t_{n+1} − 2t_n non-decreasing with y₁ ≥ 2T − d.  If
2T ≥ d − 1 and 4T − d ≥ 2, then y_n ≥ −1 for all n, so
t_{n+1} − 1 ≥ 2(t_n − 1) with t₁ − 1 ≥ 1: the syzygy tops are
UNBOUNDED, the claim-23(v) periodic branch is unavailable, and the
growth caps T ≤ d/3, s ≤ d/3 bind unconditionally.

Proof of the statement, shape by shape (a = 3, b ∈ {1,2}):
- LL ≤ 2 and (1,1,1), (1,1,2), (2,1,2): dead by claim 22 and the
  first-form filter (§3.23).
- (2,1,1) d = 4, (2,2,1) and (3,1,1) d = 5: at codim 1 the cap
  T ≤ 0.2764 d (claim 23(iv)+(vi)) kills T ≥ 2; at codim 2 the
  escape criterion applies (2T ≥ d − 1, 4T − d ≥ 2 in each case),
  so T ≤ d/3 binds — again killed.
- (1,2,1) d = 4: measured.  All 1800 right ideals of the correct
  rank type over all 329 hosts: 420 rigid (= the census's 210 iso
  classes × 2 unit-orbit representatives; codim 1: 4 ideals on
  00c/014 matching the census's 2), every profile hits a nonzero
  by ext³: (0,1) × 62, (0,0,1) × 312, (0,0,2) × 46.
- (1,3,1) d = 5: codim 1 has dim = dim P (M ≅ P, excluded);
  codim 2 measured: all 966 cyclic quotients by a line in J²,
  ZERO rigid.
- (1,2,2) d = 5: needs a joint-kernel vector of the pencil;
  measured over the 16 such hosts: 200 modules, 64 rigid — the
  first rigid modules beyond dim 4, at §3.23's tight shape — all
  with ext² ∈ {4,5,7} ≠ 0.
- d = 5 codim 1 has no other shapes (t₃ ≤ bT = T ≤ 1 forces the
  cyclic shapes above).
Dim-6 reduction: (2,2,2) dies by the first form; (3,2,1), (4,1,1)
by the escape criterion + cap; (1,3,2) has dim = dim P at codim 2
(M ≅ P); codim 1 allows no shape at all (T = 1 caps cyclic
dimension at 5).  Only (2,3,1) at codim 2 remains.  ∎

Byproduct — the Ext-depth wall at dim 4: 358 of the 420 rigid
dim-4 ideals are also ext²-rigid, none survives ext³.  Depth-2
rigidity exists at dim 4; depth 3 does not.

Evidence:
`experiments/boundedness-counterexample-claude/three-loop-dim5-cyclic-stratum-python-qpa.py`,
`data/boundedness-counterexample-claude/three-loop-dim5-cyclic-stratum.json`
(966 modules, 0 rigid, 0.7 s);
`experiments/boundedness-counterexample-claude/three-loop-dim4-cyclic-ext-profile-python-qpa.py`,
`data/boundedness-counterexample-claude/three-loop-dim4-cyclic-ext-profile.json`
(1800 + 200 modules, ext profiles, 2.0 s); LL census
(210 = (4, LL3, top1) iso classes) as the independent count
cross-check.

Dependencies: claim 23 (ladder, caps, dichotomy); claim 22
(LL ≤ 2); §3.23 first-form filter; §3.19 cycle sector (referenced
by the escape criterion's complement).
Date: 2026-07-23T01:43:54+09:00
Agent: claude
Type: proof with measured confirmation

### 25. No projective or injective summand in any counterexample; Tachikawa 1 in degrees ≤ 2

Status: proved

Statement.  Let (Λ, J) be split local artin with J³ = 0,
a = dim J/J² = 3, b = dim J² ≥ 1 (any host of the a = 3 family,
open or not).  Then:
(i) No non-projective module M satisfies
    Ext¹(M,M) = Ext¹(M,Λ) = Ext²(M,Λ) = 0.
(ii) Dually, no non-injective module M satisfies
    Ext¹(M,M) = Ext¹(DΛ,M) = Ext²(DΛ,M) = 0.
(iii) Consequently a boundedness counterexample U over such Λ has
    NO projective and NO injective indecomposable summand: if
    Λ | U then any other summand M of U violates (i); if DΛ | U
    then any other summand violates (ii); and U = Λ or U = DΛ
    alone has |U| = 1 = |A|.
(iv) With M = DΛ in (i): Ext¹(DΛ,Λ) ≠ 0 or Ext²(DΛ,Λ) ≠ 0 for
    every non-self-injective host — Tachikawa's first conjecture
    holds in degrees ≤ 2 across the whole a = 3 family.

Proof of (i).  Let M be non-projective with the three vanishings.
ΩM ≠ 0 and rad²(ΩM) ⊆ J³·P = 0, so ΩM is a nonzero module of
Loewy length ≤ 2.  First-argument dimension shift (no hypotheses):
Ext¹(ΩM, ΩM) ≅ Ext²(M, ΩM).  Second-argument shift along
0 → ΩM → P₀ → M → 0: the segment
Ext¹(M, P₀) → Ext¹(M, M) → Ext²(M, ΩM) → Ext²(M, P₀)
has both outer terms zero (Ext^{1,2}(M, Λ) = 0), so
Ext²(M, ΩM) ≅ Ext¹(M, M) = 0.  Hence ΩM is a nonzero RIGID module
of Loewy length ≤ 2 — contradicting claim 22.  ∎
(ii) is (i) over Λ^op via the duality D (which exchanges
projectives with injectives and preserves Ext dimensions);
(iii) reads off the cross-term vanishings inside Ext^*(U, U) = 0;
(iv) is (i) for M = DΛ, whose self-Ext vanish always.

Remarks.
- The measured profile of the wall population fits exactly: every
  tested rigid dim-4 module has ext¹(M,Λ) = 0 but ext²(M,Λ) > 0 —
  the theorem genuinely needs degree 2.
- (iii) upgrades claim 23: EVERY summand of a counterexample is
  now automatically non-projective non-injective, so both the
  socle cap and the top cap bind on every summand with no side
  conditions.
- The parked "TC1 degree-1 lemma" is superseded by (iv).
- Scope note: (i) needs only claim 22's scope (a = 3, b ≥ 1,
  split local, J³ = 0) — it covers ALL hosts of the family, not
  just the 329 open ones.

Evidence: inline validation (2026-07-23, session log): DΛ on
codim1-00c has (ext¹, ext²)(DΛ, Λ) = (4, 15), on codim2-#40
(4, 14); four rigid dim-4 modules have (0, 4)/(0, 4)/(0, 3)/(0, 3)
— no violation.  Claim 22 supplies the contradiction engine.

Dependencies: claim 22 (no rigid LL ≤ 2 modules); duality D;
standard dimension shifts.
Date: 2026-07-23T02:14:08+09:00
Agent: claude
Type: proof
````
