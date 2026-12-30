# Audit of the twisted periodic counterexample to the Periodicity Conjecture

Date: 2026-09-08T23:26:19+09:00
Agent: audit session (Claude Fable 5.1), independent of the constructing agents
Status: audit complete; verdict: the refutation is correct at proved/agent
status and is ready for owner check. Novelty check added 2026-09-08T23:45+09:00:
no prior counterexample found; publication priority still not certified

## Scope and starting point

This audits [the proof note](2026-09-08-222812-twisted-periodic-algebra-with-a-nonperiodic-module.md)
and [its certificate](../../../results/periodicity-conjecture-proof/skew-markov.md)
behind [Claim 7](../CLAIMS.md#7-twisted-periodicity-need-not-imply-periodicity).
The reader is assumed to know syzygies, projective bimodule resolutions,
and the definitions of periodic and twisted periodic algebras as in
Chan–Darpö–Iyama–Marczinzik, arXiv:2012.11927v4, Definition in lines 589–604.

Every load-bearing step was re-derived independently: by hand, by a new
symbolic computation with parameters kept as indeterminates, and by new
Rust QPA runs at specializations the original agents did not use. Nothing
in this audit reuses the original agents' calculations except as a target
to compare against. Scripts are listed at the end.

## Verdict

The general Periodicity Conjecture, in the form "every finite-dimensional
twisted periodic algebra is periodic" asked in Chan–Darpö–Iyama–Marczinzik
and still called open in the June 2026 Chan–Iyama–Marczinzik survey, is
refuted by Λ(q) over any algebraically closed field containing an element q
of infinite multiplicative order. In particular it fails over C with q=2
and over an algebraic closure of F_2(t) with q=t.

No error was found. The two literature-level dependencies are sound. The
symbolic parts of the note hold over every field and every nonzero
parameter, as claimed. A separate novelty check found no prior
counterexample; see the section before the script list.

## The logical chain and what was checked

The refutation needs exactly five facts. Each is listed with its status
after this audit.

1. **Λ(q) is a 36-dimensional connected algebra with the stated path basis.**
   Checked, all fields, all nonzero parameters, including the general family
   with scalars (x_1,x_2,x_3,K). Independence: the twelve-vector modules W_i
   of the note were built symbolically and every defining relation and both
   cubic families were verified on them, so e_iΛ surjects onto a
   12-dimensional module. Spanning: the four derived relations the note uses
   (mixed gf cubic, the f-triangle identity (2), vanishing of f-paths of
   length four, vanishing of g-paths of length seven) were each written as an
   explicit two-sided combination of the twelve defining relations in the
   free path algebra and verified there, with no truncation. An exhaustive
   enumeration then confirms that all 384 paths of length seven contain a
   killed subword, and every path of length one to six is a pure g-path, a
   pure f-path of length at most three, or contains a killed subword. So the
   twelve listed elements span e_iΛ. Dimension 36 follows.

2. **Every simple module has least period four.** Checked, all fields, all
   nonzero parameters. The composites d2∘d1, d3∘d2 and d4∘d3 vanish
   symbolically. The ranks 11, 13, 11 of d1, d2, d3 are bounded above by the
   vanishing composites and the radical containment, and bounded below by a
   maximal minor that is a signed Laurent monomial in the parameters, found
   by unit-pivot elimination. A monomial minor is nonzero in every
   characteristic, so the sequence (4) of the note is exact everywhere. The
   intermediate syzygy dimensions 11, 13, 11 exclude periods one to three.

3. **Ω⁴ of the regular bimodule is a twisted regular bimodule.** This is
   Green–Snashall–Solberg, Theorem 1.4, (a)⇒(b). The full local text was
   read. The hypotheses are exactly: K algebraically closed, Λ
   finite-dimensional indecomposable, all simple right modules Ω-periodic.
   Finite representation type is in the paper's title but not in the
   theorem; the paper says so explicitly on p. 3390. The proof was checked
   line by line. It uses only that the bimodule syzygy B=Ω^n(Λ) is
   projective on each side, Happel's identification S⊗_Λ P_* with the
   minimal resolution of S, and length arguments. One harmless slip: with
   their convention λ∗x=λσ⁻¹(x), the map η(λ)=λb intertwines the right
   action twisted by σ, not σ⁻¹, because bx=σ(x)b. The existence statement
   is unaffected, as the note already observes.

4. **Ω²U_λ ≅ U_{qλ} for every λ, and U_λ ≇ U_μ for λ≠μ.** Checked, all
   fields, all nonzero q and λ. The twelve-row image table of h=(a−λA)·
   was regenerated symbolically and agrees row by row with the note. Its
   rank is 10 for every nonzero λ, again by a monomial minor, so im h = ker π
   and the kernel of h is two-dimensional, spanned by w and s_2. The
   identities w·a = qλ s_2, w·A = s_2, s_2·J = 0 hold, so ker h = wΛ ≅
   U_{qλ}, and both covers are minimal because their kernels lie in the
   radical. Hom(U_λ,U_μ)=0 for λ≠μ is a two-line check: a map is a pair of
   scalars, commuting with A forces them equal, commuting with a forces
   (λ−μ)s=0. For the general family the same computation gives
   w·a = (λx_1x_2/K) s_2 and w·A = (x_2x_3/K) s_2, so the drift parameter is
   x_1/x_3, which specializes to q for the displayed algebra.

5. **No bimodule period.** If Ω^p_{Λ^e}(Λ) ≅ Λ, tensoring a projective
   bimodule resolution with U_λ gives a projective resolution of U_λ, so
   Ω^p(U_λ) ⊕ (projective) ≅ U_λ ⊕ (projective). Comparing with fact 4 at
   the even index 2p gives U_{q^pλ} ≅ U_λ, since both sides are
   two-dimensional and every projective has dimension twelve. This
   contradicts Hom=0 when q^p≠1, which holds for q of infinite order. This
   version avoids the stable category used in the note; both are valid.

Facts 1, 2, 4 and 5 are characteristic-free. Fact 3 needs algebraic
closure, and fact 5 needs q of infinite order. This matches the note's
declared scope exactly.

## Computational cross-checks

All computations below are new and independent of the original certificate,
except that the original certificate was also re-verified in this
environment. Engine: Rust QPA 0.1.0 through its Python binding, exact
arithmetic, right modules, traversal-order multiplication.

| Field, q | dim | admissible | Loewy | simple periods | syzygy dims |
|---|---|---|---|---|---|
| Q, q=3 | 36 | yes | 7 | 4,4,4 | 11,13,11,1 |
| Q, q=−1 | 36 | yes | 7 | 4,4,4 | 11,13,11,1 |
| Q, q=1/2 | 36 | yes | 7 | 4,4,4 | 11,13,11,1 |
| Q, q=1 | 36 | yes | 7 | 4,4,4 | 11,13,11,1 |
| GF(3), q=2 | 36 | yes | 7 | 4,4,4 | 11,13,11,1 |
| GF(5), q=2 | 36 | yes | 7 | 4,4,4 | 11,13,11,1 |
| GF(7), q=3 | 36 | yes | 7 | 4,4,4 | 11,13,11,1 |
| GF(8), q primitive | 36 | yes | 7 | 4,4,4 | 11,13,11,1 |
| GF(9), q primitive | 36 | yes | 7 | 4,4,4 | 11,13,11,1 |

Over Q with q=3, QPA also gives Ω²U_1≅U_3, Ω⁴U_1≅U_9, Ω⁶U_1≅U_27, none
isomorphic to an earlier member, and dim Hom(U_1,U_3)=0. The agents'
saved certificate at q=2 passed its own verification script here in under
a second. Finite-field runs only confirm the algebra and simple periods;
they say nothing about nonperiodicity, which needs infinite order.

The symbolic scripts run in about one second each. Nothing here needed a
background job.

Not re-run: the 727-second regular-bimodule diagnostic, the GAP reference
run, and the forward-citation query. None of them is load-bearing.

## Observations that are not errors

- The note proves more than it states: the general family with
  (x_1,x_2,x_3,K) has the same basis and simple resolutions, and its
  two-dimensional modules drift by x_1/x_3. Only the displayed algebra is
  needed.
- Weak symmetry and nonsymmetry for q≠1 were checked by hand as in the
  note; the socle of e_iΛ is the g-path of length six, and ABC=q·abc,
  BCA=bca force any symmetric form to vanish on abc.
- Self-injectivity is a consequence of fact 3 and is also visible from the
  simple socles; it is not needed for the refutation.
- The classical campaign's field, an algebraic closure of F_2(t), is
  covered because facts 1, 2, 4, 5 are proved over every field and fact 3
  applies verbatim.

## What remains for the owner

- The only literature dependency is Green–Snashall–Solberg, Theorem 1.4.
  The owner may wish to confirm the reading above, in particular that the
  theorem carries no representation-finiteness hypothesis. The local text
  is `references/derived/text/green-snashall-solberg-selfinjective-finite-type-theorem14.txt`, pages 4–5.
- Novelty was checked separately on 2026-09-08 after the correctness
  audit; see the next section. No prior counterexample was found.
- An explicit formula for the twist φ is not needed and was not computed.
  A natural candidate is the torus automorphism a↦q²a, b↦q⁻²b, fixing the
  other arrows, which sends U_λ to U_{q²λ}; this is unverified.

## Novelty check

Question: does the literature already contain a twisted periodic algebra
that is not periodic? Everything below was checked on 2026-09-08.
Nothing found. Exact scope is stated so the owner can judge coverage.

**Status statements.** Chan–Darpö–Iyama–Marczinzik, arXiv:2012.11927v4,
lines 244–246, asks the question and attributes the conjecture to
Erdmann–Skowroński, *The periodicity conjecture for blocks of group
algebras*, Colloq. Math. 138 (2015). Schröer's FD Atlas (2023), local
derived text lines 7267–7268, records it as Conjecture 5.29, citing the
2008 Erdmann–Skowroński survey. The June 2026 Chan–Iyama–Marczinzik
survey, arXiv:2606.25694v1, lines 769–775, calls it open. Green–Snashall–
Solberg (2003), p. 3392, already remark that finiteness of the order of σ
is unknown outside type A. The 2026 Erdmann–Jaworska-Pastuszak–Skowyrski
paper, arXiv:2603.25581v2, lines 188–199, says there are no known
generalized-quaternion-type algebras that are not periodic of period four;
that class is symmetric by definition.

**Erdmann's drift examples.** Erdmann, arXiv:1601.07480v1, constructs
weakly symmetric special biserial socle deformations Λ_q with band modules
satisfying Ω²M(λ)≅M(vλ), v of infinite order, exactly when the Brauer
graph is not a tree without multiple edges. Those algebras are not twisted
periodic, because their simple modules are not periodic:

- Symmetric case. Erdmann–Skowroński, arXiv:1706.00688v4, Corollary 3.2
  (source lines 812–820): every algebra of generalized dihedral type has a
  non-periodic simple module. Symmetric special biserial algebras of
  infinite type with non-tree or multiple-edge Brauer graphs are of this
  type.
- Deformed case. QPA check of the three smallest deformations with drift
  (script listed below): the Schulz algebra, the deformed Brauer graph
  algebra of a 2-cycle, and the deformed dihedral group algebra of order
  eight. Simple syzygy dimensions grow linearly through degree eight, with
  no return. The 2-cycle example's band module drifts as expected.

So the mechanism is old but its coexistence with periodic simples is not
in that source.

**Relation to weighted surface algebras.** At q=1 the algebra is exactly
the weighted surface algebra of Erdmann–Skowroński, arXiv:1703.02346v3,
Example 4.4: the sphere with two triangles, one g-orbit
(α₁ β₂ α₃ β₁ α₂ β₃) of length six, weight one. Their parameter function
is constant on g-orbits (lines 2826–2836), so Λ(q) for q≠1 is outside
their class and outside the generalized versions listed in the proof
note. The parameter enters the quadratic relations through length-five
paths, not only through socle terms, so it is not one of the socle
deformations studied by Białkowski–Skowroński (2003) or in *Socle
equivalences of weighted surface algebras*, arXiv:2006.12923; that paper's
abstract restricts to symmetric algebras. The Białkowski–Skowroński text
itself was not available locally or online during this check.

**Searches.** arXiv abstract search for "twisted periodic" (40 newest
hits, one relevant: CDIM), for "periodicity conjecture" with "algebra"
(8 hits, none a counterexample), and for "weakly symmetric" with
"periodic" (3 hits, none relevant). Four web searches combining twisted
periodic, not periodic, infinite order, weakly symmetric and periodicity
conjecture returned nothing beyond CDIM and the periodicity-shadows
papers of Białkowski–Skowyrski, arXiv:2411.17381 and 2411.19682, which
concern symmetric algebras. The 20 deduplicated forward citations of
CDIM recorded in the data directory were scanned by title; none claims a
counterexample. The August 2026 Wang–Zhou Snashall–Solberg counterexample,
arXiv:2608.17706, is a different conjecture.

**Conclusion.** No prior twisted periodic non-periodic algebra was found
in any source examined. Publication priority is still not certified: a
differently phrased or unpublished example could exist outside these
searches. The owner may wish to ask Erdmann, Skowyrski or Marczinzik
directly before circulating; this audit authorizes no such contact.

## Audit scripts

Exact-scope programs under `experiments/periodicity-conjecture-proof/`:

- `audit_skew_markov_symbolic.py`: sympy model of e_iΛ with general
  parameters; relations, differentials, monomial-minor ranks, the image
  table of h, kernel and drift.
- `audit_skew_markov_witnesses.py`: free-path-algebra witnesses for the
  four derived relations and the exhaustive spanning enumeration.
- `audit_skew_markov_specializations.py`: the Rust QPA table above.
- `audit_erdmann_examples_simples.py`: simple syzygies of the three
  smallest Erdmann deformations, for the novelty check.

Run each with `uv run python <path>`.
