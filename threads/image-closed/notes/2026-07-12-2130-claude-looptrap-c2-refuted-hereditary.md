Date: 2026-07-12 21:30 JST
Agent: claude
Type: counterexample

# The loop-trap algebras: Conjecture C2 refuted; the hereditary classification

Two results on the classification of algebras with distributive L_I
(frontier F1b). First, Conjecture C2 ("every connected algebra with
L_I distributive and not Boolean is local uniserial") is FALSE: the
loop-trap algebra Λ₂ below is a 4-dimensional connected string algebra
with two simples whose L_I is distributive with 20 elements. Second, the
conjecture's spirit survives in the hereditary world: for connected
hereditary algebras, distributive ⟺ Boolean ⟺ quiver A₁, A₂, or A₃ with
sink/source orientation (Theorem H).

## 1. The loop-trap family Λ_k

Λ_k = kQ/I, Q: u --a--> v with a loop ρ at v; I = (ρ^k, ρa), k ≥ 2.
This is a string algebra (special biserial, monomial: at v the only
composition ρa is killed, ρ² handled by the nilpotency bound). Strings:
trivials, a, ρ^j (j < k), a⁻¹ρ^j (1 ≤ j < k). So ind Λ_k has 2k + 1
elements:

- S_u, S_v;
- M_a = P_u (dims (1,1), ρ = 0);
- M_{ρ^j} = uniserial v-module of length j+1, j = 1..k−1;
  M_{ρ^{k−1}} = P_v;
- N_j (dims (1, j+1)): v-chain e₀ → … → e_j under ρ, with a·y = e_j
  hitting the socle (forced by ρa = 0), j = 1..k−1.

Projectives: P_u = M_a (since ρa = 0), P_v = M_{ρ^{k−1}}. Injectives:
I_u = S_u (a acts injectively on every u-space in the string list, so no
other indecomposable has S_u in its socle); I_v = N_{k−1}, since over
Λ_k^op the relation a°ρ° = 0 leaves the paths e_v, ρ°, …, (ρ°)^{k−1}, a°
and D(P_v^op) has dimension vector (1, k) with the string shape of
N_{k−1}.

## 2. Theorem LT: L_I(Λ₂) is distributive — C2 is refuted

For k = 2, write M_ρ = M_{ρ¹}, N = N₁. The only npi indecomposable is
S_v (the other four are P_u, P_v, I_u, I_v). Its cones:

- G(S_v) = {S_v, M_ρ, N}: S_v is the top of M_ρ, and N ↠ S_v via e₀*
  (the constraint φ(e₁) = φ(ρe₀) = 0 is compatible since a·y = e₁ also
  maps to 0). M_a and S_u have top S_u, so they do not generate S_v.
- C(S_v) = {S_v, M_a, M_ρ, N}: S_v is the socle of all of M_a, M_ρ, N.

So G(S_v) ⊆ C(S_v), and S_v is gen-prime (simple top). By Theorem F1,
L_I(Λ₂) is DISTRIBUTIVE. The dominance order ⪯ (x ⪯ y iff x ∈ icl(y))
is: S_v < M_ρ, S_v < N, with S_u, M_a isolated (icl(M_a) = Gen M_a ∩
Cogen M_a = {M_a, S_u} ∩ {M_a, S_v} = {M_a}; S_u ∈ Gen N but S_u ∉
Cogen N since a·y ≠ 0 blocks any embedding). Hence L_I(Λ₂) = downsets of
a V-shaped 3-poset plus two isolated points: |L_I| = 5 · 2² = 20.

Census-certified (case `looptrap_r2`, all checks C0–C10 pass, count 20,
direct distributivity check true). Λ₂ is connected, not local (two
simples), not Nakayama (vertex v has two in-arrows), and L_I(Λ₂) is
distributive and not Boolean. **Conjecture C2 (frontier F1b) is
refuted.** Note also that ⪯ is not a chain: distributive L_I does not
force chain-like dominance.

## 3. Theorem LT3: Λ₃ shows the primeness clause is indispensable

For k = 3 the npi indecomposables are S_v, M_ρ¹, N₁, and — census case
`looptrap_r3`, matching the hand computation below — ALL THREE have
nested cones (G ⊆ C):

- G(S_v) = {S_v, M_ρ¹, M_ρ², N₁, N₂} ⊆ C(S_v) = G(S_v) ∪ {M_a};
- G(M_ρ¹) = {M_ρ¹, M_ρ², N₂} ⊆ C(M_ρ¹) = {M_ρ¹, M_ρ², N₁, N₂};
- G(N₁) = {N₁} ⊆ C(N₁) = {N₁, N₂}.

Yet L_I(Λ₃) is NOT distributive (|L_I| = 40 < the 56 downsets the ⪯
order would give; direct check false). The failure is exactly a
gen-primeness failure at N₁: top N₁ = S_u ⊕ S_v is covered jointly by
the non-generators M_a (whose hom image contains y) and P_v = M_ρ²
(map w ↦ e₀ is a valid hom since ρ²e₀ = 0 in N₁; its image covers the
S_v-part of the top). So N₁ ∈ Gen({M_a, P_v}) with no single generator,
¬gen-prime, and since C(N₁) ⊄ G(N₁) (N₂ ∈ C∖G), Theorem F1's second
disjunct also fails. Consequence: **the "nested cones" condition alone
does not characterize distributivity — Λ₃ has all cones nested and is
not distributive.** The primeness clause of Theorem F1 is essential.

## 4. Structure lemmas for the distributive class

**Lemma S (loop-trap principle).** Suppose L_I(A) is distributive and
the simple S is npi with G(S) ⊆ C(S) ("type g"). Then every arrow of the
quiver of A starting at the vertex of S is a loop; moreover S ⊆
soc P(S), and a loop exists at that vertex (S is not projective).
Proof. If Ext¹(S, T) ≠ 0 with T ≁ S, a non-split extension E of S by T
is indecomposable of length 2 with top S and socle T; then E ∈ G(S) ⊆
C(S) forces S ⊆ soc E = T, absurd. Arrows from the vertex of S
correspond to such Ext-groups. P(S) ∈ G(S) gives S ⊆ soc P(S); S
non-projective gives rad P(S) ≠ 0, i.e. some arrow leaves the vertex. ∎
(Dually for type c: only loops enter the vertex.) Λ_k realizes exactly
this configuration at S_v — hence "loop-trap".

**Lemma M (peaks).** If L_I(A) is distributive, every ⪯-maximal
indecomposable is projective or injective; equivalently, every npi X is
strictly dominated (X ∈ icl(y) for some y ≇ X).
Proof. Let X be npi with the F1 disjunct "gen-prime and G ⊆ C". Since X
is non-projective, ind A ∖ [X] generates X (projective cover), so
gen-primeness yields y ≇ X with X ∈ Gen y; then y ∈ G(X) ⊆ C(X) gives
X ∈ icl(y). The other disjunct is dual, via the injective envelope. ∎

## 5. Theorem H: the hereditary classification

**Transfer Lemma.** Let A = kQ be hereditary (Q finite acyclic) and
V′ ⊆ Q₀ any vertex subset, Q′ the full subquiver. Modules supported on
V′ are exactly the kQ′-modules; for such modules, Hom, Gen- and
Cogen-membership are the same over kQ′ and over A, and a V′-supported
module that is projective (injective) over A is projective (injective)
over kQ′ (its support, the A-reachable resp. A-coreachable set of a
vertex, lies in V′, so the A-projective equals the Q′-projective).
Consequently every violation of the Theorem F1 condition over kQ′ — an
npi X with a crossing, or with a primeness failure witnessed by
V′-supported families — is a violation over A, and L_I(kQ′)
non-distributive ⟹ L_I(A) non-distributive. ∎

**Theorem H.** Let A = kQ be connected hereditary and representation-
finite. Then L_I(A) is distributive ⟺ L_I(A) is Boolean ⟺ Q is A₁, A₂,
or A₃ with sink or source orientation.
Proof. (⇐) These are exactly the connected hereditary cases where every
indecomposable is projective or injective (Theorem B; #roots ≤ 2n forces
n ≤ 3, and linear A₃ has the non-proj-non-inj S₂).
(⇒) Suppose Q has ≥ 3 vertices (A₁, A₂ are Boolean). If the underlying
tree contains a 2-path with linear orientation (u → v → w) as a full
subquiver — full because Dynkin trees have no triangles — then the
equioriented-A₃ violation (E1) transfers, so L_I is not distributive.
Otherwise every vertex is a sink or a source (bipartite orientation).
With exactly 3 vertices, Q is zigzag A₃: Boolean. With ≥ 4 vertices, the
tree either contains a path on 4 vertices — whose full subquiver is a
bipartite (zigzag) A₄, and both zigzag A₄ orientations are certified
non-distributive (census: the npi M[1,4]-type module has G = C = {itself}
and fails both primeness conditions; the two orientations are opposite,
and L_I(A) ≅ L_I(A^op)) — or it is the star K₁,₃ = D₄ with subspace or
factor orientation. The subspace orientation is certified
non-distributive (census `d4_subspace`: crossing at X₀₁ with H ∈ G∖C and
I_c ∈ C∖G, matching the hand computation; |L_I| = 2816), and the factor
orientation is its opposite. Larger stars K₁,m, m ≥ 4, are not
representation-finite. In all cases the violation transfers to A. ∎

**Remark (rep-infinite).** The Kronecker algebra also fails: for a
regular indecomposable R of dimension (1,1), the projective cover P₁ is
a single indecomposable with P₁ ∈ G(R) ∖ C(R) (Hom(regular, preprojective)
= 0) and the injective envelope I of R satisfies I ∈ C(R) ∖ G(R) — a
crossing. Via the Transfer Lemma this kills every quiver with a multiple
arrow. A full rep-infinite classification is expected to be "never
distributive" but is not pursued here.

## 6. State of the classification problem (new frontier F1b′)

Known members of the connected distributive class: the Boolean class
(every indec proj or inj; = {A₁, A₂, A₃ zigzag} among hereditary), local
uniserials k[x]/xᵏ (chains), and now the loop-trap Λ₂ (V-shaped
dominance). Known constraints: Theorem F1; Lemma S (npi simples are
loop-trapped); Lemma M (peaks are proj/inj); Theorem H (hereditary =
Boolean only); Λ₃ (nestedness alone insufficient — sharp already inside
the loop-trap family). Open: the full classification; natural next
probes are loop-traps with several sockets (u₁, u₂ → v), longer socles,
and two-sided traps.

## Proposed ledger changes

- Add: THEOREM LT (Λ₂ refutes Conjecture C2) — proved/agent +
  verified-computationally; counterexample artifacts: this note, census
  case `looptrap_r2` in `data/image-closed/li_small_census.json`,
  re-verification via `experiments/image-closed/li_small_census.py`.
- Mark frontier F1b (Conjecture C2) REFUTED; replace by F1b′
  (classification with the constraints of §6).
- Add: THEOREM LT3 (all-nested non-distributive witness; primeness
  clause indispensable) — proved/agent + census.
- Add: Lemma S, Lemma M (structure of the distributive class) —
  proved/agent.
- Add: Transfer Lemma + THEOREM H (hereditary classification:
  distributive ⟺ Boolean ⟺ A₁/A₂/A₃-zigzag) — proved/agent, with census
  certificates for the A₄-zigzag and D₄ steps; Kronecker remark.
- Census row: v3 scope now 19 cases (added looptrap_r2/r3, d4_subspace)
  with new relation-check C0; new counts 20, 40, 2816.
