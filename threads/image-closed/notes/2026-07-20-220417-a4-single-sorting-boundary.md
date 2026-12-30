# The A4 single-sorting boundary and the connected-Dynkin classification

Date: 2026-07-20 22:04:17 JST  
Agent: codex (construction and obstruction by subagent `/root/a4_sorting_search`; independently audited by `/root/a4_racg_llr` and codex)  
Type: theorem  
Strand: O5′

## 1. Conventions and statement

For an oriented Dynkin path algebra, let \(\mathcal F_I\) be the antimatroid
of complements of image-closed subcategories.  Thus its feasible-set lattice
is \(L_I^{\mathrm{op}}\), which is the side on which an Armstrong sorting
order can occur.

There are two non-equioriented \(A_4\) orientations modulo path reflection
and arrow reversal.  They have different answers.

### Theorem A4-SORT

1. For the alternating class `LRL`, \(\mathcal F_I\) is the sorting
   antimatroid of an explicit reduced word in an infinite right-angled
   Coxeter system.
2. For the one-turn class `LLR`, \(\mathcal F_I\) is not a sorting
   antimatroid for any Coxeter system, finite or infinite.
3. The alternating `LRL` antimatroid has no realization in a finite Coxeter
   system.

These assertions also hold for abstract lattice isomorphisms, not only for a
fixed labeling of the indecomposable modules.  Indeed, the feasible-set
lattice of an antimatroid reconstructs the antimatroid.  For each ground
element \(e\), the union \(M_e\) of all feasible sets omitting \(e\) is the
unique maximal feasible set omitting \(e\); these are precisely the
meet-irreducibles.  Moreover

\[
 e\in F\quad\Longleftrightarrow\quad F\nleq M_e.
\]

An abstract lattice isomorphism therefore induces a ground-set bijection and
an antimatroid isomorphism.

## 2. Coxeter facts used in the obstruction

Let \(\omega=\omega_1\cdots\omega_N\) be a reduced Coxeter word.  Armstrong's
recognition criterion can be written as follows: a position set \(D\) is a
sorted support if and only if, for every position \(a\), the bridge word

\[
 \omega_a\,\omega_{D\cap(a,N]}
\]

is reduced.  At an omitted position this says that \(\omega_a\) is not a
left descent of the selected suffix; at included positions it includes the
ordinary reducedness tests.

We also use the Coxeter gluing property: if \(\alpha\beta\), \(\alpha s\),
and \(s\beta\) are reduced, then \(\alpha s\beta\) is reduced.  Finally, a
word in distinct simple generators is reduced; the parabolic support of an
element is independent of its reduced expression; and \(xzx\), for distinct
simples, is reduced exactly when \(m_{xz}>2\).

## 3. The one-turn language

For `LLR`, put

\[
 A=[2,2],\quad B=[2,4],\quad p=[1,2],\quad q=[2,3],
 \quad u=[1,4],\quad v=[3,4].
\]

The complete field-independent rooted-circuit calculation is

\[
 \{p,q\}\to A,\qquad \{p,B\}\to A,
 \qquad \{u,q,v\}\to B.                                  \tag{1}
\]

Hence a set \(X\) is feasible exactly when

\[
 A\in X\Rightarrow X\cap\{p,q\}\ne\varnothing
                 \text{ and }X\cap\{p,B\}\ne\varnothing,
 \qquad
 B\in X\Rightarrow X\cap\{u,q,v\}\ne\varnothing.       \tag{2}
\]

The other four elements are free.  In particular,

\[
 \{A,p\},\{B,u\},\{B,q\},\{B,v\},\{A,B,q\}
 \quad\text{are feasible},                                \tag{3}
\]

whereas

\[
 \{A,q\},\{A,B\},\{B,p\},\{A,B,u\},\{A,B,v\}
 \quad\text{are not}.                                     \tag{4}
\]

There are exactly eight feasible singletons.  In a sorting antimatroid the
feasible singleton positions are precisely the first occurrences of the
simple generators.  A hypothetical length-ten word therefore uses eight
distinct simples, with multiplicities either

\[
 3,1,1,1,1,1,1,1
 \qquad\text{or}\qquad
 2,2,1,1,1,1,1,1.                                         \tag{5}
\]

The two later occurrences are exactly the positions labeled \(A,B\).

### 3.1. Excluding one triple occurrence

Suppose \(x\) occurs at \(x_1<C_2<C_3\), with \(C_2,C_3\) labeled by
\(A,B\) in some order.  The feasible support \(\{A,B,q\}\) selects both
later copies and only one other position.  If \(q=x_1\), the candidate is
nonreduced.  Otherwise, candidate reducedness forces \(q\) to lie between
\(C_2,C_3\); in every other placement the two selected later copies are
adjacent.  But then the recognition word at the omitted \(x_1\) begins with
the adjacent copies \(x_1C_2=xx\), so it is nonreduced.  This excludes the
first pattern in (5).

### 3.2. Excluding two doubled generators

Let \(A=x_2\) with earlier copy \(x_1\), and \(B=y_2\) with earlier copy
\(y_1\), where \(x\ne y\).  From the feasible pair \(\{B,q\}\), recognition
gives

\[
 y_1<q<B,qquad yqy\text{ reduced}.                        \tag{6}
\]

The set \(\{A,q\}\) fails only at its earlier \(x_1\) occurrence (including
the possibility \(q=x_1\)), while inserting \(B\) produces the feasible set
\(\{A,B,q\}\).  The insertion can repair the old test only between the two
\(x\) occurrences.  Thus

\[
 x_1<B<A.                                                  \tag{7}
\]

Moreover

\[
 m_{xy}>2.                                                 \tag{8}
\]

If \(q\le x_1\), the successful recognition test for \(\{A,B,q\}\)
contains \(xyx\), giving (8).  If \(x_1<q<B<A\), failure for \(\{A,q\}\)
says \(xqx\) is nonreduced, so \(x\) commutes with the letter at \(q\).
If \(x\) also commuted with \(y\), the successful word \(xqyx\) would
reduce by commuting the final \(x\) left, again a contradiction.

Choose \(t\in\{u,v\}\) whose position is not \(x_1\).  Feasibility of
\(\{B,t\}\) gives

\[
 y_1<t<B,qquad yzy\text{ reduced},                        \tag{9}
\]

where the letter \(z\) at \(t\) is distinct from \(x,y\).  We now prove
that \(\{A,B,t\}\) must be sorted, contradicting (4).  Its candidate word
is \(zyx\), hence reduced.

At \(y_1\), the recognition word is \(yzyx\).  Gluing with
\(\alpha=yz,s=y,\beta=x\) applies because \(yzx,yzy,yx\) are reduced.  At
\(x_1\), if \(t<x_1\) the test is the reduced word \(xyx\).  If
\(x_1<t\), gluing with \(\alpha=x,s=z,\beta=yx\) applies because
\(xyx,xz,zyx\) are reduced, proving that \(xzyx\) is reduced.  Included
positions give suffixes of the reduced candidate.  An omitted uniquely
labeled simple cannot be a left descent because it is absent from the
parabolic support of the suffix.  Every recognition test therefore passes,
the desired contradiction.  This proves the general `LLR` obstruction.

## 4. The alternating right-angled construction

Let \(W\) be the rank-eight right-angled Coxeter system with generators

\[
 x,y,p,q,r,s,a,b
\]

and exponent \(\infty\) precisely on

\[
 xp,xq,xr,xs,yq,yr,                                      \tag{10}
\]

with exponent \(2\) on all other distinct pairs.  Take

\[
 \omega=x\,y\,p\,q\,r\,y\,s\,x\,a\,b.                   \tag{11}
\]

Identify its positions with intervals by

\[
\begin{array}{c|cccccccccc}
\text{letter}&x&y&p&q&r&y&s&x&a&b\\ \hline
\text{interval}&[1,1]&[2,2]&[1,2]&[1,3]&[2,4]&[2,3]&[3,4]&[1,4]&[3,3]&[4,4].
\end{array}                                                \tag{12}
\]

In a right-angled Coxeter group, two copies of a generator cancel through a
selected intervening word exactly when every selected intervening letter
commutes with it.  Hence the second \(y\) is sorted exactly when at least one
of \(q,r\) is selected, and the second \(x\) exactly when at least one of
\(p,q,r,s\) is selected.  These are precisely the two complete `LRL`
circuits

\[
 \{[1,3],[2,4]\}\to[2,3],
 \qquad
 \{[1,2],[1,3],[2,4],[3,4]\}\to[1,4].                    \tag{13}
\]

Thus (11)--(12) give an exact antimatroid isomorphism.  Independently, the
faithful integral geometric representation was used to enumerate all
\(2^{10}=1024\) subwords: the 880 sorted supports agree exactly with the
image-feasible family, with symmetric difference zero.

## 5. Why the alternating realization must be infinite

The `LRL` triple-occurrence pattern is excluded by the same argument as
§3.1, using the feasible set consisting of its two roots and either common
stem element \([1,3]\) or \([2,4]\).  Therefore the root \([1,4]\) is the
second occurrence of a simple \(x\).  It forms a feasible pair with each of

\[
 [1,2],\ [1,3],\ [2,4],\ [3,4].                           \tag{14}
\]

Recognition forces the four distinct simple labels in (14) to lie between
the two \(x\) positions and to have Coxeter exponent greater than two with
\(x\).  The Coxeter diagram consequently has a vertex of degree at least
four.  Every finite Coxeter diagram has maximum degree at most three, by the
classification of finite Coxeter systems.  Hence no finite Coxeter system
can realize this antimatroid.

## 6. Connected ordinary Dynkin consequence

Combine Theorem A4-SORT with claims 53, 54, and 57 and with the Boolean
classification of the non-equioriented \(A_3\) case.  Over every field, for
a connected ordinary Dynkin quiver \(Q\),

\[
 L_I(kQ)^{\mathrm{op}}\text{ is an Armstrong sorting order in an arbitrary
 Coxeter system}
\]

if and only if \(Q\) is of type \(A_n\) and either

1. \(Q\) is equioriented (any \(n\)); or
2. \(n\le4\) and the arrows alternate.

Here the second family contributes the Boolean zigzag \(A_3\) and the
infinite-right-angled alternating \(A_4\) model; the smaller cases are
vacuous overlaps.  If the ambient Coxeter system is required to be finite,
the list becomes: equioriented \(A_n\), together with the Boolean zigzag
\(A_3\).  The latter is realized, for example, by a word of six distinct
commuting generators in the finite system \(A_1^6\).  No type \(D\) or
\(E\) orientation occurs.

The single-sorting property is therefore strictly stronger than
supersolvability: the one-turn `LLR` lattice is supersolvable by claim 57 but
is not a sorting order.  It is also not equivalent to the canonical ORT-I
two-sorting join, which exists for every ordinary Dynkin orientation by
claim 56.

## 7. Exact artifacts

- reusable exact Coxeter code and tests:
  `lib/python/subcat/coxeter_sorting.py`,
  `lib/python/subcat/test_coxeter_sorting.py`;
- certificate:
  `experiments/image-closed/li_a4_single_sorting_boundary.py`;
- machine-readable output:
  `data/image-closed/li_a4_single_sorting_boundary.json`;
- human-readable output:
  `results/image-closed/li_a4_single_sorting_boundary.md`.

## Canonical implications

- O5′ is resolved for connected ordinary Dynkin path algebras, with the
  arbitrary-Coxeter and finite-Coxeter classifications in §6.
- The `LLR` case is a durable counterexample to the converse
  "supersolvable antimatroid implies Coxeter sorting antimatroid" inside
  image-closed representation theory.
- The `LRL` realization is existential and noncanonical: it uses an auxiliary
  infinite right-angled system, not the quiver Weyl group or the ORT AR word.
