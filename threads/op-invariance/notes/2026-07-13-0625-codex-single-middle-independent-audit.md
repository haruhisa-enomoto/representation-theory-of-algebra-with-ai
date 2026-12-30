Date: 2026-07-13 06:25 JST
Agent: codex
Type: proof

# Independent audit: acyclic single-middle translation quivers satisfy OP

## Outcome

I independently reconstructed and adversarially checked the theorem in
`2026-07-13-0612-codex-acyclic-single-middle-tq-op.md`.  The proof passes.
In the notation of that note, let `Gamma` be a finite acyclic marked
translation multiquiver satisfying

```text
mult(y->x)=mult(tau x->y)
```

at every nonprojective `x`, and assume that every nonprojective predecessor
multiset is one copy of one vertex `mu(x)`.  If `P` is the old projective
wall and

```text
d_p = #{x notin P : mu(x)=p},
f   = |V|-|P|-sum_p d_p,
```

then its factor-ladder profile, graded by kept size, is

```text
q^f product_(p in P) ((1+q)^(d_p)+q^(d_p+1)).          (0.1)
```

The same formula on the reversed side has the same multiset of root degrees.
Consequently the pure ladder profile is reversal-invariant.  Via the audited
factor-ladder characterization, this proves graded OP for a basic split
representation-finite algebra with acyclic AR quiver whenever every
almost-split middle term is indecomposable.  This is `proved/agent`, now
independently reproved by codex on 2026-07-13; it is not an all-acyclic-AR
theorem.

## 1. Independent reconstruction of the factor-ladder collapse

Let `D` be the deleted set and use the old wall `P cap D`.  For
`x in D-P`, the first factor-ladder term is `mu(x)` if `mu(x) in D`, and is
zero otherwise.  If `mu(x)` is an old projective, the ladder has reached the
wall.  If `mu(x)` is nonprojective, translation incidence gives

```text
tau(x) -> mu(x) -> x.
```

The single-middle hypothesis at `mu(x)` says that its entire predecessor
multiset is the one copy of `tau(x)`.  Therefore the second factor-ladder
term is zero in both possible factor states:

```text
tau(x) in D:      (tau(x)-tau(x))_+ = 0;
tau(x) notin D:   (0-0)_+ = 0.
```

The second line uses the load-bearing zero-middle rule: when the internal
middle at `x` vanishes, the factor translation term also vanishes.  Thus

```text
D is Q-good
iff every x in D-P has mu(x) in P cap D.               (1.1)
```

Hence a nonprojective whose predecessor is not projective is forced kept.
For a projective root `p`, its `d_p` immediate nonprojective leaves are free
exactly when `p` is deleted.  Grading by deleted size gives the root factor

```text
1+t(1+t)^(d_p),
```

while grading by kept size gives the factor in `(0.1)` and the forced
vertices contribute `q^f`.  This proves the Q formula without strictness,
additive functions, or realizability.

## 2. Independent audit of the sigma-chain degree pairing

For an arrow `a:u->v` with nonprojective target, set

```text
sigma(a)=(tau(v)->u).
```

Translation incidence makes this an arrow with the same multiplicity.  Its
inverse exists exactly when `u` is noninjective.  A periodic sigma orbit
would concatenate to a closed directed walk, so acyclicity makes every orbit
a finite chain.

A Q leaf `p->x`, with `p` projective and `x` nonprojective, is the
penultimate arrow of exactly one sigma chain: its next arrow is
`tau(x)->p`, which is terminal because its target is projective.  Dually,
the second arrow in a chain beginning at an injective root is exactly one S
leaf.  Thus sigma chains first pair individual Q and S leaves.

The grouping by roots, which is needed for the product rather than merely
the total number of leaves, also passes:

1. If `p` is projective-injective, any chain containing a Q leaf rooted at
   `p` has exactly two arrows.  Its paired S leaf has the same root `p`, and
   conversely.  Hence `d_p=e_p`, with arbitrary common value.
2. If `p` is projective but not injective, write `p=tau(w)`.  The successors
   of `p` are the predecessor multiset of `w`, hence consist of one vertex
   with multiplicity one.  Therefore `d_p` is `0` or `1`.
3. If such a root has degree one, its sigma chain begins at an injective
   root `i`.  This `i` cannot be projective, since then the chain would have
   length two and its two wall roots would coincide.  The single-middle
   hypothesis at the nonprojective `i` makes `e_i=1`.  Reversing the chain
   gives the converse pairing between positive roots in `P-I` and `I-P`.
4. Since partial injectivity of `tau` gives `|P|=|I|`, the unpaired
   degree-zero roots occur in equal numbers.

Consequently

```text
multiset{d_p:p in P}=multiset{e_i:i in I},
```

and the forced exponents also agree.  This proves the reversal identity.

## 3. Boundary and algebra checks

The apparent AR-boundary exceptions do not enter the recursion.  A deleted
projective is already on the Q wall, so arbitrary decomposition of its
radical is never expanded; dually an injective is already on the S wall.
An arrow from an injective directly to a projective is a one-arrow sigma
chain, contributes no leaf on either side, and may have arbitrary
multiplicity.  Projective-injective hubs with several two-arrow sigma chains
give the common higher degree in item 1 above, so they are also covered.

For the algebra passage, indecomposability of

```text
0 -> tau X -> E_X -> X -> 0
```

means that the Krull--Schmidt middle is one copy of one indecomposable.  In
the split AR multiquiver this is precisely the single-middle condition.
The uniform factor-ladder law then identifies `(1.1)` and its reverse with
quotient and submodule closure.  As a useful consistency consequence, in an
actual module category the full deleted set represents the empty closed
subcategory, so `(1.1)` forces `f=0`; the displayed formula therefore has
constant coefficient one.  The pure translation-quiver theorem allows
`f>0` because an arbitrary marked TQ need not satisfy this ambient full-wall
coverage axiom.

I also checked the smallest boundary mechanisms directly:

- a projective-injective hub pairs any number of Q and S leaves rootwise;
- a direct injective-to-projective arrow of any multiplicity changes no
  ladder decision;
- the first branching mesh is the four-vertex diamond
  `0->1->3`, `0->2->3`, `tau(3)=0`; it lies outside the hypothesis and has
  equal profiles `[1,4,5,3,1]` on the two sides.

## 4. Independent computational rerun

I reran the permanent certificate with the exact recorded command:

```bash
bash tools/uv-run python \
  experiments/op-invariance/genuine_tq_orbit_class_hunt.py \
  --single-middle-op-audit-only
```

The equality-orbit generator exhausts connected acyclic binary translation
incidence presentations through six vertices.  It found `31,365`
single-middle presentations and checked `3,954,168` subset sides.  There were
zero root-degree, product-formula, profile, or termination failures.  The
paired artifacts are

```text
data/op-invariance/acyclic_tq_single_middle_op_audit.json
results/op-invariance/acyclic_tq_single_middle_op_audit.md.
```

The A3 radical-square-zero control is inside the theorem and matches the
formula.  The hereditary A3 line/fork and D4 star are excluded exactly by
their branching meshes; the lollipop is also excluded by acyclicity.  These
computations support the proof but are not proof input.

## Audit verdict and scope

The proof is correct as stated at pure acyclic single-middle TQ scope and at
the stated basic split representation-finite algebra scope.  Therefore, over
that field scope, an acyclic-AR counterexample to OP must contain a
decomposable almost-split middle.  Branching mesh overlap, not wall-boundary
branching, is the first unsolved extension gate.

## Proposed ledger changes

None without owner instruction.
