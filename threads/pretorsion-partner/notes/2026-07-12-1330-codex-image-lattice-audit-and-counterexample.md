Date: 2026-07-12 13:30 JST
Agent: codex
Type: correction

# Audit corrections and the tight-pair architecture for image-closed middles

This note supplements
`2026-07-12-1310-codex-image-closed-convex-geometry.md` after an independent
adversarial audit.  The convex-geometry theorem and its anti-exchange proof
are correct.  Four presentational points in that note need correction or
completion.

## 1. Correct closure-lattice formulas

The literal source of formulas (1.2) and (3.3) in the 13:10 note contains
two backspace-corrupted TeX commands.  The intended formulas are

\[
 \bigwedge_i\mathcal Z_i=\bigcap_i\mathcal Z_i,
 \qquad
 \bigvee_i\mathcal Z_i
 =\operatorname{icl}\!\left(
     \operatorname{add}\bigcup_i\mathcal Z_i
   \right),
\]

and

\[
 \bigvee_{L_Q,i}\mathcal T_i
 =\operatorname{Gen}\!\left(
     \bigvee_{L_I,i}\mathcal T_i
   \right),
 \qquad
 \bigvee_{L_S,i}\mathcal F_i
 =\operatorname{Cogen}\!\left(
     \bigvee_{L_I,i}\mathcal F_i
   \right).
\]

## 2. Point closures are exactly the join-irreducibles

The missing converse in Corollary 2.2 follows directly from anti-exchange.
Distinct point closures are distinct: if
(h(\{x\})=h(\{y\})) for distinct points outside (h(\varnothing)), then
anti-exchange at (h(\varnothing)) fails.

To prove that (h(\{x\})) is join-irreducible, suppose it were generated
by proper closed subsets.  Choose a minimal
(S\subseteq h(\{x\})\setminus\{x\}) such that (x\in h(S)), take
(y\in S), and put (C=h(S\setminus\{y\})).  Then

\[
 x\in h(C\cup\{y\}),
 \qquad
 y\in h(C\cup\{x\}),
\]

contradicting anti-exchange.  Since every closed set is the join of the
point closures it contains, these are all join-irreducibles.

## 3. The tight-pair embedding

There is a canonical order-reflecting complete join-embedding

\[
 \Delta:L_I(A)\longrightarrow L_Q(A)\times L_S(A),
 \qquad
 \mathcal Z\longmapsto
 (\operatorname{Gen}\mathcal Z,\operatorname{Cogen}\mathcal Z).
\]

Its image consists exactly of the tight pairs ((\mathcal Q,\mathcal S))
satisfying

\[
 \mathcal Q=\operatorname{Gen}(\mathcal Q\cap\mathcal S),
 \qquad
 \mathcal S=\operatorname{Cogen}(\mathcal Q\cap\mathcal S).
\]

For join preservation, if
(J=\bigvee_{L_I,i}\mathcal Z_i) and
(U=\operatorname{add}\bigcup_i\mathcal Z_i), then
(U\subseteq J\subseteq\operatorname{Gen}U), so
(operatorname{Gen}J=\operatorname{Gen}U); the Cogen equality is dual.
Order reflection follows from
(mathcal Z=\operatorname{Gen}\mathcal Z\cap
\operatorname{Cogen}\mathcal Z).

In general, \(\Delta\) is not meet-preserving.  The conceptual contrast is

\[
 L_I(A)\hookrightarrow L_Q(A)\times L_S(A)
 \quad\text{with the same inclusion direction},
\]

whereas

\[
 PT(A)\hookrightarrow L_Q(A)\times L_S(A)^{\mathrm{op}}.
\]

This order reversal explains why the lattice of middles does not serve as
an ordered base for the pretorsion lattice.

## 4. Exact limitation on the relation to the global lattice

For every nonzero algebra,

\[
 (0,\operatorname{mod}A)
 <(\operatorname{mod}A,\operatorname{mod}A)
 <(\operatorname{mod}A,0)
\]

has middles (0,\operatorname{mod}A,0).  Hence the middle map is neither
monotone nor antitone, and equality of middles is not a lattice congruence.

The 13:10 note's phrase "not as a sublattice" was too absolute.  What is
proved is that the middle map is not a lattice quotient and that the two
canonical endpoint sections are not order embeddings in general (already
in (A_2)).  This does not rule out an accidental abstract sublattice
isomorphic to (L_I(A)).

## 5. Meet-semidistributivity can fail

For equioriented (A_3), use interval modules and put

\[
 a=\operatorname{add}M[2,2],\qquad
 b=\operatorname{add}M[2,3],\qquad
 c=\operatorname{add}M[1,2].
\]

Then (a\wedge b=0=a\wedge c), while a nonzero map
(M[2,3]\to M[1,2]) has image (M[2,2]).  Therefore

\[
 a\wedge(b\vee c)=a\ne0.
\]

The fixed verifier and paired artifacts are:

- `experiments/pretorsion-partner/image_middle_a3_meet_sd_failure.py`;
- `data/pretorsion-partner/image_middle_a3_meet_sd_failure.json`;
- `results/pretorsion-partner/image_middle_a3_meet_sd_failure.md`.

Exact command:

```text
bash tools/uv-run python experiments/pretorsion-partner/image_middle_a3_meet_sd_failure.py
```

All checks pass.  Thus (L_I(A)) is always join-semidistributive in finite
representation type, but need not be meet-semidistributive.

## Proposed ledger changes

- Record the tight-pair complete join-embedding
  (\Delta:L_I\hookrightarrow L_Q\times L_S) and its image.
- Use the nonmonotone three-element chain above to state precisely that the
  middle partition is not a lattice congruence; replace any absolute
  "not a sublattice" wording by the canonical-section limitation.
- Add the certified equioriented-(A_3) meet-semidistributivity
  counterexample for (L_I(A)).
