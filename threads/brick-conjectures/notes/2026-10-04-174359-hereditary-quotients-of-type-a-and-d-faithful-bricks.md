# Hereditary quotients of type A and D faithful brick algebras

Date: 2026-10-04T17:43:59+09:00
Agent: Codex /root/brick_nogap_sources (constructing proof); /root (integration)
Status: proved/agent; not independently audited or owner-checked

## The hereditary quotient theorem

Let Pi be the preprojective algebra of type A_n or D_n over a field k,
and let M be a brick. Let Gamma be the connected support of M.
There is an orientation Q of Gamma and a surjection

  Pi/ann(M) -> kQ.

Consequently every quotient of Pi has no gaps in its brick dimensions.
This is about ALL QUOTIENTS of Pi, not just the already-known positive-
root dimension spectrum of Pi itself. Representation-finiteness of the
quotient is not required.

## Literature inputs and conventions

Iyama--Reading--Reiten--Thomas, arXiv:1604.08401v3:
references/items/arxiv/1604.08401v3/source/IRRT-final2.tex.
Lines307-310 assume arbitrary k and simply-laced Dynkin type.
Lines370-379 identify bricks with layers and give End(M)=k.
Lines956-957 use LEFT modules; lines1068-1079 define same-order
products of the homogeneous ideals I_i=Pi(1-e_i)Pi.
Thus every brick is isomorphic to a graded layer and its annihilator
is homogeneous for path length. Its dimension vector is a positive root.
For the latter statement, see also Asai lines1507-1513 below.

Sota Asai, Bricks over preprojective algebras and join-irreducible
elements in Coxeter groups, arXiv:1712.08311v2,12 June2018:
[arXiv:1712.08311v2](https://arxiv.org/abs/1712.08311v2)
Local source references/items/arxiv/1712.08311v2/source/arxiv-source.tex.
The unversioned local item's HTTP content-disposition pins it to v2.
Lines556-558 assume an arbitrary field and LEFT modules.
The complete type-D matrix classification is the theorem labelled
Thm_brick_D at lines1766-1861. The signed-permutation description of
join-irreducibles and the meanings of a,b,R appear at1227-1257.
All uses below concern that theorem's explicit arrow actions, not an
independent verification of its proof.

Passing to the support reduces Pi to the preprojective algebra of
Gamma. A connected subtree of D_n has type A or D. In type A all
positive roots are thin. A thin brick on any tree already gives the
desired hereditary quotient: on each support edge exactly one arrow
acts nontrivially. At most one can act nontrivially because the
two-cycle is nilpotent and acts on a one-dimensional space; at least
one must act nontrivially because otherwise the tree separates the
module. Normalize the nonzero arrows to1 along the tree. Its
annihilator quotient is the path algebra of the resulting orientation.

It remains to treat the nonthin type-D case of Asai's theorem.

## Notation extracted from Asai's matrices

Use fork vertices c and -c, where c is either1 or -1, and chain vertices
2,3,... . The positive strand has basis p_j=<j> for2<=j<=P, and the
negative strand has basis n_j=<-j> for2<=j<=N. Each fork vertex has
one basis vector. In Asai's notation

  P=a-1,  N=-b-1,
  a=w(l), b=w(|l|+1), R=w([|l|+1,n]),
  r=max{h>=0 : [1,h] is contained in ±R}.

In the nonthin case P,N>=2. If one is smaller, all vertex dimensions
are at most1, so the preceding thin case applies. Also P!=N, since
a and b cannot have the same absolute value in a signed permutation.
The longer strand covers the whole chain support, up to max(P,N).

Two endpoint facts will be used:

  -(N+1)=b belongs to R, so N+1 does not belong to R;
  P+1=a does not belong to ±R.

The second fact holds because a appears before the tail defining R,
and absolute values in the signed permutation are distinct.

Inside the chain, alpha_j goes from j+1 to j and beta_{j+1} from j
to j+1 as linear maps on these LEFT modules. All arrows in the
construction below describe linear-map direction. Retain the actual
quiver arrows inducing those selected maps and kill the reverse
arrows. Denote their orientation in the path algebra convention by Q.
Thus Q may be the opposite of the displayed action orientation when
using traversal-order multiplication; every path assertion translates
by reversing its composition order. This does not affect nonvanishing
or the resulting existence of a hereditary orientation quotient.

The following facts follow directly from Asai's displayed coefficients:

  (P) The positive strand propagates with coefficient1 along the
      orientation j-1 -> j when j belongs to R, and j -> j-1 otherwise.
      Within the chain no extra negative coordinate appears.

  (N) The negative strand propagates with nonzero coefficient along
      j -> j-1 when -j belongs to R, and j-1 -> j otherwise.
      A positive coordinate can be added only on the forward edge
      r -> r+1, where n_r goes to p_{r+1}-n_{r+1}.
      The negative coefficient remains nonzero. Missing vectors are0.

The fork actions, sufficient for the proof, are:

For r>=1:
  if2 belongs to R, then r>=2 and
      c -> p_2,  -c -> n_2,  n_2 -> c;
  if2 does not belong to R, then
      p_2 -> c,
      -c -> p_2 if r>=2,
      -c -> p_2-n_2 if r=1.
  Also n_2 -> -c if -2 belongs to R.

For r=0:
  p_2 -> c and p_2 -> -c when2 does not belong to R;
  c -> p_2-n_2 and -c -> n_2 when2 belongs to R;
  more generally c -> delta*p_2-n_2 and -c -> n_2 when -2 is not in R,
      where delta=1 if2 is in R and0 otherwise;
  n_2 -> -c when -2 belongs to R.

These formulas concern the indicated arrow, with other displayed
components allowed as specified by Asai. In particular, when2 is not
in R, the map to c kills n_2 and sends p_2 to the fork basis vector.
When r>=1 and2 is in R, the map to c kills p_2 and sends n_2 to c.

## Orientation when the positive strand is longer: P>N

Orient each chain edge by (P). Orient the edge incident with c by
the same rule: c->2 if2 is in R, and2->c otherwise.
For r>=1 orient the other fork edge -c->2.
For r=0 orient both fork edges the same way as the edge incident with c.

Every directed path wholly inside the chain acts nontrivially on a
positive basis vector, by (P). The same holds for paths ending at c.
For r=0, a path ending at either fork leaf likewise acts nontrivially
on the positive coordinate; the two fork edges are both incoming.

It remains to consider paths starting at -c, or at c when r=0.
If the initial image has a nonzero positive coordinate, that coordinate
propagates along every selected outward edge and cannot cancel: on a
selected forward edge j-1->j with j in R, a negative coordinate never
maps to a positive coordinate. This covers -c->2 when2 is not in R
and c->2 when r=0 and2 is in R.

If -c maps to n_2, an outward path along the chain can only traverse
edges whose successive indices belong to R. The negative coordinate
then propagates with coefficient1. Such a path cannot cross from N
to N+1: that edge is oriented N+1->N because -(N+1) belongs to R.
Thus the required negative basis vectors always exist. The possible
path -c->2->c, when2 is not in R, is nonzero by the fork formulas.
This checks every directed path of Q.

## Orientation when the negative strand is longer: N>P

Orient each chain edge by (N). Orient the edge at -c by the same rule:
2->-c if -2 is in R, and -c->2 otherwise.
For r>=1 orient the other fork edge2->c.
For r=0 orient both fork edges the same way as the edge at -c.

Every directed path inside the chain acts nontrivially on a negative
coordinate by (N). Any extra positive coordinate never changes the
nonzero negative coordinate. The same argument handles all selected
paths starting at a fork leaf: its image has a nonzero negative
coordinate, including p_2-n_2 and delta*p_2-n_2 in the exceptional
fork cases. Paths ending at -c also preserve a negative coordinate.

Consider a path ending at c. If r>=1 and2 is in R, its final arrow
reads the negative coordinate, so use (N). The possible path from
-c through2 to c is also nonzero.

In the remaining sink cases at c, its final arrow reads the positive
coordinate. A directed chain path toward2 follows only edges
j->j-1 with -j in R. It cannot start beyond P, because the edge at
P,P+1 is oriented P->P+1: neither sign of P+1 belongs to R.
Therefore all positive basis vectors on the path exist. Since -j in R
implies j not in R, each backward arrow carries p_j to p_{j-1}.
This makes the path to c nonzero. For r=1, the additional leaf-to-leaf
path starts with p_2-n_2 and the final arrow reads its positive
coordinate, again nonzero. This checks every directed path of Q.

All coefficients used to show nonvanishing are1 or -1, so the argument
also applies in characteristic2.

## From paths to annihilator containment

The layer grading makes ann(M) homogeneous. Kill the arrows opposite
to the chosen orientation, obtaining the usual surjection pi:Pi->kQ.
We claim ann(M) is contained in ker(pi).

Take a homogeneous component z in e_i ann(M)e_j. If pi(z) is nonzero,
then Q has its unique directed path p from i to j and deg z equals
the length of p. On a tree this is the distance from i to j. There is
only one walk in the double quiver with those endpoints and that
length, namely p. Thus z is a nonzero scalar multiple of p. But the
preceding construction makes p act nontrivially on M, contradiction.
All homogeneous endpoint components of ann(M) are therefore killed
by pi, proving the desired hereditary quotient.

## No-gap consequence for arbitrary quotients

Let A=Pi/K and let M be an A-brick of dimension d>1. Inflation makes
M a Pi-brick. The theorem gives a chain of surjections

  A -> Pi/ann_Pi(M) -> kQ,

where Q has the same Dynkin support as M. The dimension vector of M
is a positive root of that support. By the split Dynkin root
classification, kQ has an indecomposable of that dimension vector;
all its indecomposables are bricks. Its indecomposable dimension
spectrum has no gaps (equivalently, positive roots admit a chain of
simple-root deletions to a simple root). Hence kQ has a brick of
dimension d-1. Inflation supplies such a brick for A.

The proof uses the arbitrary-field form of the split Dynkin root
classification, obtainable by the usual reflection functors. In
particular it applies over algebraically closed fields, the campaign's
original scope.

## Discovery computations and scope

The construction was suggested by exact QPA tests in types A₃, D₄, D₅,
D₆ and E₆ over F₅. The [D₆/E₆ certificate package](../../../results/brick-conjectures/preprojective-quotient-no-gap.md)
preserves the finite computation. The proof above is independent of that
finite scope; no E₇ or E₈ assertion is obtained here.

## Canonical implications

All quotients of preprojective algebras of types Aₙ and Dₙ, over every
field, are excluded as brick no-gap counterexamples. Representation type
is unrestricted in this theorem. Over these algebras every brick has
End=k, so the division-ring and absolutely split conventions agree.
The unrestricted representation-finite campaign remains open. No novelty
claim or independent mathematical audit is asserted.
