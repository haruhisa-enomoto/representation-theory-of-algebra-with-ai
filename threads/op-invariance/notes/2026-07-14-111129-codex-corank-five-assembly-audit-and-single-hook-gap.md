Date: 2026-07-14T11:11:29+09:00
Agent: codex
Type: synthesis
Campaign: universal corank five
Strand: occurrence-current conservation
Related strands: reachable-core current; factor-tau ladder death geometry; boundary-moment current

# Assembly audit: the single-hook feeder boundary is still open

## 1. Verdict

The current corank-five package does not yet assemble to a proof.  The
occurrence cube and hook inclusion-exclusion close the raw interior, and the
clean spaced-pair/diamond tau-corner exchange closes one genuine degree-two
boundary.  They do not exhaust the boundary created when a fifth vertex
destroys a single face hook.  The smallest missing packet is already the
ordered one-hook middle-feeder/endpoint-branch packet described in Section 3
below.  It is strictly local and non-target-strength.

The primitive-birth theorem remains useful and correct for locating the
genuinely new five-support endpoints, but classification of endpoints is not
the same as a conservation law pairing their charges.

## 2. Exact classification of the `S -> L` access transition

Let `G subset R` be the good and rooted deletion antimatroids.  Let `D` be
good, let `D+x` be good, and suppose

```text
y in S(D)=U_R(D),
E=D union {x,y} is rooted and killed,
|E|<=5.                                                   (2.1)
```

Then `y` is nonprojective and

```text
N_E^-(y)={x}.                                             (2.2)
```

Indeed, `D` is rooted.  If `y` were projective or received an arrow from a
member of `D`, then `D+y` would already be rooted, contrary to
`y in S(D)`.  Since `D+x+y` is rooted and there is only one new possible
feeder, necessarily `x->y`.

Assume now `|E|=5`.  If `E` has no rooted killed four-face, the primitive
five-support theorem applies.  Its unique rooted face must be
`E-y=D+x`, and (2.2) identifies the last two vertices in its Hamilton path:

```text
x=c, y=w.
```

Thus this transition is exactly a primitive `H_sus` or `F_sus` birth.  In
particular there is no primitive `T_sus` transition.

Otherwise `E` has a rooted killed four-face.  Such a face is neither `E-y`,
which is good, nor `E-x`, which is unrooted.  Hence every killed four-face
has the form

```text
E-z,  z in D,                                             (2.3)
```

and contains the access edge `x->y`.  Its death has the already classified
four-support hook, `T`, or `F` provenance.  This is the inherited-access
sector.  Importantly, (2.3) does not say that the same face ladder persists
after `z` is restored: the fifth vertex can repair that ladder while another
ladder dies.  Calling every nonprimitive `S->L` transition “persistence”
would therefore be an unjustified strengthening.

For total support below five there is no new five-support endpoint: primitive
deaths are among the previously classified hook/`T`/`F` packets.  Thus (2.2)
--(2.3) give the exact support-at-most-five access split needed by the
two-color current.

## 3. The smallest missing nonfixed packet

Let the four-face `E-x` contain the hook

```text
h=(a,u,b),
a->u->b,  tau b=a,
N_(E-x)^-(u)={a},  N_(E-x)^-(b)={u}.                    (3.1)
```

There are two ways for `x` to destroy this hook.

### Middle feeder

If `x->u`, then, provided `x` does not also feed `b`, the old endpoint
ladder in the five-set starts exactly

```text
b, u, x, (theta_E x-tau_E u)_+,... .                    (3.2)
```

The clean diamond is only the special case in which the fourth layer in
(3.2) is zero by a single tau cancellation.  The proved tau-corner exchange
maps a clean spaced hook pair to precisely this clean diamond.  It gives no
reduction when

```text
(theta_E x-tau_E u)_+ != 0.                             (3.3)
```

On five support the residue in (3.3) can contain the remaining vertex and
can either reach the wall or die.  Its ordered provenance cannot be inferred
from the hook mask or from the abstract cube signs.

### Endpoint branch

If `x->b`, mesh incidence gives `a->x`, and the ladder begins

```text
b, u+x,... .                                            (3.4)
```

The simultaneous middle/endpoint case is excluded by the usual
no-transitive-triangle/CBHR constraint, but (3.4) itself can either repair
the face death or remain killed.  The latter is an `L->L` endpoint-branch
packet, not a primitive birth and not part of the clean diamond exchange.

Consequently the first missing local theorem is an occurrence-component
balance for (3.2)--(3.4), retaining the residual ladder layer, root-access
token, and any return/fold contact.  Proving only the clean
`spaced pair <-> diamond` swap does not establish this theorem.

## 4. What is and is not already exhausted

- The Boolean cube identity is exact for occurrence-labelled interior
  coordinates.  Folds and same-vertex collisions become labelled
  edge/corner terms; cyclic coordinates have no wall face.
- Hook multiplicity at most three and
  `W1-W2+W3` are exact.  They count visible hooks but do not classify the
  hookless ladders in (3.2)--(3.4).
- The clean tau-corner exchange is exact on its clean nonfixed domain.
  Its chain-wall, fixed/fold, long-return, and lifted-`T` inverse boundaries
  still require endpoint identities.
- `H_sus` is the primitive visible-hook `S->L` endpoint and `F_sus` the
  primitive hookless fixed endpoint.  Their classification supplies the
  endpoint list, not their cancellation with persistence and repair.
- Lifted `T/F` persistence and repair remain downstream boundary packets;
  the current notes list them but do not give an exhaustive componentwise
  transport theorem.

The abstract rational corner allocation is not required for a direct proof
through

```text
good_5=rooted_5-killed_5.
```

Rooted/corooted balance removes globally inaccessible five-sets, and the
integer hook/corridor current can in principle prove equality of killed
rooted five-sets directly.  Rational corner allocation is needed only if one
chooses to assemble through the spectator-subtracted `kappa_5` normal form;
it is not the first obstruction to the direct killed-set assembly.

## 5. Smallest next lemma

A genuinely useful next lemma is the following componentwise statement, not
its global sum:

> For one nonfixed hook occurrence and one fifth-vertex arrow occurrence,
> the Q/S boundary of the ordered ladders (3.2)--(3.4) is the signed sum of
> clean diamond swaps, wall/fold returns, lifted `T` contacts, and the
> `H_sus` endpoint, with no residual occurrence component.

This statement is weaker than corank five because it concerns one specified
hook/satellite occurrence component.  It has not yet been proved.  Until it
is, adding the fixed-strip token identity would still not complete the global
assembly.

## Proposed ledger changes

- Record the exact support-at-most-five `S->L` split: at support five the
  primitive transitions are precisely `H_sus/F_sus`; every other transition
  has a killed four-face containing the unique access edge, but need not
  preserve that face's dying ladder.
- Do not mark the cube plus clean tau-corner package complete.  Record the
  ordered single-hook middle-feeder/endpoint-branch ladders (3.2)--(3.4) as
  the first missing nonfixed boundary packet.
- Treat rational corner allocation as optional for the direct
  rooted-minus-killed route, not as a prerequisite for every corank-five
  proof.
