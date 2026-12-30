# Two-brick quotients reduce to one overlap comparison

Date: 2026-09-26T16:56:32+09:00
Agent: codex
Status: proved/agent

Let `A` be a representation-finite finite-dimensional algebra over `C`,
let `I subset rad A`, and suppose exactly two bricks are not annihilated
by `I`. Write `n=#simples A` and

    St(S)={W in wide(A) : S is simple in W}.

If both affected bricks have greatest stars, claim 46 already transfers
strong Sperner from smaller algebras. This note describes the remaining
case. It proves a centered rank-polynomial identity and an exact bound
on the remaining cut obstruction. It does not prove a strong-Sperner
transfer for that case.

Choose an affected brick `S` whose star has no greatest member, and
denote the other affected brick by `T`. Up to passing to the opposite
algebra, there is a unique Hom-orthogonal brick `X` admitting a nonsplit
extension with `S`, and the extension has the form

    0 -> X -> T -> S -> 0.                            (1)

Its extension space is one-dimensional. There are precisely two new
coatoms `H_+,H_-`. Both have `S` simple; exactly `H_+` contains `T`.
Their intersection has rank `n-2`.

There are representation-finite wide module categories `B,E` of rank
`n-2` and `D,F` of rank `n-3`, over `C`, with

    H_- = Filt(S) direct-sum E,
    H_+ intersect H_- = Filt(S) direct-sum F,
    greatest St(T) = Filt(T) direct-sum D.             (2)

The `S`-stars inside `H_+`, inside `H_-`, and inside their intersection
are induced copies of `wide(B)`, `wide(E)`, and `wide(F)`, respectively,
with rank shift one. Moreover

    w_D(t)=w_F(t),
    w_A(t)=w_(A/I)(t)+t w_B(t)+t w_E(t).              (3)

The two summands on the right of the second identity have the correct
common rank center. They have not been realized as a disjoint induced
partition of the new wides. In particular, the equality `w_D=w_F`
does not assert that `D` and `F` are equal or equivalent categories.

## 1. The unique nonsplit extension

We use two facts from
[`2026-09-26-143045-maximal-brick-orthogonals.md`](2026-09-26-143045-maximal-brick-orthogonals.md),
Sections 1--2:

- the middle term of a nonsplit extension between distinct
  Hom-orthogonal bricks is a brick;
- if a fixed module has zero Ext in both directions with every brick
  in its two-sided Hom-orthogonal category, that category is wide,
  and the Ext vanishings hold for all its objects.

If all bricks Hom-orthogonal to `S` had both Ext groups with `S` zero,
the second fact would make its Hom-orthogonal category wide. Adjoining
`S` to its simple set would then give a greatest member of `St(S)`,
as in Section 5 of
[`2026-09-26-154431-quotient-transfer-from-greatest-simple-wides.md`](2026-09-26-154431-quotient-transfer-from-greatest-simple-wides.md).
Thus there is a Hom-orthogonal brick `X` and a nonsplit extension.
Its middle term is an affected brick longer than `S`, so it must be
`T`. Reverse the algebra if necessary to obtain (1). In particular,
`X` is distinct from `S,T` and is annihilated by `I`.

The exact Hom sequences of (1), using `End(S)=End(X)=C`, give

    Hom(T,S)=C,    Hom(X,T)=C,    Hom(S,T)=0.           (4)

For the last equality, the connecting map from `End(S)` sends the
identity to the nonzero extension class, so is injective. For the
first two, use `Hom(X,S)=0`.

Any other nonsplit extension involving `S` and a Hom-orthogonal brick
`Y` again has middle term `T`. If its quotient is `S`, the quotient
map is a nonzero scalar multiple of the one in (1), by (4), so its
kernel is isomorphic to `X`. An extension with submodule `S` would
give a nonzero map `S -> T`, which (4) excludes. Therefore

    Ext^1(S,Y)=Ext^1(Y,S)=0
    for every Hom-orthogonal brick Y != X,
    Ext^1(X,S)=0.                                     (5)

Every nonzero class in `Ext^1(S,X)` has middle term `T`. Both its
injection and quotient map are fixed up to nonzero scalars by (4).
Consequently all nonzero extension classes lie in the same line:

    dim_C Ext^1(S,X)=1.                               (6)

This is where the algebraically closed field is used. No
arbitrary-field dimension assertion is made here.

## 2. The two new coatoms both have S simple

The longer brick `T` is maximal among affected bricks. Claim 48 gives
the wide category

    D_T={M : Hom(T,M)=Hom(M,T)=0},

with both Ext groups with `T` zero, and the greatest star member

    H_T=Filt(T) direct-sum D_T.                        (7)

The module `S` does not belong to `H_T`: it is a brick different from
`T`, and it is not Hom-orthogonal to `T` by (4).

Claim 46 gives exactly two new coatoms and puts every new wide below
one of them. A coatom having `T` simple must equal `H_T`, since (7)
is proper. If `H_T` were a coatom, every member of `St(S)` would have
to lie in the other new coatom: it contains the object `S`, whereas
`H_T` does not. That other coatom has `S` simple, because it is new
and cannot have `T` simple. It would be a greatest member of `St(S)`,
a contradiction.

Thus `H_T` is not a coatom, and both new coatoms have `S` simple.
Every member of `St(S)` lies in one of them. In particular they are
exactly the two maximal members of that star.

## 3. Only one of the coatoms contains T

Put

    D_ST={M : Hom(S plus T,M)=Hom(M,S plus T)=0}.

For a brick `Z` in this category, both Ext groups with `T` vanish
by maximality of `T`. Both Ext groups with `S` vanish by (5): the
only possible exception is `X`, but `X -> T` is nonzero. Apply the
brick-filtration criterion with fixed module `S plus T`. It proves
that `D_ST` is wide and gives all four Ext vanishings on its objects.

The exact sequences of (1) now give

    D_ST = {M : M is Hom-orthogonal to both S and X}.   (8)

Orthogonality to `S,X` implies orthogonality to `T` by the Hom exact
sequences. Conversely, for `Z in D_ST`, `Hom(Z,X)=0` follows from
`X subset T`, and `Hom(X,Z)=0` follows from
`Hom(T,Z)=Ext^1(S,Z)=0`.

It follows that

    H_SX=Filt_A({S,X} union S(D_ST))                   (9)

is the greatest wide with both `S` and `X` simple. The displayed set
is a semibrick by (8). Every other simple of a wide with `S,X` simple
belongs to `D_ST`, proving its containment in (9).

Some new coatom contains `T`, by claim 46 applied to `Filt(T)`.
It also contains `S`, so closure under the kernel in (1) puts `X`
in this coatom. In fact `X` is simple there. Otherwise its relative
simple factors `Y` have smaller ambient length, are annihilated by
`I`, and are different from `S` and `X`. They are Hom-orthogonal to
`S`, because `S` is simple in the coatom. Equation (5) gives
`Ext^1(S,Y)=0` for all of them. Ext vanishing extends along their
filtration, contradicting (6).

The coatom is therefore contained in (9), and equals it because
(9) is proper. Thus it is unique. Denote it by `H_+`, and denote the
other new coatom by `H_-`. The latter does not contain `T` or `X`:
containing `S,X` would force it to contain the extension (1).
Every member of `St(T)`, including `H_T`, lies in `H_+`.

## 4. The common Hom-orthogonal category and its rank

For a brick `Z in D_T`, we have `Z in H_+`. Also `Z` is annihilated
by `I`, since it is neither of the affected bricks `S,T`.
Precomposition by the epimorphism `T -> S` gives
`Hom(S,Z)=0`. Any nonzero morphism `Z -> S` is an epimorphism in
`H_+`, because `S` is simple there. Its underlying map of `A`-modules
would then make the affected module `S` a quotient of an
`I`-annihilated module, which is impossible. Hence `Z in D_ST`.

The brick filtrations in the wide category `D_T` extend this
orthogonality to every object. The opposite inclusion is immediate,
so write

    D=D_T=D_ST.                                       (10)

Since `H_+=H_SX` has simple set `{S,X} union S(D)` and rank `n-1`,

    rk D=n-3,       rk H_T=n-2.                       (11)

In particular the present nongreatest-star case requires `n>=3`.
No Ext vanishing between `X` and `D` in both directions is claimed.

## 5. The intersection of the coatoms has rank n-2

Use the complete simplicial g-fans `Sigma_A` and `Sigma_(A/I)`, under
their common projective Grothendieck-space identification. Claim 46
and its source-checked proof give a refinement with exactly two new
rays. Each new ray defines a new coatom. These rays are positive
module rays: the negative projective rays are unchanged under a
radical quotient.

Every indecomposable tau-rigid module is gen-minimal. The globally
injective perpendicular encoding in claim 40 consequently shows
that distinct positive rays define distinct coatoms. Thus the two
new rays `rho_+,rho_-` define precisely `H_+,H_-`. Choose nonzero
generators `r_+,r_-` of them.

Both weights make `S` stable, since `S` is simple in their respective
semistable categories. Its stable-weight region is the convex set

    C_S={theta : theta(S)=0,
          theta(L)<0 for every nonzero proper submodule L of S}.

It does not contain zero, because `S` is not an ambient simple.
The segment from `r_+` to `r_-` is contained in `C_S`.

For any `theta in C_S`, let `sigma` be its fine g-cone. The quotient
semistable rank formula from claim 46 reads

    dim(coarse carrier of sigma)-dim sigma
        = number of affected simple objects of W_A(theta).   (12)

The right side is positive, because `S` is one such simple. A fine
cone of a simplicial refinement whose rays are all coarse rays is
itself a coarse cone. Hence `sigma` contains at least one of
`rho_+,rho_-`.

For each ray of a finite simplicial fan, its coefficient in the ray
expansion on each containing cone, extended by zero on the other
cones, is a continuous nonnegative piecewise-linear function. This
is well-defined on shared faces. Denote the functions for our two
rays by `a_+,a_-`. Along the segment their sum is strictly positive,
by the preceding paragraph. The continuous function

    a_+/(a_++a_-)

takes values one and zero at the two endpoints. It therefore takes
a value strictly between zero and one. The fine cone containing
that point has both new rays. Its two-ray face is a g-cone.

The perpendicular category of a face generated by two module rays
is the intersection of their perpendicular categories. Its rank is
`n-2` by tau reduction. Thus

    rk(H_+ intersect H_-)=n-2.                        (13)

This argument uses convexity of the stable-weight region, not a
general purity assertion for stars of short affected bricks.

The literature inputs here are the ones already checked in Section 7
of [`2026-09-26-134233-one-brick-quotient-transfer.md`](2026-09-26-134233-one-brick-quotient-transfer.md):
Aoki--Higashitani--Iyama--Kase--Mizuno,
*Fans and polytopes in tilting theory I: Foundations*,
[arXiv:2203.15213v4](https://arxiv.org/abs/2203.15213v4).
The local source's quotient-coarsening and semistable-reduction
statements were rechecked for this argument. The segment and
coefficient-function argument above is an agent proof.

## 6. The smaller module categories

In `H_-`, every simple other than `S` is an old brick different from
`X`. Equation (5) kills its Ext groups with `S` in both directions.
Hom and Ext vanishings extend along filtrations, giving

    H_-=Filt(S) direct-sum E,       rk E=n-2.           (14)

Here and below every wide under consideration is a representation-finite
finite-dimensional module category, by claim 40.

Realize `H_+` as the modules of a basic algebra `C`. Its simples are
`S,X` and those of `D`. Equations (5)--(6) say that `S` is a source
vertex of its Gabriel quiver: its only outgoing nonloop arrow is
the one to `X`, and it has no incoming nonloop arrows. Self-loops
at `S` are not excluded or used.

Delete the vertex of `S`, retaining the idempotent `e`. Since there
are no paths from a retained vertex into `S`, the corner `eCe` is
the vertex quotient `C/Ce_S C`. Denote its module category, realized
as the Serre subcategory of `H_+` with no `S` composition factors,
by `B`. It has rank `n-2`.

The Serre-corner theorem of claim 44 identifies the wides in `H_+`
with `S` simple with `wide(B)`, with rank shift one. In this source
case the intermediate extension is the ordinary inclusion of the
vertex quotient: a module with an `S` composition factor has a
nonzero quotient isomorphic to `S`, and so cannot be two-sided
Hom-orthogonal to `S`. Explicitly the star isomorphism is

    V |-> Filt_A({S} union S(V)),       V in wide(B).   (15)

The intersection `K=H_+ intersect H_-` contains `S`. Using the block
splitting (14) and closure under direct summands gives

    K=Filt(S) direct-sum F,       F=K intersect E.      (16)

Equation (13) shows `rk F=n-3`. Each simple brick of `F` is old:
it is not `S`, and `H_-` omits `T`. Its composition factors inside
`H_+` are old as well, because an `I`-annihilated module has only
`I`-annihilated subquotients. Thus it has no relative `S` factor.
Filtrations give `F subset B`, and in fact `F=B intersect E`.

We have obtained the star descriptions in (2), with their induced
orders. This reasoning only passes annihilation to subquotients;
it does not assume that extensions of annihilated modules are
annihilated.

## 7. Rank-polynomial cancellation

Every new wide has exactly one of `S,T` simple, because (4) prevents
their simultaneous membership in a semibrick. The `S`-star is the
union of the two stars in (15) and (14), and their intersection is
the star in (16). The `T`-star is (7). Inclusion-exclusion therefore
gives the actual new-layer rank polynomial

    w_A-w_(A/I)=t(w_B+w_E-w_F+w_D).                   (17)

The left side is symmetric about rank `n/2`. So is `t(w_B+w_E)`,
because `B,E` have rank `n-2`. Hence `t(w_D-w_F)` is symmetric about
`n/2`. It is also symmetric about `(n-1)/2`, because `D,F` have
rank `n-3`. A polynomial symmetric about these two different centers
must be zero: the two reciprocal identities imply `f(t)=t f(t)`.
This proves (3).

This cancellation is numerical. Neither an identification of
`D,F` nor a containment-preserving replacement of the overlapping
`S`-star by the `T`-star follows from it.

## 8. The exact cut comparison still needed

Let `1<=p<n/2`, put `q=n-p`, and let `U` and `V` be families of
rank-`p` and rank-`q` wides with no containment edge between them.
For their new members, count cut vertices in the four star families:

    c_+ : S-star inside H_+,
    c_- : S-star inside H_-,
    c_0 : S-star inside H_+ intersect H_-,
    c_T : T-star.

Each count includes both `U` and `V`. Suppose `wide(B)` and
`wide(E)` have perfect matchings between their symmetric ranks
`p-1,q-1`, as they do under the smaller-rank strong-Sperner
induction hypothesis. The induced star identifications imply

    c_+ <= w_(p-1)(B),       c_- <= w_(p-1)(E).

The new part of the cut has size `c_++c_--c_0+c_T`. Equation (3)
identifies the new rank size as

    d_p=w_p(A)-w_p(A/I)=w_(p-1)(B)+w_(p-1)(E).

Consequently

    |U_new|+|V_new|-d_p <= c_T-c_0.                   (18)

If `wide(A/I)` also has the symmetric-rank matching, claim 47 gives
the full-cut bound

    delta := |U|+|V|-w_p(A) <= c_T-c_0.               (19)

Thus a deficient cut must use more vertices from the `T`-star than
from the overlapping `S`-star. There is no proof here that this is
impossible. In particular, the equal rank counts of `D,F` do not
prove the opposite inequality on arbitrary cut families.

## Canonical implications

Record the classification and overlap reduction for the two-brick
case over `C`. It applies exactly to a configuration left outside
claim 46's greatest-star transfer. The new coatom intersection and
the rank-polynomial cancellation supply structure beyond the
outer-rank matching already proved in claim 47.

The precise remaining question is to control the difference in
(19), using actual containments. General two-brick strong-Sperner
transfer and the full campaign conjecture remain open. No new
durable computation or data output is needed for this analytic result.
