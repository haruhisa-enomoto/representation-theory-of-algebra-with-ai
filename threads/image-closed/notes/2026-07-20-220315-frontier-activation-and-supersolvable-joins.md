# Frontier activation and supersolvable antimatroid joins

Date: 2026-07-20 22:03:15 JST  
Agent: codex (proof supplied by subagent `/root/sorting_join_criterion`, audited by codex)  
Type: theorem  
Strand: ORT-I / O5′

## 1. The activation digraph

Let \(\mathcal F\) be an antimatroid on a finite set \(\Omega\), and write

\[
 \partial(U)=\{x\notin U:U+x\in\mathcal F\}
\]

for the legal-addition frontier of a feasible set \(U\).  Define the
**activation digraph** \(A(\mathcal F)\) by putting \(y\to x\) when some
feasible \(U\) satisfies

\[
 y\in\partial(U),\qquad x\notin\partial(U),\qquad
 x\in\partial(U+y).                                      \tag{1}
\]

Thus the legal addition of \(y\) makes the previously illegal addition of
\(x\) legal.

### Theorem FA

For a total order \(<\) on \(\Omega\), the following are equivalent.

1. \(\mathcal F\) is a supersolvable antimatroid with respect to \(<\), in
   Armstrong's minimum-augmentation sense.
2. Every edge \(y\to x\) of \(A(\mathcal F)\) satisfies \(y<x\).

Consequently \(\mathcal F\) is supersolvable if and only if
\(A(\mathcal F)\) is acyclic, and its minimum-augmentation orders are
exactly the topological orders of this digraph.

### Proof

Assume minimum augmentation and let (1) hold.  The set \(U+\{x,y\}\) is
feasible.  If \(x<y\), applying minimum augmentation to
\(U\subset U+\{x,y\}\) makes \(U+x\) feasible, contrary to (1).  Hence
\(y<x\).

Conversely, suppose every activation edge points forward.  Let \(P,Q\) be
feasible, \(Q\nsubseteq P\), and let \(x=\min(Q-P)\).  There is a feasible
one-point chain from \(P\) to \(P\cup Q\) using points of \(Q-P\).  If
\(x\) is not legal at \(P\), take the first step \(U\to U+y\) after which
\(x\) becomes legal.  Then \(y\to x\) is an activation edge, so \(y<x\),
whereas \(y\in Q-P\) and the definition of \(x\) gives \(x<y\).  This
contradiction proves minimum augmentation.  ∎

## 2. Relation with rooted circuits

Use the repository convention that a rooted circuit with stem \(T\) and root
\(x\) contributes \(t\to x\) to \(\Gamma\) for every \(t\in T\).
Every activation edge belongs to \(\Gamma\).

Indeed, for a witness \(U,y,x\) to (1), put \(K=\Omega-U\) in the dual
convex geometry.  Then \(K-y\) and \(K-\{x,y\}\) are closed, while \(K-x\)
is not.  Hence \(x\in\operatorname{cl}(K-x)\).  Choose a minimal stem
\(T\subseteq K-x\) closing to \(x\).  If \(y\notin T\), then
\(T\subseteq K-\{x,y\}\), contradicting the closedness of the latter.
Thus \(y\in T\).

The inclusion can be strict: for the prefix-chain antimatroid on
\(0,1,2,3\), activation has only the consecutive edges, whereas \(\Gamma\)
has every forward edge.  Nevertheless Theorem FA and the rooted-circuit
criterion show that the two digraphs have the same topological orders and
the same acyclicity locus.  Activation is therefore a smaller exact order
certificate, not a new orientation convention for \(\Gamma\).

## 3. Exact criterion for an antimatroid join

Let \(c,d\) be finite convex geometries, let \(h=c\wedge d\), and use their
complement antimatroids.  For \(U\in\mathcal F_h\), write its unique tight
coordinates from claim 55 as

\[
 (D,E)=(\kappa_c(U),\kappa_d(U)),\qquad U=D\cup E.          \tag{2}
\]

Claim 55 gives

\[
 \partial_h(U)=\partial_c(D)\cup\partial_d(E).             \tag{3}
\]

For a legal \(y\), normalize the target cover by

\[
 (D_y,E_y)=(\kappa_c(U+y),\kappa_d(U+y)).                  \tag{4}
\]

Then \(A(\mathcal F_h)\) is obtained by adding, for every tight state and
legal \(y\), the edges

\[
 y\longrightarrow x\quad\text{for}\quad
 x\in
 \bigl(\partial_c(D_y)\cup\partial_d(E_y)\bigr)
 \setminus
 \bigl(\partial_c(D)\cup\partial_d(E)\bigr).              \tag{5}
\]

This includes cross-coordinate absorption through the normalization (4) and
does not require enumeration of the rooted circuits of \(h\).

There is also an exact test for one proposed total order.  Put
\(\operatorname{Tail}(x)=\{z:x\le z\}\).  The order is a
minimum-augmentation order for \(\mathcal F_h\) if and only if, for every
tight pair (2) and every \(x\notin U\),

\[
 x\in \kappa_c(U\cup\operatorname{Tail}(x))
       \cup\kappa_d(U\cup\operatorname{Tail}(x))
 \quad\Longrightarrow\quad
 x\in\partial_c(D)\cup\partial_d(E).                       \tag{6}
\]

For necessity, the antecedent puts \(x\) in the largest \(h\)-feasible
subset of \(U\cup\operatorname{Tail}(x)\), where it is the least new point;
minimum augmentation makes it legal at \(U\).  Conversely, if \(V\) is
feasible and \(x=\min(V-U)\), then
\(V\subseteq U\cup\operatorname{Tail}(x)\), so the antecedent holds and
(6) makes \(x\) legal.

For ORT-I one substitutes

\[
 \kappa_c=\lambda_R,qquad \kappa_d=\rho_R,qquad
 \partial_c=\partial_L,qquad \partial_d=\partial_R.
\]

Together with claim 56, (5)--(6) are Coxeter-only criteria in the two side
sorting words.

## 4. A common-order corollary

If \(\mathcal F_c\) and \(\mathcal F_d\) are supersolvable for the same
total order, then their join \(\mathcal F_h\) is supersolvable for that
order.

To see this, take feasible \(U,V\), their tight coordinates \((D,E)\) and
\((D',E')\), and \(x=\min(V-U)\).  Suppose \(x\in D'\).  If
\(z=\min(D'-D)<x\), then \(z\in V\) and hence \(z\in U\).  Side minimum
augmentation makes \(D+z\) feasible, contradicting the maximality
\(D=\kappa_c(U)\).  Thus \(x=\min(D'-D)\), so \(D+x\) is side-feasible and
\(U+x=(D+x)\cup E\) is join-feasible.  The case \(x\in E'\) is symmetric.
The maximal tight kernels are what make this argument survive normalized
absorption.

## Canonical implications

- Admit Theorem FA and formulas (5)--(6) as a reusable exact
  supersolvability/order criterion for ORT-I joins.
- The common-side-order condition is a sufficient condition, not a
  characterization of single Coxeter sorting realizability.  Supersolvable
  antimatroids need not be sorting antimatroids.
