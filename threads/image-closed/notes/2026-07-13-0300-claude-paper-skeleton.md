Date: 2026-07-13 03:00 JST
Agent: claude
Type: handoff

# Skeleton for the image-closed paper

Organizing the thread's 36 ledger rows into a paper plan, per the
owner's request to make the forthcoming "image-closed subcategory" paper
interesting. This is a NOTE (no TeX started — that needs explicit owner
authorization). Style constraints from the owner's standing feedback:
standard paper style, full definitions, proofs of basics, worked
examples and figures.

## Proposed arc

1. **Introduction.** The lattice L_I(A) of image-closed subcategories:
   the common roof of the classical subcategory zoo (Theorem ROOF's
   cube as Figure 1), and the pretorsion/torsion parallel:
   image-closed = middles of pretorsion theories (pretorsion-partner
   row 34) vs IE-closed = middles of (torsion, torsion-free) pairs
   (Enomoto–Sakai). Headline results: convex geometry (with the new
   general anti-exchange), the distributivity theorem in its three
   equivalent forms, the classification by extremal modules, and the
   dichotomies/refutations that contrast L_I with L_Q (BH fails,
   supersolvability conjecturally always holds).
2. **Foundations.** icl = Gen ∩ Cogen; epi–mono absorption; Prop AX
   (anti-exchange for every fin-dim A — Lemma AE + the two-module
   radical iteration); rep-finite: convex geometry, grading,
   join-irreducibles = matrix-subquotient cones; self-duality
   R_I(A;q) = R_I(A^op;q) ("OP is free"). Worked example: equioriented
   A₃ with the 56-element lattice as a figure.
3. **Deletability and classification.** Lemma SP; Theorem D
   (ex = sp ∪ si); Theorem CL (image-closed ↔ free extremal modules;
   pair form Gen(sp) ∩ Cogen(si); Gen Z = Fac(⊕sp), Cogen Z = Sub(⊕si));
   canonical join representations (CJR-I), circuit anatomy, independence
   number α-I.
4. **The distributivity theorem.** Theorem F1 (nested cones +
   primeness), Theorem F1-U (U_x-form), Theorem SD-I / CON-I / LOC
   (meet-SD, congruence-Boolean, unique-copoint equivalents); Lemma CP.
   CFY comparison and the independence examples (E1/E2/E3).
5. **Classifications of the distributive/Boolean classes.** Theorem B +
   B-C (Boolean = products of kA₁/kA₂/kA₃-zigzag); Corollary H′
   (hereditary, all representation types); F1.2 (Nakayama); Theorem T +
   RD-C (rad²-zero via the transport theorem — its own section: the
   dictionary, cone transport, μ-transport data); the loop-trap family
   (Λ₂ distributive, Λ₃/B₂ not; primeness indispensable). Open: Loewy
   length ≥ 3 general case; Conjecture RF beyond the four classes.
6. **Rank combinatorics.** Corank-one coefficient; unimodality
   Conjecture U (22/22); Sperner Conjecture S-I (17/17 exact widths);
   BH refuted (loop-trap profiles); palindromy question; supersolvable
   Conjecture SS-I (14/14) and the contrast with L_Q's lollipop;
   realizability of dominance posets as the load-bearing question.
7. **The cube and the pretorsion connection.** Theorem ROOF in full;
   the middle map PT(A) ↠ L_I (non-monotone, concept-lattice fibers —
   citing pretorsion-partner); the E-face torsion world; wide/ICE
   placement. Type-A models (F5) as a closing section or a sequel.

## Selling points to emphasize

- One lattice, three characterizations of distributivity (module-side,
  locus-side, copoint-side), each CFY-parallel but genuinely new.
- The transport theorem: a rare exact reduction (rad²-zero →
  bipartite hereditary) at the level of cones and copoints.
- The refutations are as interesting as the theorems: BH and C2 fail,
  and the failures are structural (V-shaped dominance; two-socket
  crossing).
- Everything is machine-verified on a 22-algebra census with
  first-principles GF(2) computations (checks C0–C11) — reproducibility
  as a feature.

## What is still needed before drafting

Owner decisions: scope (include rad²-zero classification or defer to a
sequel?), whether Conjectures U/S-I/SS-I go in as conjectures with data
or wait for proofs, and TeX authorization. Mathematical gaps that would
strengthen the paper most: SS-I proof (F6), the type-A arc model (F5),
and the Loewy ≥ 3 classification.

## Proposed ledger changes

None (planning note). L5 resolution and the row-35 precision fix are
recorded directly in the ledger.
