# Rank-three fans from columns and rows of a two-vertex algebra

Date: 2026-12-31T20:19:19+09:00
Agent: Codex /root/magnitude (constructing agent)
Status: proved/agent. No independent audit or owner check.

Use the differential convention and the templates in the
[short-path note](2026-12-31-200809-opposite-pairings-and-short-path-realizations.md)
and the [chain-gluing note](2026-12-31-201555-two-orthant-paths-and-dual-number-gluing.md).
Here we add ten cases from the [September subdivision list](../../../results/g-fan-rank-three-realization/path-profiles.md).
All constructions work over any field.

## Algebra

Start with vertices i,k and write

    Y=A_{ik},  B=A_{ki},  R=A_{ii}=k[h]/h²,  S=A_{kk}.

Add vertex j with A_{jj}=k. Use a left module with column components
X=A_{ij}, Z=A_{kj}, and a right module with row components
N_i=A_{ji}, N_k=A_{jk}. Set all products of a row and column element
in either order to zero. Associativity amounts to the two-vertex
multiplication and the two module structures.

First define the basic case. Put S=k[t]/t², Y=span(y₁,y₂),
B=span(b₁,b₂), X=span(x₁,x₂), Z=span(z₁,z₂). The nonzero radical
products are

    y₁t=y₂,   t b₁=b₂,   y₁ b₂=y₂ b₁=h,
    h x₁=x₂,  t z₁=z₂,   b_r x₁=z_r (r=1,2),
    y₁ z₂=y₂ z₁=x₂.                                       (1)

All omitted radical products vanish. The pairing between Y and B
is balanced and h kills Y and B, proving the two-vertex associativity.
The column action is associative because applying y after b gives the
action of yb on X and applying b after y gives zero on Z. The other
identities are the two displayed shifts by t.

The available row choices are zero, the one-dimensional row at i,
the row of dimensions (1,1) with its sole nonzero radical action
n_i y₁=n_k, and the reverse of the basic column. For the last, use
the antiautomorphism of the basic two-vertex algebra swapping y_r,b_r
and fixing t,h. This row may also be used after a change of the
two-vertex algebra via its quotient onto the basic one specified below.

The following changes are alternative, not cumulative.

* **Longer B** (stretch in the certificate). Enlarge S to scalar plus
  strictly lower triangular three by three matrices. Write t=e₂₁,
  q=e₃₂, v=qt. Enlarge B to its natural column with third basis
  vector b₃. The actions on Y and Z use the quotient killing q,v.
  The extra b₃ kills X, and y b₃=0 for every y. This factors the
  old pairing and column action through the first two entries of B.
* **Longer Z** (extra). Use the same S and B, enlarge Z to the
  natural column, and add the products

      b₃ x₁=z₃,   b₁ x₂=z₃,   b₁ h=b₃,
      b₁ y₁=q,   b₁ y₂=v.

  To check the algebra, the new B×Y pairing is S-bilinear on the
  outside and R-balanced, by tq=0, qt=v and b₃Y=0. For the triples
  YBY both associations vanish since Yq=Yv=0. For BYB the only
  nonzero results are b₁ y₁ b₂=b₁ y₂ b₁=b₃. The same two triples
  with the last b replaced by z give z₃. The products YBX still
  act by the old pairing, since Yz₃=0. The R-linearity of B acting
  on X follows from b₁ h=b₃. Also adjoin a second radical generator
  h′ to R with all products in rad R zero, b₁ h′=b₃ and h′ x₁=x₂.
  It acts trivially on Y. These identities are consistent because
  b₁ h′ x₁=z₃=b₁ x₂, y_r b₃=0 and b₃Y=0.
  Killing q,v,b₃,h′ gives the basic two-vertex quotient.
* **One more action on Y** (tied). Instead enlarge Y by w and
  enlarge S by q,v,r, with only tq=v nonzero among products in
  rad S. Add

      b₁ y₁=q,   b₂ y₁=v,   h y₁=y₂ q=y₁ v=y₁ r=w.

  The old products are unchanged. The module identity for tq=v
  is y₁ tq=w. For YBY the only nonzero triples are
  y₁ b₂ y₁=y₂ b₁ y₁=w in both associations. Both sides of BYB
  vanish. The B×Y pairing respects the shifts by t on both outside
  edges and is zero on w. The column action factors through the
  quotient killing q,v,r,w.

The radical is nilpotent in these descriptions, for example by direct
use of the products. Thus these are elementary algebras of rank three.

## Fan pieces

Write the three coordinates in the order anchor, first branch,
second branch, with the signs adjusted to (+,−,−) as before.
Retain P,J,K,A,B,C,D,E,F,T,U for rays as in the short-path note,
using B as a ray name only when discussing a fan. Put

    M=130,  L=310,  Q=331.

For the three orthants determined by the column use the following
templates.

| Anchor and branches | Basic | Changes |
| --- | --- | --- |
| i positive, j then k | Lr below | tied replaces Lr by the indicated subdivision |
| k positive, j then i | ul of the chain-gluing note | stretch gives um, extra gives wl below |
| j negative, k then i in the opposite | vR2 below | extra gives WR below |

The additional templates are

    Lr    PAF AFT BFT BTU ATU BHU ACU CJU JHU BKH JKH
    vR2   PEF BEF EAB JAB JBK
    wl    PAB ABC BCH CHM JMH BDH DJH DJK
    WR    PLF EFL BEF ABE JAB JBK

For tied replace ATU and ACU by ATQ, TUQ, ACQ and CUQ.
The reverse basic row gives the three basic pieces in the opposite
orientation. For a zero row only the old single branches remain. With
the simple row or the (1,1) row, at i negative use sr on j,k. At
k negative use respectively 0l or pl on j,i. At j positive use 0s
or ps on k,i. In the longer-B case with zero row the single branch
at i negative is the chain with mixed coordinates 31,21,11 by
Claim 7. The row cases used with the changes are exactly zero for
stretch, zero, simple or reverse basic for extra and tied, and (1,1)
for the unmodified case.

Here are the checks that these rules do apply. In the orientation
opposite the column, the reverse basic row uses only the action
through the indicated quotient. The additional diagonal elements in
the two-vertex algebra therefore vanish on the relevant cross entries
except in the following single-branch situations. In the extra case
the added b₃ is obtained from b₁ both by v on the left and h on the
right. The duplicate right action h′ and
the left action v are independent on this block even for the reverse
row, since h′ is killed in its defining quotient. In the tied case, y₁r and h y₁
supply w independently in the orthant at k negative, since r acts
trivially on the other incoming block. For the primary y₁ entry
no off-diagonal product contributes, so the two scalar operations
of the old test, repeated with r and h, fill every w entry. This
argument also proves the single-branch y test. The same argument
with v and h′ fills the b₃ entries at i negative for any of the
specified rows.

All pair checks below use the array formula M d+e N of the short-path
note, checking vanishing into shift one for these two-term complexes.

### The piece Lr and the added 331 ray

Take x=x₁, x′=x₂, y=y₁, y′=y₂. Begin with the sr matrices on x,y,y′
from the short-path note. In particular

    T=[x  y′]     U=[x  0  y′]
      [0  y ]       [0  x  y ].

Adding x′ gives Lr by subdividing AJ at C=[x x′]. For any old pair
the missing x′ entries can be supplied independently in either of two
ways. The h action on the target rows supplies them whenever the
source x matrix has full column rank. Otherwise the target differential
supplies them through changes of the source using Z if its y,y′ column
has independent rows. This means the single nonzero row or the two
independent rows of T,U,F. These conditions cover every old pair
except J to A. For C to U use the second option. For U to C, C
generates X and the final column of U spans Y by row operations.
The other new tests are the single-branch ones. This proves Lr.

In the tied case w must also be supplied. Any old target containing
the y,y′ column fills the extra entries independently by the right
actions r,q, since y₁r=y₂q=w with the other two products zero.
Among positive targets lacking that column, C generates the whole
X block, so in a map into C the h entries are free to produce w.
For target P or A, a single-column source B or F has no X column,
and the source T has x and y in independent rows, so there is again
no conflict. The only failure is U to A. Modulo source changes,
the two x′ entries come from h in the two target row coefficients.
The w entry is exactly the second of those coefficients. The y,y′
entries are unrestricted. Thus Hom(U,A[1]) has dimension one and
all the other needed vanishings persist.

The corresponding nonsplit triangle A→Q→U→A[1] gives the subdivision
at 331 by the argument of §5 of the short-path note. Its common
neighbors C and T are incompatible, since C to T is missing the
second primary x entry in the second target row. The same argument
therefore gives indecomposability and all four new cones.

### The piece at k positive

Without the extra action the mixed blocks are Z,B and give ul or
um directly. The product b_r x₁=z_r for r=1,2 is exactly the
projection used in the chain-gluing proof. For the longer Z use

    A=z₁,   B=b₁,   C=[z₁ z₂],   D=[b₁ b₂],
    M=[z₁ z₂ z₃],   H=[z₂ b₁].

The two single branches have the asserted chains by Claim 7, with
the additional b₃ supplied independently on the B branch from v
and h. The H row is minimal because b₁X spans z₁,z₃, missing z₂.
It generates all of Z by source changes. This gives J,H, and all
maps from A,C,M into H. The self-pair follows since the left action
on b₁ fills B. The tests from A,C to B use b₁X freely, with the
remaining z₂ entries supplied by the scalar and t. In reverse the
left action on b₁ suffices. From H to B the same b₁X leaves only
the z₂ entry from the scalar. The b₁ entry is free by source changes
and the lower entries from t,v. From H to D or M the target
generates Z and the left action fills B. From H to C the z₃ entry
arises from q acting on z₂, independently of the scalar, t,v acting
on b₁. From B or D to H, the b₁ row of H gives the first entry
in each column and the left action on b₁,b₂ supplies all lower
entries independently. Finally D generates Z by composition through
X and hence is compatible with J. This gives wl, which is the
subdivision of ul at M=C+J.

### The piece at j negative

Use the opposite, so the first block consists of the z_r and the
second of x₁,x₂. The old symbols A,B denote z₁,x₁ respectively.
Use E=(z₁,z₂)ᵗ, F=(x₁,x₂)ᵗ, and when present L=(z₁,z₂,z₃)ᵗ.
Both single-branch calculations are the column chains. The products
of x₁ with the internal b_r now span the entire first block. This
gives J,B and the maps from A,E to B. In reverse x₁ comes from
row changes and x₂ is supplied independently in each row by
composing z₁,z₂ with y₂,y₁ respectively. The same row-change
argument gives both maps between E and F when Z has length two
and between L and F when it has length three. In the latter case
the map from E to F also needs both z₃ coefficients. They are
supplied by the products of x₁ with b₃ and x₂ with b₁. All
other required pairs are single-branch tests. This gives vR2
and its subdivision WR on the edge PE.

As in the earlier tables, the representatives on one row or column
are indecomposable by minimality of the complementary generators.
The T,U argument only needs independence of the two Y entries modulo
their common-target radical and the triangular equal-diagonal action
on these two entries, which hold also in the tied case. All presilting
triples thus have three distinct summands. The pieces cover their
orthants by the subdivisions above. For vR2 one may start with ps,
insert E on PA and then F on PB. This proves the descriptions over
any field.
