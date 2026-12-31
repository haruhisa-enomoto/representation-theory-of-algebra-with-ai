# The tilted two-sector root word is the Auslander–Reiten word

Date: 2026-12-31T18:48:48+09:00
Agent: Codex /root/fac (constructing agent)
Status: proved/agent, no independent audit or owner check.

## Statement

Let \(B=\operatorname{End}_H(T)\) be representation finite, with
\(T\) a basic tilting module over a finite-dimensional hereditary path
algebra \(H\) over an algebraically closed field. Use the right module
and AIRT conventions of [the two-sector construction](2026-07-12-1405-codex-airt-projective-adapted-root-word.md)
and [the Hom-forward order](2026-07-12-1425-codex-hom-forward-root-word-theorem.md),
claims 7–8. We prove that in the specified word \(a b\)

* equal letters label precisely the members of one translation orbit,
  with consecutive occurrences related by \(\tau\), and
* the Coxeter graph is exactly the graph of translation orbits joined by
  irreducible maps.

Consequently the quotient-deletion masks are precisely the leftmost
reduced-subword supports of **this** AIRT word. The submodule-deletion
masks are the rightmost supports. The same statements hold in every
Hom-forward order with these labels. In particular this proves the
[trace–sorting circuit lemma](2026-07-12-1640-codex-incidence-campaign-handoff.md)
for every representation-finite incidence algebra by
[claim 6](2026-07-12-1250-codex-finite-type-structure.md).
The hereditary source need not be Dynkin.

The key calculation compares the inverse of the full Hom matrix to
the mesh read directly from \(a b\). It includes the block of maps
between the two Brenner–Butler sectors.

## Euler form at the cut between the sectors

Write \(c\) in admissible order, and use \(m_{ij}\) for the number of
edges between two distinct hereditary vertices. Let \(E\) be the
hereditary Euler form in the simple basis. In the AIRT convention
\[
 E(\alpha_i,\alpha_i)=1,\qquad
 E(\alpha_i,\alpha_j)=0,\quad E(\alpha_j,\alpha_i)=-m_{ij}
 \quad(i\text{ earlier than } j\text{ in }c).                \tag{1}
\]
This is the order with the first vertex simple projective. Equivalently,
one may fix the convention without path-multiplication choices. The
terminal full \(c\) block of \(a\), read backwards in the dual AIRT
construction, starts with the injectives. The dimension of \(I_i\)
is the reverse product of the reflections *after* \(i\) in \(c\)
applied to \(\alpha_i\). Thus its other simple coordinates occur only
later than \(i\). In the direction in which modules are represented,
an arrow starting at \(j\) and ending at \(i\) contributes to that
\(j\)-coordinate of \(I_i\). This forces exactly (1).

For the AIRT inputs see Amiot, Iyama, Reiten and Todorov,
[Preprojective algebras and c-sortable words](https://arxiv.org/abs/1002.4131v3),
`csortable5.tex` lines 164–183, 268–279, 442–487, 846–874,
1012–1056 and 1060–1130. In particular \(a\) is a sequence of
subwords of \(c\) with nested increasing supports ending in a full
\(c\), and \(b\) has nested decreasing supports. Full support at the
cut follows from tilting.

Let \(r=|a|\), write the word as \(s_{i_1}\cdots s_{i_N}\), and
let \(w_h\) denote its prefix product of length \(h\). Define
\[
    q_j(h)=a^{-1}w_h\alpha_j,\qquad
    \beta_x=q_{i_x}(x-1).
\]
Here and in products \(a\) also denotes its Weyl group element. The
initial basis at the sector cut is \(q_j(r)=\alpha_j\). For the
ordered indecomposables \(M_x\), the two-sector construction identifies
\(\beta_x=-[G M_x]\), where \(G\) is the inverse derived equivalence
to the hereditary category. In particular the roots on the first
sector are negatives of the hereditary module classes and those on
the second are positive. This *single* identification is important.

Let \(H_{xy}=\dim_k\operatorname{Hom}_B(M_x,M_y)\), writing \(H\)
also for the Hom matrix when indexed by positions. Then
\[
 H_{xy}=
 \begin{cases}
 E(\beta_x,\beta_y)&x\le y,\\
 0&x>y.
 \end{cases}                                                  \tag{2}
\]
Indeed later-to-earlier Hom vanishes, and earlier-to-later positive
Ext vanishes by Sections 1–2 of the Hom-forward note. The diagonal is
one since each module is exceptional by the hereditary layer
description and derived equivalence. The Euler form is preserved by
that equivalence. The cross-sector entries in (2) in particular use
the hereditary extension spaces, since one sector is shifted.

## A triangular matrix calculation

For a word \(W\) let \(K(W)\) have diagonal one and the following
entries above the diagonal, all others zero.

* Between consecutive occurrences of a label put \(+1\).
* Between positions \(x<y\) of distinct adjacent labels \(i,j\), put
  \(-m_{ij}\) if they are consecutive in the projection to \(i,j\).

Restriction to a contiguous interval commutes with this construction,
and reversal conjugates the transpose by the reversing permutation.

First consider decreasing nested blocks of subwords of \(c\) alone,
with the initial simple basis paired by (1). Let the moving basis
after each letter be obtained by applying the growing prefix to the
initial simple roots. Write \(\gamma_x\) for its \(i_x\)-vector just
before position \(x\), and \(D\) for the upper triangular matrix
with \(D_{xy}=E(\gamma_x,\gamma_y)\) for \(x\le y\). We claim
\[
                      D K(W)=1.                              \tag{3}
\]

In a block restrict the basis to its active labels. Its Euler form is
(1) in the cyclic order with the next letter first. In fact, when the
first label \(i\) is read, its basis vector \(b_i\) changes to
\(-b_i\) and each other \(b_j\) changes to \(b_j+m_{ij}b_i\).
The pairings among other vectors are unchanged by (1), while the
pairings with \(i\) interchange sides. This moves \(i\) to the end.
A complete block restores the initial order, and restricting to the
next smaller block preserves (1). In particular a full \(c\) and its
inverse preserve the nonsymmetric form \(E\).

Fix a row \(x\). Just before \(x\), pairing \(\gamma_x\) on the
left against the active basis gives the unit row at its label. Every
later label is active there. For each later position \(y\), the current
entry for \(i_y\) just before reading it is \(D_{xy}\). Reading it
negates this entry and adds \(m_{i_y j}D_{xy}\) to the entries for
other active \(j\). Thus for \(y>x\) its input equals the negative
of the input at the preceding occurrence of \(i_y\) if that occurrence
was at or after \(x\), or zero if there was none, plus the contributions
from neighboring letters since that occurrence and at or after \(x\).
Each such neighbor occurs at most once in this range. Indeed all blocks
from \(x\) through \(y\) contain \(i_y\), and a neighbor occurs in a
fixed order relative to it. Hence the contributors are exactly the
positions \(z\ge x\) with \(K(W)_{zy}<0\). The diagonal input is one,
which proves (3).

## Applying the calculation to the two sectors

Let \(d\) be the first position of the last full \(c\) block in \(a\).

* On positions \(d,\ldots,N\) the blocks are \(c\) followed by \(b\).
  They are decreasing nested, and the initial basis there is
  \(q_j(d-1)=c^{-1}\alpha_j\), paired by (1). Thus (3) gives the
  required inverse on this interval.
* On \(1,\ldots,r\), reverse \(a\) and use \(E^{\rm T}\).
  The blocks are decreasing nested for \(c^{-1}\). From the sector
  cut the reverse-prefix roots are \(-\beta_r,\ldots,-\beta_1\),
  since crossing the letter at its own position negates its root.
  The upper triangular matrix in (3) is therefore the reversed
  transpose of the corresponding block of \(H\). Reversing back
  gives the required inverse on this interval as well.
* The remaining entries of \(HK(a b)\) have row \(x<d\) and column
  \(y>r\). Write \(p\) for the preceding occurrence of the label
  at \(y\). It exists and \(p\ge d\). Telescoping the updates of
  \(q_{i_y}\) through this interval gives
  \[
      \beta_y+\beta_p
          =\sum_{p<z<y}m_{i_z i_y}\beta_z .
  \]
  As above there is at most one contribution per neighbor. All the
  positions here are later than \(x\), so pairing on the left by
  \(\beta_x\) and using (2) proves \((HK(a b))_{xy}=0\).

Together the three calculations give \(H^{-1}=K(a b)\).

## Recovering the labelled word and the circuits

The inverse Hom matrix also has its categorical mesh description.
Its column at \(M\) is \(e_M-[\theta M]+e_{\tau M}\) in the
indecomposable basis, omitting the last term at projectives and using
\(\theta M=\operatorname{rad}M\) there. Apply
\(\operatorname{Hom}(M_x,-)\) to the almost split sequences and the
projective radical inclusions to obtain this inverse. The positive
off-diagonal entry cannot cancel against a middle term, since in a
directed category there is no irreducible endomorphism of \(\tau M\).

Comparing the positive entries identifies the predecessor of each
letter with translation. For every pair of adjacent labels the full
central block contains both, giving a negative entry in their
two-letter projection. Conversely every arrow is such an entry.
The multiplicities are one by the
[directed word theorem](../../op-invariance/representation-directed-graded-op-categorical-proof.tex),
lines 972–1075 and 1147–1198, so no multiple hereditary edge can
remain. The word is precisely the directed AR word, with the given
module labels. Apply lines 193–230 and 2193–2229 of that theorem
(`op-invariance:14`, proved/agent) and claim 8 for change of Hom order.

In more explicit terms a set \(C\) is quotient-closed precisely when
the complementary word is **reduced** and every skipped letter is a
left ascent of the selected suffix following it. Reducedness is
essential in the July display (6.5), as
[the first-letter note](2026-07-12-1445-codex-cyclic-apr-pds-equivalence-obstruction.md)
points out. For a set \(T\), intersect all such \(C\) containing \(T\).
The result is \(\operatorname{ind}\operatorname{Fac}(\operatorname{add}T)\).
Thus \(Z\notin T\) is in this intersection exactly when the sum of the
images of **all** maps from \(T\) to \(Z\) is \(Z\), by finite length.
Taking inclusion-minimal \(T\) for each \(Z\) proves equality of the
rooted circuits, including the nonsingleton premises. No arbitrary
quantum PBW diagram assertion enters the argument.
