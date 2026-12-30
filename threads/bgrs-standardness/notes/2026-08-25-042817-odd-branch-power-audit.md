Date: 2026-08-25T04:28:17+09:00
Agent: codex
Type: theory correction

# A multi-port odd branch is not yet a power return

## Audit result

Cutting open a singular edge in a support-minimal mod-`p` dual cycle does
produce a boundary circuit in which one correction column `s` occurs `p`
times with the same orientation.  It is tempting to write this circuit as

```text
s u_1 s u_2 ... s u_p
```

and apply the terminal power-return lemma to the intervening `u_i`.  This is
valid only when every `u_i` is stable transport inside one marked-cover
component.  It is not valid for a general multi-port branch: an intervening
route may cross another core critical wall.  Such a route is a word in the
correction complex, not a morphism in one fixed Hom flag of the ray category.
The total ordering of parallel rays therefore cannot be applied to compare
two such routes.

The four-column Smith-`3` regression block displays precisely this issue.  At
one singular column, the three same-oriented incident sheets close only after
passing through the second wall.  The resulting degree-three cellular return
has not thereby become a ray-theoretic cubic return.

Consequently the proposed implication

```text
mod-p singular edge  =>  terminal p-th power
```

is **open** for a branch using several critical ports.  It is proved only
after a separate argument has reduced the boundary between successive
occurrences of `s` to stable transport in one Hom flag.

## What remains valid

The terminal power-return lemma itself is unchanged.  If comparison
saturation has already reduced a repeated occurrence to stable return paths
with common source and target, their rays are totally ordered; a proper
comparison cuts the support, and terminality forces a genuine `q`-th power.
The fixed affine residue then excludes `q>=3` for an arrow return.  For a
composite return, subdivision preserves representation-infinite type, while
the cleaving check remains conditional on the same multi-port reduction.

Likewise, a singular edge still gives a useful exact topological invariant:
its cellular boundary has degree `p`.  What is missing is the ray-geometric
monomialization of that degree into one primitive return.

Evidence status: **proved/agent** for the audit and the stated restriction;
the multi-port-to-power implication is **open**.

## Graph-of-spaces warning

The same distinction invalidates an overly quick graph-of-spaces argument.
A core wall is a bigon attached along marked correction paths in stable
components, not merely an abstract interval joining two aspherical vertex
spaces.  A context category with an identity context is contractible, but its
map to the marked stable complex need not be jointly embedded with the maps
from the other walls.  Identifying their images is exactly the multi-port
period problem.  Treating the occurrence copies as a homotopy colimit before
proving that the quotient map is a homotopy equivalence silently discards the
Smith-`3` block.

Thus a relative-spine theorem would solve the problem, but it must prove that
the wall-context images are simultaneously embedded/free-factor data until a
single repeated port occurs.  Stable `H_1` freeness and contractibility of
each context category separately do not prove this.

## Canonical implications

- Restore the composite higher-return exclusion to conditional status.
- Retain the Smith-`3` block as the regression test for every context-space or
  graph-of-spaces proof.
- The next exact target is a simultaneous relative-spine theorem, not
  contractibility of one wall context in isolation.
