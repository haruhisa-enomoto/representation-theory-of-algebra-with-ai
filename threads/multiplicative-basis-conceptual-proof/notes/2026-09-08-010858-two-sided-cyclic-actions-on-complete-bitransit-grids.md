Date: 2026-09-08T01:08:58+09:00
Agent: Codex; bounded independent audit by /root/audit_two_object_return
Status: proved/agent; the full characteristic-two basis theorem remains open

# Two-sided cyclic actions on complete bitransit grids

## 1. The local normalization theorem

Let S,T be cyclic Nakayama corners, with n,m vertices respectively,
whose full local cycles have the same primitive character chi.
Suppose the internal path products and all endpoint actions are
already normalized in a first-order deformation. Write epsilon^2=0.
Consider their cross bimodule, and assume the following complete-support
conditions.

Every cross space H_ij is nonzero and bitransit, with a whole basis

```text
H_ij = (k[q]/q^l_ij) f_ij,       l_ij>=1.              (1)
```

Both endpoint cycles act by q, including the zero action when
l_ij=1. Every internal cyclic arrow acts nontrivially on the
corresponding whole generator. Number the two action directions
cyclically, so they become the positive coordinate directions on
Z^2. Their graded formulas and possible corrections are

```text
f_u -> q^p_e f_v + epsilon kappa_e q^(p_e+1) f_v,
p_e>=0;      kappa_e is present only if p_e+1<l_v.     (2)
```

The internal arrows are not themselves the f's; (2) denotes their
action maps on H. The primary cycle q commutes with each action.
Assume the integer exponents are curl-free on every mixed square
and sum to one around every full horizontal or vertical cycle.
These identities follow from the integer weights of the nonzero
graded products in the companion. In particular they still hold
when a mixed two-step product is zero. When every l_ij>=2,
nonvanishing of the full cycle action already forces all the
individual arrow actions to be nonzero, so that extra condition
is automatic.

Under these hypotheses the following assertions hold.

* With the internal corners fixed, the necessary action-cocycle
  equations modulo changes of the cross generators leave at most
  one scalar obstruction.
* If some l_ij>=3, that obstruction is zero. All left and right
  internal actions can be normalized simultaneously, fixing both
  internal algebras and their endpoint actions.
* If all l_ij<=2, the only possible obstruction is removed by
  changing one cyclic arrow in S by a multiple of epsilon q
  times that arrow. More generally, internal changes with cycle
  coefficients c_S,c_T change the obstruction by c_S-c_T.
  These changes preserve all endpoint actions on this cross bimodule.

The proof is characteristic-free. In the characteristic-two program,
the needed action formulas are supplied by the endpoint normalization
and the primitive-character support theorem. The statement does not
cover missing Homs, zero internal-arrow actions, or one-sided endpoint
actions. Simultaneous compatibility between different pairs of corners
is a separate issue.

## 2. The exponent potential and its zero levels

Lift the two cyclic directions to Z^2. Curl-freeness gives an
integer function h whose increase on an edge is p_e. Its periods are

```text
h(i+n,j)=h(i,j)+1,       h(i,j+m)=h(i,j)+1.            (3)
```

Every p_e is zero or one: it is nonnegative and belongs to a
cycle with sum one. Thus h is coordinatewise nondecreasing.
For each fixed j its zero-level vertices are exactly n consecutive
integers in the first coordinate. Write this interval as

```text
I_j=[a_j,a_j+n-1].                                   (4)
```

To see its exact length, each horizontal period has a single
unit increase, and (3) shifts the value by one. The same argument
applies to any other level. Monotonicity and vertical periodicity give

```text
d_j=a_j-a_(j+1)>=0,       sum_(one m-period) d_j=n.    (5)
```

Fill every unit square all of whose vertices have h=0. If some
d_j=n, consecutive intervals at that row are disjoint. All other
shifts in that period are zero, so the level set consists of finite
rectangles, repeated by the translation

```text
tau(i,j)=(i+n,j-m).                                  (6)
```

Otherwise consecutive intervals overlap. The level set is a connected
strip of filled squares and edges. It is contractible: any finite
sequence of its rows is built by attaching an interval row along an
interval overlap; finite loops and their fillings lie in such a
finite sequence. The same construction contracts the strip itself.

Every zero-exponent edge on the original n-by-m action grid lifts
to this zero level after translating by a horizontal period. Two
such lifts differ by a power of tau. The zero-edge complex on the
original grid is consequently this level set modulo tau. In the
connected case its first homology is Z with primitive generator tau.
In the disconnected case its components are contractible. Small
periods cause no exception: if n=1 or m=1, (5) forces the
disconnected case. This also accounts for loops and parallel edges
in the original action grid.

## 3. Length-one spaces and the active zero-edge complex

A zero-exponent edge u->v has an available coefficient exactly
when l_v>=2. Well-definedness of its q-linear action gives
l_v<=l_u. Thus its source is then active as well, where active
means length at least two. Conversely every zero edge between
active vertices is available.

Along each interval I_j, lengths can only decrease in the positive
horizontal direction. The active vertices therefore form a prefix
interval of I_j, possibly empty. The same downward-closed property
holds along vertical zero edges. Fill squares of active vertices.

Each connected component again consists of a consecutive sequence
of interval rows, with interval overlaps. It is contractible by the
same attachment argument. If a break occurs, periodicity repeats
it every m rows, so every component has a finite row range. If
no break occurs, there is one component meeting all rows; there
cannot be two, since each row has at most one active interval.
That component is preserved by tau itself, not just by a higher
power. Finite components have no nontrivial stabilizer under tau.

It follows that the active zero-edge complex on the original grid
has at most one nonzero first cohomology coordinate. If present,
it is the sum along the primitive cycle winding once horizontally
and oppositely vertically.

On an active zero square, its two composites have exponent zero,
and q at the target is nonzero. The mixed associativity equation
therefore says precisely that the signed sum of its four kappa's
vanishes. A cross-generator change

```text
f_v -> f_v+epsilon b_v q f_v                          (7)
```

changes an available coefficient by a vertex difference. On an
unavailable edge it produces no correction. The topological statement
therefore proves the asserted upper bound of one on the obstruction
after these changes. Additional cocycle equations can only reduce it.

## 4. One space of length three kills the possible cycle

Suppose l_v>=3. Only the connected-strip case needs attention.
Put r=h(v). In the rectangle

```text
[v_1-n,v_1] times [v_2-m,v_2],                        (8)
```

the level r-1 joins v-(n,0) to v-(0,m) by a zero-edge
path. Indeed its row intervals, clipped to the rectangle, are
nonempty and still overlap. This follows from (4)-(5), or from
the elementary interval fact that intersecting row intervals which
both meet a fixed interval still have a common point in it.
The path represents the primitive tau cycle after passage to the
original grid.

For any vertex w on this path, w<=v coordinatewise and
h(v)-h(w)=1. Choose any monotone action path from w to v.
Its graded product is q times the target generator. More generally,
at every intermediate z, well-definedness of the remaining q-linear
composite gives

```text
l_z >= l_v-(h(v)-h(z)).                              (9)
```

All exponents on the path are nonnegative and total one. Formula
(9) ensures that every relevant next-power edge output survives.
It also ensures survival of the next-power output for every mixed
square interchange of such a path. The mixed cocycle equations
therefore make its first-order coefficient independent of the chosen
monotone path. Denote it C(w->v).

In particular every w on the clipped zero-level path is active,
since (9) gives l_w>=l_v-1>=2. Along a directed zero edge
w->w' of that path, additivity of path coefficients gives

```text
kappa_(w,w')=C(w->v)-C(w'->v).                        (10)
```

Both endpoint values of C are zero. They are the coefficients
of a full S cycle and a full T cycle acting at the original
vertex v, respectively. Those products are exactly q f_v by the
normalized internal products and endpoint actions, and q^2 f_v
is nonzero. Summing (10) along the clipped path forces its
primitive cycle coefficient to be zero.

Thus (7) kills all zero-edge coefficients. Finally consider an
available exponent-one edge. Its target has length at least three.
The full cycle through that edge has exactly one exponent-one edge;
all other edges have exponent zero. Survival of q^2 at this
target ensures availability throughout this cycle, by the argument
in (9). Its normalized cycle action now forces the remaining
exponent-one coefficient to be zero. This proves simultaneous
normalization with S and T fixed whenever any length is at least
three. It also proves the same conclusion if there was no active
primitive cycle to begin with.

Once the cyclic-arrow actions are fixed, associativity propagates
the normalization to every internal path, on both sides. This is
induction on path length using the already fixed internal products.

## 5. Internal changes when all lengths are at most two

In this case no exponent-one correction is available. If a cycle
coefficient remains, choose one internal cyclic arrow a in S and
make the infinitesimal change

```text
a -> a+epsilon c_S q a.                              (11)
```

On the cyclic path algebra this is a derivation to first order:
the derivative of any monomial zero relation is a scalar times
a longer path and is still zero. The change is invertible to
first order. Its effect on a full local cycle is

```text
q_x -> q_x+epsilon c_S q_x^2.                        (12)
```

It retains all internal multiplication formulas in the changed
path basis. Since q^2 H=0, the cross endpoint actions stay
fixed. Extend the internal derivation by zero as a linear cochain
on the cross spaces; its coboundary adds c_S on the available
zero edges associated with a. Its value on the primitive cycle
is c_S: that cycle crosses each S arrow a signed total of one
time. The analogous change in T contributes -c_T.

Consequently the remaining coefficient changes by c_S-c_T and can
be made zero. Then (7) removes all coefficients. An essential
cycle necessarily has an available edge for every S arrow, so
q a cannot be zero for the arrow used in (11): otherwise its
action on that available edge would contradict q f_v!=0.

This generalizes the four-action example in the
[internal-gauge note](2026-09-08-004759-internal-gauge-freedom-in-two-sided-cyclic-normalization.md).
It uses neither a triangular-matrix representation-type classification
nor a forbidden-quotient assertion.

## 6. What this contributes to simultaneous normalization

For pairs satisfying Section 1, all local action coefficients have
now been reduced to the following common-corner equations. A pair
with a length-three space requires c_S=c_T to preserve its
already normalized endpoint transport. A pair with all lengths
at most two and an active primitive cycle contributes one equation
c_S-c_T=-theta_ST, where theta_ST is its remaining coefficient.
A pair without that cycle imposes no additional equation.

If these equations admit a common solution, apply the internal
changes once. On a pair of length at least three, their common
coefficient c gives the new operator q'=q+epsilon c q^2. First
rebase its whole power basis as

```text
q^i f -> (q')^i f = q^i f+epsilon i c q^(i+1) f.     (13)
```

This restores both exact endpoint-action formulas in the new internal
bases; (7) alone in the old power basis would not do that.
Now use (7) and the local proofs separately on each cross bimodule.
They normalize every covered pair simultaneously. In particular a
forest of the full constraint multigraph is sufficient. Duplicate
or reverse equations must be retained or their consistency checked
before replacing it by a simple graph. This is a conditional consequence;
the current theory
does not show that all constraints in the companion form such
a forest or that their cycle sums always vanish.

Other cross bimodules may have missing spaces, zero arrow actions,
or one-sided primary actions. Internal changes also affect those
bimodules, so the conclusion here is expressly about covered pairs.
Even full two-sided internal normalization would still leave products
of two general cross maps and the middle-family nonvanishing problem.

## 7. Independent audit and dependencies

The fresh-context auditor /root/audit_two_object_return separately
checked the uniform length-two proof, the length-at-least-three
argument, and the extension allowing length-one spaces with nonzero
arrow actions. Its checks included the interval topology, primitive
period, mixed-square detectability, the use of normalized full cycles,
and the internal-arrow coefficient. No invalidating gap was found
within these hypotheses. Its subsequent reading of this exact note
requested the explicit rebasing (13) and the constraint-multigraph
qualification, now incorporated. Section 6's conditional consequence
then follows by applying the checked changes on disjoint cross spaces.
This audit did not establish the uncovered cases or global compatibility,
and it is not a full audit of the characteristic-two theorem.

The algebraic input is the previously established primitive-character
support, endpoint normalization, and internal cyclic Nakayama path
bases. The new proof itself consists of elementary q-linear actions,
integer weights, interval topology, and associativity. No literature
classification, cleaving-diagram theorem, computation, or standardness
result is an additional input.

## Canonical implications

The local two-sided action problem is solved on the complete bitransit
grids specified in Section 1. The only possible internal-change
equation occurs when all cross lengths are at most two; one longer
space kills that local obstruction. The active goal remains the full
normed multiplicative-basis theorem. Uncovered support patterns, common
solutions across corner pairs, general cross products, and universal
middle-family detection remain open.
