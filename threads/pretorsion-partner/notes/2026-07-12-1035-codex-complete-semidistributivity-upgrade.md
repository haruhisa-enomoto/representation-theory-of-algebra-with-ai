Date: 2026-07-12 10:35 JST
Agent: codex
Type: proof

# Complete semidistributivity of fixed-middle fibers

## Upgrade

The binary alternating-trace/reject proof in
`2026-07-12-1027-codex-fixed-middle-semidistributivity.md` has an
arbitrary-family strengthening.  For every finite-dimensional algebra \(A\)
and every image-closed middle \(\mathcal Z\), the complete fixed-middle
lattice is **completely semidistributive**, not merely semidistributive.

The new observation is to replace alternation between two trace or reject
operators by all finite words in an arbitrary family of operators, and then
choose a word whose output has minimal length.  Minimality forces that output
to be fixed by every operator in the family.

Retain the notation

\[
 \alpha(\mathcal U)=\{Y:t_{\mathcal U}(Y)\in\mathcal Z\},
 \qquad
 \beta(\mathcal G)=\{X:X/r_{\mathcal G}(X)\in\mathcal Z\},              \tag{0.1}
\]

and write concepts as \((\mathcal U_i,\mathcal G_i)\), where
\(\mathcal G_i=\alpha(\mathcal U_i)\) and
\(\mathcal U_i=\beta(\mathcal G_i)\).  We use the safe identities

\[
 \mathcal U_i\cap\operatorname{Cogen}\mathcal Z=\mathcal Z,
 \qquad
 \operatorname{Gen}\mathcal Z\cap\mathcal G_i=\mathcal Z.             \tag{0.2}
\]

## 1. Complete join-semidistributivity

### Theorem 1.1

Let \(a=(\mathcal T,\mathcal F)\), and let
\(b_i=(\mathcal U_i,\mathcal G_i)\), \(i\in I\), be a nonempty family of
fixed-middle concepts.  If \(a\vee b_i\) is independent of \(i\), then

\[
 a\vee\left(\bigwedge_{i\in I}b_i\right)=a\vee b_i
 \quad\text{for every }i.                              \tag{1.1}
\]

Proof.  Comparing second coordinates of the joins gives a common class

\[
 \mathcal F\cap\mathcal G_i=\mathcal K                 \tag{1.2}
\]

for every \(i\).  Set

\[
 \mathcal U=\bigcap_i\mathcal U_i.
\]

The concept formulas reduce (1.1) to

\[
 \mathcal F\cap\alpha(\mathcal U)=\mathcal K.          \tag{1.3}
\]

The inclusion \(\mathcal K\subseteq
\mathcal F\cap\alpha(\mathcal U)\) follows from antitonicity of \(\alpha\).
For the reverse inclusion, take

\[
 Y\in\mathcal F\cap\alpha(\mathcal U)
\]

and suppose \(Y\notin\mathcal K\).  Since \(Y\in\mathcal F\), (1.2) says
that \(Y\notin\mathcal G_i\) for every \(i\).

Consider all submodules obtained by applying a nonempty finite word of trace
operators to \(Y\):

\[
 t_{\mathcal U_{i_m}}\cdots t_{\mathcal U_{i_1}}(Y),
 \qquad m\geq1.                                         \tag{1.4}
\]

Every object in (1.4) belongs to \(\mathcal F\), because it is a submodule
of \(Y\).  Inductively, every such object lies outside every
\(\mathcal G_i\), and in particular outside \(\mathcal Z\).  Indeed, if
\(W\in\mathcal F\) lies outside all \(\mathcal G_i\), then

\[
 t_{\mathcal U_j}(W)\notin\mathcal Z
\]

because \(W\notin\alpha(\mathcal U_j)\).  This trace belongs to
\(\mathcal U_j\cap\mathcal F\), so it is not in
\(\mathcal G_j\), whose intersection with \(\mathcal U_j\) is
\(\mathcal Z\).  Equation (1.2) then shows that it is outside every
\(\mathcal G_i\).

Choose an output \(W\) of (1.4) having minimal composition length as a
module.  For every \(i\), the module

\[
 t_{\mathcal U_i}(W)
\]

is another output of (1.4), is outside \(\mathcal Z\), and is a submodule
of \(W\).  Minimality forces equality:

\[
 t_{\mathcal U_i}(W)=W
 \quad\text{for every }i.                              \tag{1.5}
\]

Traces belong to the quotient-closed class whose trace is taken, so (1.5)
gives

\[
 W\in\bigcap_i\mathcal U_i=\mathcal U.                 \tag{1.6}
\]

Moreover \(W\subseteq Y\), and hence

\[
 W\subseteq t_{\mathcal U}(Y)\in\mathcal Z.
\]

Thus \(W\in\operatorname{Cogen}\mathcal Z\).  Combining this with
\(W\in\mathcal U_i\) for any \(i\) and the first identity in (0.2) gives
\(W\in\mathcal Z\), contradicting the construction.  This proves (1.3).
\(\square\)

## 2. Complete meet-semidistributivity

### Theorem 2.1

Let \(a=(\mathcal T,\mathcal F)\), and let
\(b_i=(\mathcal U_i,\mathcal G_i)\), \(i\in I\), be a nonempty family.  If
\(a\wedge b_i\) is independent of \(i\), then

\[
 a\wedge\left(\bigvee_{i\in I}b_i\right)=a\wedge b_i
 \quad\text{for every }i.                              \tag{2.1}
\]

Proof.  Equality of the meets gives a common first half

\[
 \mathcal T\cap\mathcal U_i=\mathcal L                \tag{2.2}
\]

for every \(i\).  Put \(\mathcal G=\bigcap_i\mathcal G_i\).  It is enough
to prove

\[
 \mathcal T\cap\beta(\mathcal G)=\mathcal L.           \tag{2.3}
\]

Only the inclusion from left to right needs proof.  Take

\[
 X\in\mathcal T\cap\beta(\mathcal G)
\]

and suppose \(X\notin\mathcal L\).  Since \(X\in\mathcal T\), (2.2) says
that \(X\notin\mathcal U_i\) for every \(i\).

Consider all objects reachable from \(X\) by a nonempty finite word of
reject quotients

\[
 W\longmapsto W/r_{\mathcal G_i}(W).                   \tag{2.4}
\]

Every reachable object belongs to \(\mathcal T\), since it is a quotient of
\(X\).  Inductively, it lies outside every \(\mathcal U_i\) and outside
\(\mathcal Z\).  Namely, if \(W\in\mathcal T\) is outside every
\(\mathcal U_i\), then

\[
 W/r_{\mathcal G_j}(W)\notin\mathcal Z
\]

because \(W\notin\beta(\mathcal G_j)\).  The quotient belongs to
\(\mathcal G_j\cap\mathcal T\), so it is outside \(\mathcal U_j\); (2.2)
then puts it outside every \(\mathcal U_i\).

Choose a reachable object \(W\) of minimal length.  For every \(i\), its
\(\mathcal G_i\)-reject quotient is another non-\(\mathcal Z\) reachable
object of no greater length.  Hence the quotient map is an isomorphism:

\[
 W\cong W/r_{\mathcal G_i}(W)\in\mathcal G_i.           \tag{2.5}
\]

Full subcategories are isomorphism-closed, so

\[
 W\in\bigcap_i\mathcal G_i=\mathcal G.                 \tag{2.6}
\]

The composite \(X\twoheadrightarrow W\) is an epimorphism.  Since
\(X\in\beta(\mathcal G)\), the quotient

\[
 X/r_{\mathcal G}(X)
\]

belongs to \(\mathcal Z\).  The map to \(W\in\mathcal G\) kills the
\(\mathcal G\)-reject, so \(W\) is a quotient of this \(\mathcal Z\)-object.
Thus \(W\in\operatorname{Gen}\mathcal Z\).  Together with
\(W\in\mathcal G_i\) and the second identity in (0.2), this forces
\(W\in\mathcal Z\), a contradiction.  This proves (2.3). \(\square\)

## 3. Scope and consequences

The empty-family cases in the definition of complete semidistributivity are
vacuous; the proofs above handle every nonempty family.  The only finiteness
used is that each individual module has finite length, which supplies a
minimal length among the finite trace words or reject-quotient words.  The
indexing family and the algebra's representation type may both be infinite.

Thus every fixed-middle fiber is a complete, completely semidistributive
lattice.  This is formally as strong as the semidistributivity property of
ordinary torsion-class lattices, but here it is obtained without an extension
closure or filtration formula.

Complete semidistributivity alone does not assert algebraicity,
co-algebraicity, weak atomicity, or the existence of canonical
representations for every element in infinite type.  Those are separate
questions.  In representation-finite type the lattice is finite, so the
canonical join/meet and \(\kappa\)-consequences recorded in the 10:27 note
apply.

## Proposed ledger changes

- Strengthen the proposed row 38 upgrade from binary semidistributivity to
  complete semidistributivity of every fixed-middle fiber, for every
  finite-dimensional algebra.
- Add bialgebraicity/weak atomicity and completely irreducible labels in
  infinite representation type to Frontier 7; they do not follow formally
  from the present theorem.
