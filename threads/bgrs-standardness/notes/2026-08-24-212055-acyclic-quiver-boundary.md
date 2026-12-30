Date: 2026-08-24T21:20:55+09:00
Agent: codex
Type: literature/theory

# The acyclic-quiver boundary and bypass coordinates

## Exact literature input

Let `A=kQ/I` be a finite-dimensional basic connected
representation-finite algebra over an algebraically closed field.  If `Q` has
no oriented cycle, then `A` is standard, with no restriction on the
characteristic.

This is a direct consequence of R. Martínez-Villa and J. A. de la Peña,
*The universal cover of a quiver with relations*, J. Pure Appl. Algebra 30
(1983), 277--292.  Their Proposition 4.4 identifies absence of oriented cycles
in the universal-cover quiver with Schurity of the covering category, and
Theorem 4.5 characterizes standard representation-finite algebras by the
existence of a representation-finite Schurian cover.  If `Q` is acyclic, every
quiver cover of `Q` is acyclic; the construction in the proof of Theorem 4.5
then supplies the required finite Schurian cover.  A reusable derivative is
`references/derived/text/martinezvilla-pena-universal-cover.txt`, especially
the paragraph containing Proposition 4.4 and Theorem 4.5 on source pages
290--291.

Evidence status: **proved/literature**.

This theorem predates the BGRS contour classification and proves the entire
triangular case independently of it.

## Elementary coordinate consequence

For an acyclic quiver, the changes between vertex-fixing presentations have a
particularly transparent form.  A *bypass* is a pair `(alpha,u)` consisting of
an arrow and a different parallel path.  The corresponding transvection sends

```text
alpha |-> alpha + t u
```

and fixes the other arrows.  A dilatation rescales arrows.  Patrick Le Meur,
*The universal cover of an algebra without double bypass*, J. Algebra 312
(2007), 330--353, Proposition 1.3, proves that every vertex-fixing
automorphism of the path category of an acyclic quiver is a product of
transvections and a dilatation.  The proposition and its proof are
characteristic-free; the characteristic-zero hypothesis in that paper enters
later, in the uniqueness of a preferred homotopy presentation.  The exact
source is the versioned arXiv source
`references/items/arxiv/math-0507513v4/source/section1.tex`, from the statement
of Proposition 1.3 through its proof.

Evidence status: **proved/literature**.

Thus the Fox substitutions used in the present campaign are not an ad hoc
choice in the acyclic case: they are the elementary coordinates of the full
presentation-change group.

## Boundary for the campaign

Any counterexample to characteristic-not-two standardness must therefore have
an oriented cycle in its ordinary quiver.  An oriented cycle automatically
creates a self-dependent bypass: if the cycle is written `u=v alpha` with
first arrow `alpha`, then `alpha` is parallel to the longer path obtained by
going once around the cycle and traversing `alpha` again.  In Le Meur's
terminology this is already a double bypass.

This does not prove that the remaining orbit is a bicycle.  It does show that
there are only two conceptual regimes:

1. **unfolded/acyclic:** transvections are triangular and standardness is
   already known in all characteristics;
2. **self-folded:** an oriented cycle makes a correction feed back into an
   arrow occurring in its own bypass path, so an exact coordinate change is a
   truncated one-variable conjugacy or power-map problem.

The order-`q` bicycle block recorded earlier is precisely the minimal
self-folded regime.  Its diagonal entry `q` is the derivative of the local
power map.  The remaining proof obligation is to show that a minimal
self-folded relation-functional orbit obstruction in a representation-finite
ray category reduces to such a bicycle (or otherwise supplies a forbidden
closed chain/critical cover).  This is strictly narrower than classifying all
non-deep contours.

## Canonical implications

- The campaign may assume that the ordinary quiver contains an oriented cycle
  after disposing of the acyclic case by the independent 1983 theorem.
- Every unresolved correction block has a genuinely self-dependent bypass;
  ordinary acyclic transvection algebra cannot be the source of a
  characteristic obstruction.
- The next bridge should be formulated as a minimal self-folding theorem, not
  as a classification of individual contour shapes.
