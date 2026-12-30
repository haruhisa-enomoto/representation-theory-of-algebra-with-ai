Date: 2026-07-12 10:26 JST
Agent: codex
Type: proof

# The complete lattice of pretorsion theories

## Outcome

Let \(A\) be a finite-dimensional algebra over an arbitrary field; no
representation-finiteness assumption is made.  This note proves that
\(PT(A)\) is a complete lattice.  The key new input is a pointwise
finite-character lemma: an arbitrary intersection of partners of a fixed
first half is again a partner, and on each individual finite-dimensional
module its reject is already computed by a finite subfamily.  The dual
statement holds for partners of a fixed second half.

Combining these arbitrary partner intersections with the arbitrary-family
version of Lemma M' gives explicit formulas for all meets and joins.  It also
upgrades the fixed-middle result: every fixed-middle fiber is closed under all
nonempty ambient meets and joins, for every finite-dimensional algebra.

Throughout, intersections and lattice joins are taken among full additive,
summand-closed subcategories.

## 1. Arbitrary intersections of partners

Fix \(\mathcal T\in L_Q(A)\), and let
\((\mathcal T,\mathcal F_i)\), \(i\in I\), be an arbitrary family of
pretorsion theories.  Put

\[
 \mathcal F=\bigcap_{i\in I}\mathcal F_i.
\]

For a finite subset \(J\subseteq I\), write

\[
 \mathcal F_J=\bigcap_{j\in J}\mathcal F_j,
 \qquad r_J=r_{\mathcal F_J}.
\]

The finite partner-intersection theorem (ledger row 13) says that
\((\mathcal T,\mathcal F_J)\) is pretorsion.  Here the empty intersection is
\(\operatorname{mod}A\), which is also a partner of \(\mathcal T\).

### Lemma 1.1: pointwise finite character

For every \(X\in\operatorname{mod}A\), there is a finite
\(J_X\subseteq I\) such that

\[
 r_{\mathcal F}(X)=r_{J_X}(X).                         \tag{1.1}
\]

Proof.  If \(J\subseteq K\), then
\(\mathcal F_K\subseteq\mathcal F_J\), and therefore

\[
 r_J(X)\subseteq r_K(X).
\]

The finite subsets of \(I\) are directed under union.  Since \(X\) is
finite-dimensional, choose a finite \(J_0\) for which
\(\dim r_{J_0}(X)\) is maximal, and put \(R=r_{J_0}(X)\).  Directedness and
maximality give

\[
 r_{J_0\cup\{i\}}(X)=R                              \tag{1.2}
\]

for every \(i\in I\).

The reject quotient by a submodule-closed additive class belongs to that
class: finite length realizes the joint kernel defining the reject using
finitely many maps, and embeds the quotient in a finite direct sum of objects
of the class.  Applying this to \(\mathcal F_{J_0\cup\{i\}}\) gives

\[
 X/R\in\mathcal F_{J_0\cup\{i\}}\subseteq\mathcal F_i
\]

for every \(i\).  Hence \(X/R\in\mathcal F\), and the quotient map implies
\(r_{\mathcal F}(X)\subseteq R\).  Conversely,
\(\mathcal F\subseteq\mathcal F_{J_0}\) implies
\(R\subseteq r_{\mathcal F}(X)\).  This proves (1.1).  Notice that \(J_X\)
may depend on \(X\); no uniform finite subfamily is asserted. \(\square\)

### Theorem 1.2: arbitrary partner intersections

The pair \((\mathcal T,\bigcap_i\mathcal F_i)\) is a pretorsion theory.

Proof.  Fix \(X\), and choose \(J_0\) as in Lemma 1.1, so that
\(r_{\mathcal F}(X)=r_{J_0}(X)=R\).  Functoriality of the reject along
\(t_{\mathcal T}(X)\hookrightarrow X\) and the inclusion
\(\mathcal F\subseteq\mathcal F_{J_0}\) give

\[
 r_{\mathcal F}(t_{\mathcal T}X)
 \subseteq r_{\mathcal F}(X)=R,
 \qquad
 r_{\mathcal F}(t_{\mathcal T}X)
 \supseteq r_{J_0}(t_{\mathcal T}X).
\]

The finite-intersection pair \((\mathcal T,\mathcal F_{J_0})\) is
pretorsion, so its reject identity yields

\[
 r_{J_0}(t_{\mathcal T}X)=r_{J_0}(X)=R.
\]

Thus

\[
 r_{\mathcal F}(t_{\mathcal T}X)=r_{\mathcal F}(X).   \tag{1.3}
\]

The other canonical compatibility is inherited from the same finite pair:

\[
 t_{\mathcal T}(X/r_{\mathcal F}X)
 =t_{\mathcal T}(X/r_{J_0}X)
 =t_{\mathcal T}(X)/r_{J_0}X
 =t_{\mathcal T}(X)/r_{\mathcal F}X.                  \tag{1.4}
\]

The exact criterion of ledger row 1 now proves that
\((\mathcal T,\mathcal F)\) is pretorsion. \(\square\)

Applying the usual module duality to Theorem 1.2 proves the dual statement:
arbitrary intersections of first-half partners of a fixed \(\mathcal F\) are
partners.

## 2. Complete partner lattices and constrained minima

For \(\mathcal G\in L_S(A)\), define

\[
 \operatorname{mp}_{\mathcal T}(\mathcal G)
 =\bigcap\{\mathcal F:(\mathcal T,\mathcal F)\in PT(A),
                         \ \mathcal G\subseteq\mathcal F\}.             \tag{2.1}
\]

The indexing family is nonempty because
\((\mathcal T,\operatorname{mod}A)\) is always pretorsion.  Theorem 1.2
therefore says that (2.1) is the unique least partner of \(\mathcal T\)
containing \(\mathcal G\).  Dually, for \(\mathcal H\in L_Q(A)\), let

\[
 \operatorname{mp}^{*}_{\mathcal F}(\mathcal H)
 =\bigcap\{\mathcal T:(\mathcal T,\mathcal F)\in PT(A),
                         \ \mathcal H\subseteq\mathcal T\}.             \tag{2.2}
\]

It follows at once that the partners of a fixed \(\mathcal T\), ordered by
inclusion, form a complete lattice:

\[
 \bigwedge_i\mathcal F_i=\bigcap_i\mathcal F_i,
 \qquad
 \bigvee_i\mathcal F_i
 =\operatorname{mp}_{\mathcal T}
    \left(\bigvee_{L_S(A),i}\mathcal F_i\right).        \tag{2.3}
\]

There is a dual formula for the first-half partners of fixed \(\mathcal F\).
In particular the formerly finite-type operators

\[
 \phi(\mathcal T)=\operatorname{mp}_{\mathcal T}(0),
 \qquad
 \psi(\mathcal F)=\operatorname{mp}^{*}_{\mathcal F}(0)                \tag{2.4}
\]

exist for every finite-dimensional algebra.  Their minimality formally gives

\[
 \psi(\phi(\mathcal T))\subseteq\mathcal T,
 \qquad
 \phi(\psi(\mathcal F))\subseteq\mathcal F.             \tag{2.5}
\]

This does not restore either false triple-composite identity recorded in
ledger row 14b.

## 3. Arbitrary-family Lemma M'

Let \((\mathcal T_i,\mathcal F_i)\), \(i\in I\), be any family of
pretorsion theories, and let
\((\mathcal T'',\mathcal F''')\) be a common lower bound.  Set

\[
 \widehat{\mathcal T}=\bigcap_i\mathcal T_i,
 \qquad
 \widehat{\mathcal Z}=\widehat{\mathcal T}\cap\mathcal F'''.          \tag{3.1}
\]

The proof of Lemma M' in the 09:40 note is pointwise and does not use that the
family is finite.  Here are the details.  Since
\(\mathcal T''\subseteq\widehat{\mathcal T}\), its upward reject lemma gives

\[
 r_{\mathcal F'''}(X)
 =r_{\mathcal F'''}(t_{\widehat{\mathcal T}}X)           \tag{3.2}
\]

for every \(X\).  We also have the reconstruction identity

\[
 \widehat{\mathcal T}
 =\{X:X/r_{\mathcal F'''}(X)\in\widehat{\mathcal Z}\}. \tag{3.3}
\]

The forward inclusion follows from quotient closure.  Conversely, suppose
the displayed quotient belongs to \(\widehat{\mathcal Z}\), hence to every
\(\mathcal T_i\).  Since
\(\mathcal F_i\subseteq\mathcal F'''\), the trace-trapping lemma applied to
\((\mathcal T_i,\mathcal F_i)\) gives \(X\in\mathcal T_i\) separately for
every \(i\).  Thus \(X\in\widehat{\mathcal T}\), proving (3.3).

The one-sided criterion from the same note says that reject compatibility
(3.2), together with reconstruction (3.3), forces the trace compatibility
and hence pretorsion.  Therefore

\[
 (\widehat{\mathcal T},\mathcal F''')\in PT(A).          \tag{3.4}
\]

The assertion also covers the empty family: then
\(\widehat{\mathcal T}=\operatorname{mod}A\), and (3.4) merely states that
\((\operatorname{mod}A,\mathcal F''')\) is pretorsion for a lower bound of
the empty family, which imposes no restriction.  This last phrasing is not
needed in the meet proof below; the empty meet is checked directly.

## 4. The global complete lattice

Order pretorsion theories by

\[
 (\mathcal T,\mathcal F)\leq(\mathcal T',\mathcal F')
 \quad\Longleftrightarrow\quad
 \mathcal T\subseteq\mathcal T',\quad
 \mathcal F\supseteq\mathcal F'.                       \tag{4.1}
\]

### Theorem 4.1

For every finite-dimensional algebra \(A\), \(PT(A)\) is a complete lattice.
For any family \((\mathcal T_i,\mathcal F_i)\),

\[
 \bigwedge_i(\mathcal T_i,\mathcal F_i)
 =\left(
     \bigcap_i\mathcal T_i,
     \operatorname{mp}_{\cap_i\mathcal T_i}
       \left(\bigvee_{L_S(A),i}\mathcal F_i\right)
   \right),                                             \tag{4.2}
\]

and

\[
 \bigvee_i(\mathcal T_i,\mathcal F_i)
 =\left(
     \operatorname{mp}^{*}_{\cap_i\mathcal F_i}
       \left(\bigvee_{L_Q(A),i}\mathcal T_i\right),
     \bigcap_i\mathcal F_i
   \right).                                             \tag{4.3}
\]

Proof of (4.2).  Put

\[
 \widehat{\mathcal T}=\bigcap_i\mathcal T_i,
 \qquad
 \mathcal G=\bigvee_{L_S(A),i}\mathcal F_i,
 \qquad
 \widehat{\mathcal F}=\operatorname{mp}_{\widehat{\mathcal T}}(\mathcal G).
\]

Then \((\widehat{\mathcal T},\widehat{\mathcal F})\) is a lower bound.  If
\((\mathcal T'',\mathcal F''')\) is any lower bound, then
\(\mathcal T''\subseteq\widehat{\mathcal T}\) and
\(\mathcal G\subseteq\mathcal F'''\).  Section 3 makes
\((\widehat{\mathcal T},\mathcal F''')\) a pretorsion theory.  Minimality in
(2.1) gives
\(\widehat{\mathcal F}\subseteq\mathcal F'''\), so

\[
 (\mathcal T'',\mathcal F''')
 \leq(\widehat{\mathcal T},\widehat{\mathcal F}).
\]

This is the meet universal property.  Formula (4.3) follows by duality.

For the empty family, (4.2) gives
\((\operatorname{mod}A,0)\), the top of \(PT(A)\), and (4.3) gives
\((0,\operatorname{mod}A)\), the bottom. \(\square\)

Thus the first-coordinate projection preserves arbitrary meets and the
second-coordinate projection sends arbitrary joins to intersections.

## 5. Fixed-middle fibers as ambient sublattices

Fix an image-closed \(\mathcal Z\), and take a nonempty family
\((\mathcal T_i,\mathcal F_i)\) with common middle \(\mathcal Z\).  Its
fixed-middle meet has first half \(\bigcap_i\mathcal T_i\), by the concept
lattice formula.  It is an ambient lower bound, so it lies below the ambient
meet.  Conversely, the ambient meet has second half containing every
\(\mathcal F_i\), and therefore contains \(\mathcal Z\).  Comparing the two
lower bounds shows that the ambient meet's middle is at once contained in and
contains \(\mathcal Z\).  It is consequently \(\mathcal Z\); reconstruction
from the fixed first half and middle identifies it with the fixed-middle
meet.  The dual argument handles joins.

Therefore every fixed-middle fiber is closed under every nonempty ambient
meet and join in \(PT(A)\).  The qualification ``nonempty'' is essential:
unless \(\mathcal Z\) is an extreme middle, the fiber does not contain the
ambient top and bottom.  This is the precise complete-lattice upgrade of the
finite-type ambient-sublattice statement in ledger row 38.

## Literature boundary

The complete lattices \(L_Q(A)\) and \(L_S(A)\) are part of the CFY framework.
The assertion that the two-sided pretorsion poset \(PT(A)\) is complete, the
pointwise finite-character lemma, and formulas (4.2)--(4.3) are not supplied
by that one-sided completeness result.

## Proposed ledger changes

- Upgrade row 13: partner sets are closed under arbitrary intersections for
  every finite-dimensional algebra; fixed-half partner posets are complete;
  \(\phi\), \(\psi\), and all constrained minima exist without
  representation-finiteness.
- Upgrade row 14a from computational evidence to `proved/agent` for both
  inclusions in (2.5).
- Upgrade row 25: \(PT(A)\) is a complete lattice for every finite-dimensional
  algebra, with the arbitrary meet and join formulas (4.2)--(4.3).
- Upgrade row 38: every fixed-middle fiber is closed under all nonempty
  ambient meets and joins, without representation-finiteness.
- Mark Frontier 1's representation-finiteness question resolved; retain the
  irreducible/congruence questions.
