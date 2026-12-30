# Endpoint-only CN/DN patterns supply an occupied ordinary column

Constructing author: `/root/homological_candidates`, 2026-09-27.
This is a new reduction of the case with no selected physical strip vertex.
It takes the supplied generic-rank obstruction and fully selected-arm
elimination as authored ingredients, without independently rechecking them.

## 1. Exact remaining subsets

Let n be even, and suppose the right fork has exactly one selected
indecomposable, of either C or D type. None of the physical ordinary strip
vertices is selected. The remaining selected summands form a subset of
{A,B,R} at the left endpoint.

The exact generic ranks from DFI arXiv:1508.06287v2, source lines1545--1559,
are, up to exchanging the two tangent branches,

    A=(1,0,0), B=(0,1,1), R=(1,1,1),
    C=(1,0,1), D=(0,0,1).

Assume full support and finite global dimension. The supplied generic-rank
lemma requires the selected vectors to span Z^3. With only these endpoint
vectors, the possible left subsets are exactly

    {A,B}, {A,R}, {B,R}, {A,B,R}.

Here is the elementary enumeration. If A is present, either B or R must
also be present for full support: a single C together with A misses one
tangent branch, as does a single D together with A. Either additional B
or R completes a determinant-one basis with A and the right C/D vector.
If A is absent, both B and R are required: either alone, together with
the single right-fork vector, has rank at most2 on a three-branch support,
while B and R give A=R-B and hence a determinant-one basis with C/D.
This gives precisely the four subsets above. All proper-support cases
are already covered by the separate type-A/regular-subcurve reduction.

## 2. Augmented left endpoint

In the supplied left-end construction adjoin the formal zero vertex 0,
which is always selected and whose recorded outputs are discarded. The
left arms are the tau-pairs (A,B) and (R,0), with

    theta A=theta R=Y1,
    theta B=theta 0=X1,
    tau A=B, tau R=0.

Use ordinary strip names a1=X1,b1=Y1, followed by

    a2=N1,b2=M1,a3=X2,b3=Y2,... .

Thus a left arm (U,V) with theta U=b1 and theta V=a1 is precisely an
extra ordinary column0 with a0=U,b0=V. Its absent outer neighbors may be
represented by a fully selected column -1: they have zero retained
coordinates, and any kernel outputs there are selected and disappear
from the proper kernel graph.

The supplied fully selected-arm elimination says that an arm with both
vertices selected can be deleted without changing any unselected-source
kernel on the remaining vertices. This is an equality of proper kernel
graphs; no claim about selected-source almost split maps is needed for
this reduction.

## 3. The four dictionaries

If R is selected, the arm (R,0) is fully selected and can be deleted. The
remaining arm is the ordinary column (a0,b0)=(A,B). If R is not selected,
the only rank-eligible subset is {A,B}; delete the full arm (A,B) and use
(a0,b0)=(R,0). Hence:

| Selected physical left subset | Ordinary column0 | Selection at column0 |
| --- | --- | --- |
| {A,R} | (A,B) | a0 selected, b0 free |
| {B,R} | (A,B) | a0 free, b0 selected |
| {A,B,R} | (A,B) | both selected |
| {A,B} | (R,0) | a0 free, b0 selected |

In every case column0 is occupied. Column -1 is fully selected, while
columns1,...,L contain no selected vertices. The even D_n strip has
L=n-3, which is odd. The right CN incoming criterion therefore has an
ordinary rightmost occupied column h=0, exactly as required by its
statement. The zero-labelled selected point in the last row causes no
exception: it contributes no unselected vertex or kernel edge.

For right DN, globally exchange the two strip rows and exchange C and D
to use the CN-oriented formulas. The entries of column0 exchange rows as
well; occupancy and the fully selected cap are unchanged. Thus the same
reduction supplies an occupied ordinary prefix in every DN case too.

## Consequence and limit

There is no separate endpoint-only gap in the ordinary-occupied CN/DN
height theorem: all full-support, rank-eligible endpoint-only patterns
are instances of it after the exact column dictionary above. Proper
support and failed rank saturation are covered by their separate supplied
reductions. Once the independently constructing CN/DN ordinary-prefix
height argument is completed, it applies here uniformly for every even
n, and the graph-to-DFI interface gives global dimension at most5.

This note does not assume that all four patterns have finite global
dimension, and does not replace the remaining ordinary-prefix height
argument by finite samples. It supplies that argument's missing occupied
column hypothesis in the endpoint-only case.
