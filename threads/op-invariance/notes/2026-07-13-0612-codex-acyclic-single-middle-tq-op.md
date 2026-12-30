Date: 2026-07-13 06:12 JST
Agent: codex
Type: proof

# Acyclic single-middle translation quivers satisfy OP

## 0. Outcome

The hostile search against the acyclic Iyama--Eulerian route produced a
pure translation-quiver class theorem rather than a counterexample.

Let `Gamma` be a finite acyclic marked translation multiquiver.  Write

```text
P = old projective vertices = V minus dom(tau),
I = old injective vertices = V minus im(tau).
```

Assume the exact translation-incidence identity and the following
single-middle condition:

```text
for every x notin P, the predecessor multiset x^- consists of
exactly one copy of one vertex mu(x).                         (SM)
```

Arrows from an injective directly to a projective may have arbitrary
multiplicity; they lie in no mesh and are irrelevant to the ladder tests.

> **Theorem SM-TQ.**  Under `(SM)`, the ladder profile is invariant under
> reversal:
>
> ```text
> LP_Gamma(q) = LP_(Gamma^op)(q).
> ```
>
> More precisely, for `p in P` put
>
> ```text
> d_p = #{x notin P : mu(x)=p},
> f   = |V|-|P|-sum_p d_p.
> ```
>
> Then
>
> ```text
> LP_Gamma(q)
>   = q^f product_(p in P) ((1+q)^(d_p)+q^(d_p+1)).            (0.1)
> ```

The theorem is pure TQ combinatorics: strictness, a positive additive
function, hammock realizability, and an algebra realization are not used.

By the factor-ladder characterization, it has the following algebraic
consequence.

> **Corollary SM-AR.**  Let `A` be a basic split representation-finite
> finite-dimensional algebra (in particular, over an algebraically closed
> field).  Suppose its AR quiver is acyclic and every almost-split sequence
>
> ```text
> 0 -> tau X -> E_X -> X -> 0
> ```
>
> ending at a nonprojective indecomposable has `E_X` indecomposable.  Then
>
> ```text
> R_Q(A;q)=R_S(A;q),
> ```
>
> with the common explicit formula `(0.1)` read from the AR quiver.

Thus any counterexample to OP with acyclic AR quiver must have at least one
decomposable almost-split middle.  This is a genuine class theorem, not a
claim that all acyclic AR quivers satisfy OP.

## 1. The factor ladder collapses to a rooted-star condition

Let `D subset V` be the deleted set, so that `V-D` is the candidate
quotient-closed set.  The ladder wall consists of the **old** projectives
`P cap D`.

Fix `x in D-P`.  By `(SM)`, its first ladder layer is

```text
lambda_1(x) = mu(x)     if mu(x) in D,
              0         otherwise.                              (1.1)
```

If `mu(x)` is an old projective in `D`, the ladder has reached the wall and
is covered.  Suppose instead that `mu(x)` is nonprojective.  Translation
incidence gives the arrow

```text
tau(x) -> mu(x) -> x.
```

Because the mesh at `mu(x)` is also singleton, its unique predecessor is
`tau(x)`.  There are now only two cases.

```text
tau(x) in D:     lambda_2(x)=(tau(x)-tau(x))_+=0;
tau(x) notin D:  both the restricted middle and factor-tau term are 0.
```

This is the cancellation `(1.2)`.

In either case the ladder dies before reaching an old projective.  Hence

```text
D is Q-good
iff every x in D-P has mu(x) in P cap D.                         (1.3)
```

For each `p in P`, the vertices with `mu(x)=p` are independent leaves
conditioned on selecting the root `p`.  Every other nonprojective is forced
to stay outside `D`, hence is forced kept and contributes `q`.  At the root
block of degree `d_p`:

```text
p deleted:  the d_p leaves are independently deleted/kept,
            contributing (1+q)^(d_p);
p kept:     all leaves are forced kept,
            contributing q^(d_p+1).
```

Multiplying proves `(0.1)` on the Q side.  Equivalently, if `t` grades by
deleted size, the polynomial is

```text
product_(p in P) (1+t(1+t)^(d_p)).                              (1.4)
```

The opposite argument gives the same formulas with injective roots.  Let
`nu(z)` be the unique successor of a noninjective `z`, and put

```text
e_i = #{z notin I : nu(z)=i},             i in I.               (1.5)
```

It remains to prove that the multisets `{d_p}` and `{e_i}` agree.

## 2. Sigma-arrow chains pair the boundary degrees

On an arrow `a:u->v` with `v` nonprojective, define

```text
sigma(a) = (tau(v)->u).                                         (2.1)
```

Translation incidence makes this an arrow.  Its inverse exists exactly
when `u` is noninjective: if `u=tau(w)`, then the inverse arrow is `v->w`.
Since `Gamma` has no oriented cycles, every sigma-orbit is a finite chain.
Indeed consecutive sigma arrows concatenate in reverse order; a periodic
sigma-orbit would give a closed oriented walk and hence an oriented cycle.

A Q leaf at `p` is an arrow

```text
p -> x,               p in P, x notin P.
```

It is followed in its sigma-chain by

```text
tau(x) -> p,
```

which is terminal because its target is projective.  Conversely, at the
initial end of that same chain there are arrows

```text
i -> w,  tau(w) -> i,                  i in I,                  (2.2)
```

and the second is exactly one S leaf rooted at `i`.  Thus sigma-chains give
a bijection between individual Q and S leaves.  The point still needing
proof is that they group at the walls with the same degree multiset.

First let `p` be both projective and injective.  Any chain ending at `p`
has penultimate arrow `p->x`; because `p` is injective, that arrow is also
initial.  Conversely any chain beginning at `p` terminates after the next
arrow because `p` is projective.  Therefore

```text
d_p=e_p                       for every p in P cap I.            (2.3)
```

Now let `p in P-I`.  It is noninjective, so it is `tau(w)` for a unique
`w`.  Translation incidence and `(SM)` say that `p` has exactly one
successor.  Consequently

```text
d_p is either 0 or 1.                                          (2.4)
```

If `d_p=1`, follow its unique sigma-chain to its initial injective endpoint
`i`.  The vertex `i` cannot be projective: otherwise the chain would also
terminate immediately at `i`, forcing `i=p`, contrary to `p notin I`.
Thus `i in I-P`.  Since `i` is nonprojective, `(SM)` gives it exactly one
predecessor, so `e_i=1`.  Reversing this argument pairs every positive root
in `P-I` with exactly one positive root in `I-P`.

All positive degrees are therefore paired, with equal values.  Finally
`tau:V-P -> V-I` is a bijection, so `|P|=|I|`; the numbers of degree-zero
roots agree as well.  Hence

```text
multiset{d_p:p in P}=multiset{e_i:i in I}.                       (2.5)
```

The forced-kept exponents also agree, and the Q and S products coincide.
This proves Theorem SM-TQ.

## 3. Boundary arrows and the algebra corollary

For the algebraic statement, the Krull--Schmidt multiplicity of an
indecomposable `Y` in `E_X` is the arrow multiplicity into `X`.  Over a
split field, indecomposability of `E_X` therefore gives exactly one copy of
one predecessor and proves `(SM)` at every nonprojective vertex.

There are two apparent boundary issues, neither of which changes the proof.

1. The radical of an indecomposable projective may be decomposable, so a
   projective vertex may have many incoming arrows.  A selected projective
   is already on the Q wall; its ladder stops before its radical is read.
2. Dually, an injective may have decomposable coradical and many outgoing
   arrows.  It is already on the S wall.  An arrow from an injective directly
   to a projective is a length-one sigma-chain and contributes neither a Q
   nor an S leaf.  If either endpoint is off its wall, translation incidence
   places the arrow in an almost-split mesh, where `(SM)` controls it.

Thus projective-radical and injective-coradical boundary branching is
harmless; only branching in a genuine almost-split middle lies outside the
theorem.  The factor-ladder law identifies the two ladder profiles with
`R_Q(A;q)` and `R_S(A;q)`, proving Corollary SM-AR.

## 4. Exact computational audit and hostile controls

The permanent audit is:

```text
experiments/op-invariance/genuine_tq_orbit_class_hunt.py
data/op-invariance/acyclic_tq_single_middle_op_audit.json
results/op-invariance/acyclic_tq_single_middle_op_audit.md.
```

Command:

```bash
bash tools/uv-run python \
  experiments/op-invariance/genuine_tq_orbit_class_hunt.py \
  --single-middle-op-audit-only
```

The equality-orbit generator exhausts connected acyclic binary
translation-incidence presentations through six vertices.  Among them,
`31,365` have nonempty singleton meshes.  On all `3,954,168` subset-side
checks:

```text
Q root-degree multiset = S root-degree multiset,
ladder profile = explicit product (0.1),
Q ladder profile = S ladder profile.
```

There are zero misses.  This computation audits the proof but is not proof
input and is narrower than the harmless wall-to-wall multiplicity allowed
above.

The fixed hostile controls separate the scope correctly.

| control | verdict |
|---|---|
| hereditary A3 fork | excluded: one two-predecessor mesh |
| hereditary A3 line | excluded: one two-predecessor mesh |
| A3 radical-square-zero | included; degrees `[0,1,1]`, profile `(1+q)(1+q+q^2)^2` |
| hereditary D4 star | excluded: two three-predecessor meshes |
| lollipop | excluded: oriented cycle and branching meshes |

All five retain their previously certified OP equality; the table tests the
new theorem's hypotheses, not their truth of OP.

## 5. The first extension gate

The vertex-minimal presentation outside `(SM)` is the four-vertex diamond

```text
0 -> 1 -> 3,
0 -> 2 -> 3,                  tau(3)=0.                         (5.1)
```

Its kept profile and reversed profile are both

```text
[1,4,5,3,1].                                                     (5.2)
```

It is therefore not an OP counterexample.  It identifies the exact first
new mechanism: the deleted vertex `3` is allowed when **at least one** of
the two projective predecessors `1,2` is deleted.  A leaf is now shared by
two roots, so the independent star product `(0.1)` becomes a hyperedge/OR
factor.  With nonprojective predecessors, the positive-part coefficient
`k tau(3)-tau(3)=(k-1)tau(3)` can also survive and propagate to the next
mesh.  Controlling overlaps of these branching hyperedges under sigma
reversal is the precise next gate.  The local diamond itself balances, so
no broader one-branching theorem is claimed here.

Multiplicity one is equally load-bearing.  If a mesh has one isotype with
`m>1` copies, then along a two-step singleton-looking chain the cancellation
becomes `m^2 tau(x)-tau(x)=(m^2-1)tau(x)`, which can reach the wall instead
of dying.  Thus "one middle isotype" cannot replace the stated condition
that the middle object itself is indecomposable.

The separate hostile random search found no acyclic TQ asymmetry among
`17,403` connected presentations on 7--14 vertices (`10,156` with nonempty
meshes), but this was scratch diagnostics only and is not recorded evidence.

## Proposed ledger changes

None without owner instruction.  If recorded, enter Theorem SM-TQ and
Corollary SM-AR as `proved/agent`, cite the paired exhaustive audit only as
supporting computation, and state the necessary-counterexample condition as
"some almost-split middle is decomposable," not as a theorem for all acyclic
AR quivers.
