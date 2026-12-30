Date: 2026-07-20 23:41:16 JST
Agent: codex
Type: proof and literature bridge
Strand: module classification / EXT-MUT

# Half-cancellation mutation of extremal representatives

Let `A` be an artin algebra.  Subcategories below are full, additive, and
closed under direct summands.  For `X in ind C`, write

```text
C-X = add(ind C minus {X}).
```

This note solves the single-cover mutation problem exposed by
`image-closed:60`: after deleting an extreme indecomposable, it gives the
exact newly exposed normal and conormal summands.  The formula is local in
radical trace/reject data, and its candidates are relative AR neighbours.
The exchange is not one-for-one: its size is unbounded even for hereditary
algebras and compact endpoints.

## 1. Iyama's half cancellation and the source typo

For an additive `C` and a finite-length module `Y`, define

```text
F_C(Y) = sum {im f : U in C, f in rad_A(U,Y)},
K_C(Y) = intersection {ker g : U in C, g in rad_A(Y,U)}.       (1.1)
```

Thus `K_C(Y)` is the kernel of the natural map
`Y -> G_C(Y)=Y/K_C(Y)`, dual to `F_C`.  If `Y in ind C`, then

```text
Y in sp(C) iff F_C(Y) != Y,
Y in si(C) iff K_C(Y) != 0.                                   (1.2)
```

Indeed, `F_C(Y)=Y` means that finitely many radical maps to `Y` combine to
an epimorphism.  It cannot split, since a section would express `1_Y` as a
sum of elements of `rad End_A(Y)`.  Conversely, the components of a
nonsplit epimorphism onto indecomposable `Y` are radical, so they force
`F_C(Y)=Y`.  The second statement is dual.  This is Remark SP-c of
`image-closed:3`.

Iyama defines `F_C`, its dual `G_C`, right and left cancellation, and calls
either operation a **half cancellation** in Osamu Iyama, *Rejective
subcategories of artin algebras and orders*, arXiv:math/0311281v1,
Definition 2.3 (`references/items/papers/iyama-rejective-subcategories/
source/CHAIN.tex:771-776`).  Proposition 2.3.2(2) proves that a half
cancellation of an image-closed subcategory of modules is image-closed
(`CHAIN.tex:799-809`), and Theorem 2.3.3(2) constructs complete half
rejective chains in the finite-subcategory case (`CHAIN.tex:811-821`).
Thus the preservation half of the deletion theorem is in the literature.
The exact new-extreme update below is not stated there.

There is a source typo worth recording.  Definition 2.3(2) prints that
`F_C(Y) -> Y` is an isomorphism exactly when all epimorphisms onto `Y` split.
The word **not** is missing: (1.2) is the correct assertion.  The cancellation
criterion in the next sentence and the uses at `CHAIN.tex:783,795,807,821`
all require `F_C(Y) != Y` for a splitting projective.  Both local copies of
the arXiv source contain the same typo.

If `C` is image-closed and `Y in ind C`, then `F_C(Y)` and `Y/K_C(Y)` are
again in `C`: they are images of maps between finite sums of objects of `C`.
Consequently, when the displayed submodule is proper (respectively the
displayed kernel is nonzero),

```text
F_C(Y) -> Y,                 Y -> Y/K_C(Y)                    (1.3)
```

are the minimal right and left almost-split maps in `add C`.  These are
exactly the split-projective and split-injective cases in (1.2).  More
intrinsically, the maps represent the corresponding radical functors;
minimality follows from the monicity/epicity in (1.3).

## 2. Exact lower-cover mutation

Let `Z` be image-closed, let

```text
X in sp(Z) union si(Z),               D=Z-X.                   (2.1)
```

Then `D` is image-closed by `image-closed:4` (and by Iyama's Proposition
2.3.2(2)).  For `Y in ind D`, put

```text
N_q(X;Z) = {Y : F_D(Y) != Y and F_D(Y)+t_X(Y)=Y},
N_s(X;Z) = {Y : K_D(Y) != 0 and K_D(Y) intersect r_X(Y)=0}.   (2.2)
```

Here `t_X(Y)` is the sum of images of all maps `X -> Y`, while `r_X(Y)` is
the intersection of the kernels of all maps `Y -> X`.

**Theorem 2.1 (half-cancellation mutation).**  One has disjoint side-wise
unions

```text
sp(D) = (sp(Z) minus {X}) disjoint-union N_q(X;Z),
si(D) = (si(Z) minus {X}) disjoint-union N_s(X;Z).             (2.3)
```

In particular, every old extreme other than `X` persists.

**Proof.**  Fix `Y in ind D`.  Since `X` and `Y` are nonisomorphic
indecomposables, every map between them is radical.  Therefore

```text
F_Z(Y)=F_D(Y)+t_X(Y),
K_Z(Y)=K_D(Y) intersect r_X(Y).                               (2.4)
```

Apply (1.2) first in `Z` and then in `D`.  If `Y` was split projective in
`Z`, then `F_Z(Y)!=Y`; the inclusion `F_D(Y) subset F_Z(Y)` makes it split
projective in `D`.  Otherwise, it becomes split projective precisely when
the first condition in (2.2) holds.  The split-injective argument is dual.
This proves (2.3).  ∎

The radical endomorphism terms can be separated.  Put

```text
C_Y=D-Y,
T_Y=t_(C_Y)(Y),                      R_Y=r_(C_Y)(Y).
```

Then

```text
F_D(Y)=(rad End_A(Y))Y+T_Y,
K_D(Y)=radker(Y) intersect R_Y,                              (2.5)
```

where `radker(Y)` is the intersection of the kernels of the radical
endomorphisms of `Y`.

Nakayama over the local artinian ring `End_A(Y)` and its dual give the
equivalent formulas below.  On the dual side, one uses that every nonzero
`End_A(Y)`-stable submodule contains a nonzero vector annihilated by
`rad End_A(Y)`.

```text
N_q(X;Z)={Y : T_Y != Y and T_Y+t_X(Y)=Y},
N_s(X;Z)={Y : R_Y != 0 and R_Y intersect r_X(Y)=0}.           (2.6)
```

The first says that maps from `X` fill the private quotient of `Y` left
unfilled by every other object of `D`; the second says that maps to `X`
separate the private submodule of `Y` invisible to every other object.

## 3. Side rigidity and the normal--conormal update

There are exact inactive-side laws

```text
Gen D = Gen Z       iff X notin sp(Z),
Cogen D = Cogen Z   iff X notin si(Z).                        (3.1)
```

For the first equality, `Gen D=Gen Z` is equivalent to `X in Gen D`, since
the two categories differ only by `X`; Lemma SP identifies this with
`X notin sp(Z)`.  The other equality is dual.  Together with
`sp(C)=sp(Gen C)` and `si(C)=si(Cogen C)` from `image-closed:60`, this also
shows directly that an inactive side has no recruits:

```text
X notin sp(Z) implies N_q(X;Z)=empty,
X notin si(Z) implies N_s(X;Z)=empty.                         (3.2)
```

Suppose now that `D` is compact; this is automatic when `ind Z` is finite,
in particular in representation-finite type.  Write

```text
P_Z=direct-sum sp(Z),                  I_Z=direct-sum si(Z),
Q_X=direct-sum N_q(X;Z),               J_X=direct-sum N_s(X;Z).
```

The compatible normal--conormal pair of the lower cover is exactly

```text
P_D=basic((P_Z with X removed if present) direct-sum Q_X),
I_D=basic((I_Z with X removed if present) direct-sum J_X).    (3.3)
```

For the uncoloured extremal representative this becomes

```text
W_D=basic((W_Z/X) direct-sum Q_X direct-sum J_X).             (3.4)
```

Thus a q-only deletion changes only the normal coordinate, an s-only
deletion changes only the conormal coordinate, and a doubly extreme deletion
changes both.  Basicization in (3.3)--(3.4) is essential: a recruit on one
side may already have the other colour.

No claim is made that a lower cover of an arbitrary compact image-closed
subcategory must remain compact.  By `image-closed:60`, its compactness is
equivalent to compactness of both one-sided closures in (3.1).

## 4. Relative AR locality

The exact tests (2.2) have a smaller candidate set:

```text
Y in N_q(X;Z) implies Irr_(add Z)(X,Y) != 0,
Y in N_s(X;Z) implies Irr_(add Z)(Y,X) != 0.                  (4.1)
```

For the first assertion, suppose `Irr(X,Y)=0`.  Let `H=Hom_A(X,Y)` and let
`H_0` consist of maps whose image is contained in `F_D(Y)`.  The equality
`rad(X,Y)=rad^2(X,Y)` writes every map as a sum of factorizations through
objects of `Z`.  Terms through objects of `D` lie in `H_0`; terms through
`X` lie in `H rad End_A(X)`.  Hence

```text
H/H_0=(H/H_0) rad End_A(X).
```

Nakayama gives `H=H_0`, contradicting
`F_D(Y)+t_X(Y)=Y!=F_D(Y)`.  The other assertion is dual, using the
restrictions of maps `Y -> X` to `K_D(Y)`.

If `add D` is functorially finite in `add Z` (in particular if `ind Z` is
finite), a minimal left `add D`-approximation `X -> L_X` is minimal left
almost split in `add Z`, and a minimal right approximation `R_X -> X` is
minimal right almost split.  Here a radical endomorphism of `X` factors
through its proper image; image-closedness puts that image in `D`, which is
the only extra case beyond the approximation property.  Hence

```text
N_q(X;Z) subset ind L_X,              N_s(X;Z) subset ind R_X. (4.2)
```

The containments need not be equalities: the private filling/separation
conditions in (2.2) are the exact discriminator among the AR neighbours.

## 5. A one-to-two mutation in zigzag A4

Let `Q` be `1 -> 2 <- 3 -> 4` over an arbitrary field, with interval modules
`M[a,b]`.  Claim 49's oriented source/sink-cover rule gives the image-closed
subcategory

```text
Z={M[1,2],M[1,3],M[1,4],M[2,3],M[2,4],M[3,4]},

sp(Z)={M[1,2],M[2,4]},
si(Z)={M[1,3],M[3,4]}.                                      (5.1)
```

Delete the s-only extreme `X=M[1,3]`.  Then

```text
D={M[1,2],M[1,4],M[2,3],M[2,4],M[3,4]},

sp(D)={M[1,2],M[2,4]},
si(D)={M[1,4],M[2,3],M[3,4]}.                               (5.2)
```

The normal coordinate stays fixed, while the conormal coordinate changes by

```text
M[1,3]  --->  M[1,4] direct-sum M[2,3].                     (5.3)
```

Both recruits are genuinely new in the uncoloured extremal module, whose
number of summands increases from four to five along one lower cover.  The
check is field-independent because every relevant interval Hom is zero or
one-dimensional and its image is the oriented overlap (claim 49).

## 6. Unbounded exchange with compact hereditary endpoints

The preceding failure of one-for-one exchange is unbounded.  Let `Q_r` be
the star quiver

```text
1 -> c, 2 -> c, ..., r -> c,              r>=3,               (6.1)
```

over any field, and put `A=kQ_r`, `Z=mod A`.  Let `I_c` be the indecomposable
injective having a one-dimensional space at every vertex and identity on
every arrow.  It is split injective but not split projective in `Z`; hence

```text
D=Z-I_c                                                       (6.2)
```

is an image-closed lower cover.  Let `S_i` be the arm simple (also injective)
and

```text
X_i=ker(I_c -> S_i).                                          (6.3)
```

Thus `X_i` is the thin representation supported at `c` and all arms except
`i`.  For `r>=3`, it is indecomposable and neither projective nor injective.

**Proposition 6.1.**  The exact split-injective basis of `D` is

```text
si(D)={S_1,...,S_r,X_1,...,X_r},                              (6.4)
```

and `sp(D)` is the set of indecomposable projectives.  Moreover, with

```text
T=(direct-sum_i S_i) direct-sum (direct-sum_i X_i),
P=direct-sum {indecomposable projectives},
```

one has

```text
D=Sub T=Fac P intersect Sub T.                               (6.5)
```

In particular, both endpoints of (6.2) are compact, and deleting the one
conormal summand `I_c` recruits exactly the `r` genuinely new summands
`X_1,...,X_r`.

In compatible-pair notation, this cover is

```text
(P, I_c direct-sum (direct-sum_i S_i))
    > (P, (direct-sum_i S_i) direct-sum (direct-sum_i X_i)).
```

**Proof.**  The sequence

```text
0 -> X_i -> I_c -> S_i -> 0                                  (6.6)
```

is an injective resolution of `X_i`.  If an indecomposable `K` is not
`S_i`, then its arrow `a_i:K_i -> K_c` is injective: otherwise
`ker a_i` gives an `S_i` direct summand.  Every functional on `K_i` extends
along `a_i` to a functional on `K_c`, so applying `Hom_A(K,-)` to (6.6)
gives `Ext^1_A(K,X_i)=0`.  For `K=S_i`, the Ext space is one-dimensional
and its nonzero extension has middle term `I_c`.  By additivity and a basis
change on copies of `S_i`, every nonsplit extension of an arbitrary module
by `X_i` has an `I_c` direct summand in its middle term.  Therefore every
monomorphism from `X_i` into an object of `D` splits, proving
`X_i in si(D)`.  The `S_i` remain split injective because they are ambient
injectives.

It remains to prove that they cogenerate all of `D`.  Let `M` be
indecomposable and not isomorphic to `I_c`.  Then

```text
intersection_i im(a_i:M_i -> M_c)=0.                         (6.7)
```

Indeed, a nonzero common vector and one preimage at each arm span a copy of
`I_c` inside `M`; injectivity of `I_c` splits it, contradicting
indecomposability unless `M=I_c`.  Maps `M -> S_i` separate the vectors at
arm `i`.  A functional on `M_c` gives a map `M -> X_i` exactly when it
annihilates `im a_i`.  Consequently the maps to all `X_i` have joint kernel
at the central vertex equal to the intersection in (6.7).  The total
evaluation map into a finite sum of copies of `T` is therefore monic, so
`M in Sub T`.

Conversely, `I_c` cannot embed into a sum of copies of `T`: such an embedding
would split and make `I_c` a Krull--Schmidt summand of `T`.  Hence
`D=Sub T`.  Every split injective of `D` embeds into `T^n` and splits off, so
it is one of the displayed summands; this proves (6.4).  Finally, `D`
contains every indecomposable projective, so `Gen D=mod A=Fac P` and
`sp(D)=sp(mod A)`.  This proves (6.5) and the compactness assertion.  ∎

For `r=3`, this is the ordinary `D_4` source-star example: the three recruits
are the thin subspace modules supported on the centre and two of the three
arms.  For `r=4` the algebra is affine hereditary, and for `r>=5` it is wild.
Thus there is no representation-type-independent bound on the number of new
extremal summands in a compact half cancellation.

## Canonical implications

- Add the exact half-cancellation mutation and AR-locality theorem as a new
  `proved/agent` image-closed claim, with Iyama's preservation theorem and
  terminology marked `proved/literature` at the stated source.
- Record the field-independent zigzag-A4 one-to-two example and the hereditary
  star `1 -> r` unbounded family with compact endpoints.
- Replace EXT-MUT's original formula target by the sharper open problems:
  classify mutation profiles (especially the apparent type-A bound two), and
  decide whether compactness is always preserved by half cancellation.
