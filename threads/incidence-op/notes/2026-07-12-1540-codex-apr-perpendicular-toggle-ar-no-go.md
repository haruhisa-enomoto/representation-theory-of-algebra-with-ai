Date: 2026-07-12 15:40 JST
Agent: codex
Type: counterexample

# The valid APR aggregate survives, but perpendicular, relative-toggle, and AR maps do not

## 1. Outcome

Consider a valid simple-projective APR/Bautista reflection

```text
A  ---->  A#
```

with old simple projective `S`, new simple injective `E`, and common sector
`U=ind A#\{E}`.  Proposition 5.1 of
`2026-07-12-1405-codex-airt-projective-adapted-root-word.md` reduces the local
profile target to

```text
profile(E-boundary sets in U)
  = profile(submodule-closed sets in U avoiding E).          (1.1)
```

There is a canonical Hom-perpendicular map from the left family to the right
family.  It is direct-sum safe and gives a genuine antitone Galois connection
on the common sector.  It does **not**, however, supply the graded bijection:

1. in hereditary `A2` it is a rank-reversing bijection, not a
   size-preserving one;
2. in the valid five-point APR certificate it is not injective: boundary
   states of sizes two and three have the same perpendicular;
3. therefore no pre/post composition by intrinsic rowmotion or toggle words
   can repair it;
4. the natural closure/interior and ambient target-toggle repairs already
   collide in `A2`;
5. ordinary AR translation is undefined on the one common module that must
   move in `A2`, and any total coordinatewise repair is ruled out by the
   five-point no-coordinate-permutation certificate.

This is a precise no-go for the three proposed local mechanisms.  It does not
refute (1.1) or the equivalent cross-APR identity

```text
R_Q(A;q)=R_S(A#;q).                                         (1.2)
```

The five-point profiles still agree.  A surviving proof must distinguish
states inside one Hom-Galois fiber and hence retain richer exceptional
extension/trace data, or use a genuinely nonlocal aggregate.

## 2. The canonical perpendicular landing theorem

Let `mathcal B_E` be the Proposition 5.1 boundary family in `U`, and let
`mathcal S_E` be the submodule-closed sets in `ind A#` which avoid `E`.  For
an arbitrary subset `C subset U` define

```text
J(C)=C^(perp_U)
    ={X in U : Hom_A#(M,X)=0 for every M in C},              (2.1)

I(D)={X in U : Hom_A#(X,N)=0 for every N in D}.              (2.2)
```

### Proposition 2.1

For every `C subset U`, not only for boundary sets,

```text
J(C) lies in mathcal S_E.                                   (2.3)
```

Moreover `I` and `J` form an antitone Galois connection:

```text
C subset I(D)  iff  D subset J(C).                          (2.4)
```

### Proof

Suppose an indecomposable `Y` embeds into a finite direct sum
`X_1 direct-sum ... direct-sum X_m` with every `X_i in J(C)`.  If some
`M in C` admitted a nonzero map to `Y`, composing with the monomorphism would
give a nonzero map `M -> direct-sum X_i`, hence a nonzero component
`M -> X_i`, a contradiction.  Thus every common indecomposable submodule of
`add J(C)` again belongs to `J(C)`.

The exceptional `E` cannot be such a submodule.  Since `E` is injective, an
embedding `E -> direct-sum X_i` would split; Krull--Schmidt would then make
`E` isomorphic to an `X_i`, contrary to `X_i in U`.  This proves (2.3) with
the full direct-sum convention.  Equivalence (2.4) is simply the statement
that all Hom spaces from `C` to `D` vanish.  ∎

Thus Hom-perpendicularity is not ill-typed: it lands on exactly the desired
side.  The obstruction is loss of rank and information.

## 3. `A2`: rank reversal, toggle collisions, and the AR obstruction

Use the left-module notation of
`2026-07-12-1445-codex-cyclic-apr-pds-equivalence-obstruction.md`.  Reflect
`1->2` at `S=S_2`.  The target is `2->1`, the exceptional simple injective is
`E=S_2`, and the common modules are

```text
a=S_1,       p=P_2.
```

The only nonidentity common Hom direction is `a -> p`.  The two families are

```text
mathcal B_E = { empty, {p}, {a,p} },
mathcal S_E = { empty, {a}, {a,p} }.                         (3.1)
```

The perpendicular map is

```text
J(empty)={a,p},       J({p})={a},       J({a,p})=empty.       (3.2)
```

So `J` is a bijection here, but reverses ranks zero and two.  Its complement
`U\J(C)` is the identity on `mathcal B_E`, whose middle state `{p}` is not in
`mathcal S_E`.  The opposite perpendicular is worse in the required
direction: `I({p})=I({a,p})=empty`, so it already collides and has no analogue
of the landing theorem (2.3).  None of the elementary Galois variants is
graded.

There is also no canonical rowmotion repair obtained by first projecting to
the target closure system.  Target submodule closure and its interior satisfy

```text
cl_S({p})=cl_S({a,p})={a,p},
int_S(empty)=int_S({p})=empty.                               (3.3)
```

Each projection collides before any target rowmotion is applied; a later
permutation cannot undo the collision.

The same failure can be stated directly in toggle language.  Extend a target
toggle to an ambient set by flipping its coordinate when the resulting set
belongs to `mathcal S_E`, and otherwise fixing the set.  The first possible
target toggle always collapses two boundary states:

```text
hat t_a({p})={a,p}=hat t_a({a,p}),
hat t_p({p})=empty=hat t_p(empty).                            (3.4)
```

Source-family toggles merely permute `mathcal B_E`.  Hence precomposing
(3.4) by any source toggle word still collides, while a word containing no
target toggle never leaves the source family.  This rules out both Hom-order
toggle sweeps in the smallest valid APR example.

Finally, the almost-split sequence is

```text
0 -> a -> p -> E -> 0.                                      (3.5)
```

The common module `p` is projective-injective, so both ordinary `tau p` and
`tau^{-1}p` are undefined (zero stably).  But the unique size-preserving map
between (3.1) must send the boundary singleton `{p}` to the submodule
singleton `{a}`.  Objectwise AR translation cannot do so.  Even adjoining
`E` before applying `tau` does not help: both `{E}` and `{p,E}` have the same
stable image `{a}`.

## 4. The first five-point Hom-Galois collision

Now use the valid `GF(2)` APR specimen and zero-based target-module indices
from

```text
experiments/incidence-op/n5_apr_boundary_braid_certificate.py
data/incidence-op/n5_apr_boundary_braid_certificate.json
results/incidence-op/n5_apr_boundary_braid_certificate.md
2026-07-12-1440-codex-valid-apr-boundary-braid.md.
```

Here `E=8` and `U={0,...,17}\{8}`.  The transported old quotient-closed
states

```text
C_0={3,10},             mask 1032,
C_1={1,3,10},           mask 1034                              (4.1)
```

have old preimages with the same indices, both avoiding `S=4`.  A direct
complete-FAC check gives

```text
Fac-closure_A({3,10})={3,10},
Fac-closure_A({1,3,10})={1,3,10}.                            (4.2)
```

Thus Proposition 5.1 places both transported states in `mathcal B_E`.

Their target dimension vectors are

```text
dim M_1 =(0,1,0,1,0),
dim M_3 =(0,0,0,1,0),
dim M_10=(0,1,0,0,0).                                      (4.3)
```

For a common module `i`, let

```text
H(i)={j in U : Hom_A#(M_i,M_j) is nonzero}.
```

The exact target Hom matrices give

```text
H(1) ={0,1,4,6,10,12,13,14,16,17},
H(3) ={0,1,2,3,4,13},
H(10)={6,10,12,14,16,17}.                                  (4.4)
```

In particular

```text
H(1) subset H(3) union H(10).                               (4.5)
```

Taking complements of the unions in `U` therefore gives the explicit
collision

```text
J(C_0)=J(C_1)={5,7,9,11,15},       mask 35488.               (4.6)
```

The two inputs have different sizes.  Consequently no function factoring
through `J` can be size preserving on both, and `J` is not injective on the
boundary family.

This also closes the natural Galois-rowmotion repair.  An intrinsic toggle or
rowmotion word is a permutation of its closure family.  If `rho` is any such
permutation of `mathcal B_E` and `sigma` any such permutation of
`mathcal S_E`, then

```text
sigma J rho
```

is still noninjective: the two states `rho^{-1}(C_0)` and
`rho^{-1}(C_1)` have the same image.  The same applies to every construction
depending only on the Galois concept `(I J(C),J(C))`; (4.6) gives the same
concept for both inputs.

## 5. Why an AR-coordinate completion cannot rescue the map

The five-point certificate proves more than failure of the identity map.  It
records, for every common coordinate, the rank enumerator of states containing
that coordinate.  Fourteen boundary coordinates have no target coordinate
with the same signature.  Hence **no permutation of common module
coordinates** sends `mathcal B_E` to `mathcal S_E`.

Any total objectwise extension of AR translation which preserves set size
would have to be such a coordinate permutation, so it is ruled out.  Ordinary
partial AR translation already fails by (3.5).  Therefore an AR-based map
could survive only by being state-dependent and by mixing several modules at
once; at that point it is no longer ordinary coordinatewise AR translation.

## 6. Route verdict

The canonical perpendicular theorem (2.3) is useful structural information,
but its Galois fibers forget redundant selected generators.  Collision (4.6)
shows that this forgotten information affects the grading.  Relative
rowmotion and toggles cannot recover information after it has been discarded,
and the direct closure/toggle crossovers fail before any dynamics begin.
Coordinatewise AR translation is independently impossible.

Thus none of these mechanisms proves the local aggregate (1.1), even under
the representation-directed valid-APR conditions of the five-point example.
A viable proof must use data finer than Hom-orthogonality—most naturally the
actual exceptional extensions in boundary condition (B), or their complete
trace/joint-kernel response—and must mix states non-coordinatewise.  Merely
summing the two whole families is (1.1) itself and remains target-strength.

No OP or weak-OP counterexample is obtained.

## Proposed ledger changes

None requested.  If the owner later records this result, retain Proposition
2.1 as `proved/agent` and record (3.2)--(3.5) and the fixed five-point
collision (4.6) only as no-go results for perpendicular, relative-toggle, and
coordinatewise AR mechanisms.  Keep the graded cross-APR identity open.
