Date: 2026-07-20T19:16:27+09:00
Agent: codex
Type: theorem
Strand: orientation-sensitive Dynkin models / ACY-h

# Equioriented type A as a Coxeter sorting order, and the Dynkin boundary

This note records two complementary results.

1. For the equioriented path algebra, the entire image-closed lattice is
   anti-isomorphic to an explicit Armstrong sorting order.  This is stronger
   than the previously recorded Yoshi-permutation enumeration.
2. A single-sorting-order extension cannot hold for all orientations of type
   A, nor for any orientation in types D and E.  The obstruction is the
   failure of supersolvability, witnessed in D/E by an explicit oriented-D4
   circuit which persists through vertex-deletion quotients.

The first statement is a proved/agent synthesis: the representation-theoretic
interval model is claim 49, while the load-bearing combinatorial inputs are
source-matched results of Pilaud and Armstrong.  The resulting lattice
anti-isomorphism is not stated verbatim in either source.

## 1. The staircase word

Let

\[
 A_n^{\mathrm{lin}}=k(1\longrightarrow2\longrightarrow\cdots
 \longrightarrow n)
\]

over an arbitrary field, and let

\[
 \mathcal I_n=\{[a,b]:1\leq a\leq b\leq n\},\qquad
 N=|\mathcal I_n|=\binom{n+1}{2}.
\]

By claim 49, \(L_I(A_n^{\mathrm{lin}})\) is the inclusion lattice of
families \(\mathcal C\subseteq\mathcal I_n\) satisfying

\[
 [a,c],[b,d]\in\mathcal C,\quad a\leq b\leq c\leq d
 \quad\Longrightarrow\quad [b,c]\in\mathcal C.       \tag{IC}
\]

Work in \(S_{2n}\), with adjacent transpositions \(s_i=(i,i+1)\), and
multiply words from left to right by right multiplication on one-line
permutations.  Order the intervals first by increasing right endpoint \(b\),
and for fixed \(b\) by decreasing left endpoint \(a\).  Label the position
\([a,b]\) by \(s_{a+b-1}\).  This gives

\[
 Q_n=(s_1)(s_3s_2)(s_5s_4s_3)\cdots
       (s_{2n-1}s_{2n-2}\cdots s_n).                  \tag{1}
\]

After the first \(b\) blocks, the identity has become

\[
 (2,4,\ldots,2b,1,3,\ldots,2b-1,2b+1,\ldots,2n).
\]

Thus the product of \(Q_n\) is

\[
 \tau_n=(2,4,\ldots,2n,1,3,\ldots,2n-1).             \tag{2}
\]

It has \(N\) inversions, so (1) is reduced.  Its inverse is

\[
 \tau_n^{-1}=(n+1,1,n+2,2,\ldots,2n,n).              \tag{3}
\]

Put \(\omega_n=Q_n^{\mathrm{rev}}\), a reduced word for
\(\tau_n^{-1}\).

The ambient group here is \(S_{2n}\), of Coxeter type \(A_{2n-1}\).  It is
not the Weyl group \(S_{n+1}\) attached to the original quiver.

## 2. Greedy facets become sorted words

Pilaud's Yoshi-hill specialization identifies the families satisfying (IC)
with the positive greedy facets

\[
 P(Q_n,w),\qquad w\in[e,\tau_n]_{\mathrm B},          \tag{4}
\]

where \(\leq_{\mathrm B}\) is strong Bruhat order.  A facet of the subword
complex \(SC(Q_n,w)\) is a set of omitted positions whose complement is a
reduced expression for \(w\), and the positive greedy facet is the
lexicographically first such omitted set.

For \(\mathcal C=P(Q_n,w_{\mathcal C})\), therefore,

\[
 A_{\mathcal C}=[N]\setminus\mathcal C               \tag{5}
\]

is the lexicographically last reduced \(Q_n\)-subword for the unique Yoshi
permutation \(w_{\mathcal C}\).

Reversal of a subword complex sends the positive greedy facet to the negative
greedy facet:

\[
 \operatorname{rev}P(Q_n,w)
   =N(\omega_n,w^{-1}).                               \tag{6}
\]

The negative greedy facet is the lexicographically last omitted set.  Taking
complements in (6) shows that

\[
 S_{\mathcal C}:=\operatorname{rev}(A_{\mathcal C})
   =\operatorname{sort}_{\omega_n}(w_{\mathcal C}^{-1}), \tag{7}
\]

the lexicographically first reduced position set in Armstrong's definition.
This step is not merely reversal of arbitrary lexicographically ordered
subsets; it uses the positive/negative greedy-facet reversal (equivalently,
the left- and right-descent greedy algorithms).

Armstrong's \(\omega_n\)-sorting order is inclusion among the position sets
in (7).  Hence

\[
\begin{aligned}
 \mathcal C\subseteq\mathcal D
 &\Longleftrightarrow A_{\mathcal C}\supseteq A_{\mathcal D}\\
 &\Longleftrightarrow S_{\mathcal C}\supseteq S_{\mathcal D}\\
 &\Longleftrightarrow
 w_{\mathcal D}^{-1}\leq_{\omega_n}w_{\mathcal C}^{-1}.
                                                               \tag{8}
\end{aligned}
\]

This proves the main identification.

**Theorem A-SORT.**  For every field and every \(n\geq1\),

\[
 \boxed{
 L_I(A_n^{\mathrm{lin}})^{\mathrm{op}}
 \cong
 \operatorname{Sort}_{\omega_n}
   \bigl([e,\tau_n^{-1}]_{\mathrm B}\bigr).}
                                                               \tag{9}
\]

The isomorphism sends \(\mathcal C\) to
\(w_{\mathcal C}^{-1}\).  The underlying set on the right is the principal
strong-Bruhat ideal because \(\omega_n\) is reduced.  Its order, however, is
the sorting order, not strong Bruhat order.

## 3. Consequences and cautions

Armstrong proves that every sorting order is a supersolvable
join-distributive lattice, graded by Coxeter length, and that on its
underlying set

\[
 \text{right weak order}\ \subseteq\ \text{sorting order}
 \ \subseteq\ \text{strong Bruhat order}.             \tag{10}
\]

Therefore \(L_I(A_n^{\mathrm{lin}})\) is supersolvable and
meet-distributive for every \(n\).  Equivalently, its rooted-circuit digraph
\(\Gamma_h\) is acyclic.  Moreover,

\[
 |\mathcal C|=N-\ell(w_{\mathcal C}),
 \qquad
 R_I(q)=\sum_{w\leq_{\mathrm B}\tau_n}
              q^{N-\ell(w)}.                          \tag{11}
\]

The Yoshi permutations are exactly the \(w\in S_{2n}\) satisfying

\[
 w(i)\leq2i,qquad
 w(2n-i+1)\geq2(n-i)+1\qquad(i\in[n]),                \tag{12}
\]

and, up to the fixed compositions described by Pilaud, give the
Dumont--Randrianarivony median-Genocchi permutation model.

The Bruhat interval itself must not be called the image-closed lattice.
Already for \(n=3\), \([e,246135]_{\mathrm B}\) is not a lattice: the
simple reflections \(s_3,s_4\) have two minimal common upper bounds
\(s_3s_4,s_4s_3\) inside the interval.

This result is also distinct from the Oppermann--Reiten--Thomas theorem:
their Coxeter sorting order describes the complements of quotient-closed
subcategories, equivalently \(L_Q^{\mathrm{op}}\), using the Weyl group
attached to the quiver.  Theorem A-SORT describes \(L_I^{\mathrm{op}}\)
using the auxiliary group \(S_{2n}\).

## 4. No uniform single-sorting extension

A dual Armstrong sorting lattice must be supersolvable.  This immediately
prevents a theorem of the form (9) for every orientation of type A: the
alternating path algebra on five vertices is radical-square-zero with
separated component \(A_5\), so claim 51 gives a cycle in \(\Gamma_h\).
The same obstruction persists in every larger alternating path containing
it as a vertex-deletion quotient.

There is a sharper uniform obstruction in the remaining simply-laced Dynkin
types.

**Theorem D/E-CYCLE.**  For every field and every orientation of a connected
Dynkin diagram of type \(D_n\) or \(E_n\), the digraph \(\Gamma_h(kQ)\) is
cyclic.  Hence \(L_I(kQ)\) is not supersolvable and neither it nor its dual
is an Armstrong sorting lattice.

Proof.  It suffices first to treat the oriented \(D_4\) corolla.  If all
three arrows point into or all point out of the hub, claim 51 gives the
field-independent two-cycle; the two cases are dual.

Up to arm permutation and duality, the only remaining orientation is

\[
 1\longrightarrow0\longleftarrow2,qquad0\longrightarrow3.    \tag{13}
\]

Let \(H\) have dimension two at the hub, dimension one at each leaf, with
the two incoming maps \(1\mapsto e_1,e_2\) and outgoing map
\((x,y)\mapsto x+y\).  For a connected thin support write \(M_S\); use

\[
 M_1=M_{\{1,0\}},\quad M_{12}=M_{\{1,2,0\}},\quad
 M_{13}=M_{\{1,0,3\}},\quad M_{23}=M_{\{2,0,3\}},\quad
 M_{123}=M_{\{1,2,0,3\}}.
\]

These are indecomposable over every field.  For the only non-thin case
\(H\), the arrow equations force every endomorphism to act by the same
scalar at all four vertices.

Direct arrow-commutation calculations give an epimorphism
\(H\twoheadrightarrow M_1\), a monomorphism
\(M_1\hookrightarrow M_{12}\), and

\[
 \operatorname{Hom}(M_1,H)=0=
 \operatorname{Hom}(M_{12},M_1).
\]

Thus \(\{H,M_{12}\}\) is an \(h\)-stem at \(M_1\), giving
\(H\to M_1\).

At \(H\), the images of maps from \(M_{13}\) and \(M_{23}\) supply the
two independent top directions.  The joint map

\[
 H\longrightarrow M_1\oplus M_{123}
\]

is injective: its hub components are the functionals \([1,0]\) and
\([1,1]\), while the second component is nonzero on the leaf-3 socle.
Moreover,

\[
 \operatorname{Hom}(H,M_{13})=
 \operatorname{Hom}(H,M_{23})=0,
 \qquad
 \operatorname{Hom}(M_1,H)=
 \operatorname{Hom}(M_{123},H)=0.
\]

Thus \(\{M_{13},M_{23}\}\) is a minimal generating family,
\(\{M_1,M_{123}\}\) is a minimal cogenerating family, and every member of
their union is essential on its own side.  Hence

\[
 \{M_{13},M_{23},M_1,M_{123}\}
\]

is an \(h\)-stem at \(H\), giving \(M_1\to H\).  Therefore
\(M_1\leftrightarrow H\).  The calculation is valid in every
characteristic; in characteristic two the hub-socle line is
\(k(e_1+e_2)\).

Now let \(Q\) have type \(D_n\) or \(E_n\).  Its branch vertex and three
immediate neighbours form a full oriented \(D_4\) subquiver \(Q'\).  If
\(e\) is the sum of the deleted vertex idempotents, then

\[
 kQ'=kQ/(kQ)e(kQ).
\]

Modules over this quotient are closed under submodules and quotients of
finite sums, and their Hom spaces are unchanged.  Thus every rooted
\(q\)-, \(s\)-, or \(h\)-stem of \(kQ'\) remains a stem for \(kQ\)
(claim 50), so the oriented-D4 cycle persists.  This proves the theorem.

## 5. Viable extension route

The obstruction rules out a *single* Armstrong sorting order uniformly, but
does not remove Coxeter combinatorics from the general problem.  In Dynkin
type, Oppermann--Reiten--Thomas identify \(L_Q^{\mathrm{op}}\) with a
sorting order on the Weyl group, and vector-space duality does the same for
\(L_S^{\mathrm{op}}\).  Claim 40 gives

\[
 L_I\cong
 \{(Q,S)\in L_Q\times L_S:
     \operatorname{sp}(Q)\subseteq S,
     \operatorname{si}(S)\subseteq Q\}.                \tag{14}
\]

Consequently the natural general Coxeter target is the tight-pair locus
expressed in these two sorting-coordinate systems, not another single
sorting order.  The missing step is to express the two tightness conditions
in (14) purely through Coxeter data such as canonical subwords, inversions,
descents, or root labels.  Claim 49's source/sink cover model makes this
translation concrete for non-equioriented type A.  Special supersolvable
orientations may still admit accidental or additional single-word models,
but there can be no all-orientation theorem of that form.

There are indeed small accidental cases: for the source or sink orientation
of \(A_3\), claim 7 gives \(L_I\cong 2^6\), which can be realized
noncanonically as the sorting order of a Coxeter word on six distinct simple
generators.  This Boolean realization does not yet point to an
orientation-sensitive analogue of the staircase word.

## 6. Source audit

- Vincent Pilaud, *Plumbing bijections*, arXiv:2512.05001v1:
  `references/items/arxiv/2512.05001v1/source/MarioLuigi.tex`, lines
  199--208 (intersection-closed intervals and Yoshi permutations),
  242--256 (strong-Bruhat/subword-complex plumbing theorem), and 258--261
  (Yoshi-hill Bruhat criterion).
- Vincent Pilaud, *The greedy flip tree of a subword complex*,
  arXiv:1203.2323, Proposition 3.1 and the positive/negative greedy-facet
  reversal.
- Drew Armstrong, *The sorting order on a Coxeter group*, JCTA 116 (2009),
  arXiv:0712.1047: local TeX lines 328--353 (lex-first sorted words),
  532--541 (weak/sorting/Bruhat comparison), and 630--647
  (supersolvable join-distributive lattice and principal-Bruhat support).
- Steffen Oppermann, Idun Reiten, Hugh Thomas, *Quotient closed
  subcategories of quiver representations*, arXiv:1205.3268: local TeX
  lines 454--520 for the leftmost-word/complement correspondence and
  3370--3403 for its sorting-antimatroid formulation.

## Canonical implications

- Admit Theorem A-SORT as a new field-independent `proved/agent` claim.
- Admit Theorem D/E-CYCLE as a new field-independent `proved/agent` claim.
- Replace the equioriented part of O5 by the exact sorting-order model.
- Record that a uniform single-sorting theorem is impossible across all
  type-A orientations, and that every orientation of D/E is impossible;
  keep the compatible-pair Coxeter translation as the viable general route.
