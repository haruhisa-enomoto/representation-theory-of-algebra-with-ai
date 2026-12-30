Date: 2026-07-12 10:27 JST
Agent: codex
Type: proof

# Semidistributivity of every fixed-middle fiber

## Outcome

Let \(A\) be a finite-dimensional algebra over an arbitrary field, and let
\(\mathcal Z\subseteq\operatorname{mod}A\) be a full additive,
summand-closed, image-closed subcategory.  The complete lattice of pretorsion
theories with middle \(\mathcal Z\) is both join- and
meet-semidistributive.  No representation-finiteness assumption is needed.

The proof uses the module structure that is absent from a general formal
concept lattice.  Join-semidistributivity follows from an alternating trace
descent; meet-semidistributivity follows from the dual alternating reject
descent.  Finite length forces each descent to stabilize.

## 1. Setup

Use the safe intervals and relative polarity from the fixed-middle
concept-lattice theorem:

\[
 \alpha(\mathcal U)
 =\{Y:t_{\mathcal U}(Y)\in\mathcal Z\},
 \qquad
 \beta(\mathcal G)
 =\{X:X/r_{\mathcal G}(X)\in\mathcal Z\}.              \tag{1.1}
\]

A concept is a pair \((\mathcal U,\mathcal G)\) satisfying

\[
 \mathcal G=\alpha(\mathcal U),
 \qquad
 \mathcal U=\beta(\mathcal G).                         \tag{1.2}
\]

Every half in the safe intervals satisfies

\[
 \mathcal U\cap\operatorname{Cogen}\mathcal Z=\mathcal Z,
 \qquad
 \operatorname{Gen}\mathcal Z\cap\mathcal G=\mathcal Z. \tag{1.3}
\]

The concept-lattice operations are

\[
 \bigwedge_i(\mathcal U_i,\mathcal G_i)
 =\left(\bigcap_i\mathcal U_i,
         \alpha\!\left(\bigcap_i\mathcal U_i\right)\right),            \tag{1.4}
\]

\[
 \bigvee_i(\mathcal U_i,\mathcal G_i)
 =\left(\beta\!\left(\bigcap_i\mathcal G_i\right),
         \bigcap_i\mathcal G_i\right).                                \tag{1.5}
\]

We order concepts by inclusion of the first coordinate, equivalently reverse
inclusion of the second.

## 2. Alternating traces and join-semidistributivity

### Theorem 2.1

The fixed-middle lattice satisfies

\[
 a\vee b=a\vee c
 \quad\Longrightarrow\quad
 a\vee(b\wedge c)=a\vee b.                              \tag{2.1}
\]

Proof.  Write

\[
 a=(\mathcal T,\mathcal F),\qquad
 b=(\mathcal U,\mathcal G),\qquad
 c=(\mathcal V,\mathcal H),
\]

and suppose \(a\vee b=a\vee c\).  Comparing the second coordinates in
(1.5) gives

\[
 \mathcal F\cap\mathcal G
 =\mathcal F\cap\mathcal H.                             \tag{2.2}
\]

By (1.4)--(1.5), it is enough to prove

\[
 \mathcal F\cap\alpha(\mathcal U\cap\mathcal V)
 =\mathcal F\cap\mathcal G.                             \tag{2.3}
\]

Antitonicity of \(\alpha\) gives the inclusion from right to left.  For the
reverse inclusion, take

\[
 Y\in\mathcal F\cap\alpha(\mathcal U\cap\mathcal V)
\]

and suppose, for a contradiction, that \(Y\notin\mathcal G\).  Define a
descending chain of canonical submodules

\[
 P_0=t_{\mathcal U}(Y),\qquad
 Q_i=t_{\mathcal V}(P_i),\qquad
 P_{i+1}=t_{\mathcal U}(Q_i).                            \tag{2.4}
\]

We claim inductively that

\[
 P_i\in(\mathcal U\cap\mathcal F)\setminus\mathcal Z,
 \qquad
 Q_i\in(\mathcal V\cap\mathcal F)\setminus\mathcal Z.  \tag{2.5}
\]

Indeed, \(Y\notin\mathcal G=\alpha(\mathcal U)\) makes
\(P_0\notin\mathcal Z\).  Traces belong to their quotient-closed class, and
\(\mathcal F\) is submodule-closed, so
\(P_0\in\mathcal U\cap\mathcal F\).  Since
\(\mathcal U\cap\mathcal G=\mathcal Z\), we have
\(P_0\notin\mathcal G\).  Equation (2.2), together with
\(P_0\in\mathcal F\), gives \(P_0\notin\mathcal H\).  Hence

\[
 Q_0=t_{\mathcal V}(P_0)\notin\mathcal Z.
\]

Now \(Q_0\in\mathcal V\cap\mathcal F\), so
\(Q_0\notin\mathcal H\); using (2.2) again gives
\(Q_0\notin\mathcal G\).  Therefore
\(P_1=t_{\mathcal U}(Q_0)\notin\mathcal Z\).  This argument repeats and
proves (2.5).

The inclusions in (2.4) give

\[
 P_0\supseteq Q_0\supseteq P_1\supseteq Q_1\supseteq\cdots.             \tag{2.6}
\]

Finite length makes the sequence of lengths stabilize.  Thus for some \(i\)
the literal inclusions through a full step have equal length:

\[
 P_i=Q_i=P_{i+1}=:W
\]

as submodules of \(Y\).  It follows from (2.4)--(2.5) that

\[
 W\in(\mathcal U\cap\mathcal V\cap\mathcal F)
       \setminus\mathcal Z.                             \tag{2.7}
\]

But \(W\subseteq t_{\mathcal U\cap\mathcal V}(Y)\), and the latter object
belongs to \(\mathcal Z\) because
\(Y\in\alpha(\mathcal U\cap\mathcal V)\).  Hence
\(W\in\operatorname{Cogen}\mathcal Z\).  Together with
\(W\in\mathcal U\), the first safe identity in (1.3) forces
\(W\in\mathcal Z\), contradicting (2.7).  Thus \(Y\in\mathcal G\), and
(2.3) follows. \(\square\)

The finite-length point used above is elementary but important: a trace is a
finite sum of images, so it is an object of the additive quotient-closed
class whose trace is being taken.

## 3. Alternating rejects and meet-semidistributivity

### Theorem 3.1

The fixed-middle lattice satisfies

\[
 a\wedge b=a\wedge c
 \quad\Longrightarrow\quad
 a\wedge(b\vee c)=a\wedge b.                            \tag{3.1}
\]

Proof.  Use the notation of Theorem 2.1 and suppose
\(a\wedge b=a\wedge c\).  Comparing first coordinates in (1.4) gives

\[
 \mathcal T\cap\mathcal U
 =\mathcal T\cap\mathcal V.                             \tag{3.2}
\]

It is enough to prove

\[
 \mathcal T\cap\beta(\mathcal G\cap\mathcal H)
 =\mathcal T\cap\mathcal U.                             \tag{3.3}
\]

The inclusion from right to left is antitonicity of \(\beta\).  Take

\[
 X\in\mathcal T\cap\beta(\mathcal G\cap\mathcal H)
\]

and suppose \(X\notin\mathcal U\).  Starting from \(X\), form alternating
reject quotients

\[
 X\twoheadrightarrow P_0=X/r_{\mathcal G}(X)
 \twoheadrightarrow Q_0=P_0/r_{\mathcal H}(P_0)
 \twoheadrightarrow P_1=Q_0/r_{\mathcal G}(Q_0)
 \twoheadrightarrow\cdots.                              \tag{3.4}
\]

The dual of the induction in Section 2 gives

\[
 P_i\in(\mathcal G\cap\mathcal T)\setminus\mathcal Z,
 \qquad
 Q_i\in(\mathcal H\cap\mathcal T)\setminus\mathcal Z.  \tag{3.5}
\]

For completeness, \(P_0\in\mathcal G\cap\mathcal T\): reject quotients
belong to the submodule-closed reject class, and \(\mathcal T\) is
quotient-closed.  It is outside \(\mathcal Z\), since otherwise
\(X\in\beta(\mathcal G)=\mathcal U\).  Thus
\(P_0\notin\mathcal U\), and (3.2) gives
\(P_0\notin\mathcal V\).  Therefore its \(\mathcal H\)-reject quotient is
outside \(\mathcal Z\), producing \(Q_0\).  Now
\(Q_0\in\mathcal H\cap\mathcal T\), so
\(Q_0\notin\mathcal V\), and (3.2) gives
\(Q_0\notin\mathcal U\).  The induction continues.

Lengths cannot decrease forever.  Once they stabilize through a full
\(\mathcal G,\mathcal H\)-step, the corresponding epimorphisms in (3.4) are
isomorphisms.  Taking the stabilized \(P_i\) as \(W\), we obtain a nonzero
quotient

\[
 X\twoheadrightarrow W,
 \qquad
 W\in(\mathcal G\cap\mathcal H)\setminus\mathcal Z.     \tag{3.6}
\]

Here successive reject quotients are only isomorphic at stabilization, not
literally equal; full subcategories are closed under isomorphism.

Since \(X\in\beta(\mathcal G\cap\mathcal H)\), the quotient

\[
 X/r_{\mathcal G\cap\mathcal H}(X)
\]

belongs to \(\mathcal Z\).  The epimorphism in (3.6), whose target lies in
\(\mathcal G\cap\mathcal H\), kills this reject.  Thus \(W\) is a quotient
of a \(\mathcal Z\)-object, so
\(W\in\operatorname{Gen}\mathcal Z\).  Together with
\(W\in\mathcal G\), the second identity in (1.3) forces
\(W\in\mathcal Z\), contradicting (3.6).  This proves (3.3). \(\square\)

The finite-length fact dual to the trace statement is that the joint kernel
defining a reject is already the intersection of finitely many kernels.  The
reject quotient consequently embeds in a finite direct sum of objects of the
submodule-closed reject class and belongs to that class.

## 4. Consequences in finite representation type

If \(A\) is representation-finite, every fixed-middle fiber is a finite
semidistributive lattice.  Consequently every element has canonical join and
meet representations, and the standard \(\kappa\)-bijection identifies its
join-irreducibles with its meet-irreducibles.

There is also a useful one-module lift of every irreducible.  Let

\[
 c=\beta\alpha
\]

on the finite interval
\([\operatorname{Gen}\mathcal Z,\mathcal T^+]\subseteq L_Q(A)\).  The map
\(c\) onto its fixed-point lattice preserves joins.  If \(p\) is a
join-irreducible fixed point, choose an inclusion-minimal \(\mathcal U\) with
\(c(\mathcal U)=p\).  If
\(\mathcal U=\mathcal U_1\vee\mathcal U_2\) with both terms smaller, then

\[
 p=c(\mathcal U_1)\vee c(\mathcal U_2),
\]

contradicting join-irreducibility and minimality.  Hence \(\mathcal U\) is
join-irreducible in the interval.  Since every quotient-closed category is
the join of the one-object closures of its indecomposables over the interval
bottom, there is an indecomposable \(M\) such that

\[
 \mathcal U=\operatorname{Gen}(\mathcal Z\cup\{M\}),
 \qquad
 p=c\!\left(\operatorname{Gen}(\mathcal Z\cup\{M\})\right).             \tag{4.1}
\]

Dually, every meet-irreducible has a representative obtained from
\(\operatorname{Cogen}(\mathcal Z\cup\{N\})\) for one indecomposable
\(N\), followed by the closure \(d=\alpha\beta\) on the second safe
interval.  Formula (4.1) is a surjective labeling, not yet a classification:
different modules may have the same image, and not every one-module image
need be irreducible.  Determining the exact survival/identification relation
is the next irreducible problem.

## Proposed ledger changes

- Upgrade row 38: every fixed-middle fiber is meet- and
  join-semidistributive for every finite-dimensional algebra.  The prior
  fourteen-case computation becomes a corroborating exact audit rather than
  the evidence for a conjecture.
- In finite representation type, record canonical join/meet representations,
  the \(\kappa\)-bijection, and the one-indecomposable surjective labeling of
  the irreducibles in (4.1) and its dual.
- Replace Frontier 7's semidistributivity question by the exact
  survival/identification problem for the one-module labels and the resulting
  congruence theory.
