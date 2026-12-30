# Factor-order cover dichotomy

Date: 2026-08-31T08:56:08+09:00

Agent: Codex (GPT-5.6)

## Scope and status

This note proves a converse to Claim 32 away from branching meshes and the
Auslander--Reiten boundary.  Consecutive fixed-cokernel quotient maps are
opposite arms of a two-middle mesh whenever the occurrence nearer the
one-middle anchor ends at a nonprojective module with two middle summands.
The dual statement holds for fixed-kernel inclusions.

The result is `proved/agent` and uses no covering or finite-hammock theory.
It does not assert that every factor-order cover is a two-mesh smoothing:
three-middle occurrences and projective/injective boundary occurrences are
the exact remaining exceptions.

## 1. Monic cover theorem

Let

```text
0 -> M_0 --f_0-> N_0 --q_0-> C -> 0,
0 -> M_1 --f_1-> N_1 --q_1-> C -> 0                  (1)
```

be nonsplit sequences in which `f_0,f_1` are irreducible monomorphisms
between indecomposables.  Suppose

```text
q_0=q_1s                                                   (2)
```

and the two inequivalent quotient maps are consecutive in Claim 31's total
factor order.  Thus `q_0` is farther from the canonical right-almost-split
anchor than `q_1`.

Assume that `N_1` is nonprojective and `alpha(N_1)=2`.  The minimal right
almost-split map ending at `N_1` has the form

```text
(f_1,h): M_1 direct_sum Y -> N_1.                         (3)
```

Here `f_1` occurs as a component because it is irreducible.  Write the
almost-split sequence as

```text
0 -> T --(a_1,a_2)^T-> M_1 direct_sum Y
     --(f_1,h)-> N_1 -> 0.                                (4)
```

Quotient `(4)` by the monomorphism `f_1`.  Exactness shows that

```text
0 -> T --a_2-> Y --r=q_1h-> C -> 0                        (5)
```

is exact.  In particular `a_2` is a monomorphism.  It is an irreducible
component of the minimal left almost-split map in `(4)`, so `(5)` is another
fixed-cokernel occurrence in Claim 31's order.  It is the opposite-arm
two-mesh smoothing of `f_1`.

The map `s` in `(2)` is not a retraction, since a retraction between the
indecomposables `N_0,N_1` would be an isomorphism and make the two sequences
in `(1)` equivalent.  Hence `(3)` gives maps `u:N_0->M_1` and `v:N_0->Y`
such that

```text
s=f_1u+hv.
```

Applying `q_1` yields

```text
q_0=q_1s=(q_1h)v=rv.                                     (6)
```

Thus the occurrence `(5)` lies between `q_0` and `q_1` in the factor order.
It is not equivalent to `q_1`: the irreducible map `h` is proper, so `Y` and
`N_1` have different composition lengths.  Consecutivity therefore forces
`(5)` to be equivalent to the first sequence in `(1)`.  Hence `f_0` and
`f_1` are exactly the two opposite monic arms of `(4)`.

An irreducible monomorphism cannot end at a one-middle mesh: the sole lower
component of a short exact almost-split sequence is epic.  Consequently, in
a terminal category where every mesh has at most three middle summands, any
fixed-cokernel factor-order cover which is not a two-middle smoothing has
the following precise alternative:

```text
the nearer occurrence ends at a projective module or at a three-middle mesh.
                                                                    (7)
```

## 2. Dual theorem

Dualizing gives the fixed-kernel version.  Let two kernel inclusions arising
from irreducible epimorphisms be consecutive in their factor order, directed
toward the canonical one-middle anchor.  If the source of the nearer
irreducible epimorphism is noninjective and the almost-split sequence starting
there has two indecomposable middle summands, then the two occurrences are
opposite epic arms of that two-middle mesh.  In the terminal category a
non-smoothing cover therefore has its nearer occurrence at an injective
boundary or at a three-middle mesh.

## 3. Consequence for hook-cut blocks

Claim 32 and `(7)` now give a complete local description of a fixed-charge
factor-order chain.  Away from three-meshes and the AR boundary, successive
terms are actual two-middle smoothings.  A nonmixed smoothing remains inside
one hook-cut branching block.  A mixed smoothing crosses exactly one of
Claim 68's directed hook cuts.  Every other change is registered at a
three-middle mesh or a projective/injective boundary.

This is the missing structural basis for a broad augmenting-path argument:
the factor order cannot jump invisibly through serial material.  It does not
yet prove that an anchor reached after several three-mesh jumps lies in the
same branching block, nor does it bound how several demands can share the
same anchor.  Those are the remaining Hall-capacity questions.

## Canonical implications

- Add the factor-order cover dichotomy to the reusable claim catalog.
- Treat nonlocal factor-order jumps as branching or AR-boundary events, not
  as unrecorded two-mesh adjacency.
- Combine the dichotomy with Claim 72's extremality to build the broad
  anchor--hook augmenting paths for Claim 71.
