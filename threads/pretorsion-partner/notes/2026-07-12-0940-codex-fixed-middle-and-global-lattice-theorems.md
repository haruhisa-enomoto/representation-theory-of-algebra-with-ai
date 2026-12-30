Date: 2026-07-12 09:40 JST
Agent: codex
Type: proof

# Relative concept lattices and the lattice of pretorsion theories

## Outcome

Let \(A\) be a finite-dimensional algebra over an arbitrary field.
This note proves four structural results.

1. For every image-closed additive subcategory \(\mathcal Z\), the
   pretorsion theories with middle \(\mathcal Z\) form a complete
   lattice, without any representation-finiteness assumption. This is
   the formal-concept lattice of a relative-orthogonality Galois
   connection.
2. The fixed-\((\mathcal T,\mathcal Z)\) problem has an exact answer:
   \(\mathcal Z\) is realized with first half \(\mathcal T\) precisely
   when \(\mathcal T\) is a fixed point of one explicit biorthogonal
   closure operator inside the safe interval
   \([\operatorname{Gen}\mathcal Z,\mathcal T^+]\).
3. The open Lemma \(M'\) in ledger row 25 holds for every
   finite-dimensional algebra. Consequently, if \(A\) is
   representation-finite, the entire pretorsion poset \(PT(A)\) is a
   finite lattice, with the meet and join formulas conjectured there.
4. If two pretorsion theories are comparable, their outer cross is
   again pretorsion. It follows that a fixed-middle fiber is an ambient
   interval if and only if it is a singleton.

An exact audit of all fourteen stored complete censuses finds that
every fixed-middle fiber is an ambient sublattice and satisfies both
semidistributive laws. Semidistributivity is computational evidence,
not part of the general proof.

## 1. Safe intervals and relative orthogonality

Fix a full additive, summand-closed, image-closed subcategory
\(\mathcal Z\subseteq\operatorname{mod}A\). Use the endpoint categories
from the general image-middle theorem and define

\[
\mathsf Q_{\mathcal Z}
 =[\operatorname{Gen}\mathcal Z,\mathcal T^+]
 \subseteq L_Q(A),
\qquad
\mathsf S_{\mathcal Z}
 =[\operatorname{Cogen}\mathcal Z,\mathcal F^+]
 \subseteq L_S(A).                                      \tag{1.1}
\]

For \(\mathcal T\in\mathsf Q_{\mathcal Z}\) and
\(\mathcal F\in\mathsf S_{\mathcal Z}\), put

\[
\alpha_{\mathcal Z}(\mathcal T)
 =\mathcal T^{\perp_{\mathcal Z}},
\qquad
\beta_{\mathcal Z}(\mathcal F)
 ={}^{\perp_{\mathcal Z}}\mathcal F,                    \tag{1.2}
\]

where the first class consists of objects \(Y\) for which every map
\(T\to Y\), \(T\in\mathcal T\), factors through an object of
\(\mathcal Z\), and the second is defined dually.

The safety bounds imply

\[
\mathcal T\cap\operatorname{Cogen}\mathcal Z=\mathcal Z,
\qquad
\operatorname{Gen}\mathcal Z\cap\mathcal F=\mathcal Z.   \tag{1.3}
\]

### Proposition 1.1: trace and reject formulas

For \(\mathcal T\in\mathsf Q_{\mathcal Z}\),

\[
\alpha_{\mathcal Z}(\mathcal T)
 =\{Y:t_{\mathcal T}(Y)\in\mathcal Z\}
 \in\mathsf S_{\mathcal Z}.                              \tag{1.4}
\]

For \(\mathcal F\in\mathsf S_{\mathcal Z}\),

\[
\beta_{\mathcal Z}(\mathcal F)
 =\{X:X/r_{\mathcal F}(X)\in\mathcal Z\}
 \in\mathsf Q_{\mathcal Z}.                              \tag{1.5}
\]

Proof of (1.4). If \(Y\in\mathcal T^{\perp_{\mathcal Z}}\), apply
relative orthogonality to the inclusion
\(t_{\mathcal T}(Y)\hookrightarrow Y\). Its factorization through a
\(\mathcal Z\)-object embeds the trace in a finite
\(\mathcal Z\)-sum. Since the trace belongs to \(\mathcal T\), (1.3)
puts it in \(\mathcal Z\).

Conversely, suppose \(t_{\mathcal T}(Y)\in\mathcal Z\). The image of a
map \(T\to Y\) is a quotient of a \(\mathcal T\)-object and a submodule
of \(t_{\mathcal T}(Y)\), hence belongs to
\(\mathcal T\cap\operatorname{Cogen}\mathcal Z=\mathcal Z\). The map
therefore factors through its image.

The trace formula makes submodule closure transparent. If \(W\subseteq
Y\) and \(t_{\mathcal T}(Y)\in\mathcal Z\), then

\[
t_{\mathcal T}(W)\subseteq t_{\mathcal T}(Y),\qquad
t_{\mathcal T}(W)\in
\mathcal T\cap\operatorname{Cogen}\mathcal Z=\mathcal Z.
\]

It also shows that \(\alpha_{\mathcal Z}(\mathcal T)\) contains
\(\operatorname{Cogen}\mathcal Z\) and is contained in
\(\mathcal F^+\).

For (1.5), if \(X\in{}^{\perp_{\mathcal Z}}\mathcal F\), apply relative
orthogonality to

\[
X\twoheadrightarrow X/r_{\mathcal F}(X).
\]

Finite length makes the target an object of \(\mathcal F\): it embeds
in a finite direct sum of \(\mathcal F\)-objects. It also becomes a quotient of a
\(\mathcal Z\)-object. Thus it belongs to
\(\operatorname{Gen}\mathcal Z\cap\mathcal F=\mathcal Z\). Conversely,
if this quotient is in \(\mathcal Z\), every map from \(X\) to an
\(\mathcal F\)-object kills the reject and factors through the quotient.
Quotient closure and the bounds in (1.1) follow dually. \(\square\)

The definitions give the polarity equivalence

\[
\mathcal T\subseteq\beta_{\mathcal Z}(\mathcal F)
\quad\Longleftrightarrow\quad
\mathcal F\subseteq\alpha_{\mathcal Z}(\mathcal T).       \tag{1.6}
\]

Hence

\[
c_{\mathcal Z}=\beta_{\mathcal Z}\alpha_{\mathcal Z},
\qquad
d_{\mathcal Z}=\alpha_{\mathcal Z}\beta_{\mathcal Z}     \tag{1.7}
\]

are closure operators on the two safe intervals.

## 2. Fixed concepts are exactly fixed-middle pretorsion theories

### Theorem 2.1: fixed-middle concept-lattice theorem

The assignment

\[
\mathcal T\longmapsto
(\mathcal T,\alpha_{\mathcal Z}(\mathcal T))
\]

is an order-isomorphism from
\(\operatorname{Fix}(c_{\mathcal Z})\) onto the pretorsion theories
whose middle is \(\mathcal Z\). Its inverse takes the first half.

Necessity follows from Facchini--Finocchiaro--Gran Proposition 2.7:
for an existing pretorsion theory, the two halves are mutual relative
orthogonals with respect to their middle.

Here is a direct proof of sufficiency, which is the substantive point.
Let

\[
\mathcal F=\alpha_{\mathcal Z}(\mathcal T),
\qquad
\mathcal T=\beta_{\mathcal Z}(\mathcal F).               \tag{2.1}
\]

The intersection is \(\mathcal Z\). Indeed, if
\(X\in\mathcal T\cap\mathcal F\), then \(1_X\) factors through a
\(\mathcal Z\)-object, making \(X\) a summand of that object.

Write \(t=t_{\mathcal T}\). For every \(X\), define

\[
K_X=\bigcap_{\substack{u:t(X)\to Z\\Z\in\mathcal Z}}\ker u. \tag{2.2}
\]

Finite length reduces this to a finite intersection, so
\(t(X)/K_X\) embeds in a finite \(\mathcal Z\)-sum. It is also a
quotient of a \(\mathcal T\)-object. Therefore

\[
t(X)/K_X\in
\mathcal T\cap\operatorname{Cogen}\mathcal Z=\mathcal Z. \tag{2.3}
\]

We claim

\[
t(X/K_X)=t(X)/K_X.                                      \tag{2.4}
\]

Let \(U=t(X/K_X)\), and let \(E\) be its inverse image in \(X\). Then
\(t(X)\subseteq E\) and \(E/K_X=U\). For a map \(h:E\to F_0\), with
\(F_0\in\mathcal F\), the restriction \(h|_{t(X)}\) is
\(\mathcal Z\)-trivial by (2.1). Its factorization through a
\(\mathcal Z\)-object kills \(K_X\), so \(h\) descends to
\(\bar h:U\to F_0\). Since \(U\in\mathcal T\), this descended map is
again \(\mathcal Z\)-trivial. Hence every \(E\to\mathcal F\) is
\(\mathcal Z\)-trivial, and

\[
E\in\beta_{\mathcal Z}(\mathcal F)=\mathcal T.
\]

The trace is the largest \(\mathcal T\)-submodule of \(X\), so
\(E=t(X)\), proving (2.4). Equations (1.4), (2.3), and (2.4) give
\(X/K_X\in\mathcal F\).

It remains to verify preexactness of

\[
t(X)\xrightarrow{i_X}X\xrightarrow{q_X}X/K_X.           \tag{2.5}
\]

The composite \(q_Xi_X\) factors through its image
\(t(X)/K_X\in\mathcal Z\) by (2.3).

If \(q_Xa:W\to X/K_X\) factors as

\[
W\to Z_0\xrightarrow{v}X/K_X,
\qquad Z_0\in\mathcal Z,
\]

then \(J=\operatorname{im}v\) is a quotient of a
\(\mathcal T\)-object. Hence

\[
\operatorname{im}(q_Xa)\subseteq J
\subseteq t(X/K_X)=t(X)/K_X.
\]

Thus \(a\) factors uniquely through \(i_X\), proving the
\(\mathcal Z\)-prekernel property.

If \(bi_X\) factors as \(t(X)\to Z_0\to Y\), its first factor kills
\(K_X\) by (2.2). Therefore \(b\) descends uniquely through \(q_X\),
which is the \(\mathcal Z\)-precokernel of \(i_X\). The Hom axiom is
already built into (2.1). Thus (2.5) proves that
\((\mathcal T,\mathcal F)\) is pretorsion. \(\square\)

### Corollary 2.2: complete-lattice formulas

The fixed-middle fiber is a complete lattice for every
finite-dimensional \(A\). For any family
\((\mathcal T_i,\mathcal F_i)\) in the fiber,

\[
\bigwedge_i(\mathcal T_i,\mathcal F_i)
 =
\left(
 \bigcap_i\mathcal T_i,\,
 \alpha_{\mathcal Z}\!\left(\bigcap_i\mathcal T_i\right)
\right),                                                \tag{2.6}
\]

and

\[
\bigvee_i(\mathcal T_i,\mathcal F_i)
 =
\left(
 \beta_{\mathcal Z}\!\left(\bigcap_i\mathcal F_i\right),\,
 \bigcap_i\mathcal F_i
\right).                                                \tag{2.7}
\]

Equivalently, the first half of the join is

\[
c_{\mathcal Z}\!\left(
 \operatorname{Gen}\bigcup_i\mathcal T_i\right).         \tag{2.8}
\]

This uses only the standard fact that the fixed points of a closure
operator on a complete lattice form a complete lattice. The required
completeness of \(L_Q(A)\) and \(L_S(A)\) is also explicit in the CFY
preprint, in the propositions at source lines 433--477.

The empty meet and join identify the endpoints:

Indeed,

\[
\alpha_{\mathcal Z}(\operatorname{Gen}\mathcal Z)=\mathcal F^+.
\]

To check this directly, maps from \(\operatorname{Gen}\mathcal Z\)
have the same images as maps from finite \(\mathcal Z\)-sums after
precomposition by generating epimorphisms. Thus the
\(\operatorname{Gen}\mathcal Z\)-trace of \(Y\) lies in \(\mathcal Z\)
exactly when every image of a map \(Z\to Y\) lies in \(\mathcal Z\):
for the reverse implication, such an image belongs to
\(\operatorname{Gen}\mathcal Z\cap\operatorname{Cogen}\mathcal Z
=\mathcal Z\). Equations (1.4)--(1.5) now give

\[
c_{\mathcal Z}(\operatorname{Gen}\mathcal Z)
=\beta_{\mathcal Z}(\mathcal F^+)=\mathcal T^-,
\qquad
\alpha_{\mathcal Z}(\mathcal T^+)=\mathcal F^-.
\]

Therefore

\[
\top_{\mathcal Z}=(\mathcal T^+,\mathcal F^-),
\qquad
\bot_{\mathcal Z}=(\mathcal T^-,\mathcal F^+).           \tag{2.9}
\]

### Corollary 2.3: exact fixed-\((\mathcal T,\mathcal Z)\) criterion

For \(\mathcal T\in L_Q(A)\) and \(\mathcal Z\subseteq\mathcal T\),
there is a pretorsion theory with first half \(\mathcal T\) and middle
\(\mathcal Z\) if and only if

\[
\begin{gathered}
\mathcal Z\text{ is image-closed},\\
\operatorname{Gen}\mathcal Z
\subseteq\mathcal T\subseteq\mathcal T^+(\mathcal Z),\\
c_{\mathcal Z}(\mathcal T)=\mathcal T.
\end{gathered}                                          \tag{2.10}
\]

The partner is unique and equals

\[
\alpha_{\mathcal Z}(\mathcal T)
 =\{Y:t_{\mathcal T}(Y)\in\mathcal Z\}.                 \tag{2.11}
\]

This resolves the general fixed-\((\mathcal T,\mathcal Z)\)
realizability problem as a one-step biorthogonal fixed-point test.

## 3. Closing the global pair-lattice gap

We first isolate a useful strengthening of ledger Theorem A.

### Lemma 3.1: one-sided compatibility plus reconstruction

Let \(\mathcal T\in L_Q(A)\), \(\mathcal F\in L_S(A)\),
\(\mathcal Z=\mathcal T\cap\mathcal F\), and write \(t,r\) for their
trace and reject. Suppose

\[
r(X)=r(t(X))                                             \tag{3.1}
\]

for every \(X\), and

\[
\mathcal T=\{X:X/r(X)\in\mathcal Z\}.                   \tag{3.2}
\]

Then

\[
t(X/r(X))=t(X)/r(X),                                    \tag{3.3}
\]

and \((\mathcal T,\mathcal F)\) is pretorsion.

Proof. Put \(Q=X/r(X)\), \(U=t(Q)\), and let \(P\) be the inverse image
of \(U\) in \(X\). Equation (3.1) gives \(r(X)\subseteq t(X)\), hence

\[
t(X)/r(X)\subseteq U,\qquad t(X)\subseteq P.
\]

The reject quotient \(Q\) belongs to \(\mathcal F\); since
\(\mathcal F\) is submodule-closed, \(U\in\mathcal T\cap\mathcal F
=\mathcal Z\). Functoriality along
\(t(X)\subseteq P\subseteq X\) gives

\[
r(X)=r(t(X))\subseteq r(P)\subseteq r(X),
\]

so \(r(P)=r(X)\). Hence \(P/r(P)=U\in\mathcal Z\), and (3.2) puts
\(P\) in \(\mathcal T\). Trace maximality gives \(P=t(X)\), which is
(3.3). Ledger Theorem A now applies. \(\square\)

For completeness, the two earlier lifting lemmas used below admit the
following short independent proofs.

### Lemma 3.2: upward reject compatibility

If \((\mathcal T_0,\mathcal F)\) is pretorsion and
\(\mathcal T_0\subseteq\widehat{\mathcal T}\in L_Q(A)\), then

\[
r_{\mathcal F}(X)
 =r_{\mathcal F}(t_{\widehat{\mathcal T}}(X)).           \tag{3.4}
\]

Indeed,
\(t_{\mathcal T_0}(t_{\widehat{\mathcal T}}X)
=t_{\mathcal T_0}(X)\). Apply the existing pretorsion identity
\(r(Y)=r(t_{\mathcal T_0}Y)\) first to \(Y=X\) and then to
\(Y=t_{\widehat{\mathcal T}}X\).

### Lemma 3.3: trace trapping

Suppose \((\mathcal T,\mathcal F)\) is pretorsion,
\(\mathcal F\subseteq\mathcal G\in L_S(A)\), and

\[
r_{\mathcal G}(X)\subseteq P\subseteq X,
\qquad
P/r_{\mathcal G}(X)\in\mathcal T.
\]

Then \(P\subseteq t_{\mathcal T}(X)\).

Indeed, \(r_{\mathcal G}(X)\subseteq r_{\mathcal F}(X)\). The image of
\(P\) in \(X/r_{\mathcal F}(X)\) is a quotient of
\(P/r_{\mathcal G}(X)\), hence belongs to \(\mathcal T\). It is
therefore contained in

\[
t_{\mathcal T}(X/r_{\mathcal F}(X))
=t_{\mathcal T}(X)/r_{\mathcal F}(X).
\]

Since \(r_{\mathcal F}(X)\subseteq t_{\mathcal T}(X)\), the result
follows.

### Theorem 3.4: Lemma \(M'\)

The open Lemma \(M'\) in ledger row 25 holds for every
finite-dimensional algebra.

Take a meet configuration

\[
(\mathcal T'',\mathcal F''')\in PT(A),
\qquad
\widehat{\mathcal T}=\mathcal T\cap\mathcal T',
\qquad
\mathcal T''\subseteq\widehat{\mathcal T},
\]

where \(\mathcal T,\mathcal T'\) have pretorsion partners
\(\mathcal F,\mathcal F'\subseteq\mathcal F'''\), respectively. Put

\[
\widehat{\mathcal Z}
 =\widehat{\mathcal T}\cap\mathcal F''',
\qquad
r'''=r_{\mathcal F'''}.
\]

Lemma 3.2 gives

\[
r'''(X)=r'''(t_{\widehat{\mathcal T}}(X)).               \tag{3.5}
\]

We claim the reconstruction identity

\[
\widehat{\mathcal T}
 =\{X:X/r'''(X)\in\widehat{\mathcal Z}\}.                \tag{3.6}
\]

If \(X\in\widehat{\mathcal T}\), the reject quotient is a quotient of a
\(\widehat{\mathcal T}\)-object and belongs to
\(\mathcal F'''\), proving the forward inclusion.

Conversely, suppose \(X/r'''(X)\in\widehat{\mathcal Z}\). In
particular this quotient belongs to both \(\mathcal T\) and
\(\mathcal T'\). Apply Lemma 3.3 with \(P=X\) first to
\((\mathcal T,\mathcal F)\), then to
\((\mathcal T',\mathcal F')\). This gives
\(X\in\mathcal T\cap\mathcal T'=\widehat{\mathcal T}\).

Lemma 3.1 applied to (3.5)--(3.6) proves that
\((\widehat{\mathcal T},\mathcal F''')\) is pretorsion. \(\square\)

### Corollary 3.5: the global pretorsion lattice

If \(A\) is representation-finite, \(PT(A)\) is a finite lattice.
For two pretorsion theories,

\[
(\mathcal T,\mathcal F)\wedge(\mathcal T',\mathcal F')
 =
\left(
 \mathcal T\cap\mathcal T',
 \operatorname{mp}_{\mathcal T\cap\mathcal T'}
   (\mathcal F\vee_{L_S}\mathcal F')
\right),                                                \tag{3.7}
\]

where \(\operatorname{mp}_{\mathcal U}(\mathcal G)\) denotes the
smallest partner of \(\mathcal U\) containing \(\mathcal G\). Dually,

\[
(\mathcal T,\mathcal F)\vee(\mathcal T',\mathcal F')
 =
\left(
 \operatorname{mp}^{*}_{\mathcal F\cap\mathcal F'}
   (\mathcal T\vee_{L_Q}\mathcal T'),
 \mathcal F\cap\mathcal F'
\right).                                                \tag{3.8}
\]

The partner minima exist because the relevant partner sets are finite,
nonempty, and intersection-closed.

To prove (3.7), its right side is visibly a lower bound. Any other lower
bound \((\mathcal T'',\mathcal F''')\) gives exactly the meet
configuration of Theorem 3.4. Hence
\((\mathcal T\cap\mathcal T',\mathcal F''')\) is pretorsion, forcing
\(\mathcal F'''\) to contain the minimum in (3.7). The dual proof gives
(3.8).

In particular, the projection \(PT(A)\to L_Q(A)\) preserves meets, and
the second coordinate sends joins in \(PT(A)\) to meets in \(L_S(A)\)
(equivalently, \(PT(A)\to L_S(A)^{\mathrm{op}}\) preserves joins).

## 4. Rectangle completion and nonconvex fibers

### Theorem 4.1: outer rectangle lemma

For any two comparable pretorsion theories

\[
(\mathcal T_1,\mathcal F_1)
\leq
(\mathcal T_2,\mathcal F_2),
\]

the outer cross

\[
(\mathcal T_2,\mathcal F_1)                             \tag{4.1}
\]

is a pretorsion theory.

Proof. Let \(t_i,r_i\) be the corresponding traces and rejects.
Lemma 3.2 gives

\[
r_1(X)=r_1(t_2(X)).
\]

Since \(\mathcal F_2\subseteq\mathcal F_1\), one has
\(r_1(X)\subseteq r_2(X)\). The single-theory trace-quotient lemma for
\((\mathcal T_2,\mathcal F_2)\), applied to
\(N=r_1(X)\), gives

\[
t_2(X/r_1(X))=t_2(X)/r_1(X).
\]

These are exactly the two identities in ledger Theorem A for (4.1).
\(\square\)

### Corollary 4.2: interval obstruction

Let \(R_{\mathcal Z}\) be the fixed-middle fiber. Then

\[
R_{\mathcal Z}\text{ is an interval in }PT(A)
\quad\Longleftrightarrow\quad
|R_{\mathcal Z}|=1.                                    \tag{4.2}
\]

If the fiber is not a singleton, take its distinct canonical bottom and
top. By two-out-of-three, both coordinates are strict. Their outer
cross lies strictly between them by Theorem 4.1. Its middle strictly
contains \(\mathcal Z\): equality would give the same first half and
middle as the top but a different second half, contradicting
reconstruction. Thus the ambient interval contains an element outside
the fiber. The converse is immediate.

The inner cross of two distinct comparable same-middle theories is
never pretorsion: it still has middle \(\mathcal Z\), so two-out-of-three
would force equality with an endpoint.

### Corollary 4.3: fixed-middle fibers are ambient sublattices

For representation-finite \(A\), every \(R_{\mathcal Z}\) is a
sublattice of \(PT(A)\).

For example, let \(m_{\mathcal Z}\) be the meet from (2.6), and let
\(m\) be the ambient meet. Both have first half
\(\mathcal T_1\cap\mathcal T_2\), and
\(m_{\mathcal Z}\leq m\). The second half of \(m\) is contained in that
of \(m_{\mathcal Z}\), but contains both original second halves and
therefore contains \(\mathcal Z\). Its intersection with the common
first half is consequently both contained in and contains
\(\mathcal Z\). The two meets have the same first half and middle, so
reconstruction makes them equal. The join statement is dual.

## 5. Exact fourteen-case audit

The permanent probe checks every fixed-middle fiber in every stored
complete relation over \(\mathbf F_2\).

| case | fibers | singleton = interval | all lattice = ambient sublattice = SD both | componentwise = distributive = graded = modular |
|---|---:|---:|---:|---:|
| \(A_2\) | 8 | 4 | 8 | 7 |
| \(A_3\) linear | 56 | 24 | 56 | 49 |
| \(A_3\) radical-square-zero | 28 | 8 | 28 | 25 |
| \(A_3\) fork | 64 | 40 | 64 | 58 |
| lollipop | 40 | 24 | 40 | 37 |
| \(A_4\) linear | 608 | 236 | 608 | 528 |
| \(A_4\) alternating | 880 | 544 | 880 | 832 |
| \(A_4\) one-flip | 784 | 464 | 784 | 722 |
| commutative square | 996 | 452 | 996 | 908 |
| \(A_5\) linear | 9440 | 3328 | 9440 | 8148 |
| \(D_4\), 0-in | 2816 | 2080 | 2816 | 2752 |
| \(D_4\), 1-in | 2128 | 1440 | 2128 | 2034 |
| \(D_4\), 2-in | 2128 | 1440 | 2128 | 2034 |
| \(D_4\), 3-in | 2816 | 2080 | 2816 | 2752 |

Thus all checked fibers satisfy both semidistributive laws. Exactly two
profiles occur:

- distributive, modular, graded, with componentwise operations;
- non-distributive, nonmodular, non-graded, without componentwise
  operations, but still meet- and join-semidistributive.

No general semidistributivity claim is made. Formal concept lattices can
have very general structure, so this persistent pattern needs a
module-theoretic explanation.

The smallest negative witness is already
\(A=k(1\to2)\), \(\mathcal Z=0\). The five ordinary torsion pairs form
\(N_5\), which is semidistributive but nonmodular, nondistributive, and
non-graded. For pair masks \((1,2)\) and \((2,5)\), the naive
componentwise join is \((3,0)\), not pretorsion; the actual join is
\((7,0)\).

The rectangle lemma was checked on all 231,587 distinct comparable
same-middle pairs: every outer cross is pretorsion with strictly larger
middle, and no inner cross is pretorsion.

Reproduction:

    bash tools/uv-run python experiments/pretorsion-partner/pretorsion_fixed_middle_lattice_probe.py

Permanent artifacts:

- experiments/pretorsion-partner/pretorsion_fixed_middle_lattice_probe.py
- data/pretorsion-partner/pretorsion_fixed_middle_lattice_probe.json
- results/pretorsion-partner/pretorsion_fixed_middle_lattice_probe.md

## 6. Literature boundary

The exact source boundary was checked again.

- Facchini--Finocchiaro--Gran, J. Pure Appl. Algebra 225 (2021),
  references/items/arxiv/1908.03546v2/source/main.tex, lines 235--240,
  proves relative-biorthogonal reconstruction only for an already
  existing pretorsion theory. Its existence theorem at lines 539--572
  assumes a proposed reflective half and additional relative-normality,
  prekernel, and idempotence conditions. It does not give the safe
  module-theoretic sufficiency theorem above.
- Campanini--Fedele--Yildirim, arXiv:2511.19223,
  references/items/papers/campanini-fedele-yildirim-lattices-of-pretorsion-classes/source/CampaniniFedeleYildirim.tex,
  lines 433--477, proves that \(L_Q(A)\) and \(L_S(A)\) are complete
  lattices. Lines 1415--1458 explicitly leave general pairs for further
  checking. It contains neither the fixed-middle concept lattice nor
  the lattice of pretorsion theories.
- Mantovani--Messora, J. Pure Appl. Algebra 230 (2026),
  references/items/arxiv/2510.07040v2/source/main.tex, lines 45--76 and
  550--741, studies fixed-\(\mathcal Z\) torsion theories and categorical
  closure operators under prenormality hypotheses. It does not state
  the relative-Hom concept lattice, image-safe module criterion, or the
  global \(PT(A)\) lattice theorem.

The fact that fixed points of a Galois closure form a complete lattice is
standard order theory. The new content here is that safe mutual
relative orthogonality is sufficient for the FFG preexactness axiom in
\(\operatorname{mod}A\), and that this closes both the fixed-middle and
global pair-lattice problems. A targeted web search found no exact
prior statement; this is evidence, not an absolute novelty
certification.

## 7. Audit status

The fixed-middle Galois construction and its direct preexactness proof
were independently checked in a strict proof audit. A separate audit
checked Lemmas 3.1--3.3, Lemma (M'), both global lattice formulas,
the rectangle lemma, the interval obstruction, and the ambient
sublattice argument. The exact census table and promoted script were
also independently matched against the scratch calculation; the
per-fiber two-profile assertion has zero mismatches in every case.

## Proposed ledger changes

- Add the FIXED-MIDDLE CONCEPT-LATTICE THEOREM: for every
  finite-dimensional algebra and every image-closed \(\mathcal Z\), the
  fixed-middle fiber is the complete lattice of
  \(c_{\mathcal Z}\)-closed objects in
  \([\operatorname{Gen}\mathcal Z,\mathcal T^+]\), with formulas
  (2.6)--(2.9). Status: proved/agent.
- Resolve Frontier 1b completely by the fixed-\((\mathcal T,\mathcal Z)\)
  criterion (2.10)--(2.11).
- Upgrade ledger row 25: Lemma \(M'\) is proved for every
  finite-dimensional algebra; for representation-finite \(A\),
  \(PT(A)\) is a finite lattice with meet/join (3.7)--(3.8). Record the
  independent reproofs of Lemmas U and P in Sections 3.2--3.3.
- Add the outer rectangle lemma and the universal consequence that a
  fixed-middle fiber is an ambient interval exactly when it is a
  singleton. For representation-finite \(A\), fixed-middle fibers are
  ambient sublattices.
- Record the exact fourteen-case fiber audit. Both semidistributive laws
  hold in every fiber; the equality
  componentwise = distributive = graded = modular holds in counts
  shown above. Keep general semidistributivity open.
