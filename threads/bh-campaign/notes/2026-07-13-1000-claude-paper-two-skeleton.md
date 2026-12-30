Date: 2026-07-13 (sequence ID 1000; wall clock ~06:00 JST)
Agent: claude
Type: handoff

# Paper II skeleton: copoints, lazy maximal submodules, and the distributivity of L_Q

Companion to the Paper I skeleton (note 0005 §3: extreme levels /
bottom-heaviness / abstract boundary). This consolidates the λ-arc
(sessions of 2026-07-12/13) into a publishable-shaped unit. All
attributions per the correction notes 0330/0650; the May brief and June
summary are the project baseline throughout.

## 1. Lattice layer (any finite convex geometry; proved this program)

- Theorem UC: left-modular = union-compatible (anti-exchange necessary;
  N₅ counterexample as closure system). [Diff against Liu–Sagan /
  Edelman–Jamison pending; the identification with the May brief's
  dependency-graph supersolvability criterion via McNamara–Thomas is
  the new bridge.]
- Theorem UC-CIRC: left-modular ⟺ splits no rooted circuit; cones
  harmless. Lemma SJ: every junction is split ⟹ distributive ⟺ NO
  junctions.
- Proposition J2-μ: non-junction-root ⟺ avoiding classes join-closed ⟺
  unique copoint; mutual-epi rigidity byproduct (K̂ ∪ {N} closed).

## 2. Module layer (artin algebras; proved this program)

- Lemma J1: junction roots are nonlocal (Nakayama).
- Lemmas TC / CV / CC: copoint traces have summands in the copoint; two
  copoint traces cover N; every outside module co-covers against a
  copoint trace.
- Proposition λ ≤ μ and Proposition λ-TRACE: lazy maximals = EXACTLY
  the maximal copoint traces; λ = #copoints-with-maximal-trace.
  (Sharpens June §7.1's two-line theorem.)
- Theorem λμ-LOC: local N (any artin algebra): λ = μ = 1 with trace =
  rad N; engine = Fac-monotonicity of Loewy length (radical summands
  never generate).
- Theorem QF (to be diffed against the June retract/descent theorem):
  L_Q(A/I) = principal ideal, restriction a lattice quotient;
  UC-descent ⟹ supersolvability descends to algebra quotients.

## 3. The central conjecture and its state

**Conjecture λ = μ** (rep-finite, algebraically closed — both necessary:
G₂ [June] and the Jordan band example [May brief]): every copoint trace
of every indecomposable is a maximal submodule. Equivalent forms:
trace-maximality = (a) coatoms of L_N are top-hyperplanes + (b) radical
absorption; implies June's lazy-maximal conjecture over k̄ and yields
the classification-free proof of CFY 4.4 (via §1: distributive ⟺ no
junctions ⟺ all μ = 1 = λ ⟺ all local by λμ-LOC + trace = rad).
Evidence: λ = μ exactly on ~100 indecomposables (10 algebras, corrected
hom-combination scan); trace-maximality + radical absorption directly
certified 42/42 (independent pipeline). Open residue: the
"shallow top-covering" exclusion (a radical summand escaping a copoint
must cover top-slots through maps of smaller Loewy length — rule this
out in rep-finite k̄).

## 4. Supersolvability chapter (application layer)

The May-brief criterion re-proved via §1; generic supersolvability
(21-algebra scan, |L| to 1800, linear-time digraph test); the lollipop
failure as a fixed 8-element modular-skeleton phenomenon; descent under
algebra quotients (first structural failure family). New open:
lollipop-like quotient witnesses for all failures.

## 5. What must close before submission-shaped writing

(i) the shallow-cover exclusion (= λ = μ nonlocal); (ii) diffs: UC vs
Liu–Sagan/EJ, QF vs June's descent theorem, λ-TRACE vs the May L_N
theory; (iii) worked examples: D4 root (λ=μ=3), G₂, the Jordan band
module — all three already computed; (iv) the F_p-species λμ-scan the
June text requested (tooling exists). TeX out of scope per owner.

## Proposed ledger changes

None without owner instruction; this note is the consolidation record
of the λ-arc (notes 0720→0930 + three scan result files).
