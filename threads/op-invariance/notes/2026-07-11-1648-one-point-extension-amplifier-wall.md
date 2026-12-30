Date: 2026-07-11 16:48 JST
Agent: codex
Type: proof

# One-point-extension amplifier: exact closure calculus, a compensation theorem, and the finite-type wall

## Scope and outcome

This is the ONE-POINT-EXTENSION AMPLIFIER route of the approved full OP
campaign.  The aim was to turn a known failure of a marked Q/S refinement
(especially the hereditary D4 singleton-cone mismatch) into an actual rank
profile mismatch by attaching a new source or sink which records the mark.

The route does not produce a counterexample.  It produces three exact pieces
of information instead.

1. Modules and Fac/Sub closure over a one-point extension admit an exact
   triangular description.  The residual category is **not** just `mod A`:
   all indecomposable objects of a subspace category occur, including objects
   whose old component is decomposable.  Full direct-sum generation is encoded
   by a two-component trace, and Sub by a two-component joint kernel.
2. If the attaching module is a split simple injective, all those mixed
   objects collapse and there is a rigorous compensation identity

   ```text
   R_Q(A[M];q)=[3]_q R_Q(A;q),
   R_S(A[M];q)=[3]_q R_S(A;q).                        (0.1)
   ```

   The dual statement holds for a one-point coextension by a split simple
   projective.  Thus the most controlled attachment preserves, rather than
   amplifies, OP.
3. The two modules carrying the actual D4 singleton-cone mismatch both leave
   the representation-finite scope: one produces affine D4 and the other has
   a Kronecker quotient.  Natural largest-cone lollipop attachments meet the
   same infinite-type wall.  Six independently certified representation-finite
   controls, including crossing and bowtie tails, all still satisfy OP; the
   non-palindromic controls show that this is not reversal symmetry.

No ledger or paper claim is changed here, and no OP proof is claimed.

## 1. Exact module model: all mixed indecomposables are a subspace category

Let `A` be a finite dimensional `k`-algebra and `M` a finite dimensional right
`A`-module.  Use the source-extension convention

```text
              [ k  M ]
T=A[M] :=     [ 0  A ].                              (1.1)
```

The standard triple description is recorded, in the same convention up to
the displayed order of tensor factors, in Happel--Reiten--Smaloe,
*Tilting in Abelian Categories and Quasitilted Algebras*,
`references/derived/text/happel-reiten-smalo-tilting-in-abelian-categories.txt`,
lines 3807--3823.  Everything needed below is rederived directly.

A right `T`-module is a triple

```text
N=(V,X,phi),
V in mod k,  X in mod A,
phi: V tensor_k M -> X.                              (1.2)
```

A morphism `(V,X,phi)->(W,Y,psi)` is a pair `(b,a)` with

```text
b:V->W,  a:X->Y,  and  a phi = psi(b tensor 1_M).    (1.3)
```

Kernels and cokernels are componentwise, with the induced structure map.
Hence `(b,a)` is monic (respectively epic) exactly when both components are.
Write

```text
iX=(0,X,0),
S_*=(k,0,0),
P_*=(k,M,id_M).                                      (1.4)
```

Here the old slice `i(mod A)` is a Serre subcategory, `S_*` is the new simple
injective, and `P_*` is the new indecomposable projective.  Every triple has
two canonical exact sequences

```text
0 -> iX -> (V,X,phi) -> S_*^(dim V) -> 0,             (1.5)

0 -> (V,im phi,phi) -> (V,X,phi) -> i(coker phi) -> 0. (1.6)
```

These sequences already show why “old modules plus the new projective and
simple” is not an indecomposable list.

For the exact list, adjoint the structure map:

```text
hat(phi): V -> Hom_A(M,X),
v |-> (m |-> phi(v tensor m)).                       (1.7)
```

If `K=ker hat(phi)`, choose a vector-space complement of `K` in `V`.  The
triple then splits as

```text
(V,X,phi) = S_*^(dim K) direct-sum (V/K,X,bar phi).  (1.8)
```

Consequently every new indecomposable other than `S_*` has injective
`hat(phi)`.  After identifying `V` with its image, all such objects are
precisely the indecomposable objects

```text
(X,U),  0 != U subset Hom_A(M,X),                    (1.9)
```

of the subspace category of the functor `Hom_A(M,-)`, with evaluation as
structure map.  Isomorphisms act simultaneously by `Aut_A(X)` and change of
basis in `U`.  Importantly, `X` in (1.9) need not be indecomposable even when
the triple is.  Formula (1.9), not `ind A union {S_*,P_*}`, is the complete
new-indecomposable interface.

## 2. Exact Fac/Sub closure, including direct sums

Let `C` be an additive subcategory of `mod T`.  Write

```text
C_0 = {X : iX in C}
```

for its old part and let `C_1` be its triples with nonzero new component.
For a target `N=(V,X,phi)`, define

```text
T_V^C(N) = sum im b,
T_X^C(N) = sum im a,                                 (2.1)
```

where both sums range over **all** compatible morphisms `(b,a):G->N` with
`G in C`.  Their pair is the two components of the canonical trace
`Tr_C^T(N)`.  Therefore

```text
N in Fac_T(add C)
  <=> T_V^C(N)=V and T_X^C(N)=X.                     (2.2)
```

This is an all-direct-sums statement: a map from a finite direct sum is a
tuple of maps from its summands, so its component images sum exactly as in
(2.1).  No quotient-of-one-generator test has been used.

Dually put

```text
R_V^C(N) = intersection ker b,
R_X^C(N) = intersection ker a,                       (2.3)
```

over all compatible maps `(b,a):N->G`, `G in C`.  This pair is the joint
kernel of all maps to `C`.  Since the Hom spaces are finite dimensional, a
finite basis of maps realizes the joint kernel by one map to a finite direct
sum.  Hence

```text
N in Sub_T(add C)
  <=> R_V^C(N)=0 and R_X^C(N)=0.                     (2.4)
```

There are particularly useful exact old shadows.  If
`G=(W,Y,psi) in C_1`, then a map `G->iZ` has new component zero, so its old
component annihilates `im psi` and factors uniquely through `coker psi`.
Conversely every map `coker psi->Z` gives such a `T`-map.  Thus

```text
Fac_T(add C) intersect i(mod A)
 = i Fac_A(add(C_0 union {coker psi_G : G in C_1})).  (2.5)
```

On the Sub side, a map `iZ->G` is simply an arbitrary `A`-map `Z->Y`; there
is no compatibility condition beyond zero on the new component.  Therefore

```text
Sub_T(add C) intersect i(mod A)
 = i Sub_A(add(C_0 union {Y_G : G in C_1})).          (2.6)
```

Equations (2.2)--(2.6) are the exact triangular closure calculus requested by
this route.  They isolate the asymmetry one hopes to amplify: a mixed object
has Q-shadow `coker psi` but S-shadow its entire old component `Y`.  They also
show the missing compensation: all the other subspaces (1.9) interact through
the compatibility equation (1.3).

As a small universal consequence, each closed old category `D` has two
closed lifts

```text
iD,       iD union {S_*}                             (2.7)
```

on both the Q and S sides.  Indeed a quotient or submodule of a direct sum of
old objects and `S_*` still has zero structure map, hence decomposes into an
old object and copies of `S_*`.  Thus `(1+q)R_A(q)` is only the baseline part
of either extension profile; the remaining terms come from (1.9).

## 3. Compensation theorem for a split simple injective attachment

Assume now that `M` is simple injective and

```text
End_A(M)=k.                                           (3.1)
```

**Theorem (simple-injective compensation).**  For `T=A[M]`,

```text
R_Q(T;q)=[3]_q R_Q(A;q),
R_S(T;q)=[3]_q R_S(A;q),
[3]_q=1+q+q^2.                                       (3.2)
```

In particular OP holds for `T` if and only if it holds for `A`.

**Proof.**  A nonzero map `M->X` is monic because `M` is simple, and it
splits because `M` is injective.  Thus

```text
X=M^r direct-sum X_0,       Hom_A(M,X_0)=0.           (3.3)
```

Under (3.1), `Aut_A(M^r)=GL_r(k)`.  It sends every `d`-dimensional subspace
of `Hom_A(M,M^r)=k^r` to a coordinate subspace, whose evaluation is the
inclusion of `M^d` as a direct summand.  Equations (1.8)--(1.9) therefore
split every triple as a direct sum of old modules, copies of `S_*`, and
copies of `P_*`.  The only new indecomposables are exactly `S_*` and `P_*`.

On the Q side, `P_*` has quotient `S_*` and has no nonzero old quotient,
because `coker(id_M)=0`.  Hence, independently over every
`D in L_Q(A)`, the allowed new sets are

```text
empty,  {S_*},  {S_*,P_*}.                           (3.4)
```

Thus `L_Q(T)` is the product of `L_Q(A)` with a three-element chain, proving
the first formula in (3.2).

For Sub, `S_*` is an independent toggle.  The projective `P_*` may be
included exactly when the old set contains `M`, since `iM` is its unique
nonzero proper indecomposable submodule.  The point `M` is itself a free
coordinate of `L_S(A)`: adding it never forces another object, and removing
it cannot break Sub-closure, since an embedding of `M` into an indecomposable
`X != M` would split and make `M` a summand of `X`.  If

```text
R_S^M(A;q)=sum_(D in L_S(A), M in D) q^|D|,
```

then freeness gives

```text
R_S^M(A;q) = q/(1+q) R_S(A;q).                       (3.5)
```

Choosing `S_*` and then choosing `P_*` precisely over the sets counted by
(3.5) yields

```text
R_S(T;q)
 =(1+q)(R_S(A;q)+q R_S^M(A;q))
 =(1+q+q^2)R_S(A;q).                                 (3.6)
```

This proves the theorem.  ∎

Applying vector-space duality gives the exact coextension analogue: a
one-point coextension by a split simple projective also multiplies both
profiles by `[3]_q`.

This theorem is the cleanest possible attempted amplifier, and its answer is
compensation rather than mismatch.  In the hereditary D4 orientation
`0->1,2,3`, the center simple is injective in the right-module convention;
the certified experiment gives exactly `[3]_q R_{D4}`.

## 4. The actual D4 marked coordinates force infinite type

Return to hereditary D4 with arrows

```text
0 -> 1,   0 -> 2,   0 -> 3.                          (4.1)
```

The exact `GF(2)` faithful singleton certificate in
`2026-07-11-1518-faithful-duality-boundary-obstruction.md` has

```text
Q singleton closures: [1,1,1,1,1,1,1,5],
S singleton closures: [1,1,1,1,1,1,1,4].             (4.2)
```

The exceptional Q coordinate is

```text
P_0,       dim P_0=(1,1,1,1).                        (4.3)
```

The source extension by `P_0` adds one arrow `*->0` and no relation.  Its
underlying graph is the four-arm star, affine `tilde D4`.  Hence it is
representation-infinite.  Thus the most literal amplifier of the Q-side
size-5 cone exits the conjecture's finite-type domain.

The exceptional S coordinate is the highest-root module

```text
H,         dim H=(2,1,1,1).                          (4.4)
```

Its minimal projective presentation has the dimension-forced form

```text
0 -> P_1 direct-sum P_2 direct-sum P_3
  -> P_0^2 -> H -> 0.                                (4.5)
```

Consequently `A[H]` has two arrows `*=>0`; its three new relations end at
the three leaves.  Quotienting by the ideal generated by those leaves leaves
the two-arrow Kronecker algebra on `{*,0}`.  Therefore `A[H]` is
representation-infinite as well.  This argument is independent of the
choice of the three linear relations and of the ground field.  Passing to
opposites gives the same wall for coextensions.

So the D4 cone mismatch cannot be converted into an OP mismatch by attaching
directly through either exceptional marked module: precisely those two
attachments are affine/Kronecker.

## 5. Lollipop wall and mandatory finite controls

For the lollipop

```text
1 -a-> 2,   x:2->2,   ax=0,   x^3=0,                 (5.1)
```

the absolute Q singleton-cone profile is
`[1,1,2,2,3,3,4]`, while the opposite profile is
`[1,1,2,2,3,4,6]`.  The mixed module `N` of dimension `(1,3)` realizes the
largest native Q cone.  Its minimal cover has arrows `u:*->1`, `v:*->2` and
the binomial syzygy

```text
u a = v x^2.                                         (5.2)
```

The exact QPA finite-type diagnostic returns `false` by Bongartz's sufficient
infinite-type test for this extension.  It also returns `false` for the
projective attachment through `P_2=(0,3)`.  These are the two direct
large-local-module amplifier candidates; neither is representation-finite.

The durable experiment then tested only attachments with an independent
finite-type certificate.  Conventions and the exact command are in
`results/op-invariance/one_point_extension_amplifier_probe.md`; the paired
machine data are
`data/op-invariance/one_point_extension_amplifier_probe.json`, regenerated by
`experiments/op-invariance/one_point_extension_amplifier_probe.py`.

```text
case              attachment     #ind   #closed   profile       result
A3 fork           central S       12       192    palindromic   MATCH
D4                center S        14       576    palindromic   MATCH
D4                leaf S          20      1920    palindromic   MATCH
lollipop          P_1 tail        12       120    palindromic   MATCH
crossing          P_1 tail        18      3120    nonpal.       MATCH
bowtie            P_1 tail        20      1920    nonpal.       MATCH
```

Every MATCH is the triple equality

```text
R_Q(T;q)=R_S(T;q)=R_Q(T^op;q),                        (5.3)
```

with Q computed by full traces and S independently by joint kernels.  The
representation-finite certificates are:

- hereditary Dynkin D4 and D5 for the first and third rows;
- radical-square-zero with Dynkin separated quiver for the D4 center row;
- an exact monomial string/no-band certificate, including the complete string
  count, for the lollipop, crossing, and bowtie projective tails.

Three further exact controls explain the compensation:

```text
R(A3-fork[S_2]) = R(D4),
R(D4[S_0])      = [3]_q R(D4),
R(lollipop[P_1])= [6]_q R(lollipop).                  (5.4)
```

The middle identity is Theorem (3.2); the other two are certified profile
identities, not promoted here as general theorems.  The crossing projective
tail is, after the self-opposite arm symmetry, the established crossing-tail
control where the singleton-cone multisets already diverge after attachment.
Nevertheless its entire non-palindromic profile agrees in (5.3).  The bowtie
tail is a second non-palindromic mandatory control.  Hence reversal symmetry
cannot explain the matches, and a visibly enlarged marked mismatch still does
not become an OP mismatch.

## 6. Exact obstruction to the amplifier strategy

The hoped-for schematic formula was something like

```text
R_Q(A[M]) = universal old part + q^c times a marked Q statistic of M,
R_S(A[M]) = universal old part + q^c times the corresponding marked S statistic.
```

Equations (1.9) and (2.2)--(2.6) show exactly why this is false.  The new
projective has Q-shadow zero and S-shadow `M`, but every nonzero subspace
`U subset Hom_A(M,X)` can create another mixed indecomposable.  Those mixed
objects have their own, generally different, Q-shadows `coker(ev_U)` and
S-shadows `X`, and direct sums combine their compatible traces.  The
compensation terms are therefore the entire subspace category, not a bounded
correction determined by the singleton cone of `M`.

There are only two ways the present route made that correction controllable:

1. if `M` is split simple injective, all evaluations split and the correction
   collapses to `P_*`, giving the proved `[3]_q` compensation;
2. if one attaches through the genuinely asymmetric D4/lollipop coordinates,
   the subspace problem becomes affine, Kronecker, or Bongartz-infinite before
   a finite OP profile exists.

The finite crossing and bowtie tails sit between these extremes.  Their mixed
subspace categories are finite but nontrivial, and the exact computation shows
aggregate compensation without a pointwise pairing.  Proving that compensation
for a broader extension class would require a new identity for the whole
subspace category.  Restating its Q/S profile equality would again be
target-strength, so this route is blocked as a direct counterexample amplifier.

## Proposed ledger changes

- Add a `proved/agent` triangular-interface lemma: (1.9) gives all new
  indecomposables, and (2.2)--(2.6) give exact all-direct-sum Fac/Sub closure
  and old shadows for a one-point extension.
- Add the split simple-injective compensation theorem (3.2), with the dual
  simple-projective coextension statement.
- Record the direct D4 marked amplifier as blocked by representation type:
  the size-5 Q coordinate gives affine D4 and the size-4 S coordinate has a
  Kronecker quotient.  Record the two certified lollipop infinite-type walls.
- Record the selected finite scope exactly as machine evidence only: six
  representation-finite extensions, including non-palindromic crossing and
  bowtie tails, satisfy `Q=S=Q(op)` over `GF(2)`.
- Do not record an OP counterexample or a general one-point-extension theorem;
  outside the split-simple case the complete subspace-category compensation
  remains the exact unresolved mechanism.

## Audit addendum: direct sums in the free Sub-coordinate argument

The freeness assertion used in (3.5) also holds against submodules of direct
sums, as required by the campaign convention.  Let `D in L_S(A)`, let
`Y in add D`, and suppose

```text
N subset Y direct-sum M^r.
```

Put `K=N intersect M^r`.  Since `M^r` is semisimple homogeneous, `K` is a
finite direct sum of copies of `M`; since `M` is injective, so is `K`.
Therefore `K subset N` splits.  A chosen complement `N'` embeds under the
projection to `Y` (its kernel is `K`), so `N' in add D`.  Hence

```text
N = K direct-sum N' in add(D union {M}),
```

which proves that adjoining `M` preserves Sub-closure.  Conversely, if
`M in D` and `Y in add(D-{M})`, then an `M` summand of a submodule of `Y`
would embed in `Y`; injectivity would split that embedding and make `M` a
direct summand of `Y`, contrary to Krull--Schmidt.  Thus removing `M` also
preserves Sub-closure, completing the direct-sum proof that `M` is a free
coordinate.

The same splitting verifies the claim about `P_*`.  Once `M in D`, a
submodule of `iY direct-sum P_*^r` with new component `W subset k^r` contains
`W tensor M` in its old component.  This is a sum of copies of the injective
`M`, so it splits; after choosing a complement of `W` in `k^r`, the triple
decomposes as

```text
P_*^(dim W) direct-sum iZ
```

with `Z` a submodule of `Y direct-sum M^(r-dim W)`, hence `Z in add D` by
Sub-closure.  Kernel directions in the new vector space split off copies of
`S_*` by (1.8), so the independent `S_*` toggle causes no extra object.
Conversely `iM subset P_*`, so including `P_*` necessarily requires
`M in D`.  This proves, with arbitrary direct sums included, the closure
check used in (3.6).
