# Intrinsic phi in linear type A and the Bell projection conjecture

Date: 2026-07-11
Time: 18:10 JST
Agent: claude
Type: proof

Continuation of NOTE1 (2026-07-11-1700) and NOTE2 (2026-07-11-1730);
conventions and conditionality on ledger row 1 as there. This note
resolves, for linear A_n: the realizability classification (NOTE2 §3),
Frontier 2 (intrinsic phi), and the BELL PROJECTION CONJECTURE
(ledger row 21) — all proved below (Theorems T1, T2 and the Corollary
in §3), with full proof texts in §§6-7 and their audit trail recorded.

## 1. Coordinates

A = k(1→2→⋯→n). T ∈ L_Q ↔ row-prefix vector β (M[a,b] ∈ T ⟺ b ≤ β_a;
every indec has simple top, so single-quotient closure = Gen-closure
here, unlike row 22's peak warning). F ∈ L_S ↔ column vector α
(M[a,b] ∈ F ⟺ a ≥ α_b). Derived in this session (proofs in the T1
write-up): t_T(M[c,d]) = M[e,d], e = min{e ∈ [c,d] : β_e ≥ d} (0 if
none); r_F(M[c,d]) = M[b*+1, d], b* = max{b ∈ [c,d] : α_b ≤ c} (whole
module if none).

## 2. Theorem T1 (linear A_n): realizability, Z0, and intrinsic phi

Notation: E_d = {a ≤ d : β_a ≥ d} (socle column of T);
s_d = min{a : β_a = d−1} (∞ if none; "first row stopping exactly one
short of d").

  Z0(T) := add{ M[a,d] ∈ T : ∃ a' < a with β_{a'} = d−1 }.

THEOREM T1. For additive Z ⊆ T: (T, F_Z) is a pretorsion theory with
T ∩ F_Z = Z ⟺ Z ⊇ Z0(T) and Z is closed under submodules-lying-in-T.
Consequently Z_min(T) = Z0(T), and the minimal partner is
  φ(T) = add{ M[c,d] : c ≥ α_d }, α_d = 1 + max{a ∈ E_d : a ≤ s_d}
  (α_d = 1 if the max is over the empty set),
and the partner lattice is the box of NOTE2 §3 with explicit chain
lengths c_d(T) = #{a ∈ E_d : a ≤ s_d} (E_d = socle column of T, s_d as
in the proof), so |P_T| = ∏_d (c_d(T) + 1).
STATUS: PROVED (within-session proof agent; full text §7; audited by
the coordinating session; every intermediate lemma additionally
machine-verified by the agent from raw definitions, exhaustively over
all (T,Z) for n ≤ 4 and 139,836 cases at n = 5). Note the proof needs
no Krull–Schmidt or hereditary input beyond elementary interval
combinatorics, and holds over any field.

Computational verification (recorded): experiments/pretorsion-partner/
pretorsion_phi_formula_probe.py — Z0 = T∩φ(T) and the α-formula equals
the stored φ masks for all 870 T's (A2..A5); plus NOTE2's box probe
(set equality 870/870).

## 3. Theorem T2: the Bell count

Let I_n = {α(β)} be the image of the φ-formula. THEOREM T2:
|I_n| = B_{n+1}. STATUS: PROVED (within-session proof agent; full text
in §6 below; audited line-by-line by the coordinating session; all
intermediate structural lemmas additionally machine-verified
exhaustively for n ≤ 6 and the count for n ≤ 8). Structure of the
proof: (1) α_d(β) depends only on the predicates [β_a = d−1],
[β_a ≥ d]; (2) KEY LEMMA: each fiber α⁻¹(v) is closed under
coordinatewise max, so it has a canonical maximal realization β*(v),
and Top(v) := {a : β*(v)_a = max} is well-defined; (3) extension law:
(v,x) ∈ I_n ⟺ x ∈ {1, n+1} ∪ (Top(v)+1), with an explicit evolution
rule for Top; (4) hence the image is the depth-n slice of the classical
Bell generating tree, with an explicit bijection to restricted-growth
strings of length n+1. Byproducts: an intrinsic one-pass membership
test for I_n (state T_d ⊆ [1,d]), and |Top(α)| = #{d : α_d = d+1}.

COROLLARY (of T1 + T2, both proved): the BELL PROJECTION CONJECTURE
(ledger row 21) holds: |im φ| = B_{n+1} for linear A_n, all n. Chain:
T1 identifies φ(T) = F_{Z₀(T)} with column vector α(β) (Lemma B at
z = ẑ); α ↦ mask is injective; T ↔ β is bijective; so
|im φ| = |I_n| = B_{n+1} by T2. The proof supersedes the ORT
permutation heuristics of the pre-reset memos: T2's bijection Φ maps
im φ explicitly to restricted-growth strings (equivalently set
partitions of [n+1]), with |Top(α)| = #{d : α_d = d+1} recording the
number of blocks minus one. Conditionality: row 1 (Theorem A) only.

## 4. The n! companion

#distinct Z_min(T) over T ∈ L_Q = n! — verified at formula level for
n ≤ 8 (2, 6, 24, 120, 720, 5040, 40320). Open (conjecture); note the
contrast: minimal middles are counted by n!, minimal partners by
B_{n+1}.

## 5. Assorted

- D5 census: still computing at the time of writing (three orientations;
  |W(D5)| = 1920 classes per side makes the QPA oracle the bottleneck);
  results in a follow-up computation note.
- Housekeeping: pretorsion_phi_type_a.py imports the archived
  residual_cambrian_fibers module and is broken as checked in; the ORT
  functions were copied (verbatim, with provenance) into
  pretorsion_partner_poset_probe.py, which supersedes it for the
  coordinate conversion.

## 6. Full proof of Theorem T2 (produced by a within-session proof agent;
## audited by the coordinating session; notation R_n, I_n, α as in §2-3)

# The image of the map β ↦ α has cardinality B_{n+1}

## 0. Setup and notation

For n ≥ 0 let R_n := {β = (β_1,…,β_n) : β_a ∈ {a−1, a, …, n}}, so
|R_n| = (n+1)!. For β ∈ R_n and d ∈ {1,…,n}:
  s_d(β) = min{a : β_a = d−1} (∞ if none);
  p_d(β) = max{a ≤ d : β_a ≥ d and a ≤ s_d(β)} (0 if empty);
  α_d(β) = p_d(β) + 1 ∈ {1,…,d+1}.
I_n = α(R_n). A restricted-growth string (RGS) of length m is
r = (r_1,…,r_m) with r_1 = 0 and 0 ≤ r_{j+1} ≤ 1 + max(r_1,…,r_j);
their number is B_m.

THEOREM. |I_n| = B_{n+1} for all n ≥ 1.

## 1. Elementary properties

LEMMA 1 (locality). (a) β_a = d−1 forces a ≤ d, so s_d ∈ {1..d} ∪ {∞}.
(b) α_d(β) depends only on (β_1..β_d), through the predicates
[β_a = d−1] and [β_a ≥ d]. (c) α_d = d+1 ⟺ s_d = ∞ ⟺ d−1 does not
occur in β.
Proof. (a) a−1 ≤ β_a = d−1. (b) By (a). (c) If s_d = ∞ then β_d ≠ d−1
and β_d ≥ d−1 give β_d ≥ d, and a ≤ s_d is vacuous, so p_d = d.
Conversely p_d = d needs d ≤ s_d and β_d ≥ d; β_d ≠ d−1, so by (a)
s_d = ∞. ∎

LEMMA 2 (description of small values). For 1 ≤ x ≤ d: α_d(β) = x iff
there is t ∈ {x,…,d} with (i) β_t = d−1, β_a ≠ d−1 for a < t (t = s_d);
(ii) β_a < d for x ≤ a ≤ t; (iii) if x ≥ 2 then β_{x−1} ≥ d. Positions
a ≤ x−2 are unconstrained.
Proof. (⇐) s_d = t ≤ d; by (ii) no candidate for p_d in [x,t]; by (iii)
a = x−1 qualifies when x ≥ 2 (for x = 1 there is none), and smaller
positions only give smaller candidates; so p_d = x−1. (⇒) p_d = x−1
forces s_d = t finite (Lemma 1(c)), t ≥ x (for x ≥ 2 since
β_{x−1} ≥ d ≠ d−1 = β_t; trivial for x = 1), maximality gives (ii),
and p_d ≥ 1 gives (iii). ∎

LEMMA 3 (invariance). (a) Truncation: α_d depends only on β_1..β_d.
(b) The values n−1 and n are interchangeable for α_1..α_{n−1}.
(c) π(β) := (min(β_1, n−1),…,min(β_{n−1}, n−1)) ∈ R_{n−1} satisfies
α_d(π(β)) = α_d(β) for d ≤ n−1; hence truncation maps I_n into I_{n−1}.
Proof. (a) = Lemma 1(b). (b) For d ≤ n−1 the predicates [· = d−1]
(d−1 ≤ n−2) and [· ≥ d] (d ≤ n−1) do not separate n−1 from n.
(c) From (a),(b). ∎

## 2. Fibers are join-closed; Top sets

LEMMA 4 (join closure). If α(β) = α(γ) = v then α(β ∨ γ) = v
(coordinatewise max). Hence each fiber has a unique coordinatewise-
maximal element β*(v).
Proof. Fix d, x = α_d(β) = α_d(γ), δ = β ∨ γ. If x = d+1: d−1 occurs in
neither β nor γ (Lemma 1(c)), and δ_a = d−1 forces one of them = d−1;
so α_d(δ) = d+1. If x ≤ d: let s = s_d(β) ≤ s' = s_d(γ) (WLOG). Verify
Lemma 2 for δ with t = s: (ii) on [x,s]: β_a < d there, and γ_a < d
since a ≤ s ≤ s'; so δ_a < d, and δ_s = max(d−1, γ_s) = d−1.
(i): for a < s, neither β_a nor γ_a equals d−1 (minimality; a < s').
(iii): δ_{x−1} ≥ β_{x−1} ≥ d. ∎

DEFINITION. Top(v) := {a : β*(v)_a = n} for v ∈ I_n (equivalently,
some realization attains the top value n at a — join-closure makes
simultaneous attainment automatic). ℓ(v) := |Top(v)| + 2.
Projection argument: if γ ∈ R_n realizes (v,x), v ∈ I_{n−1}, and
γ_a = n with a ≤ n−1, then π(γ)_a = n−1, so a ∈ Top(v).

## 3. Extension law and Top evolution

PROPOSITION 5. Let v ∈ I_{n−1}, T = Top(v) = {t_1 < ⋯ < t_k},
β* = β*(v) (so {a : β*_a = n−1} = T).
(A) (v,x) ∈ I_n ⟺ x ∈ E(v) := {1, n+1} ∪ {t+1 : t ∈ T}; in particular
truncation I_n → I_{n−1} is onto and |E(v)| = k+2 = ℓ(v).
(B) Top of the children:
 1. Top((v,n+1)) = T ∪ {n}                     (label ℓ(v)+1);
 2. Top((v,1)) = (T∖{t_1}) ∪ {n} if k ≥ 1, ∅ if k = 0   (label ℓ(v));
 3. x = t_i+1, i < k: Top = {t_1..t_i} ∪ {t_{i+2}..t_k} ∪ {n} (label ℓ(v));
 4. x = t_k+1: Top = T                          (label ℓ(v)).
Unified form of 2-4: for x ≤ n, if u = min(T ∩ [x, n−1]) exists the new
Top is (T∖{u}) ∪ {n}; otherwise it is T.

Proof. Constructions start from β*, bump n−1 ↦ n at chosen positions
(Lemma 3(b)), append γ_n ∈ {n−1, n} (Lemma 3(a)); exclusions use
Lemma 2 at d = n plus the projection argument.
(A) membership: x = 1: γ = (β*, n−1): no n-entries, s_n finite, α_n = 1.
x = n+1: bump all of T, append n: n−1 absent, α_n = n+1. x = t_i+1:
bump t_1..t_i, append n−1: γ_{x−1} = n; first n−1 at t = t_{i+1} (i<k)
or t = n (i=k), t ≥ x; no n-entries in (t_i, t]; α_n = x by Lemma 2.
(A) exclusion: 2 ≤ x ≤ n needs γ_{x−1} = n (Lemma 2(iii)), so
x−1 ∈ T by projection.
(B1): the (A) construction for n+1 has n at all of T ∪ {n};
nothing more possible (projection).
(B2): p_n = 0 forbids n-entries at positions ≤ s_n. a = t_1: γ_{t_1} = n
forces t_1 > s_n and γ_{s_n} = n−1 with s_n < t_1, projecting to
s_n ∈ T below min T — contradiction. k = 0, a = n: γ_n = n forces
s_n ≤ n−1, projecting into T = ∅ — contradiction. Inclusions (k ≥ 1):
for a ∈ T, a > t_1: bump only a, append n−1 (first n−1 still at t_1;
only n-entry beyond s_n = t_1). For a = n: γ = (β*, n) (s_n = t_1, no
n-entries ≤ t_1).
(B3): exclusion of t_{i+1}: an n at t_{i+1} needs t_{i+1} > s_n > t_i
(s_n ≥ t_i as p_n = t_i ≤ s_n, and γ_{s_n} = n−1 ≠ n = γ_{t_i}), and
projecting puts s_n ∈ T strictly between t_i and t_{i+1} — empty.
Inclusion: bump t_1..t_i and t_{i+2}..t_k, append n: first n−1 at
s_n = t_{i+1}; window (t_i, t_{i+1}] has no n; p_n = t_i; the bumps
beyond s_n and γ_n = n are harmless and realize n at all claimed
positions.
(B4): exclusion of a = n as in (B2)(ii) with s_n > t_k impossible.
Inclusion: bump all of T, append n−1: s_n = n, p_n = t_k, α_n = t_k+1. ∎

COROLLARY 6 (Bell generating tree). The tree on ⨆ I_n (parent =
truncation; children (v,x), x ∈ E(v); label ℓ) has root label 2 and
every label-ℓ node has ℓ children: ℓ−1 of label ℓ and one (x = n+1) of
label ℓ+1 — the classical Bell tree. Moreover
|Top(w)| = #{d : α_d = d+1}.                                  (6.1)

## 4. Intrinsic characterization

PROPOSITION 7 (one-pass membership test). Given (α_1..α_n),
α_d ∈ [1, d+1]: set T_0 = ∅ and for d = 1..n require
α_d ∈ A_d := {1, d+1} ∪ {t+1 : t ∈ T_{d−1}}, updating
T_d = T_{d−1} ∪ {d} if α_d = d+1; T_d = (T_{d−1}∖{u_d}) ∪ {d} if
α_d ≤ d and u_d = min(T_{d−1} ∩ [α_d, d−1]) exists; else T_d = T_{d−1}.
Then α ∈ I_n ⟺ all tests pass; and then T_d = Top(α_1..α_d),
|T_d| = #{e ≤ d : α_e = e+1}.
Proof. Induction on d via Lemma 3(c) and Proposition 5. ∎

## 5. The count

LEMMA 8 (standard). #RGS of length m = B_m (blocks in order of minima;
r_j = index of block containing j).

THEOREM 9. Φ: I_n → RGS(n+1), Φ(α)_1 = 0,
Φ(α)_{d+1} = #{y ∈ A_d : y < α_d}, is a bijection; hence |I_n| = B_{n+1}.
Proof. With μ_d = max(r_1..r_{d+1}) one proves inductively
μ_d = |T_d|: the rank r_{d+1} ranges in [0, |A_d|−1] = [0, μ_{d−1}+1] —
the RGS condition — hitting the max exactly when α_d = d+1 = max A_d.
Conversely an RGS decodes uniquely: at step d, |T_{d−1}| = max(r_1..r_d)
so r_{d+1} ≤ |A_d| − 1 and there is a unique α_d ∈ A_d of rank r_{d+1};
Proposition 7 keeps the prefix in I_d. ∎

## 6. Sanity checks

n = 2→3 scan reproduces the observed extension sets ({1,4}, {1,3,4},
{1,3,4}, {1,2,4}, {1,2,3,4}), the absence of (1,2), the child-count
labels [2,3,3,3,4] and the totals 15 = B_4, 52 = B_5. Fiber example:
α⁻¹(2,3,1) = {(2,2,2),(2,2,3),(2,3,2),(2,3,3)}, join-closed with max
(2,3,3), Top = {2,3}, E = {1,3,4,5} — matching Proposition 5/7.
Machine verification (agent scratch): |I_n| = B_{n+1} and Proposition 7
exact for n ≤ 8; join-closure, Top-formula, extension law and
succession rule exhaustively for n ≤ 6. All passed.


## 7. Full proof of Theorem T1 (produced by a within-session proof agent;
## audited by the coordinating session)

Throughout, k is a field, A = k(1 → 2 → ⋯ → n), mod A the
finite-dimensional right modules = representations V_1 → ⋯ → V_n.
M[a,b] is the interval module (k on [a,b], identity maps); M[x,y] = 0
for x > y; min ∅ = ∞.

### 1. Preliminaries

LEMMA 1.1. Submodules of M[a,b]: exactly M[e,b], e ∈ [a, b+1] (a chain);
quotients: M[a,c], c ∈ [a−1, b], with M[a,b]/M[e,b] ≅ M[a,e−1]. Top S_a,
socle S_b.
Proof. A subrepresentation has U_i ∈ {0,k} with U_i = k forcing U_j = k
for j ∈ [i,b] (identity maps); so U = M[e,b], e = min{i : U_i ≠ 0}.
Quotients and top/socle follow. ∎

LEMMA 1.2. Hom(M[a,b], M[c,d]) ≠ 0 ⟺ c ≤ a ≤ d ≤ b; then it is
1-dimensional, a nonzero map has image M[a,d] and kernel M[d+1,b].
Proof. A morphism is scalars φ_i on the common support with commuting
squares. If φ ≠ 0 with minimal i: i > a leads to φ_i = 0 via the square
at i−1 (whether or not i−1 ≥ c); so i = a and c ≤ a ≤ d. The squares
force constancy λ on [a, min(b,d)]; if b < d the square at b → b+1
forces λ = 0; so d ≤ b. Conversely constant λ on [a,d] is a morphism. ∎
In particular End(M[a,b]) = k: intervals are indecomposable, pairwise
non-isomorphic.

LEMMA 1.3 (decomposition). Every representation is a direct sum of
interval modules, with uniquely determined multiset of intervals.
Proof. Existence by induction on n: decompose the restriction W to
vertices ≤ n−1; let u_1..u_r be the vertex-(n−1) basis vectors of the
summands M[a_j, n−1] (a_1 ≤ ⋯ ≤ a_r), f: V_{n−1} → V_n. Processing
j = 1..r: if f(u_j) ∈ span of kept f(u_i) (i < j), subtract via the
morphisms M[a_j,n−1] → M[a_i,n−1] of Lemma 1.2 (an automorphism of W of
the form id + nilpotent), killing f(u_j); else keep j. Kept strands
extend to M[a_j, n]; unkept strands and the short strands stay; a basis
completion of V_n gives copies of M[n,n]. Uniqueness: the multiplicity
m_{ab} is determined by ranks of the composites V_i → V_j via
inclusion-exclusion. ∎

LEMMA 1.4 (chain trick). For interval N and intervals M_i:
(a) ⊕M_i ↠ N ⟹ some M_i ↠ N (images of components form a chain in N,
their sum is the largest); (b) N ↪ ⊕M_i ⟹ N ↪ some M_i (kernels of
components form a chain, intersection is the smallest). ∎

LEMMA 1.5. Additive summand-closed T is quotient-closed ⟺
T = add{M[a,b] : b ≤ β_a} for a row vector β, β_a ∈ {a−1,…,n}; dually
submodule-closed F = add{M[a,b] : a ≥ α_b}, α_b ∈ {1,…,b+1}.
Proof. (⇒) Lemma 1.1 makes each row a prefix. (⇐) A quotient Y of
X ∈ T decomposes into intervals (1.3), each a quotient of X (project),
hence of a single summand of X (1.4(a)), hence in T (1.1). Dual for F. ∎

Fix T with vector β; E_d := {e ≤ d : β_e ≥ d} (so M[e,d] ∈ T ⟺ e ∈ E_d).

LEMMA 1.6 (trace). t_T(M[c,d]) = M[e,d], e = min(E_d ∩ [c,d]) (0 if
empty); t_T(M[c,d]) ∈ T; and Y ∈ T ⟺ t_T(Y) = Y.
Proof. Images of maps from T-indecomposables into M[c,d] are the M[a,d]
with a ∈ E_d ∩ [c,d] (Lemma 1.2 with b ≤ β_a); they form a chain, sum =
the largest = M[e,d]. The trace is a quotient of a T-object, hence ∈ T.
Y ∈ T gives t = Y via id. ∎

LEMMA 1.7 (reject). For submodule-closed F (vector α):
r_F(M[c,d]) = M[b*+1, d], b* = max{b ∈ [c−1,d] : M[c,b] ∈ F} (with
M[c,c−1] = 0 ∈ F; b* = c−1 ⟹ r = whole; b* = d ⟹ r = 0). Moreover
X/r_F(X) ∈ F and r_F(X) = 0 ⟺ X ∈ F.
Proof. Kernels of nonzero maps M[c,d] → M[a,b] ∈ F are M[b+1,d] for
b ∈ [c,d] with α_b ≤ c ⟺ M[c,b] ∈ F; a chain, intersection = the one of
maximal b. ∎

LEMMA 1.8 (additivity). t and r commute with finite sums; the criteria
hold at X ⊕ Y iff at X and at Y; so indecomposables suffice. ∎

### 2. Lemma A and the shape of F_Z

Z ⊆ T additive, summand-closed. F_Z := {Y : t_T(Y) ∈ Z} is additive,
summand-closed, determined by its indecomposables.

LEMMA A. T ∩ F_Z = Z. Proof: Y ∈ T ⟹ t(Y) = Y, so Y ∈ F_Z ⟺ Y ∈ Z. ∎

Columns: Z_d := {a : M[a,d] ∈ Z} ⊆ E_d, z_d := min Z_d (∞ if empty).
Membership (2.1): M[c,d] ∈ F_Z ⟺ E_d ∩ [c,d] = ∅ or
min(E_d ∩ [c,d]) ∈ Z_d. "Column-closed in T" ⟺ each Z_d upward closed
in E_d ⟺ Z_d = {a ∈ E_d : a ≥ z_d} (2.2).

LEMMA B. F_Z is submodule-closed ⟺ Z column-closed in T; then F_Z has
column vector α_d = p_d + 1, p_d := max{e ∈ E_d : e < z_d} (0 if none).
Proof. (⇐) By (2.1)+(2.2), membership of M[c,d] survives increasing c;
Lemma 1.4(b) upgrades to arbitrary submodules. Failure of membership
⟺ E_d ∩ [c, z_d) ≠ ∅ ⟺ c ≤ p_d, giving α_d = p_d + 1.
(⇒) If M[a,d] ∈ Z, a < a′ ≤ d, M[a′,d] ∈ T∖Z: then M[a,d] ∈ F_Z but its
submodule M[a′,d] ∉ F_Z (both are their own traces, Lemma 1.6). ∎

### 3. The criterion at an indecomposable

Assume Z column-closed; F := F_Z. Fix X = M[c,d].

PROPOSITION 4.1. If X ∈ F then (i), (ii) hold at X. (r_F(X) = 0 and
t(X) ∈ Z ⊆ F ⟹ r_F(t(X)) = 0; (ii) trivial.) ∎

MAIN CASE X ∉ F: e := min(E_d ∩ [c,d]) exists, e < z_d,
t := t_T(X) = M[e,d] ≠ 0. Set b₂ := max({b ∈ [e,d] : z_b ≤ e} ∪ {e−1});
note b₂ ≤ d−1 (z_d > e).

LEMMA 4.2. r_F(t) = M[b₂+1, d]. Proof: for b ∈ [e,d], the quotient
M[e,b] of t lies in T, so ∈ F ⟺ ∈ Z (Lemma A) ⟺ e ≥ z_b; apply the
second form of Lemma 1.7 to t. ∎

Write r_F(X) = M[b₁+1, d] (Lemma 1.7). For b ∈ [e,d]:
m_b := min(E_b ∩ [c,b]) = min(E_b ∩ [c,e]) (e ∈ E_b, so ≤ e).

LEMMA 4.3. b₁ ≤ b₂; so criterion (i) at X ⟺ b₁ = b₂.
Proof. If b₁ ≥ e: M[c,b₁] ∈ F gives m_{b₁} ≥ z_{b₁} by (2.1); m_{b₁} ≤ e
gives z_{b₁} ≤ e, so b₁ competes in b₂'s maximum. If b₁ ≤ e−1: ≤ b₂ by
definition. Injectivity of b ↦ M[b+1,d] finishes. ∎

PROPOSITION 4.4 (reduction). For X ∉ F:
  (i) ∧ (ii) at X ⟺ (♦): no e′ ∈ [c, e) has β_{e′} ≥ b₂.
Proof. CASE b₂ ≥ e: (i) ⟺ M[c,b₂] ∈ F ⟺ m_{b₂} ≥ z_{b₂}. Given (i):
r = M[b₂+1,d] ⊆ t, X/r = M[c,b₂], t(X/r) = M[m_{b₂}, b₂],
t/r = M[e,b₂]: (ii) ⟺ m_{b₂} = e. If (♦): E_{b₂} ∩ [c,e−1] = ∅ so
m_{b₂} = e ≥ z_{b₂} (b₂'s definition): (i) and (ii) hold. If ¬(♦):
m_{b₂} < e, and either (i) fails (m < z_{b₂}) or (ii) fails (m ≠ e).
CASE b₂ = e−1 (z_b > e ∀b ∈ [e,d]): r_F(t) = t. If e = c: b₁ = b₂ = c−1
(Lemma 4.3), r = X = t, (ii) trivial, (♦) vacuous. If e > c:
(i) ⟺ M[c,e−1] ∈ F; given (i): r = t, X/r = M[c,e−1], t/r = 0, so
(ii) ⟺ t_T(M[c,e−1]) = 0 ⟺ E_{e−1} ∩ [c,e−1] = ∅ ⟺ (♦) (and this also
implies (i)). ∎

### 4. The combinatorial core

s_d := min{a′ : β_{a′} = d−1} (∞ if none; s_d ∉ E_d when finite);
ẑ_d := min{a ∈ E_d : a > s_d} (∞ if none).

LEMMA 5.1. Z₀(T) is column-closed with columns {a ∈ E_d : a > s_d},
thresholds ẑ_d; and for column-closed Z:
Z ⊇ Z₀(T) ⟺ z_d ≤ ẑ_d ∀d ⟺ (∗): every a ∈ E_d with a < z_d has
a ≤ s_d. ∎

THEOREM 5.2. For column-closed Z: criteria at all indecomposables ⟺ (∗).
Proof. (∗) ⟹: let X = M[c,d] ∉ F, e, b₂ as above; suppose ¬(♦): some
e′ ∈ [c,e) has β_{e′} ≥ b₂. (1) e′ ∉ E_d: β_{e′} ≤ d−1. (2) (∗) at d
for a = e < z_d: e ≤ s_d, so e′ < s_d and β_{e′} ≠ d−1: b := β_{e′} ≤ d−2.
(3) b ≥ b₂ ≥ e−1 so b+1 ∈ [e,d−1]; e ∈ E_{b+1} (e ≤ b+1, β_e ≥ d > b+1);
row e′ stops exactly at b, so s_{b+1} ≤ e′ < e. (4) (∗) at b+1 for
a = e > s_{b+1}: e ≥ z_{b+1}, so b₂ ≥ b+1 > b ≥ b₂ — contradiction.
Hence (♦) holds and Proposition 4.4 finishes.
⟹ (∗): if a ∈ E_d, a > s_d =: s < ∞, a < z_d, take X = M[s,d]:
e = min(E_d ∩ [s,d]) = ẑ_d ≤ a < z_d so X ∉ F; e′ := s ∈ [s, e) with
β_s = d−1 ≥ b₂: (♦) fails, so a criterion fails at X. ∎

### 5. Main theorem

THEOREM. (T, F_Z) is pretorsion and T ∩ F_Z = Z ⟺ Z is column-closed
in T and Z ⊇ Z₀(T).
Proof. Lemma A gives the intersection unconditionally. (⇐): Lemma B
(submodule-closure + α-formula), Lemma 5.1 ((∗)), Theorem 5.2, Lemma 1.8.
(⇒): Lemma B gives column-closure; Theorem 5.2 + Lemma 5.1 give
Z ⊇ Z₀(T). ∎

Machine cross-check (agent, from raw definitions — traces as sums of
images, rejects as intersections of kernels): Lemma A, Lemma B, the
α-formula, Proposition 4.4, Theorem 5.2, and the main theorem verified
exhaustively over all (T,Z) for n ≤ 4 (10,104 cases) and all
column-closed Z plus 200 random Z per T at n = 5 (139,836 cases).


## Proposed ledger changes (await owner)

- Row 21 (Bell projection conjecture) → proved/agent (claude
  2026-07-11; conditional on row 1; via Theorems T1 + T2 below, each
  with within-session audit + exhaustive machine verification of all
  intermediate lemmas; independent codex reproof welcome). Evidence:
  this note §§2-3, 6-7; experiments/pretorsion-partner/
  pretorsion_phi_formula_probe.py + paired data/results.
- New row: THEOREM T1 (linear A_n realizability): (T, F_Z) pretorsion
  with T∩F_Z = Z ⟺ Z ⊇ Z₀(T) and Z column-closed in T;
  Z₀(T) = add{M[a,d] ∈ T : ∃a′<a, β_{a′} = d−1}; φ(T) = F_{Z₀(T)} with
  explicit column vector; |P_T| = ∏(c_d+1), c_d = #{a ∈ E_d : a ≤ s_d}
  — proved/agent. Upgrades NOTE2's box characterization from
  verified-computationally to proved; resolves Frontier 2 (intrinsic
  phi) and Frontier 1c box sufficiency for linear A.
- New row: THEOREM T2: the image of the α-formula has cardinality
  B_{n+1}, via fiber join-closure, an explicit extension law, and a
  bijection with restricted-growth strings — proved/agent. Byproduct:
  intrinsic one-pass membership test for im φ.
- New row: #distinct Z_min = n! for linear A_n — verified at formula
  level for n ≤ 8; open (now a pure combinatorics question about the
  Z₀ formula).
- Frontier: retire "Bell projection" and "intrinsic phi (linear A)"
  items (proved); add: (a) n! conjecture; (b) type D analogues of Z₀/
  box (socle columns become socle posets); (c) transfer of T1's
  obstruction mechanism (♦) to Lemma M′; (d) OEIS/formula hunt for the
  pretorsion counts now that φ is explicit.
