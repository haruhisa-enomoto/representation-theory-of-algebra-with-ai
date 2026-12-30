# The incoming-D2 branch of an asymmetric CN tail

Constructing author: `/root/fresh_candidates`, 2026-09-27.
This is an original construction using the incoming-D2 criterion supplied by
`/root/homological_candidates`, the cap supplied by `/root`, and the CD
transfer supplied by `/root/paper_candidates`. These ingredients are used
with their constructing-author provenance; they are not independently
audited here. The no-incoming-D2 branch is assigned to a different author.

## Setup and supplied inputs

Use the CN labels of `cn-both-free.md`: X=a_L and Y=b_L are free, C1 is
selected, and D1,C2,D2 are free. The ordinary strip satisfies

```
θa_i=a_(i−1)+b_(i+1), θb_i=b_(i−1)+a_(i+1),
τa_i=b_i, τb_i=a_i,
θX=a_(L−1)+D1+D2, θY=b_(L−1)+C1+C2,
θC_i=X, θD_i=Y, τC_i=D_i.
```

Let h be the rightmost occupied ordinary column; every ordinary vertex to
its right is unselected. Put `d=L−h>=1`. The incoming criterion in
`homological/cn-incoming-d2.md` says that D2 has an incoming proper kernel
edge precisely when the selected part of column h contains

```
Z_h=a_h if d is even, and Z_h=b_h if d is odd.
```

The present note treats that branch. The existence of an occupied ordinary
column, including an augmented column zero when required, is the separate
endpoint reduction in `homological/cn-endpoint-only-reduction.md`.

All cyclicity assertions concern the directed proper relative kernel graph.
Selected kernel terms are omitted from that graph but retained as
projectives when applying Hom(M,−).

## Odd d gives a self-cycle

Suppose d is odd and b_h is selected. Translate h to zero for the pulse
calculation, so the empty ordinary tail consists of columns 1 through d.
First temporarily select a_0 as well. The source a_1 has retained levels

* a single right-moving alternating-row vertex from column 1 through d,
  reaching X=a_d at time `d−1`;
* D1+D2 at time d;
* Y=b_d at time `d+1`;
* the single left-moving row vertex b_(d−k) at time `d+1+k`, for
  `k=0,...,d−1`.

The next term b_0 is selected, at time `2d+1`. At time `2d+2` the negative
residual is `−a_1`. All intermediate rightward or leftward terms not listed
cancel the τ of the preceding level. At the fork, the two D-coordinates
produce `2Y−Y=Y`, and the next two C-coordinates cancel against their
τ-predecessors. Thus a_1 has a self-kernel.

The same self-kernel survives if a_0 is unselected. To see this without
assuming linearity of arbitrary truncated recurrences, treat its retained
coefficients as nonnegative external input into b_1. For odd d, a unit
b_1 pulse moves right alternating rows, reaches Y at time `d−1`, then C2
at time d, then zero, and has sole proper negative residual D2 at time
`d+2`. It never visits a_1 and never has a positive D2 coordinate.

For the original a_1-source any such input into b_1 starts no earlier than
time two. The negative D2 outputs of these added pulses therefore occur no
earlier than time `d+4`, after the base pulse's only positive D2 term at
time d. They cannot cancel that base term, cannot cancel its a_1 kernel,
and cannot cancel one another because none has positive D2. At every other
unselected coordinate all added residuals are nonnegative or zero, and the
base pulse has no negative term there. Coordinatewise truncation thus
commutes with this particular superposition. The selected b_0 prevents any
additional leftward tail output; the arbitrary left-side behavior feeding
a_0 is accounted for by its nonnegative inputs into b_1.

Consequently the self-kernel a_1 at level `2d+2` persists for the actual
selection pattern. Global acyclicity excludes odd d in the incoming-D2
branch.

## Even d and a full column h give a two-cycle

Now d is even, so the incoming criterion requires a_h selected. A unit
source a_(h+1) moves right alternating rows to Y, then to C2, then vanishes
with sole proper kernel D2. Its left term a_h is selected, so this pulse
never enters the opposite part of the graph. In particular,

```
K(a_(h+1))={D2}.
```

If b_h is selected too, the D2-source moves left in the b-row and stops at
b_h, with sole kernel a_(h+1), by the ray formula in `cn-both-free.md`.
This gives the two-cycle `D2 -> a_(h+1) -> D2`.

Thus in the acyclic incoming-D2 case one necessarily has

```
d even, a_h selected, b_h unselected,
all ordinary columns h+1,...,L completely unselected.
```

No bound on d is asserted. In fact the following transfer is independent
of its positive even value.

## Exact core transfer for an even tail

Call the graph at or to the left of column h the core; it can have any
opposite boundary. The only possible core-to-tail entry is
`b_h -> a_(h+1)`, because a_h is selected. A unit a_(h+1) input has the
right-moving pulse just described: it reaches Y, then C2, then has sole
proper negative D2 at delay `d+2`. It never visits b_(h+1), so it returns
no positive signal to the core. It also has no positive D2 term.

Arbitrary nonnegative input pulses therefore superpose exactly. The only
negative unselected coordinate of any input response is D2, and no input
response has a positive coefficient there. There is no cancellation
between different input responses. In particular, for a source in the
core the retained core dynamics agree with those obtained by attaching an
ordinary empty ray to its right. The proper kernel on the core is its
ordinary-strip kernel, and there is an additional D2 kernel for each
occurrence of b_h in that retained core ladder. Its multiplicity is the
sum of those b_h coefficients. The delays of these D2 outputs affect no
retained coordinate.

Equivalently, replace the entire CN tail by a free ordinary column h+1
and a fully selected ordinary column h+2. Denote b_(h+1) in this cap by D.
The cap input a_(h+1) moves to a selected right neighbor and then has sole
proper negative D; it has no core feedback. Hence it has exactly the same
core kernel support and D-output support as the CN input, although with a
different output delay. This is the cap interface used in
`root/cn-even-cap-bridge.md`.

### Source D2 and an arbitrary opposite boundary

The D2-source itself reaches b_(h+1) at time d, and b_h at time `d+1`.
Up to selected right-hand outputs, its two-level state at this crossing is
exactly the cap's D-source state at times zero and one. The old CN ray
cancels a rightward term which is selected in the cap; both retain precisely
b_h on entering the core.

Thereafter the retained core states agree, including any behavior caused
by an opposite physical boundary. Every new core-to-tail input has the
zero-feedback response already proved. Its negative output is D2 in CN
and D in the cap, with different delays but the same multiplicity. These
negative outputs cannot affect the retained dynamics or cancel the initial
fork unit, which occurred strictly earlier. Thus the outgoing relative
kernel support of D2 is exactly that of cap D.

This proves equality of the induced relative kernel graphs on

```
core unselected vertices together with D2
```

and the corresponding cap vertices. It does not require that a selected
ordinary b-row absorber occur before another physical fork.

When there is such an absorber, the description specializes to the simple
formula: if j<h is the largest selected b-index, then
`K(D2)={a_(j+1)}`, omitting the term if selected. If no b-index occurs in
an already ordinary left continuation, the corresponding one-sided
frontier has one point and the proper kernel is empty.

## Arbitrary original tail sources: a Hom-projective-dimension argument

The induced graph comparison suffices for core sources and D2. The following
argument treats all other original tail/fork sources without asserting an
unproved source-by-source graph identification.

Let the original selected module be M, and put

```
T=M ⊕ b_h ⊕ D2.
```

The selected column h is now full, and the right fork is CD: C1 and D2 are
selected, while D1 and C2 remain free. For a source v strictly to the right
of h, the T-ladder cannot cross this fully selected wall. Its middle terms
can involve only `a_h,b_h,C1,D2`.

Use the supplied CD transparent-tail transfer from
`papers/dfi-cd-transparent-boundary.md`. To the right of a fully selected
ordinary wall it has no unselected kernel target: in the corresponding
ordinary strip the selected points lie on or to the left of that wall,
so the frontier of a source on its right has a single minimal point.
Moreover, neither wall coordinate can be a negative kernel output because
its τ-mate is selected and has retained coefficient zero. Consequently a
right add(T)-approximation of v has kernel and middle terms satisfying

```
K_v in add(C1,D2),
T_v in add(a_h,b_h,C1,D2).
```

If v is newly selected in T, its trivial approximation has the same stated
property. These assertions use the physical CD ladder, so selected kernel
terms are retained even though the transparent-strip description records
only proper kernels.

Write `F=Hom_R(M,−)`. The approximation need not be surjective as an
R-module map. Nevertheless it yields the short exact sequence

```
0 -> F(K_v) -> F(T_v) -> F(v) -> 0,
```

because every summand of M belongs to add(T), so the right approximation
is surjective after applying F. Left exactness identifies its kernel.

The ordinary cap height theorem, through the exact core+D2 interface,
gives projective-dimension bounds over End_R(M):

```
pd F(b_h) <=3,
pd F(D2) <=2.
```

The second bound uses the cap's extra source a_(h+1), whose sole proper
kernel is D, together with the cap height bound three. Also F(a_h) and
F(C1) are projective because a_h and C1 are selected in M. Therefore

```
pd F(K_v) <=2,
pd F(T_v) <=3,
pd F(v) <= max(pd F(T_v), pd F(K_v)+1) <=3.
```

This gives the required Hom-projective-dimension bound for every original
tail and fork source, including the source impulses not represented by a
core vertex. It is a projective-dimension argument, not a claim that their
original relative kernel heights were separately classified.

## Coverage and dependencies

This completes the incoming-D2 branch, subject to the separately authored
ordinary cap height theorem and CD transfer used above:

* odd d is impossible under acyclicity;
* even d with both rows at h selected is impossible;
* even d with only a_h selected admits the exact composable core+D2 cap,
  and every remaining original source has Hom-projective dimension at most
  three by the add(T) argument.

The no-incoming-D2 branch is assigned to `/root/homological_candidates` and
is not claimed proved here. The existence/normalization of h and the
conversion from these Hom bounds to the final global-dimension statement
remain with their respective constructing authors. This note does not
independently audit those arguments or declare the campaign settled.
