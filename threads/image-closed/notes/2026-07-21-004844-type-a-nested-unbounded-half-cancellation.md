# Type-A half cancellation: nested recruits and unbounded genuine exchange

Date: 2026-07-21T00:48:44+09:00
Agent: codex
Type: proof and certified computation
Strand: EXT-MUT

## 1. Setup

Let `Z` be image-closed, let `X in sp(Z) union si(Z)`, and put
`D=Z-X`.  Claim 61 gives the coloured recruit sets

```text
Rq_X(Z)=sp(D)-sp(Z),                 Rs_X(Z)=si(D)-si(Z).
```

Old extremes other than `X` persist.  It is therefore useful to separate
side recolouring from genuinely new uncoloured summands:

```text
G_X(Z)=(sp(D) union si(D))-((sp(Z) union si(Z))-{X}).          (1.1)
```

The proposed type-A bound `|G_X(Z)|<=2` is false.  The correct structural
statement found here is nesting, not bounded exchange, and a dense family has
`|G_X(Z)|=(n-1)/2` in type `A_n` for every odd `n>=5`.

## 2. Irreducibles inside an image-closed subcategory

**Lemma 2.1.**  Let `C` be a full additive image-closed subcategory of an
abelian category.  Every irreducible morphism between indecomposable objects
of `C` is either monic or epic.

**Proof.**  Factor an irreducible `f:U->V` through its image:

```text
U ->> im(f) >-> V.
```

Image-closedness puts `im(f)` in `C`.  By irreducibility, the first factor is
a section or the second is a retraction.  An epic section is an isomorphism,
making `f` monic; a monic retraction is an isomorphism, making `f` epic. ∎

Claim 61 says that a new q-extreme `Y` admits a relative irreducible
`X->Y` in `add Z`, while a new s-extreme admits a relative irreducible
`Y->X`.  For an oriented type-A path, a mono or epi between interval modules
forces their supports to be nested.  Hence:

**Theorem 2.2 (recruit nesting).**  For every field, every orientation of
`A_n`, and every half cancellation `Z -> Z-X`, every coloured recruit `Y`
satisfies

```text
supp(Y) subset supp(X)       or       supp(X) subset supp(Y).   (2.1)
```

This includes recruits which were already extreme on the opposite side.
Equivalently, the relative-AR candidate arrow from claim 61 is necessarily a
monomorphism or an epimorphism.  The conclusion is only nesting with `X`;
different recruits need not be nested with one another.

## 3. A dense unbounded family

Fix `m>=2`, put `n=2m+1`, and orient edge `e` of `A_n` by `L` exactly when
`e mod 4` is `0` or `1`, with `R` otherwise.  Thus the word begins

```text
LRRLLRRL...
```

and the even vertices `v_j=2j`, `1<=j<=m`, are alternating source and sink
turns.  Put

```text
A_j^-=[2j-1,2j],             A_j^+=[2j,2j+1],
Y_j=[2j-1,2j+1],             S_j=[2j+1,2j+1]  (j<m),
X=[1,n],
D=add{A_j^-,A_j^+,Y_j (1<=j<=m), S_j (1<=j<m)},
Z=add(D,X).                                                     (3.1)
```

Odd `j` gives the source fork (cap)
`2j-1 <- 2j -> 2j+1`; even `j` gives the sink fork (cup).

### 3.1. Image-closedness

All length-two intervals belong to `D`, all length-three intervals centred at
an even vertex are the `Y_j`, and all internal odd simples are the bridge
simples `S_j`.  Every other nonsimple interval `J` contains consecutive even
turn centres `c,u`, one a source and one a sink, with a directed subpath

```text
c -> (odd vertex) -> u
```

or its opposite.  No indecomposable in `D` contains both centres.  In the
displayed direction, a submodule of `J` containing the source `c` must also
contain `u`; hence no map from `D` to `J` covers the q-requirement at `c`.
Dually, a quotient of `J` containing the sink `u` must also contain `c`, so no
map from `J` to `D` covers the s-requirement at `u`.  The reverse direction is
the same argument with the roles exchanged.

The outside simples are the even source/sink turns and possibly the two path
endpoints.  A direct one-edge check shows that `D` covers only one of their
q/s requirements.  Thus claim 49's source/sink-cover rule proves that `D` is
image-closed.  Equivalently, if the bridge simples are initially omitted,
the two adjacent arms both q- and s-cover each bridge, and these are the only
extra intervals in the image closure.

For a proper nonsimple `J` outside `Z`, the family `D` misses the q-source and
s-sink just exhibited.  The full interval `X` can repair the q-side only via
`X->J` and the s-side only via `J->X`.  These two Hom conditions impose
opposite orientations at any strict support boundary, so they cannot both
hold.  For an outside simple, `X` reinforces the same already-covered side as
the adjacent arm and leaves the other side missing.  Therefore `Z` is also
image-closed.  This argument uses collective source/sink covers and hence
handles arbitrary matrices, not merely maps between indecomposables.

### 3.2. Exact extremes

For odd `j`, the two maps `Y_j->A_j^-,A_j^+` are epimorphisms and their
product is monic.  For even `j`, the dual maps from the arms into `Y_j` are
monic and their sum is epic.  The bridge simple lies between two consecutive
arms and has both a nonsplit epi into it and a nonsplit mono out of it.  The
source/sink-cover rule therefore gives

```text
sp(D)={Y_j:j odd} union {A_j^-,A_j^+:j even},
si(D)={A_j^-,A_j^+:j odd} union {Y_j:j even}.                  (3.2)
```

The first source `v_1=2` of `X` is missed by every radical map from `D` to
`X`, and the first sink turn `v_2=4` is missed by every radical map from `X`
to `D`.  Thus `X` is both split projective and split injective in `Z`.
For odd `j`, the epimorphism `X->>Y_j` destroys the split-projectivity of
`Y_j`; for even `j`, the monomorphism `Y_j>->X` destroys its
split-injectivity.  Arm colours and bridge non-extremality do not change, so

```text
sp(Z)={X} union {A_j^-,A_j^+:j even},
si(Z)={X} union {A_j^-,A_j^+:j odd}.                           (3.3)
```

Combining (3.2)--(3.3) yields

```text
Rq_X(Z)={Y_j:j odd},              Rs_X(Z)={Y_j:j even},
G_X(Z) ={Y_1,...,Y_m}.                                        (3.4)
```

Hence one deletion has exactly `m=(n-1)/2` genuinely new summands.  This is
a field-independent proof that genuine exchange is unbounded already among
arbitrarily oriented type-A path algebras.  For even rank `2m+2`, extend this
`A_(2m+1)` quiver by one endpoint.  Claim 50 preserves q/s/h closure on the
endpoint-deletion quotient, hence also the relative sp/si sets of the two
supported endpoints.  This gives `floor((n-1)/2)` recruits in every rank
`n>=5`.

At `m=3`, the first three-recruit example is `A7` with word `LRRLLR`:

```text
Z={
 [1,2],[1,3],[1,7],[2,3],[3,3],[3,4],
 [3,5],[4,5],[5,5],[5,6],[5,7],[6,7]
},
X=[1,7].

sp(Z)   ={[1,7],[3,4],[4,5]},
si(Z)   ={[1,2],[1,7],[2,3],[5,6],[6,7]},
sp(Z-X) ={[1,3],[3,4],[4,5],[5,7]},
si(Z-X) ={[1,2],[2,3],[3,5],[5,6],[6,7]}.
```

Thus `[1,3]` and `[5,7]` are genuine q-recruits, while `[3,5]` is a genuine
s-recruit.

## 4. Certified finite-rank boundary

An exhaustive field-independent source/sink-cover census over every labelled
orientation through `A6` checked 13,715,522 image-closed states and
112,549,745 half cancellations.  The maxima of (1.1) for `A1,...,A6` are

```text
0,0,1,2,2,2.                                                  (4.1)
```

An independent GF(2) Gen/Cogen calculation agrees on every closed set and
every split-projective/injective mask through `A4`.  Binary MILP optimization
over all reflection/opposition orbit representatives and all deleted
intervals gives

```text
max(A7)=3,                 max(A8)=3,                 max(A9)=4, (4.2)
```

with all 5,096 subproblems solver-optimal at zero recorded gap and every
returned witness independently rechecked by the direct cover implementation.
Equations (4.1)--(4.2) have status `verified-computationally`; HiGHS does not
supply a formal mathematical certificate.  In particular, the statement that
`A7` is the first rank permitting three genuine recruits has this
computational status on its negative `n<=6` side, while the displayed `A7`
witness is `proved/agent` over every field.

The dense-family formulas were also independently checked for `2<=m<=15` by
testing every outside interval and recomputing all four extreme sets.  This is
a regression check, not a dependency of the proof.

## 5. The remaining extremal problem

The computed sequence through `A9` is

```text
0,0,1,2,2,2,3,3,4.
```

It supports the open conjecture

```text
max |G_X(Z)| = floor((n-1)/2) for n>=5,                       (5.1)
```

which the family attains.  The exceptional value at `A4` is `2`, rather than
`floor(3/2)=1`.  Nesting alone cannot prove (5.1), since quadratically many
intervals are nested with a fixed interval.  Nor can recruits simply be
injected into distinct private requirements: for the `A5` word `LLRL`, the
image-closed class

```text
Z={[1,3],[1,4],[1,5],[2,4],[2,5],[4,5]},       X=[1,4]
```

genuinely recruits `[1,5]` and `[2,4]` on the q-side, and both use source `3`
as their private q-requirement.  A proof of (5.1) therefore needs a more
global separation or packing invariant.

## 6. Evidence

- `experiments/image-closed/type_a_half_cancellation_census.py`
- `experiments/image-closed/type_a_half_cancellation_milp.py`
- `experiments/image-closed/type_a_half_cancellation_dense_family.py`
- `data/image-closed/type_a_half_cancellation_a1_a6.json`
- `data/image-closed/type_a_half_cancellation_milp_a7_a9.json`
- `data/image-closed/type_a_half_cancellation_dense_family_m2_m15.json`
- `results/image-closed/type_a_half_cancellation_profiles.md`

The exact reproduction commands and scopes are recorded in the result file.

## Canonical implications

- Add the mono/epi lemma, type-A recruit nesting theorem, and dense unbounded
  family as claim 62, with dependencies on claims 49, 50, and 61.
- Correct O10: the apparent type-A bound two is refuted, and genuine exchange
  is unbounded.  The rank-dependent maximum (5.1) replaces it as the open
  finite-type extremal question.
- Record (4.1)--(4.2) only as `verified-computationally` and preserve the exact
  census/optimizer artifacts.
