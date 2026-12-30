# Arrow-orbit mesh Hall reduction

Date: 2026-08-31T03:36:43+09:00

Agent: Codex (GPT-5.6)

## Scope and status

This note gives a boundary-permutation-aware Hall reduction for the terminal
category of Claim 30.  The reduction and its local curvature identity are
`proved/agent`.  Saturation of the resulting graph in the exact 748-state
QPA corpus is `verified-computationally` only in that finite scope.  The
universal Hall inequality remains open.

Unlike the failed local Ext-multiplication map in Claim 66, this graph lets
an arrow use the meshes encountered anywhere along its complete
arrow-translation orbit.  It therefore retains the entire finite-orbit
boundary interval.

## 1. The orbit-expanded graph

Let `theta(B->X)=(tau X->B)` be arrow translation.  Its orbits partition the
irreducible-arrow occurrences.  For an orbit `O`, let `M(O)` be the set of
meshes at which two successive arrows of `O` form an upper/lower arm pair.
Make a bipartite graph as follows:

- the left vertices are the individual irreducible-arrow occurrences;
- the right vertices are two labelled copies `(X,0),(X,1)` of every mesh;
- every arrow in `O` is adjacent to both copies of every mesh in `M(O)`.

Arrows in one orbit have the same neighborhood.  Hence Hall's condition for
arbitrary left subsets is equivalent to

```text
sum_(O in T)|O| <= 2 |union_(O in T) M(O)|             (1)
```

for every family `T` of complete arrow orbits: for a fixed family the
hardest left subset contains all arrows in each orbit it meets.  A
left-saturating matching injects all `A` arrow occurrences into the `2E`
mesh slots and proves the terminal magnitude inequality.

This is a sufficient strengthening, not an equivalent reformulation of the
original inequality: the latter is only `(1)` for the family of all orbits.

## 2. Exact subset curvature

For a family `T`, let `r_X(T)` be the number of middle-summand arms of the
mesh `X` belonging to selected orbits.  Let `p_X(T)` and `q_X(T)` count the
selected upper and lower monic arms.  Put

```text
delta_X(T)=2-r_X(T)-p_X(T)+q_X(T).                     (2)
```

If `f(T)` is the number of finite selected orbits, then

```text
sum_(O in T)|O|=sum_X r_X(T)+f(T).                     (3)
```

Indeed, a finite orbit of `L` arrows traverses `L-1` meshes, whereas a cyclic
orbit traverses `L` meshes, with arm occurrences counted with multiplicity.

Every finite orbit begins at an irreducible arrow whose source is injective
and ends at one whose target is projective.  The first arrow is epic, since
a monomorphism out of an injective splits, and the last is monic, since an
epimorphism onto a projective splits.  Along the orbit, the monic indicators
of consecutive lower and upper arrows telescope.  Cyclic orbits contribute
zero.  Therefore

```text
f(T)=sum_X(p_X(T)-q_X(T)).                              (4)
```

Combining `(2)`--`(4)` gives the exact Hall-slack identity

```text
2 |union_(O in T) M(O)| - sum_(O in T)|O|
  =sum_(X met by T) delta_X(T).                        (5)
```

For the family of all orbits, the one-arm and two-arm terms in `(5)` vanish,
and a three-arm term is `q_X-p_X-1`.  Thus `(5)` recovers exactly Claim 30's
terminal surplus.

## 3. The local sign table

At a three-arm mesh write `P` for the upper-monic index set and `Q` for the
lower-monic index set.  Claim 62's cross-polarity exclusion says that the
only possibilities are

```text
P empty,                 Q arbitrary;
Q={1,2,3},               P arbitrary;
P={i},                   Q={1,2,3} minus {i}.
```

The last line is the realizable type `(1,2)`.  Substitution in `(2)` shows:

- `delta_X(T)>=0` for every one- or two-arm selected subset;
- for all three arms, `delta_X(T)=q_X-p_X-1`;
- the only negative value is `-1`, occurring when all arms of a type `00`
  or type `33` mesh are selected.

For later use, the zero-curvature partial patterns have the following exact
finite list:

- at a two-arm mesh, one selected arm whose upper arrow is monic and lower
  arrow is epic;
- at type `00` or `01`, two selected arms which are epic on both sides;
- at type `23` or `33`, two selected arms which are monic on both sides;
- at type `12`, one or two selected arms containing its distinguished
  upper-monic/lower-epic index.

This list follows directly from Claim 62's three possible forms for `(P,Q)`.
It is `proved/agent`, independently of the census.

Thus a Hall failure is not an arbitrary graph defect.  It is a family of
whole boundary orbits containing more fully occupied monochromatic
three-meshes than the positive curvature supplied by its partial boundary
meshes and nonmonochromatic three-meshes.

After decomposing the selected orbit--mesh incidence graph into connected
components, one component already has negative curvature.  The live
universal target can therefore be stated sharply:

> A connected family of complete arrow-translation orbits in a terminal AR
> quiver cannot have negative total curvature `(2)`.

This is the new no-exit form of the boundary problem.  Partial meshes with
positive curvature are literal exits.  A minimal negative component can
meet the omitted orbits only through zero-curvature partial patterns; those
patterns are the next candidates for Liu--Brenner propagation.

A stronger single target would also settle terminal equality:

> Every orbit family which fully occupies at least one three-arm mesh has
> strictly positive curvature `(2)`.

Indeed, a family with no fully occupied three-mesh has only nonnegative
local terms.  The stronger statement therefore implies Hall for every
family.  Applied to the family of all orbits, it also makes the terminal
surplus strictly positive whenever a three-middle mesh exists.

## 4. Exact finite evidence

The durable verifier is

```text
experiments/magnitude-module-categories/verify_arrow_orbit_mesh_hall.py
```

It uses the source-faithful QPA Rust port through Python binding 0.1.0,
right modules over `GF(2)`, left-to-right path composition, and uncapped AR
knitting.  It exhausted the established 748 terminal states:

```text
corpus                                              states
positive-definite incidence algebras on 5/6 points   131
prior bound-path corpus                               75
tested three-vertex S5 corpus                          70
all orientations of D4--D8 and E6--E8                 472
```

The combined objects are

```text
arrows                  60,446
meshes                  32,708
finite theta-orbits      4,028
cyclic theta-orbits         23
```

Every orbit-expanded graph has a matching saturating all arrows, and every
individual orbit has slack at least one.  By contrast, the doubled graph
using only the meshes immediately adjacent to each arrow fails in 339 of the
748 states.  Thus the success is genuinely due to full-orbit transport, not
to an unnoticed local injection.

For every one of the 4,323 three-arm meshes, the verifier additionally forces
all incident orbits and solves the integral maximum-closure problem over all
orbit-family enlargements by a minimum cut.  Every resulting maximum
deficiency is strictly negative.  Thus every selected family fully occupying
a three-mesh has strictly positive curvature in this finite scope.

There are 4,141 forced closures selecting the entire arrow-orbit system and
182 proper closures, omitting at most three orbits.  The 182 proper closures
have 719 partial boundary-mesh occurrences.  Every one has the single
profile

```text
(alpha,r,p,q,delta)=(2,1,1,0,0),
```

namely a mixed two-arm mesh cut along its same-index upper-monic/lower-epic
hook.  None uses one of the three possible zero-curvature partial
three-mesh patterns listed above.  This finite rigidity suggests the next
target: reduce a minimal nonpositive family to a subsystem whose only cuts
are these mixed two-mesh hooks, then apply intrinsic degree propagation to
that subsystem.

Machine output:
`data/magnitude-module-categories/arrow-orbit-mesh-hall.json`.
Human-readable computation record:
[`results/magnitude-module-categories/arrow-orbit-mesh-hall.md`](../../../results/magnitude-module-categories/arrow-orbit-mesh-hall.md).

## Canonical implications

- Use `(5)` as the primary boundary-permutation-aware terminal reduction.
- The immediate universal target is the exclusion of a connected negative
  orbit family, not a local arrow-to-adjacent-mesh injection.
- Prefer the stronger unified target that any family fully occupying a
  three-mesh has positive curvature; it would also give terminal strictness.
- In a minimal negative family, inspect only zero-curvature partial boundary
  patterns; positive-curvature partial meshes already provide exits.
- First test the sharper mixed-two-mesh boundary lemma suggested by all 182
  proper optimal closures; do not assume it universally from the census.
- The 748-state matching is finite evidence and must not be cited as a proof
  of universal Hall.
