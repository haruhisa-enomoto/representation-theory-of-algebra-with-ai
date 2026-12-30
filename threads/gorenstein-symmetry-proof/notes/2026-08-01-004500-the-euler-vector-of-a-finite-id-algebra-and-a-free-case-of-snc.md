# The Euler vector of a finite-`id` algebra, and a free case of SNC

Date: 2026-08-01T00:37:38+09:00 (OS clock; the `004500` in this
file's name was an estimate written before the clock was read, and is
kept only as a stable identifier)
Thread: gorenstein-symmetry-proof, stratum P-59
Status: proved/agent, self-contained

This takes the route the METHOD CONSTRAINT names as untried: push
everything through the FINITE projective resolution of `DA := D(_AA)`
as a right module, `pd(DA_A) = id(_AA) = n`. It does use
`id(_AA) < ∞` essentially, as claim 65(e) demands.

`A` is a basic artin algebra with `id(_AA) = n < ∞`; simples are
indexed `1..r`; `S_i` are the simple LEFT modules, `dim G ∈ N^r` is the
dimension vector of a left module `G` (over a field with all
`End(S_i) = k`; otherwise weight the counts below by `dim_k End(S_i)`).

## 1. The Euler form is defined, and is a fixed integer vector

**Lemma P59-1.** For a f.g. left module `G` put

```text
⟨G⟩ := Σ_{j≥0} (-1)^j dim_k Ext^j_A(G, {}_AA) .
```

The sum is finite (`Ext^{>n}(−,A) = 0`), and `⟨−⟩` is additive on short
exact sequences because the long exact sequence of `Ext^*(−,A)`
terminates. Hence `⟨−⟩` factors through `K_0(mod A) = Z^r`: there is a
fixed vector `c = (c_1,…,c_r) ∈ Z^r`, `c_i = ⟨S_i⟩`, with

```text
⟨G⟩ = ⟨c, dim G⟩   for every f.g. left module G.
```

Call `c` the **Euler vector** of `A`.

**Lemma P59-2 (three ways to compute `c`).** Let
`0 → {}_AA → I^0 → ⋯ → I^n → 0` be the minimal injective coresolution
of the left regular module, `Q_• → DA_A` the corresponding minimal
projective resolution of the right module `DA` (so `I^j = D(Q_j)`), and
let `m_{ji}` be the multiplicity of `e_iA` in `Q_j`, equivalently of
`I(S_i)` in `I^j`. Let `C` be the Cartan matrix, `C_{ij} = dim e_iAe_j`,
and `u = (1,…,1)`. Then

```text
(1)  c_i = Σ_{j=0}^{n} (-1)^j m_{ji} ,
(2)  C^T c = C u ,
(3)  c = (C^T)^{-1} C u          when det C ≠ 0 .
```

*Proof.* (1) `Ext^j(S_i, A) = H^j Hom(S_i, I^•)` and the Euler
characteristic of a complex equals that of its cohomology, so
`c_i = Σ_j (-1)^j dim Hom(S_i, I^j) = Σ_j (-1)^j m_{ji}`, since
`Hom(S_i, I(S_l)) = δ_{il}k`.
(2) Compare dimension vectors of right modules in
`Σ_j (-1)^j [Q_j] = [DA]`. The right module `e_lA` has dimension-vector
entry `C_{li}` at vertex `i`, and `dim (DA)e_i = dim e_iA = (Cu)_i`. ∎

Note (2) says `c` is a Cartan-matrix object; it is the same kind of
datum the sibling `cartan-determinant-counterexample` experiments
manipulate. If `C` is symmetric and invertible then `c = u`.

## 2. What the Euler vector says about the kernel

**Theorem P59-3.** Let `id(_AA) = n < ∞`.

1. If `G` is a semi-Gorenstein-projective left module then
   `dim_k Hom_A(G, A) = ⟨c, dim G⟩`. In particular the dimension of the
   dual of a semi-GP module is a LINEAR function of its dimension
   vector.
2. If `G` is a totally `A`-orthogonal left module
   (`Ext^{≥0}(G,A) = 0`) then `⟨c, dim G⟩ = 0`.
3. Hence if `⟨c, d⟩ ≠ 0` for every nonzero `d ∈ N^r` — for instance if
   every `c_i > 0` — then no nonzero totally `A`-orthogonal left module
   exists: **the Strong Nakayama Conjecture holds for left modules**,
   and every nonzero semi-GP left module has `Hom_A(G,A) ≠ 0`.

*Proof.* All three are Lemma P59-1 applied to a module whose higher
`Ext` into `A` vanishes. ∎

Part 3 is worth stating twice: SNC on the LEFT is exactly the thing
claim 64(d) gets for free on the RIGHT and cannot get on the left, and
claim 67 shows it is the whole residual gap on the Auslander stratum.
Here it is bought by a positivity condition on `r` integers computable
from the injective coresolution of `_AA`.

**Corollary P59-4 (new sufficient condition for GSC).** Let `A` be an
artin algebra with

```text
id(_AA) = n < ∞ ,
A Auslander-Gorenstein (grade Ext^i(M,A) ≥ i for all i ≥ 1) ,
⟨c, d⟩ ≠ 0 for every nonzero d ∈ N^r   (e.g. all c_i > 0) .
```

Then `A` is Iwanaga-Gorenstein with `id(A_A) ≤ n`.

*Proof.* Theorem P59-3(3) gives SNC on the left; claim 67(c) turns SNC
on the left into `id(A_A) ≤ n` on the Auslander stratum. ∎

Both hypotheses beyond `id(_AA) < ∞` are FINITE checks: the Auslander
condition is finite here (claim 67(a): `I^k = 0` for `k > n`), and `c`
is `r` integers.

**Corollary P59-5 (`c = u`, a concrete criterion).** By Lemma
P59-2(2), `c = u` is a solution of `C^T c = C u` iff
`(C^T u)_i = (C u)_i` for every `i`, i.e. iff

```text
dim_k Ae_i = dim_k e_iA   for every vertex i,
```

and it is the unique solution when `det C ≠ 0`. Equivalently
`[D(_AA)] = [A_A]` in `K_0(proj-A)`. Under those two conditions:

- `dim_k Hom_A(G,A) = dim_k G` for every semi-Gorenstein-projective
  left module `G` — the dual preserves dimension on `⊥A`;
- SNC holds on the left, and with the Auslander condition, `A` is
  Iwanaga-Gorenstein with `id(A_A) ≤ n` (Corollary P59-4).

The hypothesis "left and right projectives at each vertex have equal
dimension" holds for weakly symmetric and symmetric algebras and is a
finite check for any presentation.

## 3. Consistency checks

- **Self-injective `A`.** `n = 0`, `I^0 = {}_AA = ⊕ D(e_{σ(i)}A)` for
  the Nakayama permutation `σ`, so each `I(S_i)` occurs exactly once
  and `c = u > 0`. Theorem P59-3(3) then says every nonzero left module
  has `Hom(G, {}_AA) ≠ 0`, true because `soc(_AA)` contains every
  simple. ✓
- **`A = k[x]/(x²)`.** `C = (2)`, symmetric and invertible, `c = 1 > 0`;
  and for the simple `G = k`, `dim Hom(k,A) = dim soc A = 1 = c·1`. ✓
- **Hereditary `A = kQ`, `Q : 1 → 2`.** `C = [[1,1],[0,1]]`, `u=(1,1)`,
  `Cu = (2,1)`, `c = (C^T)^{-1}(2,1) = (2,-1)`. So `c` is NOT positive
  in general, and positivity is a genuine hypothesis, not a theorem.
  SNC still holds here for other reasons — the criterion is sufficient,
  never necessary.
- **Symmetric invertible Cartan matrix.** `c = u > 0` by Lemma
  P59-2(2), so Corollary P59-4 applies to every Auslander-Gorenstein
  algebra with `id(_AA) < ∞` and symmetric invertible `C`.

## 3b. Free numerical constraints on `⊥A`

These need no positivity hypothesis at all.

**Corollary P59-6 (half-space).** For every semi-Gorenstein-projective
left module `G`, `⟨c, dim G⟩ = dim_k Hom_A(G,A) ≥ 0`. So the dimension
vectors of `⊥A` all lie in the half-space `⟨c, −⟩ ≥ 0`, and any
`d ∈ N^r` with `⟨c, d⟩ < 0` is NOT the dimension vector of a
semi-Gorenstein-projective module. Totally `A`-orthogonal modules lie
on the hyperplane `⟨c, −⟩ = 0`.

Example: for `LA` (loop `x` at 1, `a : 1→2`, `I = (x²)+J³`) the run
gives `c = (-2,3)`, so every semi-GP left module satisfies
`3 d_2 ≥ 2 d_1`. This is a genuine restriction, not a tautology.

**Corollary P59-7 (syzygy recursion).** `⊥A` is closed under `Ω`, so
the constraint applies to every syzygy. Writing `a_i = dim_k e_iA`,
`t = dim top(G)` and `g_m = ⟨c, dim Ω^m G⟩`,

```text
dim Ω G = C t − dim G ,      hence      g_{m+1} = ⟨a, top Ω^m G⟩ − g_m ,
```

using `C^T c = C u` and `(Cu)_i = dim e_iA`. Every `g_m ≥ 0`, so the
alternating recursion bounds the tops of the whole syzygy chain of a
semi-GP module. For a totally `A`-orthogonal `G` this starts at
`g_0 = 0` and gives `g_1 = ⟨a, top G⟩ = dim P^*`, which matches
`(ΩG)^* ≅ P^*` directly — the recursion is consistent and not vacuous.

**Lemma P59-8 (the kernel's dual).** For `G` semi-GP with
`K = ker φ_G`, `K^* ≅ Ext^1_A(G/K, A)`. Proof: `G^* → K^*` is zero by
definition of `K`, so the long exact sequence of
`0 → K → G → G/K → 0` reads `0 → (G/K)^* → G^* → 0 → K^* →
Ext^1(G/K,A) → Ext^1(G,A) = 0`. In particular `K = 0` iff
`Ext^1(G/K,A) = 0` is NOT what this gives — only `K^* = 0` iff
`Ext^1(G/K,A) = 0`, and `K^* = 0` is strictly weaker than `K = 0`.
Recorded because it is the exact place where the degree-`0` information
this stratum controls stops short of the kernel.

**Lemma P59-9 (when the `℧`-step survives without torsionlessness).**
Let `G` be semi-Gorenstein-projective, `K = ker φ_G`, and
`G → R` the minimal left `add(A)`-approximation, so `ker(G → R) = K`
and `0 → G/K → R → ℧G → 0` is exact. Then

```text
Ext^1(℧G, A) = 0                       (always) ,
Ext^2(℧G, A) ≅ Ext^1(G/K, A) ≅ K^* ,
Ext^{i}(℧G, A) ≅ Ext^{i-2}(K, A)       for i ≥ 3 .
```

Hence `℧G` is semi-Gorenstein-projective **iff `K` is totally
`A`-orthogonal**, and in particular whenever `G` is torsionless
(`K = 0`). Proof: the long exact sequence of `0 → G/K → R → ℧G → 0`
with `Ext^{≥1}(R,A) = 0`, plus `R^* ↠ (G/K)^* ≅ G^*` (approximation)
for degree `1`, plus Lemma P59-8 and the long exact sequence of
`0 → K → G → G/K → 0` for the rest.

This is the lemma that corrects Lemma P57-2: "the `℧`-orbit of a
semi-GP module stays semi-GP" is true only for torsionless `G`, which
is exactly the hypothesis claim 61(a) carries.

**Corollary P59-10.** If SNC holds on the left — e.g. if `⟨c,d⟩ ≠ 0`
for all nonzero `d ∈ N^r`, by Theorem P59-3(3) — then for a semi-GP
left module `G`:

```text
℧G is semi-Gorenstein-projective  ⟺  G is torsionless.
```

So under the positivity hypothesis the kernel of claim 66 becomes:
does the `℧`-step preserve `⊥A`? One step of the tower, not the whole
tower.

## 4. Honest limits

- The Euler vector controls `Hom_A(G,A) ≠ 0`, i.e. degree `0`. It says
  nothing about TORSIONLESSNESS, which is the actual kernel (claim 66's
  readable form). `Hom(G,A) ≠ 0` is strictly weaker than `ker φ_G = 0`:
  `Λ(q)` has semi-GP modules with nonzero dual that are still not
  torsionless. So this stratum does not close GSC and is not a fourth
  formal trap either — it proves a strictly weaker statement, by a
  method that visibly uses `id(_AA) < ∞`.
- Corollary P59-4 needs the Auslander condition, which is not implied
  by `id(_AA) < ∞`. Its reach is therefore unknown until the two
  hypotheses are measured on a real stratum. Measuring `c` is cheap and
  is the obvious next computation; measuring the Auslander condition is
  not.
- The route does answer the METHOD CONSTRAINT's demand — it is the
  first argument in this thread that consumes the finite projective
  resolution of `DA_A` rather than only its length.
