Date: 2026-07-13 01:00 JST
Agent: claude
Type: proof

# The transport theorem and the complete rad²-zero classification

This note answers the core of Question T affirmatively (cone transport
along the rad²-zero dictionary) and uses it to CLASSIFY the
radical-square-zero algebras with distributive L_I — closing the
rad²-zero case of frontier F1b′. With Nakayama (F1.2), hereditary
(Theorem H), and now rad²-zero (Theorem RD-C), three algebra classes are
fully classified.

Setting: A finite-dimensional with rad²A = 0, Γ its separated quiver
(sources Q₀, sinks Q₀′; an arrow i → j′ per arrow i → j of Q, loops
allowed in Q and giving v → v′), kΓ hereditary. By Lemma R2, M ↦ X_M =
(top M, rad M, δ) bijects non-simple indecomposables of A with
non-simple indecomposables of kΓ, and non-simple indecomposables satisfy
(i) rad = soc = sum of arrow images and (ii) no top vector is killed by
all arrows.

## 1. Theorem T (transport)

For A-modules M, N in add(non-simple indecomposables):

(1) The map Φ: Hom_A(M, N) → Hom_Γ(X_M, X_N), φ ↦ (φ̄ on tops, φ|_rad),
is well defined and SURJECTIVE, with kernel the "radical homs"
{φ : φ(rad M) = 0, im φ ⊆ rad N} ≅ Hom_k-semisimple(top M, rad N).
(2) φ is epi ⟺ Φ(φ) is epi. (3) φ is mono ⟺ Φ(φ) is mono.
Consequently, for non-simple indecomposables M, N:
N ∈ Gen_A(M) ⟺ X_N ∈ Gen_Γ(X_M), and N ∈ Cogen_A(M) ⟺ X_N ∈ Cogen_Γ(X_M).

Proof. Well-defined: φ(rad M) = φ(rad A·M) = rad A·φ(M) ⊆ rad N, and
arrow-equivariance descends. Surjective: given a Γ-map (f, g), pick a
vector-space splitting M = T̃ ⊕ rad M and set φ(t̃ + r) = f̃(t̃) + g(r);
arrow-equivariance holds because arrows send T̃ into rad via δ and kill
rad (rad² = 0). Kernel: φ̄ = 0 and φ|_rad = 0 means φ factors
top M → rad N; any such semisimple-module map is A-linear since both
sides are killed by rad A.
(2) If φ is epi then φ̄ = f is epi, and g is epi because
rad N = rad A·N = rad A·φ(M) = φ(rad M). Conversely f epi gives
φ(M) + rad N = N, so φ is epi by Nakayama.
(3) If φ is mono then g = φ|_rad is mono; and f is mono: if f(t̄) = 0
then φ(t̃) ∈ rad(N) for a lift t̃, and by (ii) some arrow a has
a·t̃ ≠ 0, whence 0 ≠ φ(a·t̃) = a·φ(t̃) ∈ rad A·rad N = 0, absurd.
Conversely if (f, g) is mono and φ(t̃ + r) = 0, the top component gives
f(t̄) = 0, so t̃ = 0, then g(r) = 0 forces r = 0.
The Gen/Cogen statements follow by applying (2), (3) to M^k and using
surjectivity of Φ on sums. ∎

**Lemma T.1 (simples are inert).** For non-simple N: simple modules never
contribute to generating or cogenerating N (their traces lie in
rad N = soc N; maps to semisimples kill rad N = soc N ≠ 0), and dually on
the Γ-side (source-simples have zero Hom into non-simple indecomposables
by (ii); sink-simple traces lie in the Γ-radical, which is full at sinks
by (i)). Hence the cones G, C, and gen-/cogen-primeness of non-simple
indecomposables transport along the dictionary. Moreover projectives and
injectives match (X_{P_v} = P^Γ_v, X_{I_w} = I^Γ_{w′} by comparing
(top, rad, δ) data), so "npi" transports at non-simples, and by Theorem
LOC the copoint count μ = 1 transports at non-simple modules. ∎
(This proves the μ-transport observed for D₄ ↔ B₂ at the value 1; the
transport of the exact values ≥ 2 remains open, F2′.)

## 2. Theorem RD (reduction) and Theorem RD-C (classification)

**Theorem RD.** For rad²A = 0: L_I(A) is distributive ⟺
(a) every non-simple npi kΓ-representation satisfies the F1 condition
    (computed in mod kΓ), and
(b) every npi simple A-module S_v has nested support cones: with
    T_v(M), R_v(M) the top- and radical-multiplicity of S_v in a
    non-simple indecomposable M,
    {M : T_v(M) ≠ 0} ⊆ {M : R_v(M) ≠ 0} or the reverse inclusion.
Proof. Theorem F1 quantifies over npi indecomposables of A. At
non-simples, the F1 condition transports verbatim (Theorem T + Lemma
T.1). At an npi simple S_v, primeness is automatic and
G(S_v) ∖ {S_v} = {M : S_v ∈ top M} = {T_v ≠ 0},
C(S_v) ∖ {S_v} = {M : S_v ⊆ soc M} = {R_v ≠ 0} (soc = rad at
non-simples; other simples are never in these cones). ∎

**Theorem RD-C.** Let A = kQ/rad² be connected and non-semisimple. Then
L_I(A) is distributive ⟺
(a′) every connected component of the separated quiver Γ is A₁, A₂, or
     a zigzag A₃ (equivalently: every vertex of Q has at most 2
     in-arrows and at most 2 out-arrows; a vertex with two out-arrows
     sends them to vertices of in-degree 1; a vertex with two in-arrows
     receives them from vertices of out-degree 1; loops counted on both
     sides), and
(b) as in Theorem RD (an explicit finite check, since by (a′) the
    non-simple indecomposables are the arrow modules M_a, the
    two-in-one modules W (for an A₃-sink component), and the
    one-into-two modules (for an A₃-source component)).
Proof. Given (a′), kΓ has no npi indecomposables at all (Theorem B list:
A₁, A₂, A₃ zigzag are exactly the hereditary quivers where every
indecomposable is projective or injective), so (a) of Theorem RD is
vacuous. Conversely suppose some component of Γ has ≥ 4 vertices or a
multiple edge (linear A₃ components cannot occur: Γ is bipartite). If
the component is a tree, it contains a 4-vertex path (zigzag A₄, since
bipartite) or a K₁,₃ full subquiver, whose certified non-simple npi
violations (M[1,4]-, M[2,3]-, X-, H-type) transfer up by the hereditary
Transfer Lemma. A multiple edge gives a Kronecker full subquiver
(certified crossing at a regular). If the component contains a cycle,
take an induced (chordless) cycle: its full subquiver is an ALTERNATING
cycle (bipartite), and Lemma Ã below kills it. ∎

**Lemma Ã.** Let Γ′ be an alternating (bipartite) orientation of a cycle
Ã_{2m−1}, m ≥ 2. The all-ones representation R (dimension 1 at every
vertex, every arrow map the identity) is indecomposable (End(R) = k:
scalar compatibility propagates around the cycle), non-simple, and
neither projective nor injective; top R = ⊕(source simples) and
soc R = ⊕(sink simples), both with ≥ 2 distinct summands. The projective
family {P_i : i a source} generates R (the trace of P_i covers the
i-part of the top and its arrow images), yet no single indecomposable
generates from within the family (an epi P_i^k ↠ R would force top R to
be S_i-isotypic). Hence R is not gen-prime; dually with the injectives
{I_j : j a sink}, R is not cogen-prime. So F1 fails at the non-simple
npi module R, and L_I(kΓ′) is not distributive. By the Transfer Lemma
(¬gen-prime transfers: the witness family is Γ′-supported and
membership is ambient-independent) the violation lifts to any hereditary
algebra containing Γ′ as a full subquiver. ∎

**Corollary H′ (Theorem H in full generality).** For every connected
finite-dimensional path algebra kQ (no representation-finiteness):
L_I(kQ) is distributive ⟺ Boolean ⟺ Q ∈ {A₁, A₂, A₃ sink, A₃ source}.
Proof. If Q has ≥ 3 vertices and a linearly oriented 2-path, transfer
E1; otherwise Q is bipartite, and with ≥ 4 vertices its underlying graph
contains a 4-path or K₁,₃ (tree case), a multiple edge (Kronecker), or
an induced cycle (Lemma Ã) — all transfer violations. Two-vertex cases:
A₂ (Boolean) or Kronecker-type (fails). In particular Conjecture RF
holds for all hereditary algebras. ∎

**Corollary RF-rad².** Conjecture RF holds for rad²-zero algebras:
L_I distributive forces Γ to be a disjoint union of A₁/A₂/A₃, in
particular Dynkin, so A is representation-finite (Gabriel's rad²-zero
criterion). ∎

**Cross-checks (census).** Λ₂: Γ = A₃-sink, (a′) ✓; npi simple S_v has
{T_v ≠ 0} = {M_ρ, N₁} ⊆ {R_v ≠ 0} = {M_a, M_ρ, N₁} ✓ — distributive ✓.
Linear Nakayama kA₃/rad²: Γ = two A₂'s, (a′) ✓; but at S₂:
{T₂ ≠ 0} = {M[2,3]} and {R₂ ≠ 0} = {M[1,2]} are incomparable — (b)
fails ⟹ non-distributive ✓ (census: 28, false). Cyclic kÃ₂/rad²: (b)
fails at both simples ✓ (census: 13, false). B₂: Γ = D₄, (a′) fails ✓
(census: 736, false). All four match the recorded lattices.

## 3. State of the classification F1b′

Classified: Nakayama (F1.2), hereditary (Theorem H), rad²-zero
(Theorem RD-C). Not yet covered: Loewy length ≥ 3 with several simples
(the local uniserials k[x]/xᵏ are distributive for all k, while Λ₃ —
Loewy length 3, two simples — is not; so depth interacts with the quiver
in a way none of the three classified classes sees). Natural next step:
a Loewy-filtration transport or a direct bound-quiver analysis in CFY's
style for the general admissible ideal.

## Proposed ledger changes

- Add THEOREM T + Lemma T.1 (cone/primeness/npi transport along the
  rad²-zero dictionary; Φ surjective with radical-hom kernel; epi/mono
  correspondence; μ = 1 transports) — proved/agent; resolves the core of
  Question T (row 28) affirmatively at the cone level; exact μ ≥ 2
  transport stays open in F2′.
- Add THEOREM RD + THEOREM RD-C (complete classification of rad²-zero
  algebras with distributive L_I; CFY-style quiver conditions) +
  Lemma Ã (alternating cycles fail by double prime-failure at the
  all-ones regular) + Corollary RF-rad² — proved/agent; census
  cross-checks Λ₂, kA₃/rad², kÃ₂/rad², B₂.
- Upgrade Theorem H (row 18) to Corollary H′: connected hereditary path
  algebras of ANY representation type: distributive ⟺ Boolean ⟺
  A₁/A₂/A₃-zigzag; Conjecture RF proved for all hereditary algebras.
- Update F1b′: rad²-zero case RESOLVED; remaining general case = Loewy
  length ≥ 3 with ≥ 2 simples.
- Update row 23 (Conjecture RF): now proved for Boolean, hereditary
  (all), Nakayama, and rad²-zero classes.
