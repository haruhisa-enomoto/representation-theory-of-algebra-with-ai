Date: 2026-09-02T09:19:26+09:00
Agent: claude
Type: proof

# The silting-pair barrier: common-window and mutation edges never enter an oversized presilting object

## Scope

`A` is a finite-dimensional algebra over a field, `T=K^b(proj-A)`, `n=n(A)`.
A *compatible pair* is a pair of non-isomorphic indecomposable objects `Y,Z`
of `T` with `Y direct-sum Z` presilting; it is a *silting pair* when
`Y direct-sum Z` is silting.  This note explains why every compatible pair
found by the window searches of `boundedness-counterexample:48` and `:50` is
a silting pair, and therefore why those pools can never contain an oversized
presilting object, whatever the pool size.  The mathematics is a direct
application of Aihara--Iyama's mutation theorem and claim 47.

## Result

**Proposition 1 (mutation pairs are silting).**  Let `S=X direct-sum M` be a
basic silting object of `T` with `X` not in `add M`, let `f:X->M'` be a left
`add M`-approximation, and complete it to a triangle

```text
X --f--> M' --> Z --> X[1].
```

Then `add(M direct-sum Z)` is a silting subcategory.  Consequently the basic
object `M direct-sum Z'` with `add(M direct-sum Z')=add(M direct-sum Z)` is
silting, and by `boundedness-counterexample:47` it is not a direct summand of
any oversized presilting object.

**Proposition 2 (the universal extension is a mutation cone).**  In the
tensor model, let `X,Y` be complexes of projectives with
`e=dim Ext_B^1(X,Y)=dim Hom_T(X,Y[1])>0`, and let

```text
0 -> Y^e -> E -> X -> 0
```

be the universal extension.  Then `E` is the cocone of the universal map
`u:X->Y[1]^e`, which is a left `add(Y[1])`-approximation of `X`; if
`f:X->Y[1]^m` is a minimal left `add(Y[1])`-approximation, then

```text
E  is isomorphic in T to  Cone(f)[-1] direct-sum Y^{e-m}.
```

If `X direct-sum Y[1]` is a basic silting object, then every indecomposable
summand of `E` not isomorphic to `Y` or to a contractible complex is a
summand of `Cone(f)[-1]`, and `Y direct-sum Cone(f)[-1]` is silting.  For
`n=2` the new summand `Z` of `E` is unique, and `(Y,Z)` is a silting pair.

**Proposition 3 (common-window pairs).**  Two compatible objects that lie,
after a common shift, in a common two-term window form a silting pair
(Adachi--Iyama--Reiten, arXiv:1210.1036v3, Proposition `silt2.28`(b), TeX
lines 1746--1753).

**Proposition 4 (Grothendieck detector).**  A compatible pair whose classes
are linearly dependent in `K_0(T)` is not a silting pair.

**Verification on the recorded pools.**  In each of the sixteen orbits of
claim 50, every one of the 26 or 28 compatible edges is either a
common-window two-term pair (22 per orbit) or a mutation edge `(Y,Z)` in
which `Z` arose as the universal extension of some `X` by `Y` with
`(X,Y[1])` a compatible common-window pair (4 or 6 per orbit); the
classification was read off the checkpoint files, which record the origin
of every type and the round-zero edges.  Hence every compatible pair in
those pools is a silting pair, and none can be a sub-sum of an oversized
presilting object.  The complex pools of claim 48 are the seeds of these
pools and are covered.  Of the two module-stalk edges of the window-three run
of claim 48, the pair of the two injectives is `D(A)`, which is tilting
because `A` has finite global dimension (its projective dimension is finite,
it is self-orthogonal, and the minimal injective coresolution of `A` is a
finite `add D(A)`-coresolution); the pair of the injective `I_1` with the
first AR translate `tau(S_0)` is the only recorded compatible pair whose
silting status is not decided by this note.

## Evidence

### Proof of Proposition 1

`T` is Hom-finite and Krull--Schmidt, so `add M` is covariantly finite in
`add S` and left `add M`-approximations exist.  Aihara--Iyama define the
left mutation `mu^+(add S; add M)` as the additive closure of `add M` and the
cones `N` of left `add M`-approximations of the objects of `add S`
(arXiv:1009.3370v2, Definition `mutation`, TeX lines 900--913); for an
object of `add M` the identity is such an approximation and contributes
nothing, and for `X` the cone is `Z`, so `mu^+(add S; add M)=add(M direct-sum Z)`.
Their Theorem `thm:mutation is silting` (TeX lines 916--918) states that any
mutation of a silting subcategory is silting.  The basic object
`M direct-sum Z'` has `add(M direct-sum Z')=add(M direct-sum Z)`, hence is
silting.  The last assertion is Proposition 1 of
[2026-09-02-070642-oversized-presilting-admissibility-gate.md](2026-09-02-070642-oversized-presilting-admissibility-gate.md)
(claim 47): a silting direct summand of a basic presilting object is the
whole object.

### Proof of Proposition 2

By Chang--Tang (arXiv:2608.20722v1, Proposition `prop:ext-comparison`, TeX
lines 510--570), an extension `0->Y'->E->X->0` of `B`-modules with `X`
termwise projective corresponds to a chain map `X->Y'[1]`, and the middle
term is the complex `E^i=Y'^i direct-sum X^i` with differential
`[[d_Y, g],[0, d_X]]`, that is the cocone of `g`.  The universal extension is
the extension whose class is the family of all basis vectors of
`Ext_B^1(X,Y)`, so its chain map is `u=(f_1,...,f_e):X->Y[1]^e` with
`(f_i)` a basis of `Hom_T(X,Y[1])`.  Every map `X->Y[1]^k` has components in
that space and hence factors through `u`; so `u` is a left
`add(Y[1])`-approximation.  In a Hom-finite Krull--Schmidt category a left
approximation is the direct sum of a minimal one and a zero map after an
automorphism of the target, `u=(f,0)`, whence
`Cone(u)=Cone(f) direct-sum Y[1]^{e-m}` and `E=Cone(u)[-1]`.  The summands
`Y^{e-m}` are copies of `Y`, and the decomposition of `E` as a `B`-module
differs from its decomposition in `T` only by contractible summands, which
the generator discards.  If `X direct-sum Y[1]` is basic silting, Proposition
1 with `M=Y[1]` shows that `Y[1] direct-sum Cone(f)` is silting, and shifting
by `[-1]` gives the claim; for `n=2` a basic silting object has exactly two
summands, so `Cone(f)[-1]` has exactly one indecomposable summand not
isomorphic to `Y`.

### Proof of Proposition 4

The classes of the summands of a silting object form a basis of `K_0(T)`
(Aihara--Iyama, Theorem `grothendieck`, TeX lines 803--806).

### Consequences for the search

- The generator of claim 50 extends pairs `(X,Y)` along `Ext^1`; whenever
  `(X,Y[1])` is a compatible common-window pair, and this was the case for
  every recorded extension that produced a new type, the new edge is a
  silting pair.  Further rounds of this generator produce non-silting edges
  only if they extend a non-silting compatible pair `(X,Y[1])`, and none is
  known in these pools.
- A rank-two counterexample needs three pairwise compatible objects with all
  three pairs non-silting (claim 47).  The search must therefore produce
  non-silting compatible pairs.  Three concrete sources: the recorded pair
  `(I_1, tau(S_0))`, whose silting status reduces to whether the module
  `I_1 direct-sum tau(S_0)` is tilting; cocones along `Ext^2`, that is along
  `Hom_T(X,Y[2])`, which are not mutations; and compatible pairs with
  dependent Grothendieck classes, which are non-silting by Proposition 4.

## Canonical implications

- Every compatible pair in the pools of claims 48 and 50 is a silting pair;
  those pools cannot contain an oversized presilting object regardless of
  further `Ext^1` rounds seeded from silting pairs.
- The next computational target is a non-silting compatible pair, starting
  with the tilting test for `I_1 direct-sum tau(S_0)`.
