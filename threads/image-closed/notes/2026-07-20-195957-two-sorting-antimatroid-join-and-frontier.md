Date: 2026-07-20T19:59:57+09:00
Agent: codex
Type: theorem
Strand: ORT sorting-coordinate gluing
Campaign: ORT-I

# The image-closed lattice as the join of two sorting antimatroids

This note resolves the primary Dynkin target of campaign ORT-I.  The
missing-set antimatroid dual to the image-closed lattice is the antimatroid
join of the left and right ORT/Armstrong sorting antimatroids.  Every
image-feasible missing set has a unique tight two-coordinate presentation;
the compatibility, covers, and normalization are all computable from Coxeter
reducedness tests.

The abstract gluing theorem and the Coxeter frontier calculation below are
`proved/agent`.  The left sorting description in the hereditary Dynkin case
is `proved/literature` with the hypotheses stated in Section 6; the right
description follows by duality.  The representation-directed extension is
`proved/agent`, conditional on the independently reproved
`op-invariance:124`.

## 1. Abstract antimatroid join

Let `Omega` be finite, let `c,d` be convex-geometry closure operators on
`Omega`, and put

\[
 h(X)=c(X)\cap d(X).
\]

Write `F_c,F_d,F_h` for the antimatroids of complements of closed sets.  For
`U subset Omega`, put

\[
 \kappa_c(U)=\Omega\setminus c(\Omega\setminus U)
             =\bigcup\{D\in\mathcal F_c:D\subseteq U\},                 \tag{1}
\]

and similarly for `d` and `h`.  Thus `kappa_c(U)` is the unique largest
`c`-feasible subset of `U`.  For `D in F_c`, define its legal-extension
frontier by

\[
 \partial_c(D)=\{x\notin D:D\cup\{x\}\in\mathcal F_c\}.                \tag{2}
\]

### Theorem AJ (join and unique tight coordinates)

The pointwise meet `h` is a convex geometry, and

\[
 \boxed{
 \mathcal F_h=\mathcal F_c\vee\mathcal F_d
 =\{D\cup E:D\in\mathcal F_c, E\in\mathcal F_d\}.}                   \tag{3}
\]

Here the middle expression denotes the standard antimatroid join.  Define

\[
 \mathcal T(c,d)=
 \{(D,E)\in\mathcal F_c\times\mathcal F_d:
   \partial_c(D)\cap E=\varnothing=
   \partial_d(E)\cap D\}.                                             \tag{4}
\]

Then union is an inclusion-order isomorphism

\[
 \mathcal T(c,d)\longrightarrow\mathcal F_h,\qquad
 (D,E)\longmapsto D\cup E,                                            \tag{5}
\]

where the left side has componentwise inclusion.  Its inverse is

\[
 U\longmapsto (\kappa_c(U),\kappa_d(U)).                               \tag{6}
\]

Thus every union in (3) is feasible, but an arbitrary decomposition need not
be unique.  Conditions (4) select its unique canonical, or **tight**,
decomposition.

### Proof

The pointwise intersection of two finite convex-geometry closures is again a
convex-geometry closure.  Idempotence follows from

\[
 h(hX)\subseteq c(cX)\cap d(dX)=hX
\]

and extensivity.  For anti-exchange, suppose distinct `x,y notin h(A)` both
satisfy `x in h(A+y)` and `y in h(A+x)`.  Fix `r=c` or `d`.  If
`x notin r(A)`, then `y notin r(A)` (otherwise adding `y` changes no
`r`-closure), and anti-exchange for `r` gives a contradiction.  Hence
`x in r(A)`, and then `r(A+x)=r(A)` forces `y in r(A)`.  Applying this to
both `c` and `d` gives `x,y in h(A)`, another contradiction.

De Morgan gives, for every `U`,

\[
 \kappa_h(U)=\kappa_c(U)\cup\kappa_d(U).                               \tag{7}
\]

Therefore `U in F_h` exactly when
`U=kappa_c(U) union kappa_d(U)`.  This proves one inclusion in (3).  For the
other, if `D in F_c`, `E in F_d`, and `U=D union E`, then
`D subset kappa_c(U)` and `E subset kappa_d(U)`, so (7) gives
`U subset kappa_h(U) subset U`.

The antimatroid interval property implies, for feasible `D subset U`,

\[
 D=\kappa_c(U)
 \quad\Longleftrightarrow\quad
 \partial_c(D)\cap U=\varnothing.                                    \tag{8}
\]

Indeed, if `D` is not the largest feasible subset of `U`, augmentation from
`D` toward that largest subset supplies a legal new element in `U`.
For `U=D union E`, the right side of (8) is exactly
`partial_c(D) intersect E=empty`; the dual statement holds for `d`.
Thus (4) is equivalent to (6), proving existence and uniqueness.  Monotonicity
of the two kernels proves the forward order implication in (5), and taking
unions proves the converse.

The antimatroid hypothesis is essential.  For an arbitrary closure the
augmentation step in (8) can fail, and mutual-frontier representations need
not be unique.

## 2. Lattice operations and covers

Let `(D,E)` and `(D',E')` be tight, and put

\[
 U=D\cup E,\qquad V=D'\cup E'.
\]

In the feasible-set lattice `F_h` (hence in the dual of the closed-set
lattice),

\[
\begin{aligned}
 (D,E)\vee(D',E')
   &=\bigl(\kappa_c(U\cup V),\kappa_d(U\cup V)\bigr),                 \tag{9}\\
 (D,E)\wedge(D',E')
   &=\bigl(\kappa_c(U\cap V),\kappa_d(U\cap V)\bigr)                 \tag{10}\\
   &=\bigl(\kappa_c(D\cap D'),\kappa_d(E\cap E')\bigr).
\end{aligned}
\]

Thus meet is componentwise meet in the two side feasible lattices.  Join
requires tight normalization: raw componentwise unions can fail (4) and can
be strictly smaller than the two canonical coordinates.

For a tight pair `(D,E)` representing `U`,

\[
 \boxed{\partial_h(U)=\partial_c(D)\cup\partial_d(E).}                \tag{11}
\]

For `x` in this frontier, the cover \(U\lessdot U+x\) has new coordinates

\[
 \bigl(\kappa_c(U+x),\kappa_d(U+x)\bigr).                              \tag{12}
\]

The `c`-coordinate contains `x` exactly when `x in partial_c(D)`, and likewise
on the `d` side.  If `x` is absent from one side frontier, that coordinate
stays fixed.  An active coordinate may nevertheless absorb old cross-side
elements of `U`; this is the precise reason that an `h`-shelling need not be
a global shuffle of a `c`-shelling and a `d`-shelling.

For (11), a legal `c`-extension of `D`, together with `E`, makes `U+x` a
union in (3).  Conversely, if `U+x` is `h`-feasible, `x` lies in at least one
of its two side kernels.  Augment from the old side kernel; maximality inside
`U` forces the first new legal element to be `x`.

## 3. Coxeter specialization

Let

\[
 R=r_1r_2\cdots r_N                                                     \tag{13}
\]

be a reduced word in a Coxeter system.  Let `F_L(R)` be the family of
Armstrong `R`-sorted supports: the lexicographically first reduced position
sets representing elements occurring as subwords of `R`.  It is a
supersolvable antimatroid in the natural order on `[N]`.

Define the right-sorted support by

\[
 \operatorname{right}_R(u)
 =\operatorname{rev}
   \bigl(\operatorname{left}_{R^{\rm rev}}(u^{-1})\bigr).              \tag{14}
\]

Equivalently, it is the colexicographically maximal reduced support for `u`
inside `R`.  The family `F_R(R)` of right-sorted supports is a supersolvable
antimatroid in the reverse position order.

For `A subset [N]`, let

\[
 \lambda_R(A)=\bigcup\{D\in\mathcal F_L(R):D\subseteq A\},\qquad
 \rho_R(A)=\bigcup\{E\in\mathcal F_R(R):E\subseteq A\}.               \tag{15}
\]

These are purely Coxeter-combinatorial.  Supersolvability gives a direct
algorithm: scan the positions of `A` from left to right, adding a position
when the current support remains left-sorted, to obtain `lambda_R(A)`; scan
from right to left for `rho_R(A)`.  Inductively, the next element of the
largest feasible subset is the least still-unseen element, so supersolvable
augmentation makes it legal; any legal element outside that largest subset
would contradict maximality.

### Theorem ORT-I (two-sorting model)

Suppose the positions of `R` are labeled by the indecomposable modules of a
representation-finite algebra `A` so that

* complements of quotient-closed subcategories are `F_L(R)`, and
* complements of submodule-closed subcategories are `F_R(R)`.

Then the missing position sets of image-closed subcategories are exactly

\[
 \boxed{
 \mathcal F_I(R)=\mathcal F_L(R)\vee\mathcal F_R(R)
 =\{D\cup E:D\in\mathcal F_L(R),\ E\in\mathcal F_R(R)\}.}             \tag{16}
\]

Equivalently, a single position set `A` is image-feasible if and only if

\[
 \boxed{A=\lambda_R(A)\cup\rho_R(A).}                                 \tag{17}
\]

Its unique tight coordinates are

\[
 (D,E)=(\lambda_R(A),\rho_R(A)),                                      \tag{18}
\]

and they satisfy

\[
 \partial_L(D)\cap E=\varnothing=\partial_R(E)\cap D.                 \tag{19}
\]

The tight pairs, under componentwise inclusion, are canonically isomorphic
to `L_I(A)^op`.  The image-closed category represented by `A` is

\[
 \mathcal X_A=\operatorname{add}\{X_p:p\notin A\}.                    \tag{20}
\]

Its quotient and submodule hulls have missing sets `D` and `E`, respectively.
Formulas (9)--(12), with `c=L` and `d=R`, give all joins, meets, and covers of
the combinatorial model.  In particular,

\[
 R_I(A;q)=
 \sum_{(D,E)\text{ tight}}q^{N-|D\cup E|}.                             \tag{21}
\]

Proof.  On indecomposable subsets, image closure is the pointwise meet of
quotient closure and submodule closure.  Apply Theorem AJ to their complement
antimatroids and then use the two assumed sorting identifications.  Formula
(17) is (7).  The module-theoretic tight-pair criterion of
`image-closed:40` is recovered because

\[
 \partial_L(D)=\operatorname{sp}(\Omega\setminus D),\qquad
 \partial_R(E)=\operatorname{si}(\Omega\setminus E),                  \tag{22}
\]

so (19) is exactly `sp(Q) subset S` and `si(S) subset Q` after taking
complements.

## 4. A module-free blocker and cover test

The remaining frontier predicate in (19) also has an exact Coxeter form.
For `P subset [N]`, write `R_P` for the position subword in increasing order.

If `D` is left-sorted and `j notin D`, then

\[
 \boxed{
 j\in\partial_L(D)
 \Longleftrightarrow
 r_aR_{D\cap(a,j)}r_j\text{ is reduced for every }a<j.}               \tag{23}
\]

Equivalently,

\[
 \ell\bigl(r_aR_{D\cap(a,j)}r_j\bigr)
     =2+|D\cap(a,j)|\qquad(a<j).                                      \tag{24}
\]

If a bridge fails, its Coxeter length is exactly `|D intersect (a,j)|`.
In root language, with
`w^D_{a,j}=r_aR_{D intersect (a,j)}`, condition (23) says

\[
 w^D_{a,j}(\alpha_{r_j})>0\qquad\text{for every }a<j.                 \tag{25}
\]

Dually, for right-sorted `E` and `j notin E`,

\[
 \boxed{
 j\in\partial_R(E)
 \Longleftrightarrow
 r_jR_{E\cap(j,a)}r_a\text{ is reduced for every }a>j.}               \tag{26}
\]

Therefore a left/right pair `(D,E)` is tight precisely when

\[
\begin{array}{ll}
 \text{for every }j\in E\setminus D,&
 \text{some }a<j\text{ makes }r_aR_{D\cap(a,j)}r_j\text{ nonreduced},\\
 \text{for every }j\in D\setminus E,&
 \text{some }a>j\text{ makes }r_jR_{E\cap(j,a)}r_a\text{ nonreduced}.
\end{array}                                                           \tag{27}
\]

Together with left/right sortedness, (27) is the requested tight-pair
membership test with no `Gen`, `Cogen`, split projectivity, or split
injectivity.  The corresponding one-set test is (17), with `lambda_R` and
`rho_R` obtained by the greedy scans following (15).

For completeness, Armstrong's corrected all-position recognition criterion
is

\[
 D\text{ left-sorted}
 \Longleftrightarrow
 R_{\{a\}\cup(D\cap(a,N])}\text{ is reduced for every }a.             \tag{28}
\]

For `D+j`, the tests at `a>=j` are already supplied by sortedness of `D`.
For `a<j`, write

\[
 \alpha=r_aR_{D\cap(a,j)},\quad s=r_j,\quad
 \beta=R_{D\cap(j,N]}.
\]

The words `alpha beta` and `s beta` are reduced by (28).  Armstrong's gluing
lemma says that `alpha beta`, `alpha s`, and `s beta` reduced imply
`alpha s beta` reduced, while the converse follows by taking a prefix.  This
proves (23); reversal proves (26).

The word “corrected” in (28) matters only at the level of quotation:
Armstrong's Corollary 3.4 assumes the support is already reduced.  The
all-position version retains that hypothesis internally and also detects
nonreduced candidate supports.

## 5. Choice invariance

Changing a Hom-compatible linear extension exchanges adjacent incomparable
modules.  Their Coxeter letters commute.  If `R'` is obtained by swapping
such positions and `sigma` is the position transposition, Armstrong's
commutation invariance gives

\[
 \operatorname{left}_{R'}(u)=
 \sigma\operatorname{left}_R(u),\qquad
 \operatorname{right}_{R'}(u)=
 \sigma\operatorname{right}_R(u).                                    \tag{29}
\]

It consequently transports kernels, frontiers, tight pairs, operations, and
covers.  The module labels satisfy

\[
 X'_{\sigma(p)}=X_p.                                                    \tag{30}
\]

Thus the model is independent of the chosen linear extension after positions
are identified by module labels.  Raw numeric masks are not invariant, and a
noncommuting braid move is not an allowed identification in this statement.

## 6. Representation-theoretic scope

1. **Ordinary Dynkin path algebras over an algebraically closed field.**
   Oppermann--Reiten--Thomas identify complements of quotient-closed
   subcategories with the leftmost reduced subwords of the full AR word for
   `w_0`; Armstrong identifies these with `R`-sorted supports.  Applying the
   same theorem to `Q^op` and transporting by vector-space duality and word
   reversal gives the right-sorted submodule side.  Hence Theorem ORT-I holds
   for every orientation and every simply-laced Dynkin type.

2. **Finite fields.**  ORT's finite-field theorem gives the corresponding
   leftmost-subword classification for arbitrary hereditary algebras over a
   finite field.  For an ordinary split Dynkin path algebra the folding is
   trivial; duality again supplies the right side.  Thus the same ordinary
   Dynkin conclusion holds over finite fields.  No arbitrary-field upgrade is
   claimed here.

3. **Representation-directed algebras.**  Claim `op-invariance:124` proves
   that every basic representation-directed algebra over an algebraically
   closed field has a reduced full AR mesh word `R` whose quotient-closed and
   submodule-closed complements are exactly the left- and right-sorted
   supports.  Therefore Theorem ORT-I, including (17), (23)--(27), operations,
   covers, and choice invariance, extends verbatim to that entire scope.  This
   application inherits the claim's `proved/agent` status.

The representation-directed extension is therefore directly relevant, not
merely analogous: Theorem AJ is representation-free, and claim 124 supplies
exactly its two side inputs.

## 7. Reconciliation with equioriented type A

For `A=k(1->...->n)`, Theorem A-SORT (`image-closed:53`) gives a second,
exceptional one-word realization.  If `A` is an image-feasible missing module
set, order its interval modules by the staircase order of that theorem and
reverse the resulting support.  Then

\[
 (D,E)\longmapsto A=D\cup E
 \longmapsto \operatorname{rev}_{\mathcal I_n}(A)                     \tag{31}
\]

identifies the tight two-ORT pairs with the sorted supports of the auxiliary
staircase word in `S_(2n)`.  The first model uses two sorting antimatroids in
the quiver Weyl group `S_(n+1)`; the second uses one sorting antimatroid in the
auxiliary group `S_(2n)`.  Formula (31) reconciles their lattices but does not
assert a homomorphism between those Coxeter groups.

For other orientations of type A and for Dynkin D/E, the two-coordinate model
still works.  What fails in general is only the collapse to one Armstrong
sorting order: `image-closed:54` records the supersolvability obstruction.

## 8. Source and proof locators

* Drew Armstrong, *The sorting order on a Coxeter group*, Definition 3.1,
  Corollary 3.4, the gluing lemma, Theorem 4.4, and commutation invariance:
  `references/items/papers/armstrong-the-sorting-order-on-a-coxeter-group/source/sorting_JCTA.tex`,
  especially lines 312--455 and 576--675.
* Steffen Oppermann, Idun Reiten, and Hugh Thomas, *Quotient closed
  subcategories of quiver representations*, Sections 2, 10, 11, and 13:
  `references/items/papers/oppermann-reiten-thomas-quotient-closed-subcategories-of-quiver-representations/source/arxiv_2014-01-10.tex`,
  especially lines 454--520, 2260--2599, and 3341--3403.
* Representation-directed two-side input and choice invariance:
  `threads/op-invariance/representation-directed-graded-op-categorical-proof.tex`,
  especially lines 1696--1715, 2116--2189, and 2240--2270; canonical claim
  `op-invariance:124`.
* Abstract tight-pair predecessor: `image-closed:40`.

## Canonical implications

* Replace opportunity O5's “tight conditions not yet translated” obstruction
  by Theorem ORT-I: all ordinary Dynkin orientations and types now have a
  completely Coxeter-combinatorial two-sorting model.
* The model extends to all basic representation-directed algebras over an
  algebraically closed field, conditionally only on the already proved/agent
  claim `op-invariance:124`.
* Keep the distinction between a general **join of two** sorting antimatroids
  and the exceptional equioriented-A **single** auxiliary sorting order.
* The normalized cover calculus explains why the previously refuted global
  shuffle property was stronger than, and unnecessary for, two-sorting
  gluing.
