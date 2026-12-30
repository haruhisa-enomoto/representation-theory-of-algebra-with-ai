Date: 2026-07-12 10:44 JST
Agent: codex
Type: proof

# Fixed-half partner lattices are contracted convex geometries

## Outcome

Fix a quotient-closed class \(\mathcal T\).  The partners of
\(\mathcal T\) admit an exact description that is valid for every
finite-dimensional algebra, without representation-finiteness.  Let

\[
 \mathcal F_0=\phi(\mathcal T),
 \qquad
 \mathcal Z_0=\mathcal T\cap\mathcal F_0.              \tag{0.1}
\]

A full additive \(\mathcal Z\subseteq\mathcal T\) is the middle of a
pretorsion theory with first half \(\mathcal T\) if and only if

\[
 \mathcal Z_0\subseteq\mathcal Z,
 \qquad
 \mathcal Z=\mathcal T\cap\operatorname{Cogen}\mathcal Z.              \tag{0.2}
\]

Equivalently, \(\mathcal Z=\mathcal T\cap\mathcal G\) for some
\(\mathcal G\in L_S(A)\), and \(\mathcal Z\) contains \(\mathcal Z_0\).
The partner is then uniquely

\[
 \mathcal F=\alpha_{\mathcal Z}(\mathcal T)
 =\{Y:t_{\mathcal T}(Y)\in\mathcal Z\}.                \tag{0.3}
\]

For representation-finite \(A\), condition (0.2) says that the fixed-half
partner lattice is the contraction at \(\mathcal Z_0\) of the restriction
of the submodule convex geometry \(L_S(A)\) to \(\operatorname{ind}\mathcal T\).
Consequently every fixed-half partner lattice is a finite convex-geometry
lattice, hence graded and join-semidistributive.  This proves the grading
conjecture in ledger row 33.  The dual statement holds for partners of a
fixed \(\mathcal F\), using the quotient convex geometry.

## 1. The trace-contraction theorem

### Theorem 1.1

Let \(A\) be finite-dimensional, let \(\mathcal T\in L_Q(A)\), and define
\(\mathcal F_0,\mathcal Z_0\) by (0.1).  For a full additive summand-closed
\(\mathcal Z\subseteq\mathcal T\), the following are equivalent.

1. There is a pretorsion theory \((\mathcal T,\mathcal F)\) with middle
   \(\mathcal Z\).
2. There is \(\mathcal G\in L_S(A)\) such that
   \(\mathcal Z=\mathcal T\cap\mathcal G\), and
   \(\mathcal Z_0\subseteq\mathcal Z\).
3. The two conditions in (0.2) hold.

When they hold, the partner is (0.3).

Proof.  The equivalence of (2) and (3) is elementary.  If
\(\mathcal Z=\mathcal T\cap\mathcal G\), then
\(\operatorname{Cogen}\mathcal Z\subseteq\mathcal G\), so

\[
 \mathcal T\cap\operatorname{Cogen}\mathcal Z
 \subseteq\mathcal T\cap\mathcal G=\mathcal Z.
\]

The reverse inclusion is automatic.  Conversely, in (3) take
\(\mathcal G=\operatorname{Cogen}\mathcal Z\).

Suppose (1) holds.  Then
\(\mathcal Z=\mathcal T\cap\mathcal F\) with
\(\mathcal F\in L_S(A)\).  Minimality of
\(\mathcal F_0=\phi(\mathcal T)\) gives

\[
 \mathcal Z_0=\mathcal T\cap\mathcal F_0
 \subseteq\mathcal T\cap\mathcal F=\mathcal Z,
\]

which proves (2).

Now assume (2), and put

\[
 \mathcal F=\alpha_{\mathcal Z}(\mathcal T).
\]

First, \(\mathcal Z\) is image-closed: the image of a map between its
objects is a quotient of a \(\mathcal T\)-object and a submodule of a
\(\mathcal G\)-object, hence lies in
\(\mathcal T\cap\mathcal G=\mathcal Z\).  We also have

\[
 \operatorname{Gen}\mathcal Z\subseteq\mathcal T.      \tag{1.1}
\]

For every map \(T\to Z\), with \(T\in\mathcal T\) and
\(Z\in\mathcal Z\), its image again lies in
\(\mathcal T\cap\mathcal G=\mathcal Z\).  Thus

\[
 \mathcal T\subseteq\mathcal T^+(\mathcal Z),          \tag{1.2}
\]

so \(\mathcal T\) lies in the safe first-half interval.  The relative
polarity therefore supplies a submodule-closed class \(\mathcal F\), and

\[
 \mathcal T\cap\mathcal F=\mathcal Z.                  \tag{1.3}
\]

Indeed, for \(X\in\mathcal T\), the trace
\(t_{\mathcal T}(X)=X\), so membership in \(\mathcal F\) is precisely
membership in \(\mathcal Z\).

It remains to prove that \(\mathcal T\) is fixed by the other polarity.
Since \(\mathcal Z_0\subseteq\mathcal Z\), the trace formulas give

\[
 \mathcal F_0
 =\alpha_{\mathcal Z_0}(\mathcal T)
 \subseteq\alpha_{\mathcal Z}(\mathcal T)=\mathcal F.  \tag{1.4}
\]

Take \(X\in\beta_{\mathcal Z}(\mathcal F)\).  Then

\[
 X/r_{\mathcal F}(X)\in\mathcal Z\subseteq\mathcal T. \tag{1.5}
\]

Inclusion (1.4) reverses the rejects:

\[
 r_{\mathcal F}(X)\subseteq r_{\mathcal F_0}(X).
\]

Hence \(X/r_{\mathcal F_0}(X)\) is a quotient of the object in (1.5), and
belongs to \(\mathcal T\).  It also belongs to \(\mathcal F_0\), by the
finite-length reject-quotient property.  Therefore

\[
 X/r_{\mathcal F_0}(X)\in\mathcal Z_0.
\]

Reconstruction for the existing pretorsion theory
\((\mathcal T,\mathcal F_0)\) forces \(X\in\mathcal T\).  This proves

\[
 \beta_{\mathcal Z}(\mathcal F)\subseteq\mathcal T.
\]

The reverse inclusion is the extensivity of the Galois closure.  Thus
\(\mathcal T=\beta_{\mathcal Z}(\mathcal F)\), and the fixed-middle
concept theorem makes \((\mathcal T,\mathcal F)\) pretorsion.  Uniqueness of
\(\mathcal F\) follows from reconstruction. \(\square\)

The decisive point is that (0.2) means closure under submodules of finite
sums, followed by intersection with \(\mathcal T\).  It is stronger than the
naive condition ``closed under submodules of each individual object that
happen to lie in \(\mathcal T\)'', whose sufficiency was correctly rejected
in the earlier partner-lattice note.

## 2. Convex-geometry structure and lattice operations

Assume now that \(A\) is representation-finite.  On the finite ground set

\[
 E_{\mathcal T}=\operatorname{ind}\mathcal T,
\]

define

\[
 \operatorname{cl}^{S}_{\mathcal T}(\mathcal X)
 =\operatorname{ind}\left(
    \mathcal T\cap\operatorname{Cogen}(\operatorname{add}\mathcal X)
  \right).                                               \tag{2.1}
\]

The established submodule convex geometry \(L_S(A)\) restricts to a convex
geometry on \(E_{\mathcal T}\), and (2.1) is its closure operator.  The set
\(\operatorname{ind}\mathcal Z_0\) is closed in this restriction.  Theorem
1.1 and the reconstruction order-isomorphism

\[
 \mathcal F\longmapsto\mathcal T\cap\mathcal F          \tag{2.2}
\]

identify the partner lattice of \(\mathcal T\) with the contraction of this
convex geometry by \(\operatorname{ind}\mathcal Z_0\).

It follows that every cover adds exactly one indecomposable to the middle,
and the rank is

\[
 \rho_{\mathcal T}(\mathcal F)
 =\#\operatorname{ind}(\mathcal T\cap\mathcal F)
  -\#\operatorname{ind}\mathcal Z_0.                    \tag{2.3}
\]

In particular, every fixed-\(\mathcal T\) partner lattice is graded and
join-semidistributive.  A cover may add several indecomposables to
\(\mathcal F\) outside \(\mathcal T\); formula (2.3), rather than
\(\#\operatorname{ind}\mathcal F\), is the intrinsic rank.

For an arbitrary family of realized middles \(\mathcal Z_i\), the lattice
operations become

\[
 \bigwedge_i\mathcal Z_i=\bigcap_i\mathcal Z_i,
\]

\[
 \bigvee_i\mathcal Z_i
 =\mathcal T\cap\operatorname{Cogen}
   \left(\operatorname{add}
     \left(\mathcal Z_0\cup\bigcup_i\mathcal Z_i\right)
   \right).                                               \tag{2.4}
\]

The partner corresponding to either middle is recovered by (0.3).  Formula
(2.4), including its \(\mathcal Z_0\) term, also handles the empty join.

The standard convex-geometry stem--cone argument gives the sharper lattice
dichotomy

\[
 \text{fixed-\(\mathcal T\) partner lattice is semidistributive}
 \quad\Longleftrightarrow\quad
 \text{it is distributive}.                              \tag{2.5}
\]

Indeed, convex-geometry lattices are join-semidistributive, while any
junction circuit produces a meet-semidistributive failure; without junctions
the closure lattice is distributive.  Thus fixed-half lattices behave quite
differently from fixed-middle fibers, which are always completely
semidistributive but can be nondistributive.

## 3. Dual theorem

Fix \(\mathcal F\in L_S(A)\), and put

\[
 \mathcal T_0=\psi(\mathcal F),
 \qquad
 \mathcal Z_0'=\mathcal T_0\cap\mathcal F.
\]

By duality, a full additive \(\mathcal Z\subseteq\mathcal F\) is realized
with second half \(\mathcal F\) if and only if

\[
 \mathcal Z_0'\subseteq\mathcal Z,
 \qquad
 \mathcal Z=\operatorname{Gen}\mathcal Z\cap\mathcal F.                \tag{3.1}
\]

For representation-finite \(A\), the fixed-\(\mathcal F\) partner lattice
is the contraction at \(\mathcal Z_0'\) of the restriction of the quotient
convex geometry \(L_Q(A)\) to \(\operatorname{ind}\mathcal F\).  It has the
dual-looking but again cardinality rank

\[
 \rho_{\mathcal F}(\mathcal T)
 =\#\operatorname{ind}(\mathcal T\cap\mathcal F)
  -\#\operatorname{ind}\mathcal Z_0'.                   \tag{3.2}
\]

## 4. Smallest meet-semidistributive failure

Let \(A=kQ\) for the fork

\[
 1\longrightarrow2,
 \qquad
 1\longrightarrow3,
\]

and use the corresponding left-representation notation for this hand
description.  Put

\[
 \mathcal T=\operatorname{add}(S_1,M_{12},M_{13},P_1).
\]

This is a torsion class, so \(\mathcal Z_0=0\).  Theorem 1.1 realizes the
three middles

\[
 a=\operatorname{add}P_1,
 \qquad b=\operatorname{add}M_{13},
 \qquad c=\operatorname{add}M_{12}.                     \tag{4.1}
\]

Their pairwise intersections give

\[
 a\wedge b=0=a\wedge c.                                \tag{4.2}
\]

There is a diagonal monomorphism

\[
 P_1\hookrightarrow M_{12}\oplus M_{13},               \tag{4.3}
\]

so the relative Cogen closure of \(b\cup c\) contains \(P_1\); in fact

\[
 b\vee c=\operatorname{add}(M_{12},M_{13},P_1).
\]

Therefore

\[
 a\wedge(b\vee c)=a\ne0,                               \tag{4.4}
\]

which violates meet-semidistributivity.  This is the smallest structural
warning against transferring the fixed-middle theorem to fixed-half
partners.

## Proposed ledger changes

- Upgrade rows 24 and 29 with Theorem 1.1: fixed-\(\mathcal T\) realized
  middles are exactly the relative submodule-closed traces above
  \(\mathcal Z_0\), with the dual fixed-\(\mathcal F\) statement.
- Upgrade row 33 from computational evidence to a theorem: every fixed-half
  partner lattice in representation-finite type is a contracted restriction
  of \(L_S\) or \(L_Q\), hence a graded convex-geometry lattice with rank
  (2.3) or (3.2), and is always join-semidistributive.
- Record the exact dichotomy (2.5) and the fork-\(A_3\) witness (4.1)--(4.4)
  that meet-semidistributivity can fail.
- Mark Frontier 4 structurally resolved: the partner lattices are precisely
  these contractions.  Retain the separate problem of describing the base
  middle \(\mathcal Z_0\) intrinsically without first computing \(\phi\).
