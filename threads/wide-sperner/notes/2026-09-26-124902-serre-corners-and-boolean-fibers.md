# Serre corners and Boolean fibers from tops and socles

Date: 2026-09-26T12:49:02+09:00
Agent: codex
Status: proved/agent; the commutative-square certificate has its separate finite rational verification scope

Let `A` be a representation-finite finite-dimensional algebra over a
field `k`, and label its simple right modules `S_1,...,S_n`. The results
apply in particular over the campaign field `C`. All categories below
are full and closed under isomorphisms.

Wides containing an ambient Serre subcategory form the wide lattice of
a corner algebra. The resulting Boolean partition uses every compatible
ambient simple: remove all ambient simples from a semibrick, and then
adjoin any of their compatible partners.
The polynomial of non-simple parts with fixed top-and-socle support is
palindromic. These facts give an unrestricted-family Hall criterion and
an explicit symmetric Boolean decomposition when each nonsimple brick
has only two distinct simple classes in its top and socle.

The general conjecture remains open. In particular, arbitrary upper
intervals are not covered by the corner theorem: a commutative-square
example below has upper-interval rank vector `(1,6,5,1)`.

## 1. The Serre upper-interval theorem

We may assume `A` basic. For `E subset {1,...,n}`, let `e` be the sum
of the primitive idempotents indexed by `E`, put `B=eAe`, and let

    T_E={X : Xe=0}=Filt{S_i : i not in E}.

The exact restriction functor and its two adjoints are

    Q:mod A -> mod B,             Q(X)=Xe,
    L(N)=N tensor_B eA,
    R(N)=Hom_B(Ae,N).

The actions in the last formula are the usual right `A`-actions induced
by left multiplication on `Ae`. We have `QL=QR=id`. Thus both adjoints
are fully faithful. In particular, `B` is representation-finite: `L`
embeds its indecomposable isomorphism classes among those of `A`.

**Theorem.** The assignments

    W |-> QW,                 V |-> Q^(-1)V              (1)

are inverse order isomorphisms

    [T_E,mod A] in wide(A)  ~=  wide(B).

They shift rank by `n-|E|`:

    rk W=n-|E|+rk(QW).                                   (2)

Here `QW` means the full subcategory of objects isomorphic to images.

We give the wide-subcategory argument, rather than assuming that an
exact functor sends every wide to a wide. First, if `W` contains `T_E`
and a morphism `f:X->Y` has kernel and cokernel in `T_E`, then

    X in W iff Y in W.                                  (3)

Indeed, factor `f` through its image and use wide closure under kernels,
cokernels and extensions. The unit `X->RQX` has kernel and cokernel
in `T_E`, since its image under `Q` is an isomorphism. Hence

    X in W iff RQX in W.                                (4)

For a morphism `g:QX->QY` with `X,Y in W`, apply `R`. Its source
and target are in `W` by (4); applying the exact functor `Q` to its
kernel and cokernel proves that `QW` is closed under kernels and
cokernels. For an extension

    0 -> QX -> N -> QY -> 0,

left exactness of `R` gives an injection `RQX->RN`. Its cokernel
`C` satisfies `QC=QY`. By (4), `C` belongs to `W`, so the extension
with terms `RQX,C` puts `RN` in `W`. Thus `N` belongs to `QW`.
This proves extension closure. Conversely, inverse image under `Q`
preserves kernels, cokernels and extensions. Equation (4) proves that
the two assignments in (1) are inverse.

Equivalently, `Q` realizes the Serre quotient `W/T_E` as `QW`.
The simples killed by this quotient are exactly the ambient simples
`S_i`, `i not in E`. All are simple in `W` as well. The other
simples give precisely the simples of the quotient, proving (2).

## 2. The semibrick link and the correct lifting functor

Write `Delta(A)` for the simplicial complex of semibricks. The link of
the face `{S_i:i not in E}` is naturally isomorphic to `Delta(B)`.
This assertion concerns semibrick inclusion, not wide inclusion after
removing these ambient simples.

Here are explicit objects for the correspondence. Define

    I(N)=image(L(N) -> R(N)),                            (5)

where the map is induced by `id_N` under the adjunctions. The functor
`I` is fully faithful, `QI=id`, and its image consists of the modules
`X` satisfying

    Hom(T_E,X)=0=Hom(X,T_E).                             (6)

For clarity, `L(N)` has no nonzero quotient in `T_E`, and `R(N)`
has no nonzero submodule in `T_E`, by adjunction. Their image has
both properties. Conversely, if (6) holds, the counit `LQX->X` is
surjective and the unit `X->RQX` is injective, because their respective
cokernel and kernel are in `T_E`. Their composite has image `X`, so
`X=I(QX)`. Any map of `B`-modules induces a compatible pair of maps
on `L` and `R`, hence a map of their images. A map between such images
which is zero under `Q` has image in `T_E`, and is zero by (6).
This proves full faithfulness.

Thus (5) gives a bijection between bricks of `B` and bricks of `A`
Hom-orthogonal in both directions to the deleted ambient simples.
It preserves all pairwise Hom spaces, so it gives the claimed link
isomorphism. It takes each retained ambient simple to the same ambient
simple. Membership in `T_E` is built from the deleted simples by
extensions, so testing (6) on those simples suffices.

The lift (5) need not preserve wide containment without adjoining
`T_E`. For example, take the linearly oriented hereditary `A_4` and
delete vertex 2. The interval brick on vertices `{1,3}` of the corner
lies in the Serre wide generated there by `S_1,S_3`. Its lift is the
interval module on `1,2,3`, which does not lie in
`Filt_A{S_1,S_3}`. Adding the deleted simple restores the isomorphism
(1). Thus link identification alone is not a transfer theorem for
endpoint matchings.

## 3. A larger Boolean partition

Let `C` be a semibrick containing no ambient simple modules. Define

    H(C)={i : S_i occurs in the top or socle of some B in C},
    h(C)=|H(C)|,             r(C)=|C|.

Only the set of simple isomorphism classes is counted; multiplicities
in a top or socle are irrelevant. For the empty semibrick both numbers
are zero.

The top-support and socle-support of `C` are disjoint. If a simple
occurs in the top of one member and the socle of another, the composite
through that simple is a nonzero Hom. For distinct members this
contradicts semibrick orthogonality. For the same nonsimple brick it
is a noninvertible nonzero endomorphism, again impossible.

An ambient `S_i` is Hom-orthogonal to `C` exactly when `i not in H(C)`.
Every wide therefore occurs in exactly one family

    B_C={Filt(C union {S_i:i in I}) : I subset [n] minus H(C)}.  (7)

The indexing set `I` is obtained by removing all ambient simples from
the simple-object semibrick of the wide. Distinct members of (7) obey
wide inclusion exactly when their index sets obey inclusion. One
direction is extension closure. In the other direction, an ambient
simple contained in a wide must be one of its simple objects. Hence
no additional comparabilities occur inside (7).

Thus (7) is an induced Boolean lattice of dimension `n-h(C)`, beginning
at rank `r(C)`. Its center is

    n/2+delta(C),             delta(C)=r(C)-h(C)/2.       (8)

These families coarsen the P1 partition. P1 only adjoins ambient simples
outside the entire support of `C`; (7) also permits those inside that
support but outside its top and socle. Fixing which of these additional
simples occur recovers the P1 subfamilies of a given (7).

For `F subset [n]` put

    c_F(t)=sum_(C with H(C)=F) t^r(C),

where `C` ranges over semibricks with no ambient simple. Counting the
link in Section 2 by (7) gives, for every `E subset [n]`,

    w_(e_E A e_E)(t)
       =sum_(F subset E) c_F(t)(1+t)^(|E|-|F|).         (9)

Here `w_B(t)` is the wide-rank polynomial of `B`.

**Theorem.** Each `c_F(t)` has nonnegative coefficients and is
palindromic about `|F|/2`:

    c_F(t)=t^|F| c_F(1/t).                              (10)

Nonnegativity follows from its definition. The corner algebra in (9)
is representation-finite with `|E|` simples, so its rank polynomial
is palindromic of degree `|E|` by claim 1. Induct on `|E|`, starting
with `c_empty=1`. The terms for proper `F` in (9) are palindromic
of degree `|E|` by induction. Subtracting them proves (10) for `E`.
Nonnegativity in (9) also shows that `deg c_E<=|E|`.

In particular, the numbers of non-simple parts of sizes `r` and
`|F|-r` with the same top-and-socle support `F` agree. This is a
counting theorem; it does not assert containment between the paired
Boolean families.

## 4. Hall consequences and a positive class theorem

Fix `0<=p<n/2` and `q=n-p`. For the family (7) write

    m=n-h(C),       j=p-r(C),       k=q-r(C).

Its rank-`p` and rank-`q` levels have sizes `C(m,j)` and `C(m,k)`;
a binomial coefficient is zero outside its ordinary range.

If `delta(C)>=0` and the first level is nonempty, then

    0<=j<k<=m,              j+k<=m.

Consequently `C(m,j)<=C(m,k)`. The Boolean containment graph between
these two levels is biregular: source degree `C(m-j,k-j)`, target
degree `C(k,j)`. Counting edges incident to an arbitrary source family
proves Hall's inequality for it. Different (7) are disjoint, so the
inequalities add.

**Family theorem.** Any rank-`p` family all of whose non-simple parts
satisfy `h(C)<=2r(C)` has at least as many containing rank-`q` wides.
There is no bound on the size of the family and no subquotient-closure
assumption. Dually, any rank-`q` family with `h(C)>=2r(C)` satisfies
the lower-neighborhood Hall inequality at rank `p`.

For the dual assertion, a nonempty target level and `h>=2r` imply
`0<=j<k<=m` and `j+k>=m`. Count edges in the reverse Boolean
bipartite graph, where the target level is now the smaller side.

A hypothetical deficient source family must therefore contain a member
with `h(C)>2r(C)`. In particular, some nonsimple brick in that member
has at least three distinct simple classes in its top and socle. A
deficient family on the target side must contain a member with
`h(C)<2r(C)`. These conditions supplement the size and closure
constraints from claims 42 and 44; they do not contradict one another.

The same argument gives an explicit matching lower bound for the full
rank pair. Put

    Phi_p=sum_C max(0,
        C(n-h(C),p-r(C))-C(n-h(C),n-p-r(C))).            (11)

There is a containment matching of size at least `w_p-Phi_p` using
only edges within (7). Indeed, each Boolean graph has maximum matching
equal to the smaller of its two level sizes. Since (7) coarsens P1,
this bound is at least as strong as the corresponding fiberwise P1
bound: `min(sum a_i,sum b_i)>=sum min(a_i,b_i)`.

**Positive class theorem.** Suppose every nonsimple brick `B` has at
most two distinct ambient simple classes occurring in its top or socle.
Then (7) is a symmetric Boolean decomposition of `wide(A)`. In
particular, `wide(A)` is strongly Sperner.

Under this hypothesis every `C` satisfies `h(C)<=2r(C)`. If a term
of `c_F` had `r>|F|/2`, symmetry (10) would force a term at
`|F|-r<|F|/2`, contradicting the same inequality for that term.
Hence every nonzero term has `r=|F|/2`. Equation (8) makes every
Boolean family symmetric about `n/2`, proving the assertion.
The hypothesis holds, for example, for every representation-finite
Nakayama algebra and every linearly oriented hereditary `A_n` algebra:
their nonsimple bricks have simple top and simple socle, necessarily
nonisomorphic by the brick property.

The general case has nonzero values in (11). The palindromicity in (10)
balances the numerical discrepancies for fixed `F`, but does not
supply the containments needed to move between different (7). Proving
that additional expansion remains the unresolved campaign step.

## 5. Why the Serre hypothesis cannot be omitted

Over any field take the commutative-square algebra

    1 --a--> 2 --c--> 4,
    1 --b--> 3 --d--> 4,           ac=bd.

All its indecomposables are thin, with the following supports and all
arrows inside a support acting as the identity:

    1, 2, 3, 4, 12, 13, 24, 34,
    U=123, D=234, P=1234.                               (12)

Here is completeness over every field. The module `P` is both the
projective at vertex 1 and the injective at vertex 4. If the common
composite `M_1->M_4` of a module is nonzero, choose a vector in `M_1`
and a linear functional on `M_4` with nonzero pairing under that
composite. The corresponding maps `P->M->P` have invertible composite,
so split off `P`. Repetition leaves a module on which both length-two
paths are zero. Choose complements to the incoming images at vertices
2 and 3. The remaining representation is a direct sum of a representation
of the outward fork `1->{2,3}` and one of the inward fork `{2,3}->4`.
The elementary rank decomposition of each two-arm fork gives exactly
the first ten modules in (12). This proves representation finiteness.
The connected thin representations in (12) have scalar endomorphisms.

The complete submodule list of `P` is

    0, 4, 24, 34, D, P.                                (13)

Indeed its spaces are one-dimensional and all arrow maps are identities,
so supports of submodules are exactly the upward-closed subsets of the
diamond. Enumerating chains in (13), requiring each successive quotient
to belong to a semibrick, gives the following simple-object semibricks
of all wides containing `P`:

| Global rank | Simple-object semibricks |
|---|---|
| 1 | `{P}` |
| 2 | `{1,D}`, `{2,P}`, `{3,P}`, `{4,U}`, `{12,34}`, `{13,24}` |
| 3 | `{1,2,34}`, `{1,3,24}`, `{2,3,P}`, `{2,4,13}`, `{3,4,12}` |
| 4 | `{1,2,3,4}` |

To check exhaustion directly, the factor sets of semibrick filtrations
of `P` are `{P}`, the four displayed rank-two sets without `P`, the
four rank-three sets without `P`, and the ambient-simple set. Each
factor set other than `{P}` is a maximal semibrick, by Hom inspection
of (12). The only bricks compatible with `P` are `2,3`, accounting
for the other three rows containing `P`. Hom inspection here involves
only equalities or vanishing of scalars along identity arrows, and is
valid in every characteristic.

Thus `[Filt(P),mod A]` has relative rank vector `(1,6,5,1)`.
It cannot be the wide lattice of a tau-tilting finite algebra, since
such lattices are rank-symmetric by claim 1. This refutes even that
abstract upper-interval model, beyond the previously excluded model
by a tau-perpendicular category of `A`. It does not refute
wide-Sperner: the interval is not asserted to be a wide lattice.

The [certificate manifest](../../../results/wide-sperner/serre_corner_boundary.md)
records exact QPA verification over `Q`: all 121 Hom dimensions,
the 14 comparable proper subquotients in (13), all 46 semibricks,
and the 13 members of this interval. The validity over `C` uses the
classification and calculation above, not a field-extension inference.

## 6. Inputs and canonical implications

The adjunctions for an idempotent and the elementary Serre quotient
description are proved in the form used above. Rank symmetry is
claim 1, with its exact-source audit of Aoki--Higashitani--Iyama--Kase--Mizuno,
[arXiv:2203.15213v4](https://arxiv.org/abs/2203.15213v4). The top/socle
partner characterization is the fact already recorded in claim 40;
Section 3 includes its direct argument. No finite computation is used
to establish Sections 1--4.

Record the corner theorem, the Boolean partition and palindromicity,
and the Hall and positive-class consequences as `proved/agent`.
Strengthen the upper-interval obstruction in claim 24. The general
Hall inequality and the full campaign remain open.
