Date: 2026-07-12 09:02 JST
Agent: codex
Type: handoff

# Top--socle block incidence has unbounded Ferrers cores

## Outcome

Regard every indecomposable as an edge from its top block to its socle block,
as suggested by the component factorization in
`2026-07-12-0752-codex-top-socle-component-factorization.md`.  This is useful
bookkeeping, but it does **not** give a tree or a bounded crossing-block
decomposition for gentle trees.

Already for the linearly oriented hereditary `A_n`, the collapsed incidence
graph has edges

```text
Q_i -- S_j    exactly when i <= j.                              (0.1)
```

After its two pendant edges are removed, this is one 2-connected Ferrers
block of cycle rank `(n-1)(n-2)/2`.  Thus even the block-cut refinement has an
unbounded atom.  For even `n`, neither pendant factor can be absorbed into its
neighboring block polynomial, so a factor-polynomial good-leaf induction has
no first move.

A five-vertex half-crossing gives the same obstruction with a genuine
direct-sum Horn rule.  Its unique nontrivial block has six vertices, eight
edges, and cycle rank three.  One pendant `[2]_q` factor can migrate, but the
remaining two pendant factors cannot; the factor induction then stops at the
2-connected core.  The full Q/S profile still agrees.  This is an obstruction
to the block-factor mechanism, not an OP counterexample and not an
obstruction to the larger signed nonlocal leaf recurrence of
`2026-07-12-0848-codex-signed-leaf-transfer-and-boolean-boundary.md`.

## 1. The incidence graph

Let `mathcal Q` be the top-block partition and `mathcal S` the socle-block
partition.  Define a bipartite multigraph by putting one edge `e_M` between
the unique blocks containing `M`, for every `M in ind A`.  Let `H(A)` be its
simple collapse.  A Q-block polynomial is attached to its `mathcal Q` vertex,
and an S-block polynomial to its `mathcal S` vertex.

This construction retains the component factorization but forgets the Horn
rules inside an edge bundle.  Therefore graph-theoretic peeling is useful only
if the neighboring block polynomial has a universal migration rule.

## 2. Hereditary linear `A_n`: an unbounded 2-connected block

Take

```text
1 -> 2 -> ... -> n.                                             (2.1)
```

The indecomposables are the intervals `[i,j]`, `1<=i<=j<=n`.  Their tops and
socles are respectively `S_i` and `S_j`.  No two simple labels co-occur in a
top or in a socle, so all top and socle blocks are singletons.  This proves
(0.1), with the edge `Q_i--S_j` represented by `[i,j]`.

The only graph leaves are `S_1` and `Q_n`.  Delete them and their incident
simple edges.  The remaining graph has

```text
Q_1,...,Q_(n-1),    S_2,...,S_n,    edges Q_i--S_j iff i<=j.     (2.2)
```

For `n>=3`, (2.2) is 2-connected.  If a nonextreme vertex is deleted, the
remaining `Q_1` and `S_n` still connect both shores.  If `Q_1` is deleted,
`Q_2` and `S_n` do so; if `S_n` is deleted, `Q_1` and `S_(n-1)` do so.  It has

```text
n(n+1)/2 - 2 edges,    2n-2 vertices,
cycle rank (n-1)(n-2)/2.                                      (2.3)
```

Hence the block-cut tree consists of two bridge blocks attached to one atom
whose cycle rank grows quadratically.

There is no hidden direct-sum issue in this example.  Every interval is
uniserial with simple top.  If a direct sum maps onto it, one component hits
the simple top and is surjective by Nakayama.  Dually, if it embeds into a
direct sum, one component is nonzero on its essential simple socle and is
already injective.  Consequently the block systems are chains:

```text
P^Q_i(q)=[n-i+2]_q,                 P^S_j(q)=[j+1]_q.            (2.4)
```

The two graph leaves both have polynomial `[2]_q`; their neighbors both have
polynomial `[n+1]_q`.  A local factor absorption would require
`[2]_q | [n+1]_q`.  For even `n`, evaluation at `q=-1` gives

```text
[2]_(-1)=0,                 [n+1]_(-1)=1,                         (2.5)
```

so neither leaf is good.  The equality of the full products in this hereditary
case comes instead from the nonlocal pairing
`P^Q_i=P^S_(n+1-i)`.  It is not a pruning of `H(A)`.

## 3. A half-crossing with the direct-sum rule visible

Let `A` have

```text
a:1->0,    b:2->0,    c:0->3,    d:3->4,       ac=0,             (3.1)
```

and no other relation.  This is a representation-finite gentle tree.  Write

```text
A_a=M(a), B_b=M(b), C=M(c), D=M(d),
F=M(a^(-1)b), Y=M(bc), Z=M(bcd), U=M(cd).                       (3.2)
```

Together with the five simples these are all thirteen strings.  The top
blocks and their modules are

```text
Q_{12}: S1,A_a,F,S2,B_b,Y,Z;      Q_0: S0,C,U;
Q_3: S3,D;                         Q_4: S4.                       (3.3)
```

All socle-label blocks are singleton, with module bundles

```text
S_0: A_a,F,B_b,S0;    S_1:S1;    S_2:S2;
S_3:Y,C,S3;           S_4:Z,U,D,S4.                              (3.4)
```

Thus the nontrivial block of `H(A)` has shores

```text
{Q_{12},Q_0,Q_3},             {S_0,S_3,S_4}                     (3.5)
```

and edges

```text
Q_{12}--S_0,S_3,S_4;
Q_0   --S_0,S_3,S_4;
Q_3   --S_3,S_4.                                                (3.6)
```

It is 2-connected, with six vertices and eight edges, hence cycle rank three.
The remaining vertices `S_1,S_2,Q_4` are leaves attached respectively to
`Q_{12},Q_{12},S_4`.

### Exact block polynomials

The only collective quotient rule is visible inside `Q_{12}`:

```text
{A_a,B_b} -> F.                                                  (3.7)
```

Indeed the two arm submodules have sum `F`, giving an epimorphism
`A_a direct-sum B_b -> F`.  The unary quotient rules are

```text
A_a->S1,    Z->Y->B_b->S2,    F->S1,S2.                         (3.8)
```

To enumerate (3.7)--(3.8), choose a state `i=0,1,2` on the chain
`S1<A_a` and a state `j=0,1,2,3,4` on
`S2<B_b<Y<Z`.  The `F` multiplier is

```text
             j=0       j=1       j>=2
i=0           1          1          1
i=1           1        1+q        1+q
i=2           1        1+q          q,                           (3.9)
```

because `F` is optional exactly when both simple tops are already present,
and is forced when both arms are present.  Summing `q^(i+j)` times (3.9)
gives

```text
P^Q_{12}=[1,2,3,4,4,3,2,1]
          =[2]_q(1+q^2)[5]_q.                                  (3.10)
```

All remaining components have simple top or simple socle, so the same
Nakayama/essential-socle argument as in Section 2 makes their closure unary.
The `S_0` component is the ideal system of the fork
`F>{A_a,B_b}>S0`.  Therefore

```text
Q side:  P^Q_{12}=[2](1+q^2)[5],  P^Q_0=[4],
         P^Q_3=[3],                P^Q_4=[2];

S side:  P^S_0=(1+q^2)[3],         P^S_1=P^S_2=[2],
         P^S_3=[4],                P^S_4=[5].                    (3.11)
```

This independently gives the common profile

```text
[1,5,14,29,48,66,77,77,66,48,29,14,5,1]                       (3.12)
```

and total `480`; no positive evidence is being extrapolated beyond this
hand calculation.

### Why good-leaf factor migration stops

Either `S_1` or `S_2` can first migrate into `Q_{12}`, since (3.10) has one
factor `[2]`.  After that move the neighboring polynomial is

```text
(1+q^2)[5],                                                      (3.13)
```

which is nonzero at `q=-1`; the other `[2]` leaf cannot migrate.  The third
leaf is `Q_4` with polynomial `[2]`, but its neighbor has polynomial `[5]`,
also nonzero at `q=-1`.  No new graph leaf is exposed, because (3.5)--(3.6)
is one 2-connected block.  Thus the good-leaf factor algorithm makes one
move and stops, even though (3.11) has equal total products.

## 4. Mandatory battery

The same direct interval/string check gives the following mechanism audit.

| specimen | collapsed incidence graph | factor behavior |
|---|---|---|
| hereditary `1->2<-3` | tree | `P^Q_{13}=[2]P^S_2`; only one of the two symmetric S leaves can be absorbed, after which the remote `[2]` factors cancel |
| hereditary `1->2->3<-4<-5` | tree | the full top block is `{1,2,4,5}` (the shorter central intervals remove the apparent provisional cycle); `P^Q=[2][3]^2P^S_3` |
| hereditary alternating `1->2<-3->4<-5` | tree | `P^Q_{135}=[2]P^S_{24}` |
| isolated crossing `a:1->0,b:2->0,c:0->3,d:0->4`, `ad=bc=0` | one `C4` block with four pendant edges | the two core polynomials and the pendant `[2]` factors match under the visible reversal |
| adjacent crossing tree of the 08:40 notes | tree after all top/socle equivalences | the symmetric specimen has matching block sizes `1,1,1,4,20`; scalar elimination still fails because the edge bundles retain repeated `A3/A2` Horn data |
| asymmetric adjacent-crossing leaf extension | tree | the Q leaf `{S3,M(3->7)}` has `[3]`, and exactly `P^S_{27}=[3]P^Q_{25}`; this is a genuine good-leaf aggregate migration |

For the last two rows, the profiles and exact `GF(2)` direct-sum audit are in
`2026-07-12-0840-codex-adjacent-crossing-boundary-memory.md` and its paired
artifacts.  The present note adds only the block-incidence interpretation.

The battery shows both phenomena: good leaves explain some aggregate factor
migrations, but neither their existence nor a bounded block-cut core is
structurally guaranteed.  Any continued use of block incidence must attach
the full Horn boundary response to an unbounded Ferrers block; the bare graph
and its vertex polynomials are insufficient for a gentle-tree induction.

## Proposed ledger changes

- Add a route obstruction: the top--socle block incidence graph of a gentle
  tree can have an unbounded 2-connected Ferrers block; for linear hereditary
  `A_n` its cycle rank is `(n-1)(n-2)/2`.
- Record that a factor-polynomial good-leaf induction can have no first move
  (linear `A_n` for even `n`) or can stop after one move (the half-crossing
  (3.1)), even though OP holds in those examples.
- Retain block incidence only as bookkeeping for aggregate migrations such as
  the asymmetric `[3]` factor; it is not by itself a compositional proof
  mechanism.
