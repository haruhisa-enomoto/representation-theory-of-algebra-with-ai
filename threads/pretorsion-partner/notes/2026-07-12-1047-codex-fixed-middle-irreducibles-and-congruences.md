Date: 2026-07-12 10:47 JST
Agent: codex
Type: proof

# Irreducibles and congruences of fixed-middle fibers

## Outcome

Fix an image-closed middle \(\mathcal Z\).  This note gives an exact
single-module description of the completely join- and meet-irreducible
objects in its concept lattice, valid without representation-finiteness.  It
also translates the \(\kappa\)-bijection into trace/reject language.

In representation-finite type there is a further structural theorem: every
fixed-middle fiber is congruence-uniform.  The key is a module-length
potential on its join-irreducibles.  Every arrow of the join-dependency
relation strictly decreases this potential; module duality gives the dual
acyclicity.  Thus the semidistributive fibers proved in the 10:27 and 10:35
notes are in fact finite bounded/congruence-uniform lattices.

## 1. Single-module lifts and join density

Retain the relative polarity

\[
 \alpha:\mathsf Q_{\mathcal Z}\longrightarrow\mathsf S_{\mathcal Z},
 \qquad
 \beta:\mathsf S_{\mathcal Z}\longrightarrow\mathsf Q_{\mathcal Z},
\]

and put

\[
 c=\beta\alpha,
 \qquad
 d=\alpha\beta,
 \qquad
 \mathcal B=\operatorname{Gen}\mathcal Z,
 \qquad
 \mathcal T_0=c(\mathcal B)=\mathcal T^- .             \tag{1.1}
\]

For an indecomposable \(M\in\mathcal T^+\), define

\[
 \mathcal A_M=\operatorname{Gen}(\mathcal Z\cup\{M\}),
 \qquad
 \mathcal P_M=c(\mathcal A_M),
 \qquad
 \mathcal F_M=\alpha(\mathcal A_M)=\alpha(\mathcal P_M),              \tag{1.2}
\]

and let

\[
 \mathbf j_M=(\mathcal P_M,\mathcal F_M)               \tag{1.3}
\]

be the corresponding fixed concept.  The equality of the two expressions
for \(\mathcal F_M\) is the Galois identity \(\alpha c=\alpha\).

### Proposition 1.1: single-module join density

For every fixed-middle concept \((\mathcal T,\mathcal F)\),

\[
 (\mathcal T,\mathcal F)
 =\bigvee_{M\in\operatorname{ind}(\mathcal T\setminus\mathcal T_0)}
    \mathbf j_M.                                        \tag{1.4}
\]

Proof.  If \(M\in\mathcal T\), then
\(\mathcal A_M\subseteq\mathcal T\).  Since \(\mathcal T\) is fixed,
\(\mathcal P_M=c(\mathcal A_M)\subseteq\mathcal T\), so every joinand in
(1.4) lies below \((\mathcal T,\mathcal F)\).  Conversely, the join contains
the fiber bottom \(\mathcal T_0\) and every indecomposable of
\(\mathcal T\setminus\mathcal T_0\); hence its first half contains all of
\(\mathcal T\).  Equality follows.  If the indexing set is empty, the empty
join is the fiber bottom, as required. \(\square\)

### Corollary 1.2: completely join-irreducible classification

Every completely join-irreducible fixed-middle concept is \(\mathbf j_M\)
for some indecomposable \(M\).  This holds for every finite-dimensional
algebra.  In representation-finite type it classifies all
join-irreducibles.

Indeed, apply complete join-irreducibility to the representation (1.4).

The order and identification relations are exact:

\[
 \mathbf j_M\leq\mathbf j_N
 \quad\Longleftrightarrow\quad
 M\in\mathcal P_N
 \quad\Longleftrightarrow\quad
 \mathcal F_N\subseteq\mathcal F_M.                    \tag{1.5}
\]

For the first equivalence, one implication is immediate.  Conversely, if
\(M\in\mathcal P_N\), then the quotient-closed class \(\mathcal P_N\)
contains \(\mathcal Z\) and \(M\), hence contains \(\mathcal A_M\), and
fixedness gives \(\mathcal P_M\subseteq\mathcal P_N\).  The second
equivalence is the reversal of second coordinates in the concept order.  In
particular,

\[
 \mathbf j_M=\mathbf j_N
 \quad\Longleftrightarrow\quad
 \mathcal F_M=\mathcal F_N.                             \tag{1.6}
\]

Thus the natural labels are equivalence classes of indecomposables under
equality of their relative-orthogonal classes, not individual modules.

## 2. Exact survival criterion

For an indecomposable \(M\), put

\[
 \mathbf K_M
 =\bigvee\{\mathbf j_N:\mathbf j_N<\mathbf j_M\},      \tag{2.1}
\]

and denote its first half by \(\mathcal K_M\).  Formula (1.5) gives

\[
 \mathcal K_M
 =c\!\left(
   \operatorname{Gen}\left(
    \mathcal Z\cup
    \{N:\mathcal F_M\subsetneq\mathcal F_N\}
   \right)
  \right).                                               \tag{2.2}
\]

Every proper concept below \(\mathbf j_M\) lies below \(\mathbf K_M\).
Indeed, Proposition 1.1 expresses it as a join of single-module lifts, all
strictly below \(\mathbf j_M\).  Thus \(\mathbf K_M\) is the join of *all*
proper elements below \(\mathbf j_M\).

### Theorem 2.1: survival

The following are equivalent:

\[
 \begin{split}
 &\mathbf j_M\text{ is completely join-irreducible};\\
 &\mathbf K_M<\mathbf j_M;\\
 &M\notin\mathcal K_M.
 \end{split}                                             \tag{2.3}
\]

When these conditions hold, \(\mathbf K_M\) is the unique lower cover of
\(\mathbf j_M\).

The first two conditions are the complete-lattice definition after (2.1).
If \(M\in\mathcal K_M\), then \(\mathcal K_M\), being fixed and containing
\(\mathcal Z,M\), contains \(\mathcal P_M\), so equality holds in (2.1).
The converse follows from \(M\in\mathcal P_M\).  This proves (2.3).

The criterion says that a module label survives precisely when its lift is
not jointly regenerated by all strictly smaller lift classes.

## 3. Dual classification

Put

\[
 \mathcal D=\operatorname{Cogen}\mathcal Z.
\]

For an indecomposable \(N\in\mathcal F^+\), define

\[
 \mathcal B_N=\operatorname{Cogen}(\mathcal Z\cup\{N\}),
 \qquad
 \mathcal Q_N=d(\mathcal B_N),
 \qquad
 \mathcal T_N=\beta(\mathcal B_N)=\beta(\mathcal Q_N),                 \tag{3.1}
\]

and

\[
 \mathbf m_N=(\mathcal T_N,\mathcal Q_N).              \tag{3.2}
\]

Every completely meet-irreducible concept is \(\mathbf m_N\) for some
indecomposable \(N\).  In the inclusion order on fixed second halves, let

\[
 \mathcal L_N
 =\bigvee_{\operatorname{Fix}(d)}
   \{\mathcal Q_P:\mathcal Q_P<\mathcal Q_N\}.          \tag{3.3}
\]

Then \(\mathbf m_N\) is completely meet-irreducible exactly when

\[
 \mathcal L_N<\mathcal Q_N,
 \quad\text{equivalently}\quad N\notin\mathcal L_N.     \tag{3.4}
\]

Its unique upper cover in the concept order is

\[
 (\beta(\mathcal L_N),\mathcal L_N).                    \tag{3.5}
\]

These are the direct duals of Sections 1--2.

## 4. The relative \(\kappa\)-bijection

Suppose \(\mathbf j_M\) survives.  Complete meet-semidistributivity gives
an intrinsic maximum

\[
 \kappa(\mathbf j_M)
 =\max\{(\mathcal T,\mathcal F):
          \mathcal K_M\subseteq\mathcal T,
          \ M\notin\mathcal T\}.                       \tag{4.1}
\]

To see this, the concepts in braces are exactly those \(x\) satisfying

\[
 \mathbf j_M\wedge x=\mathbf K_M.                       \tag{4.2}
\]

One direction is immediate.  Conversely, if the two conditions in (4.1)
hold, the meet lies between \(\mathbf K_M\) and \(\mathbf j_M\), but it
cannot be \(\mathbf j_M\) because it does not contain \(M\); it is therefore
the unique lower cover.  Complete meet-semidistributivity says that the join
of all solutions of (4.2) is again a solution, proving the existence of the
maximum.

In second-half language, (4.1) is

\[
 \mathcal F_{\kappa(M)}
 =\min\left\{
   \mathcal F\in\operatorname{Fix}(d):
   \mathcal F\subseteq\alpha(\mathcal K_M),
   \ M/r_{\mathcal F}(M)\notin\mathcal Z
  \right\}.                                             \tag{4.3}
\]

For surviving \(M,N\), the exact pairing criterion
\(\kappa(\mathbf j_M)=\mathbf m_N\) is the conjunction

\[
 \mathcal K_M\subseteq\beta(\mathcal B_N),
 \qquad
 M/r_{\mathcal B_N}(M)\notin\mathcal Z,                 \tag{4.4}
\]

and

\[
 \mathcal L_N\subseteq\mathcal F_M,
 \qquad
 t_{\mathcal A_M}(N)\notin\mathcal Z.                  \tag{4.5}
\]

Equations (4.4) and (4.5) translate respectively

\[
 \mathbf j_M\wedge\mathbf m_N=\mathbf j_{M,*},
 \qquad
 \mathbf j_M\vee\mathbf m_N=\mathbf m_N^*.
\]

The trace and reject formulas (0.1) from the semidistributivity note give the
displayed module conditions.

## 5. A strict length potential for dependency

Assume for the rest of the note that \(A\) is representation-finite.  Every
join-irreducible in the fixed-middle fiber is completely join-irreducible.
For such an element \(\mathbf j\), define

\[
 \lambda(\mathbf j)
 =\min\{\ell(M):M\text{ indecomposable and }\mathbf j_M=\mathbf j\}.    \tag{5.1}
\]

Let \(D\) be the standard join-dependency relation: for distinct
join-irreducibles \(\mathbf j,\mathbf k\),
\(\mathbf j\,D\,\mathbf k\) means that there is a concept \(x\) with

\[
 \mathbf j\leq\mathbf k\vee x,
 \qquad
 \mathbf j\nleq\mathbf k_*\vee x.                      \tag{5.2}
\]

### Theorem 5.1: dependency strictly decreases length

If \(\mathbf j\,D\,\mathbf k\), then

\[
 \lambda(\mathbf k)<\lambda(\mathbf j).                \tag{5.3}
\]

Proof.  Choose an indecomposable \(M\) of length
\(\lambda(\mathbf j)\) with \(\mathbf j_M=\mathbf j\), and choose a witness
\(x=(\mathcal U,\mathcal F_x)\) for (5.2).  Let

\[
 \mathcal G=\mathcal F_{\mathbf k}\cap\mathcal F_x,
 \qquad
 \mathcal H=\mathcal F_{\mathbf k_*}\cap\mathcal F_x. \tag{5.4}
\]

These are the second halves of \(\mathbf k\vee x\) and
\(\mathbf k_*\vee x\).  By (1.5) and (5.2),

\[
 M\in\beta(\mathcal G)\setminus\beta(\mathcal H).       \tag{5.5}
\]

Put

\[
 Q_{\mathcal G}=M/r_{\mathcal G}(M),
 \qquad
 Q_{\mathcal H}=M/r_{\mathcal H}(M).                   \tag{5.6}
\]

Then

\[
 Q_{\mathcal G}\in\mathcal Z,
 \qquad
 Q_{\mathcal H}\in\mathcal H\setminus\mathcal Z.     \tag{5.7}
\]

We claim \(Q_{\mathcal H}\notin\mathcal F_{\mathbf k}\).  Otherwise
\(Q_{\mathcal H}\in\mathcal G\).  The quotient
\(M\twoheadrightarrow Q_{\mathcal H}\) would give

\[
 r_{\mathcal G}(M)\subseteq r_{\mathcal H}(M).
\]

Since \(\mathcal G\subseteq\mathcal H\), reject monotonicity gives the
reverse inclusion.  The rejects would be equal, contradicting (5.7).

Now take the \(\mathcal T_{\mathbf k}\)-trace

\[
 P=t_{\mathcal T_{\mathbf k}}(Q_{\mathcal H}).          \tag{5.8}
\]

The preceding claim and
\(\mathcal F_{\mathbf k}=\alpha(\mathcal T_{\mathbf k})\) imply
\(P\notin\mathcal Z\).  Moreover,

\[
 P\in\mathcal T_{\mathbf k}
       \cap\mathcal F_{\mathbf k_*},
 \qquad
 P\notin\mathcal T_{\mathbf k_*}.                      \tag{5.9}
\]

The first assertion uses \(Q_{\mathcal H}\in
\mathcal F_{\mathbf k_*}\) and submodule closure; the second follows from
\(\mathcal T_{\mathbf k_*}\cap\mathcal F_{\mathbf k_*}=\mathcal Z\).

Choose an indecomposable summand \(N\) of \(P\) outside
\(\mathcal T_{\mathbf k_*}\).  Then
\(\mathbf j_N\leq\mathbf k\) but
\(\mathbf j_N\nleq\mathbf k_*\).  Since \(\mathbf k_*\) is the unique
lower cover of \(\mathbf k\), this forces

\[
 \mathbf j_N=\mathbf k.                                \tag{5.10}
\]

Consequently

\[
 \lambda(\mathbf k)
 \leq\ell(N)
 \leq\ell(P)
 \leq\ell(Q_{\mathcal H})
 \leq\ell(M)
 =\lambda(\mathbf j).                                  \tag{5.11}
\]

If equality held throughout, the quotient in (5.6), the trace inclusion in
(5.8), and the summand choice would all be isomorphisms.  Thus
\(N\cong M\), making \(\mathbf k=\mathbf j\), contrary to the definition of
\(D\).  Hence (5.3) is strict. \(\square\)

In particular, the join-dependency digraph has no directed cycles.  Applying
the same theorem after module duality to
\(\operatorname{mod}A^{\mathrm{op}}\) proves that the dependency digraph of
the dual lattice is also acyclic.

## 6. Congruence-uniformity

The standard finite-lattice dependency criterion says that a finite
semidistributive lattice is bounded, equivalently congruence-uniform, when
the join-dependency relations of it and its dual are acyclic.  Theorem 5.1
and its module-dual version therefore give the following.

### Theorem 6.1

For every representation-finite algebra \(A\) and every image-closed
\(\mathcal Z\), the fixed-middle pretorsion fiber is a finite
congruence-uniform lattice.

Its congruence lattice is the ideal lattice of the congruence-forcing poset on
the surviving module-lift classes.  With the convention (5.2), the generating
dependency relation has the exact closure form

\[
 [M]D_{\mathcal Z}[N]
 \quad\Longleftrightarrow\quad
 [M]\ne[N]\ \text{ and there exists }\mathcal U\in\operatorname{Fix}(c)
\]

such that

\[
 M\in
 c(\mathcal A_N\vee_{L_Q}\mathcal U)
 \setminus
 c(\mathcal K_N\vee_{L_Q}\mathcal U).                 \tag{6.1}
\]

Indeed, (6.1) is (5.2) translated through (1.5) and the fixed-lattice join
formula.  The forcing order is the transitive closure of this relation, with
the usual orientation convention for contracted congruences.

For terminology, the local source
`references/items/arxiv/1708.02104/source/core_label_order.tex`, lines
142--150, records the equivalence of the finite bounded and
congruence-uniform terminology; its line 403 points to the standard FJN
semidistributive criterion.  The new content here is the module-length
potential (5.1)--(5.11).

## Proposed ledger changes

- Add the single-module join/meet density, exact identification, and survival
  criteria (1.5)--(3.4) to the fixed-middle row.
- Record the trace/reject \(\kappa\)-description (4.1)--(4.5).
- Add Theorems 5.1 and 6.1: in representation-finite type every fixed-middle
  fiber is congruence-uniform; its dependency relation strictly decreases the
  minimum module-length potential.
- Replace Frontier 7's irreducible/congruence question by the finer tasks of
  computing the dependency poset explicitly in Dynkin coordinates and
  determining algebraicity/co-algebraicity in infinite representation type.
