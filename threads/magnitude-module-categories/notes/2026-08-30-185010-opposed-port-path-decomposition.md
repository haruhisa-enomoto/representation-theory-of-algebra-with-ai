# Opposed-port path decomposition at three-arm meshes

Date: 2026-08-30T18:50:10+09:00

Agent: Codex (GPT-5.6)

## Scope and status

Continue in Claim 30's terminal representation-finite category.  This note
shows that all three-arm ports can be spliced through opposite-index ports,
except for exactly `q_X-p_X` unmatched ports of each colour.  The resulting
global mono and epi trajectories are finite paths by Liu's strict degree
comparison.  The result is `proved/agent` and uses no covering theory.

This does not prove the terminal inequality.  It turns the local surplus into
an exact path-end count: every nonmonochromatic three-arm mesh contributes at
least one ordinary end, while only the further `q_X-p_X-1` ends are available
to compensate the monochromatic meshes.

## 1. The local opposed-turn graphs

Fix a three-middle almost-split sequence

```text
0 -> A --(a_1,a_2,a_3)--> B_1 direct_sum B_2 direct_sum B_3
     --(b_1,b_2,b_3)--> X -> 0.                         (1)
```

Put

```text
P={i | a_i is monic},                 Q={j | b_j is monic},
p=|P|,                                q=|Q|.
```

The length argument in Claim 30 has the following indexed form:

```text
i in P  implies  {1,2,3} minus {i} is contained in Q.   (2)
```

Indeed, if `a_i` is monic and `{i,j,k}={1,2,3}`, then
`length(X)-length(B_j)>0` and `length(X)-length(B_k)>0`, so `b_j` and
`b_k` are monic.

Define the **monic opposed-turn graph** `H_m(X)` with vertex classes `P` and
`Q`, and put an edge between the upper port `i in P` and the lower port
`j in Q` exactly when `i!=j`.  Every such edge is a legitimate opposite
monic turn.  A direct case analysis using `(2)` gives

```text
number of components of H_m(X)
  =q-p+1  if (p,q)=(3,3),
  =q-p    otherwise,                                  (3)
```

where the empty graph at type `(0,0)` has zero components.  More explicitly:

- if `p=0`, the `q` lower ports are isolated;
- if `p=1,q=2`, the graph is a two-leaf star;
- if `p=1,q=3`, that star and the same-index lower port are the two
  components;
- if `p=2,q=3`, the graph is connected; and
- if `p=q=3`, it is `K_(3,3)` with its diagonal matching removed and is
  connected.

In particular `H_m(X)` has a matching saturating all `p` upper ports and
leaving exactly `q-p` lower ports unmatched.

There is a dual graph.  Its lower vertex class is `Q^c`, the lower epic
ports, and its upper vertex class is `P^c`, the upper epic ports; again join
distinct indices.  The dual of `(2)` says that a lower epic port is adjacent
to both opposite upper epic ports.  Therefore

```text
number of components of H_e(X)
  =q-p+1  if (p,q)=(0,0),
  =q-p    otherwise,                                  (4)
```

where the empty graph at type `(3,3)` has zero components.  It has a matching
saturating all `3-q` lower epic ports and leaving exactly

```text
(3-p)-(3-q)=q-p
```

upper epic ports unmatched.

Thus both colours admit a local derangement matching.  At a type `(3,3)`
mesh all monic ports are paired and at a type `(0,0)` mesh all epic ports are
paired.  Every nonmonochromatic mesh leaves exactly `q-p>=1` ports unmatched
in each colour.

## 2. Global path decomposition

Start with Claim 30's fixed-cokernel monic strands through two-arm meshes.
At each three-arm mesh, choose one of the matchings from Section 1 and splice
the end at every matched lower monic port to the start at its paired upper
monic port.  Along each fixed-charge strand the cokernel charge is constant.
At a three-arm splice the trajectory goes from a lower charge `V_j` to an
opposite upper charge `U_i`; Claim 56 gives

```text
length(V_j)>length(U_i).
```

Hence charge length strictly decreases at every three-arm splice.  A
component containing such a splice cannot be a cycle.  A component containing
no three-arm splice is one of Claim 30's original finite paths, whose
non-cyclicity follows from Liu's strict right-degree comparison.

Every upper monic port at a three-arm mesh is spliced, and an irreducible
monomorphism cannot start at an injective.  It follows that every component
starts at the upper monic arm of a one-middle mesh.  It ends either

- at an irreducible monomorphism ending at a projective; or
- at one of the `q_X-p_X` unmatched lower monic ports of a
  nonmonochromatic three-arm mesh.

Consequently the monic construction decomposes all monic arrow occurrences
into `E_1` finite directed paths and gives the exact endpoint identity

```text
E_1=ell+sum_(alpha(X)=3)(q_X-p_X).                       (5)
```

The epi construction is dual.  Splice every lower epic port through an
opposite upper epic port by joining the end at that upper port to the start at
the paired lower port.  Claim 56 makes the epic charge length decrease
strictly at every such splice; a component without one is finite by Liu's
strict left-degree comparison.  Every resulting component starts at the
lower epic arm of a one-middle mesh and ends either at an irreducible epi
starting at an injective or at one of the `q_X-p_X` unmatched upper epic
ports of a nonmonochromatic three-arm mesh.  It gives a second path
decomposition and the same identity `(5)`.

The local matchings need not be unique, but existence and all endpoint
counts are intrinsic.  Equation `(5)` was already known from the signed arm
balance; the new content is its realization by two simultaneous families of
cover-free, degree-descending paths with precisely located ends.

## 3. What remains for compensation

Write `d_X=q_X-p_X`.  The terminal surplus is

```text
sum_(alpha(X)=3)(d_X-1).                                (6)
```

The path decomposition makes `(6)` literal:

- a nonmonochromatic mesh has `d_X>=1`; its first unmatched port is the
  ordinary end needed merely to terminate the local flow;
- its further `d_X-1` unmatched ports are the positive reserve; and
- a monochromatic mesh has no unmatched port and contributes the negative
  unit `-1`.

Thus the remaining theorem is exactly an injection of the monochromatic
meshes into the **extra**, not merely all, unmatched path ends.  The local
derangement removes same-index hooks from every selected splice, so any
failure of such an injection must be global: it has to propagate through
whole degree-descending paths and finite arrow-translation orbits.  This is
the same no-exit obstruction isolated by Claims 54--55, now with the
unoriented local turns replaced by explicit opposed-port path ends.

An arbitrary incidence crown still gives no contradiction.  The
bidirected-three-star regression of Claim 49 has many graph cycles but enough
unmatched path ends; the proof must use a shortage of the extra ends.

## Canonical implications

- Add the local derangement and global path decomposition as Claim 57.
- In the Hall no-exit target, use `q_X-p_X` unmatched ports as the exact
  local exits and reserve only `q_X-p_X-1` of them at each nonmonochromatic
  mesh for monochromatic compensation.
- Treat same-index turns as avoidable in the chosen path decomposition;
  their mere occurrence in the full incidence graph is not an obstruction.
