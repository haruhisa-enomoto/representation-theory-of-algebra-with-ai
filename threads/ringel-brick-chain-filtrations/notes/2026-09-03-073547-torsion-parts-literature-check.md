# Literature check: torsion parts of a fixed module

Date: 2026-09-03T07:35:47+09:00
Agent: Claude (Fable 5.1)

## Purpose

Owner asked whether the core of claim 8 (a module has only finitely many
submodules `U` with `Hom(U, M/U) = 0`, equivalently only finitely many
torsion parts `t_T(M)` as `T` ranges over all torsion classes) is already
known, in particular in the Iyama school.  Sources checked from local
versioned arXiv TeX unless stated.

## Findings

1. **Pavon, arXiv:2509.12983v2 (2026-04-07), "Detecting derived
   equivalences with the CHZ criterion".**  Defines for an object `M` the
   set `tM` of torsion parts and the partition of `tors(A)` into intervals
   `tors(M/e)` (TeX lines 340--366), and asks explicitly (TeX lines
   1087--1090):

   > Question. Is the set `tM` finite for every finitely generated module `M`
   > over an artin algebra?

   He proves finiteness only for commutative noetherian rings and for `M`
   projective or injective over a hereditary artin algebra (via finitely many
   isoclasses of submodules), and remarks that the 3-Kronecker tree module of
   type (2,2) has infinitely many nonisomorphic submodules, none of which is a
   torsion part.  His Corollary `derived-partition` (TeX lines 936--950): for
   an artin algebra with `gldim <= 2` and `M = A + DA`, each interval
   `tors(M/e)` lies inside or outside the set `tors^d(A)` of torsion pairs
   whose HRS tilt induces derived equivalence.  Claim 8's Proposition 2.2
   answers his question affirmatively for finite-dimensional algebras over a
   field, and therefore gives: for such `A` with `gldim A <= 2`, `tors^d(A)`
   is a finite union of intervals of `tors A`.  No citing work answers the
   question (OpenAlex and Semantic Scholar report zero forward citations).

2. **Pavon, arXiv:2312.04384v1, JPAA 2024, "Torsion-simple objects".**
   Lemma `torsion-characterisation`: `tM = {U <= M : Hom(U, M/U) = 0}`.
   This is exactly the solid-submodule reformulation.  Torsion-simple means
   `tM = {0, M}`; finite-length torsion-simple objects are those with a single
   simple composition factor up to isomorphism.  No finiteness statement for
   general `tM`.

3. **Asai--Iyama, arXiv:2404.13232v3 (2026-03-06), "M-TF equivalences".**
   Coarsens TF equivalence on the dual real Grothendieck group by the
   semistable torsion parts `t_theta M`, `w_theta M`, `f_theta M` of a fixed
   `M`; proves the closures form a finite complete generalized fan, the
   normal fan of the Newton polytope `N(M)`.  Only semistable (numerical)
   torsion pairs are considered; general torsion classes appear only through
   two-term silting.  No mention of Ringel, brick chain filtrations, or
   Grassmannian tangent spaces.

4. **Fei, arXiv:1909.10151v3 (IMRN 2022), "Combinatorics of
   F-polynomials", and arXiv:1911.10513v6 (JLMS 2023).**  Vertices of the
   Newton polytope `N(M)` are exactly the dimension vectors of stability
   torsion parts `t_delta(M)`, `t^v_delta(M)`; each is the unique
   subrepresentation of its dimension vector and satisfies `Hom(L, M/L) = 0`
   (1911.10513v6 TeX lines 1215--1216, citing 1909.10151 Lemma 4.1 and
   Proposition 4.7).  This is the stability-detected half of the picture.
   The converse fails: for Kronecker `M = R_a + R_b` with `a != b`, the solid
   submodule `R_a` is not `t_theta(M)` for any `theta`, since `R_a` and `R_b`
   have equal dimension vectors.  So general torsion parts strictly refine
   the Newton-polytope vertices, and finiteness of general torsion parts is
   not a consequence of Fei's or Asai--Iyama's finiteness.

5. **Treffinger, arXiv:1810.06322v6 (JPAA 2024).**  Chains of torsion
   classes induce HN filtrations of every object.  No finiteness statement
   for a fixed object over all chains.

6. **DIRRT, arXiv:1711.01785v2.**  Brick labelling of `Hasse(tors A)`; no
   statement about torsion parts of a fixed module.

## Assessment

The statement "a finite-dimensional module has only finitely many torsion
parts over all torsion classes" appears to be new and answers an explicit
2026 question of Pavon.  The isolated-point mechanism is not used in any
source found.  The natural next paper framing is therefore the
torsion-part theorem, with Ringel's questions and Pavon's question and the
`tors^d` corollary as applications, and Fei / Asai--Iyama as the
stability-side comparison.

## Canonical implications

- Claim 8 now has a second named application (Pavon's question); no status
  change.
