# Projective-injective deletion and strong Sperner

Date: 2026-09-26T13:20:06+09:00
Agent: codex
Status: proved/agent

Let `A` be a basic representation-finite finite-dimensional algebra over
any field `k`, with `n` simple modules. All modules are right modules.
Deleting a nonsimple indecomposable projective-injective module gives
an induction step for wide-Sperner. The step preserves symmetric Boolean
and symmetric chain decompositions as well, when they are available.

The partition below is by the **simple objects of a wide subcategory**.
It is not a partition according to whether that subcategory contains the
deleted module as an object. This distinction is necessary even in the
commutative-square application.

The general conjecture remains open. The theorem reduces a minimal
counterexample to an algebra with no projective-injective modules; it
does not establish the conjecture on that remaining class.

## 1. Quotient algebras give induced wide subposets

Let `I` be any ideal of `A` and put `B=A/I`. Inflation identifies
`B`-modules with the `A`-modules annihilated by `I`, preserving Hom
spaces. In particular it identifies bricks and semibricks in this
subcategory.

For a wide `V` of `B`, define

    L_I(V)=Filt_A S(V),

where `S(V)` denotes its simple-object semibrick. This is an injective,
rank-preserving order map onto an induced subposet of `wide(A)`.
Its image consists exactly of the wides all of whose simple objects
are annihilated by `I`.

Indeed, if a `B`-module has a filtration as an `A`-module, every term
and every factor is also annihilated by `I`. Thus, for a semibrick `T`
of `B`,

    Filt_A(T) intersect mod B = Filt_B(T).               (1)

For two such semibricks `S,T`, containment of their extension closures
can be tested on the members of `S`. Equation (1) proves that this
containment is the same over `A` and `B`. The semibrick/wide
correspondence proves the image description and rank preservation.

In particular, if `I` annihilates every brick of `A`, then `L_I` is
an order isomorphism onto the whole wide lattice. No assertion that
inflation sends extension-closed categories to extension-closed
categories is needed; `L_I` explicitly takes the ambient extension
closure.

## 2. The module deletion lemma

Let `P=e_i A` be nonsimple, indecomposable and injective, and write

    soc P = S_j,       I=soc(e_i A) subset A.

Here the equality with `S_j` is up to isomorphism. Its copy inside
`A` defines `I`. The socle is simple and essential because `P` is
indecomposable injective.

**Lemma.** `I` is a nonzero two-sided ideal contained in `rad A`.
An indecomposable `A`-module is not annihilated by `I` if and only if
it is isomorphic to `P`. Consequently

    ind(A/I) = ind(A) minus {P}.                        (2)

To check the ideal assertion, consider left multiplication from
`e_i A` to any `e_l A`. A map nonzero on `soc P` is injective,
since this socle is essential. It splits because `P` is injective.
For `l!=i`, this is impossible: the two indecomposable projectives
are nonisomorphic. For `l=i`, an endomorphism preserves the socle.
These observations give `A I subset I`; right stability is the
definition of a socle submodule. Nonsimplicity gives `I subset rad A`.
The same argument shows that every radical endomorphism of `P` kills
its socle, and hence `(rad A)I=0` as well.

Now suppose `M I!=0`. Choose `m in M e_i` and `s in I` with
`ms!=0`. The map

    P -> M,       e_i a |-> ma

is nonzero on the simple socle, hence injective, and splits by
injectivity of `P`. Thus `P` is a summand of `M`. Conversely,
`P I!=0` because `e_i s=s`. This proves (2). In particular, `A/I`
is representation-finite, has the same `n` simple modules, and has
strictly smaller dimension than `A`.

This elementary argument is the projective-injective rejection
mechanism in the precise form used here. It does not assume that
`P` is a brick or that `k` is algebraically closed.

## 3. The two cases for the wide poset

Put `B=A/I` as in Section 2.

**Nonbrick case.** If `P` is not a brick, every brick is annihilated
by `I`, by (2). Section 1 therefore gives a rank-preserving order
isomorphism

    wide(B) ~= wide(A).                                 (3)

**Brick case.** Suppose `P` is a brick. Its top `S_i` and socle
`S_j` are distinct. If they were isomorphic, composing the quotient
to the top with the inclusion of the socle would give a nonzero,
noninvertible endomorphism of the nonsimple brick `P`.
Define the algebra with those two vertices removed by

    C=A/A(e_i+e_j)A.                                    (4)

It has `n-2` simple modules and is representation-finite; if no
vertices remain, its wide poset is the single rank-zero element. Since
`P=e_i A` is also the injective envelope of `S_j`,

    Hom_A(P,X)=0 iff X e_i=0,
    Hom_A(X,P)=0 iff X e_j=0.                           (5)

For the second equivalence one can use
`P ~= D(Ae_j)` and `Hom_A(X,D(Ae_j)) ~= D(Xe_j)`.
Consequently the bricks compatible with `P` are exactly the bricks
of `C`.

Every semibrick not containing `P` is a semibrick of `B`, by (2).
Every semibrick containing `P` has the unique form

    {P} union T,       T a semibrick of C.               (6)

Moreover, projectivity and injectivity of `P` kill all cross
extensions in (6), as well as self-extensions of `P`. Thus

    Filt_A({P} union T) = add P direct-sum Filt_C(T).     (7)

The category `mod C` is a Serre subcategory of `mod A`, so its
extension closure in (7) is the same in either category. Hom
vanishing in (5) and splitting of these extensions also verify
directly that the right-hand side of (7) is wide.

Equations (1), (6) and (7) partition `wide(A)` into two disjoint
induced subposets:

    L_I(wide(B)),                  with rank unchanged;
    {add P direct-sum V : V in wide(C)},  with rank increased by 1.
                                                               (8)

There may be additional comparabilities between the two parts.
They are not needed for the transfer theorem. In particular, the
first part can contain wides which contain `P` as an object but do
not have `P` as a simple object.

For the rank polynomials, (8) gives

    w_A(t)=w_B(t)+t w_C(t).                             (9)

Both summands are symmetric about global rank `n/2`: the second
has local degree `n-2` and is shifted by one.

## 4. Strong-Sperner and decomposition transfer

**Theorem.** In the nonbrick case, wide-Sperner is unchanged by
`A -> B`. In the brick case, if `wide(B)` and `wide(C)` are
strongly Sperner, then `wide(A)` is strongly Sperner. The same
implication holds separately for symmetric chain decompositions
and symmetric Boolean decompositions.

Here is a direct proof of the strong-Sperner assertion; it does not
require either smaller poset to have a chain decomposition. For a
positive integer `r`, let `X` be a family in `wide(A)` containing
no chain of `r+1` members. Intersect `X` with the two parts of (8).
Both intersections have the same chain restriction. Their sizes
are bounded by the sums of the `r` largest rank sizes of their
respective smaller posets.

The rank sequences of `wide(B)` and `wide(C)` are symmetric and
unimodal by claim 1. After the shift in (8), both have center `n/2`.
Pad the second sequence by zero at global ranks 0 and `n`, and
pad outside the rank range when `r>n+1`. The same choice of the
`r` central ranks attains the largest-rank sum in both sequences.
Adding the two bounds and using (9) gives exactly the sum of the
`r` largest ranks of `wide(A)`. Those central ranks themselves
give an `r`-family, so the bound is attained.

For symmetric chain or Boolean decompositions, take the union of
the decompositions of the two parts. Their rank centers agree,
and (8) preserves their induced orders. Chains which are saturated
in either part have adjacent global ranks and remain saturated in
`wide(A)`. Additional comparabilities across parts do not affect
the decomposition as a partition into subposets.

The quotient and the vertex deletion both have smaller dimension.
Thus, if a counterexample exists over a fixed field, one of least
dimension cannot have a nonsimple projective-injective module.

## 5. Simple projective-injectives and the minimal case

A simple projective-injective is an isolated division-algebra
factor. Indeed simplicity of `e_i A` gives `e_i rad A=0`, and
simplicity of the isomorphic injective `D(Ae_i)` gives
`(rad A)e_i=0`. Basicness then makes both off-diagonal bimodules
at `e_i` zero, and `e_i A e_i` is a division algebra. Its wide
poset is a two-element chain.

For completeness, strong Sperner is preserved by direct products
of the wide posets under consideration. Here this can be deduced
from the established linkage criterion, without assuming a new
categorical product assertion. A rank-symmetric strongly Sperner
wide poset has the symmetric vertex-disjoint saturated linkages
of claim 34. Put an independent variable on every cover edge.
For each opposite-rank map, the determinant of the corresponding
power of the raising matrix is a nonzero polynomial: the usual
sign-reversing tail swap cancels intersecting path families, and
a vertex-disjoint family gives an edge monomial with a unique
path decomposition. The product of these finitely many determinant
polynomials is nonzero. Specialize the edge variables to positive
rationals outside its zero set. This gives a cover-supported
strong-Lefschetz raising map.

For two such maps `L,L'`, their sum on the tensor product is
`L tensor 1+1 tensor L'`. The symmetric-string argument in
[claim 43's proof](2026-09-26-103230-two-shadow-raising-operator.md),
Section 2, proves that it is strong Lefschetz. It is supported on
covers of the product, so its opposite-rank determinants give
endpoint matchings and hence strong Sperner. The categorical
identity `wide(A_1 x A_2)=wide(A_1) x wide(A_2)` is proved there
as well. This argument concerns an auxiliary raising map; it does
not prove the specified operator of claim 43 strong Lefschetz.

It follows that a dimension-minimal basic counterexample is
connected and has **no projective-injective modules**. This is
an induction reduction, not a resolution: such algebras exist.
For example, the hereditary outward `D_4` quiver has none.
Its central projective has a three-simple socle, the leaf
projectives are not injective, and the remaining injectives are
not projective. Thus projective-injective deletion does not
eliminate the general branching case.

## 6. Application to the commutative square over every field

Consider

    1 --a--> 2 --c--> 4,
    1 --b--> 3 --d--> 4,            ac=bd.

The [all-field classification](2026-09-26-124902-serre-corners-and-boolean-fibers.md),
Section 5, gives its eleven indecomposables, all bricks:

    1,2,3,4,12,13,24,34,123,234,1234.

The thin module `P=1234` is projective-injective, with top `S_1`
and socle `S_4`. Its socle ideal is the line spanned by `ac=bd`.
Thus the quotient `B` has both length-two paths zero. By (2) it
has exactly the first ten indecomposables in the list. They are
still bricks. The side algebra `C` in (4) is the semisimple
algebra on vertices 2 and 3.

Claim 42 proves strong Sperner for any four-simple representation-
finite algebra with at most ten bricks: its sole nontrivial
opposite-rank pair satisfies `w_1<=2H(4,1)=10`. It therefore
applies to `B`. The two-simple semisimple algebra `C` has a Boolean
wide poset. The transfer theorem proves that `wide(A)` is strongly
Sperner over **every field**, including the campaign field `C`.

The rank polynomials provide a check on the partition:

    w_B(t)=1+10t+20t^2+10t^3+t^4,
    t w_C(t)=t+2t^2+t^3,
    w_A(t)=1+11t+22t^2+11t^3+t^4.

The four members of the second part of (8) have simple sets
`{P}`, `{P,S_2}`, `{P,S_3}`, `{P,S_2,S_3}`. The larger upper
interval above `Filt(P)` also has members in the first part of
(8); its asymmetric rank vector from claim 24 is fully compatible
with this partition and the strong-Sperner conclusion.

No new computation is needed for this application. Its completeness
and field scope use the cited analytic classification, and the
transfer proof is independent of the finite certificates.

## 7. Canonical implications

Record the projective-injective deletion theorem and its induction
consequence as `proved/agent`. It gives a valid transfer for these
specific ideals; the failed arbitrary ideal-layer transfer of
claim 22 remains false. The commutative square is now covered by
an all-field strong-Sperner proof.

The campaign target, claim 31, remains open. A proof for the
remaining representation-finite algebras without projective-
injectives, or another mechanism which covers them, is still
required. None of the excluded Exchange-Rule or archived
three-simple routes is used here.
