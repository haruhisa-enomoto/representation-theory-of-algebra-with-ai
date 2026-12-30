# Prescribed-port absorption and the aligned `(1,2)` exception

Date: 2026-08-31T02:06:58+09:00

Agent: Codex (GPT-5.6)

## Scope and status

Continue Claims 57--61 in the terminal representation-finite category.  This
note proves the exact local matching theorem for terminating a specified
colour path at a nonmonochromatic three-middle mesh.  It shows that Claim
61's no-second-fork statement is stronger than the matching-aware absorption
actually needed: a finite endpoint with `p>0` is usually harmless.

The result is `proved/agent`.  It is finite three-element combinatorics and
uses no covering, unfolding, or finite-hammock theorem.

## 1. Prescribing all unmatched monic ports

At a three-middle mesh, let `I={1,2,3}` index the middle summands.  Let

```text
P={i in I | the upper arm i is monic},
Q={j in I | the lower arm j is monic},
p=|P|,                    q=|Q|.
```

Claim 30 gives `p<=q`.  Claim 57 matches every upper monic port to a lower
monic port of a different index.  Thus a local monic matching is an injection

```text
mu:P -> Q,                         mu(i)!=i.              (1)
```

Let `L` be a proposed set of unmatched lower monic ports.  Necessarily
`L` is contained in `Q` and `|L|=q-p`.  Such a matching with unmatched set
exactly `L` exists if and only if there is a fixed-point-free bijection

```text
P -> Q minus L.                                          (2)
```

The complete criterion is

```text
(2) exists unless p=1 and Q minus L=P.                  (3)
```

Indeed, the cases `p=0` and `p=3` are immediate.  If `p=1`, `(3)` is exactly
the only obstruction.  If `p=2`, write `R=Q minus L`, so `P` and `R` are
two-element subsets of `I`.  If `P=R`, interchange their two elements.  If
`P!=R`, write `P={x,a}` and `R={x,b}` with `a,b,x` distinct and use
`x->b`, `a->x`.  Both bijections avoid the diagonal.

The criterion records one small warning at type `(1,3)`.  If `P={i}` and
`Q=I`, the two ports `Q minus P` cannot *both* be prescribed as unmatched,
because that leaves only the forbidden same-index port `i` for the upper
arm.  Either extra port can nevertheless be prescribed individually.

## 2. Absorbing one specified monic passage

Assume `q>p`, and fix a lower monic port `j in Q` at which a selected monic
path arrives.  There is a matching `(1)` which leaves `j` unmatched except
in precisely the following configuration:

```text
(p,q)=(1,2),             P is a proper subset of Q,
j is the unique element of Q minus P.                   (4)
```

To see this, choose an unmatched set `L` of size `q-p` containing `j` and
apply `(3)`.  When `q-p>=2`, `L` can be chosen so that `Q minus L!=P`; when
`q-p=1`, the types `(0,1)` and `(2,3)` cause no obstruction.  At type
`(1,2)`, failure occurs exactly as in `(4)`.

Write the exceptional aligned type `(1,2)` configuration as

```text
P={i},                    Q={i,j},              i!=j.    (5)
```

Then the matching is forced:

```text
mu(i)=j,
```

and the same-index lower port `i` is unmatched.  Thus a path arriving at the
extra lower port `j` must pass through the unique upper monic port `i`; every
other specified lower monic port at a nonmonochromatic mesh can be absorbed
there by a suitable local matching.

Because `i!=j`, the forced passage in `(5)` is still opposed.  Claim 56's
exact sequence therefore makes its monic cokernel charge decrease strictly.

## 3. Dual prescribed epic absorption

The lower epic index set is `I minus Q` and the upper epic index set is
`I minus P`.  Claim 57's epic matching is the same fixed-point-free injection
problem with these two sets.  Its unmatched upper epic ports again number
`q-p`.

Consequently every specified upper epic port at a nonmonochromatic mesh can
be left unmatched, with exactly the dual occurrence of `(4)` as the only
exception.  In the aligned notation `(5)`, the exceptional upper epic port
is again the extra index `j`.  If `l` is the third index, the forced epic
matching pairs the lower epic port `l` with the upper epic port `j` and
leaves the upper epic port `l` unmatched.  This forced turn is opposed, so
the epic kernel charge decreases strictly in Claim 56's direction.

For completeness, the all-unmatched-set criterion has the dual warning at
type `(0,2)`: the two upper epic ports indexed by `Q` cannot both be
prescribed as unmatched.  Either one can be prescribed individually, which
is the assertion used for path absorption.

## 4. Consequence for the terminal route

A selected monic trajectory which reaches a nonmonochromatic three-mesh can
be terminated at its actual lower port after changing the local matching,
unless it reaches the extra port of the aligned type `(1,2)` configuration.
Only there is it forced through the mesh, and that forced step strictly lowers
the cokernel charge.  The dual statement holds for selected epic
trajectories.

Thus the matching-independent targets `(NF_m)` and `(NF_e)` remain sufficient
but are not necessary.  A matching-aware proof need not show that every
critical fixed-charge strip ends with `p=0` or `q=3`.  It is enough to control
the network whose genuine through-vertices are

```text
monochromatic type 33 or 00 meshes,
and the exceptional extra port of an aligned type (1,2) mesh.             (6)
```

Every other nonmonochromatic encounter can absorb the specified colour path.
The exceptional `(1,2)` transition is not neutral: Claim 56 supplies strict
charge descent.  What remains is global simultaneity.  Several marked paths
can request unmatched capacity at the same mesh, and the ordinary first
unmatched mono/epi pair is used to stitch the alternating component.  The
next proof obligation is to show that a minimal deficient alternating Hall
tree cannot be supported entirely on the forced-through network `(6)`.

## Canonical implications

- Record the prescribed unmatched-port criterion and its one-port corollary
  as Claim 62.
- Retain Claim 61 as a strong sufficient route, but make prescribed-port
  absorption the primary matching-aware replacement.
- Localize every forced nonmonochromatic continuation to the extra port of an
  aligned type `(1,2)` mesh; it carries strict charge descent.
- Move the live terminal target from universal no-second-fork to simultaneous
  absorption, equivalently exclusion of a deficient Hall tree supported on
  type `33`, type `00`, and forced aligned-`(1,2)` passages.
