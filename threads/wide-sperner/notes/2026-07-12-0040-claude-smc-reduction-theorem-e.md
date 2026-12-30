Date: 2026-07-12 00:40 JST
Agent: claude
Type: proof

# The SMC reduction: n=3 strongly-Sperner reduces to an Ext-dichotomy (E2′)

Master reduction note. Λ rep-finite over a field, 3 simples. Builds on the
laws of `2026-07-11-2250-...md`. All computational claims: 231-case string
corpus + Π(A₃) + 3 non-SB loop algebras + 74 QPA rad²-zero cases.

## 1. The canonical escape: 2-SMC partners

Let φ: sbrick₁ → sbrick₂ be the Asai/2-term-simple-minded-collection
bijection (applet /pair/2_smc; = the rank-symmetry bijection). Realization
(data-confirmed on the worked example, formula verified for P₂ against
first principles): for a brick M,

  φ({M}) = S(W_R(M^⊥)),  φ⁻¹({M}) = S(W_L(^⊥M)),

the co-semibrick of the torsion pair (T(M), M^⊥), resp. its dual. Both are
2-element semibricks (rank reversal, n=3).

VERIFIED LAWS (0 violations):
  SMC-1 (370/370 fulls): φ({M}) or φ⁻¹({M}) is a DEEP pair (no simple
        member) for every full brick M.
  SMC-2 (231/231 cases): the bipartite graph fulls × deeps with options
        {φ({M}), φ⁻¹({M})} ∩ deeps admits a PERFECT MATCHING (Hopcroft–
        Karp verified). Note φ and φ⁻¹ are globally injective, so the
        options graph is a union of two partial matchings.
  SMC-3: the via-pair of a hermit (partners of its two mixed homes)
        equals its SMC partner in the appropriate direction; e.g.
        worked example: vias(I₂-type) = φ({M}), vias(P₂-type) = φ⁻¹({M}).
  SMC-4 (amalgam): for the co-semibrick {B₁,B₂} = φ({M}) there is an
        exact sequence 0 → S_s → B₁ ⊕ B₂ → M → 0 (s the middle vertex;
        verified numerically on examples; expected = SMC mutation
        triangle, Koenig–Yang/BTZ) whose sub-sequences realize the
        memberships M ∈ μ(B_i) — the displacement incidences.

## 2. Membership ⟺ Ext-vanishing (PROVED)

LEMMA E1. Let M be any brick, S a simple with Hom(M,S) = 0. If
Ext¹(M,S) ≠ 0 then S ∉ W_R(M^⊥). Dually (Hom(S,M) = 0): if
Ext¹(S,M) ≠ 0 then S ∉ W_L(^⊥M).
Proof. Take 0 ≠ η ∈ Ext¹(M,S), Z the extension 0 → S → Z → M → 0.
Hom(M,Z): the sequence 0 → Hom(M,S) = 0 → Hom(M,Z) → End(M) →∂→
Ext¹(M,S) with ∂(id) = η ≠ 0 and End(M) a division ring, so ∂ is
injective and Hom(M,Z) = 0: Z ∈ M^⊥. But S ⊆ Z with Z/S = M ∉ M^⊥,
violating the defining peeling property of W_R(M^⊥) at S. ∎ (Dual: the
extension 0 → M → Z′ → S → 0 lies in ^⊥M with kernel M ∉ ^⊥M.)

LEMMA E1′ (converse). If Ext¹(M,S) = 0 (and Hom(M,S) = 0) then
S ∈ W_R(M^⊥). Proof: for Z ∈ M^⊥, S ↪ Z: Hom(M,Z/S) embeds into
Ext¹(M,S) = 0 via the connecting map (as Hom(M,Z) = 0), so Z/S ∈ M^⊥;
S ∈ M^⊥ since Hom(M,S) = 0. Simples of mod Λ inside a wide are simple
objects of it. ∎ (Dual likewise.)

COROLLARY. For M full (top-supp {t}, soc-supp {u,v}):
  φ({M}) contains a simple ⟺ Ext¹(M,S_u) = 0 or Ext¹(M,S_v) = 0;
  φ⁻¹({M}) contains a simple ⟺ Ext¹(S_t,M) = 0.
(Eligibility: only S_u, S_v can lie in M^⊥, only S_t in ^⊥M — this uses
top∩soc disjointness of bricks and fullness.)

## 3. THE KERNEL: Theorem E ⟺ E2′

THEOREM E (target): for every full brick M, φ({M}) or φ⁻¹({M}) is
simple-free (hence a deep pair, giving SMC-1).

E2′ (equivalent form, by §2): NO full brick M has
    Ext¹(S_t, M) = 0  AND  (Ext¹(M, S_u) = 0 or Ext¹(M, S_v) = 0),
(t the top vertex, u,v the socle vertices; dual form for (2,1)-shaped
fulls via op-duality).

VERIFIED: 370/370 fulls (applet /calculator/2/ext_zero; direction
convention checked against an arrow extension).

PARTIAL RESULTS toward E2′ (proved this session):
  (a) Hereditary case: t cannot be a sink (else M ≅ S_t^p not a brick),
      and any arrow t→j gives Ext¹(S_t,M) ≥ (dim M)_j ≥ 1 by sincerity:
      E2′ holds. (Consistent: NC(W) known.)
  (b) Syzygy form: with P(M) = P_t^p, Ext¹(M,S_u) ≅ Hom(ΩM, S_u)
      (since Hom(P_t,S_u) = 0): so Ext¹(M,S_u) = 0 ⟺ u ∉ top-supp ΩM.
      Dually Ext¹(S_t,M) ≅ Hom(S_t, Ω⁻M): = 0 ⟺ t ∉ soc-supp Ω⁻M.
      E2′ ⟺ no full brick with (u or v) ∉ top ΩM and t ∉ soc Ω⁻M.
  (c) Uniqueness facts under the assumed vanishings: Ext¹(M,S_u) = 0 ⇒
      Ext¹(M/S_u, S_u) ≅ k spanned by [M]; Ext¹(S_t,M) = 0 ⇒
      Ext¹(S_t, ker(M ↠ S_t)) ≅ k spanned by [M]. (Connecting-map
      computations with Hom(M,S_u) = 0 = Hom(S_t,M) and End M = k.)
  (d) AR forms: Ext¹(M,S_u) = 0 ⟺ every S_u ↪ τM extends over I_u;
      Ext¹(S_t,M) = 0 ⟺ every component τ⁻M ↠ S_t lifts to P_t.

## 4. Assembly of the n=3 proof (contingent on E2′ + two residues)

Given E2′ (⇒ Theorem E ⇒ SMC-1):
  - simples → Serre coatoms: SDR on the 6-cycle incidence (proved);
  - non-full non-simple B → μ(B): unique simple partner (proved,
    2026-07-11-2250 note §1), injective;
  - fulls → deeps: SMC options; needs
    (RES-1: assignment) Hall for the union of the two injective option-
    maps φ, φ⁻¹ — combinatorially a union of two matchings; must exclude
    deficient L-L alternating paths. Verified 231/231; proof outstanding.
    (RES-2: incidence) the matched deep is reachable in the atom–coatom
    graph: non-hermit fulls are members of their pair-deeps (trivial);
    hermits enter via displacement M → μ(B_i), B_i ∈ S(D): SMC-4 amalgam
    sub-sequences; proof outstanding (expected from SMC mutation theory).
  - then the atom–coatom graph has a perfect matching, and by the n=3
    matching criterion (row 8; independent re-verification still owed)
    wide(Λ) is strongly Sperner. With rank symmetry + unimodality: Peck.

## 5. Status

E2′ is the campaign's n=3 kernel: a self-contained statement in classical
homological algebra. Everything upstream of it in §4 is proved except
RES-1, RES-2, and the row-8 re-verification. n ≥ 4 proceeds separately
via the T1-stuck deviant-core program (2250 note §3).

## Proposed ledger changes

- New row (proposed): "n=3 SMC reduction: strongly-Sperner for rep-finite
  3-simple algebras reduces to E2′ + RES-1 + RES-2 (+ row 8): proved
  reductions with LEMMA E1/E1′; E2′/SMC-1/SMC-2 verified-computationally
  (370 fulls / 231 algebras / plus non-SB spot checks)" — status:
  proved/agent for the reduction lemmas; open for E2′.
- No changes to existing rows.
