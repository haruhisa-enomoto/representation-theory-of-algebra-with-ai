# Filtered Newton restrictions and an unavoidable gluing obstruction

Date: 2026-09-26T12:12:00+09:00
Agent: codex
Status: proved/agent; the separate rational QPA verification has the finite scope stated in Section 5

The Newton length filtration makes each toric restriction to a wide
subcategory a strict filtered surjection. Its associated graded map is
the expected projection on semibrick monomials. This does not extend to
simultaneous restrictions: intersections of restriction kernels need not
commute with associated grading. Moreover, no selection of defining
g-cones makes these restriction maps functorial on all wide inclusions.
Both failures occur on a representation-finite four-simple algebra over
`C`. Neither is a counterexample to wide-Sperner.

## 1. Restriction to one wide subcategory

Let `A` be tau-tilting finite over `C`, and use the Newton bases from
[claim 44's proof](2026-09-26-113717-newton-bases-and-subquotient-hall.md).
Write `H(A)` for the rational Chow ring of its g-fan toric variety.
For a wide `U`, write `z_U=product_(B in S(U)) z_B`. Put

    lambda(U)=sum_(B in S(U)) length_A(B),
    F_d H(A)=span_Q{z_U : lambda(U)<=d}.

This is a multiplicative filtration, compatible with Chow degree. Its
associated graded ring has basis the semibrick monomials and relations
given by squares and pairs of non-Hom-orthogonal bricks.

Fix a wide `W` and any g-cone `sigma` whose semistable category is `W`.
Jasso reduction identifies the star fan at `sigma` with the g-fan of an
algebra whose module category is `W`. Thus toric pullback gives

    r_sigma:H(A) -> H(W).

Here `H(W)` means this intrinsic g-fan Chow ring, with brick variables
labelled by objects of `W`. Give its Newton basis the same ambient
`A`-length weights, rather than composition length inside `W`.

**Proposition.** The map `r_sigma` is a strict filtered surjection. On
associated graded rings it sends a brick variable to itself when that
brick belongs to `W`, and to zero otherwise. In particular, in degree `p`,

    gr ker(r_sigma|H^p(A))
      = span{z_U : rk U=p and U is not contained in W}.       (1)

In (1) the notation `z_U` denotes its associated graded monomial. The
graded projection is independent of `sigma`, and these projections
compose under nested wide inclusions.

To prove the proposition, the Newton-face theorem and the restriction
formula for toric divisors give

    r_sigma(z_B)=z^W_(F_sigma B),
    F_sigma B=bar t_sigma(B)/t_sigma(B).                     (2)

The module on the right is an `A`-subquotient of `B` and belongs to `W`.
When `B` belongs to `W`, it is exactly `B`. Otherwise it is a proper
subquotient and has strictly smaller ambient length.

We need a length bound even when `F_sigma B` is not a brick. In any
reduction category, let `X` be an arbitrary module and expand its Newton
class in the brick Newton basis. The rank-one mixed-volume argument in
claim 44 applies to `X`: a nonzero pairing against a rank-one
perpendicular monomial implies that its simple brick is a subquotient
of `X`. All such bricks have ambient length at most `length_A(X)`.
The unitriangular pairing matrix and backward substitution then give
the same bound on every brick occurring in the expansion of `z_X`.

More generally, all the filtration arguments in claim 44 work with
any strictly positive additive weight on modules. Ambient `A`-length
restricted to `W` is such a weight: it is additive in short exact
sequences of `W` and positive on each nonzero object. Consequently
(2) preserves the filtration and has exactly the stated leading map.

Every semibrick in `W` is also a semibrick in `A`. Its Newton product
therefore lifts through (2) at the same weight. This proves surjectivity
and the stronger equality

    r_sigma(F_d H(A))=F_d H(W)

in every Chow degree. Strictness identifies the graded kernel with the
kernel of the graded map. Finally, a wide `U` is contained in `W`
exactly when all members of `S(U)` belong to `W`, proving (1).

These arguments also hold over a field over which every brick of `A`
has scalar endomorphisms. This extension is not needed for the campaign
over `C`.

## 2. A stronger simultaneous statement would imply Hall

Let `n=#simples(A)`, take `0<=p<n/2`, and put `q=n-p`. For each
rank-`q` wide `V`, use the canonical cone with rays `G(V)` and denote
its restriction by `r_V`. For a family `Y` of rank-`q` wides put

    K_Y=intersection_(V in Y) ker(r_V|H^p(A)),
    N(Y)={U : rk U=p and U is contained in some V in Y}.

If one had

    gr K_Y=intersection_(V in Y) gr ker(r_V|H^p(A)),          (3)

then (1) would give `dim K_Y=w_p-|N(Y)|`. The right side of (3)
is the coordinate span of the monomials outside `N(Y)`.

On the other hand, let `m_V` be the orbit-closure class of this cone,
of degree `p`, and let `ell` be an ample class. The projection formula
shows that `f m_V=0` for `f in K_Y`. Therefore `K_Y` is orthogonal
to `span{m_V:V in Y}` under the nondegenerate hard-Lefschetz pairing

    (f,g) |-> integral(f g ell^(n-2p)).

The classes `m_V` are independent by claim 44. It follows that

    dim K_Y <= w_p-|Y|.

Combined with (3), this gives `|N(Y)|>=|Y|`. Thus (3) for all such
families would prove endpoint Hall and hence the campaign conjecture.
The next section refutes (3), already for two coatoms and `p=1`.

## 3. The outfork and its two forced restrictions

Work over any field `k` with right modules over

    A=kQ/(ab,ac),       Q: 1 --a--> 2 --b--> 3,
                                    2 --c--> 4.

Paths are written in traversal order. To distinguish an arrow from a
module, the symbols `a,b,c` below refer to modules only when used as
object labels. The eight indecomposables are the following thin modules;
every arrow between two nonzero spaces has matrix `[1]`.

| Label | Dimension vector | Nonzero arrows |
|---|---|---|
| `1` | `(1,0,0,0)` | none |
| `2` | `(0,1,0,0)` | none |
| `3` | `(0,0,1,0)` | none |
| `4` | `(0,0,0,1)` | none |
| `a` | `(1,1,0,0)` | `a` |
| `b` | `(0,1,1,0)` | `b` |
| `c` | `(0,1,0,1)` | `c` |
| `f` | `(0,1,1,1)` | `b,c` |

Here is a classification argument over the stated arbitrary field.
In a representation write `K=ker b intersect ker c` inside the space
at vertex 2. The relations place `im a` in `K`. Split `ker a` at
vertex 1, then split `im a` inside `K`. These pieces yield copies of
`1`, `a`, and `2`. On a complement `C` to `K`, the pair `(b,c)`
is jointly injective. Its two kernels intersect trivially, so split

    C=ker(b|C) direct-sum ker(c|C) direct-sum D.

The images of `D` under `b` and `c` are injective and disjoint from
the corresponding images of the other summands. Choosing compatible
bases gives copies of `c`, `b`, and `f`. The remaining spaces at
vertices 3 and 4 give copies of `3` and `4`. Each listed module has
endomorphism ring `k`, so this proves completeness and representation
finiteness over every field, including `C`.

The two almost split sequences ending in `1` and `b` are

    0 -> 2 -> a -> 1 -> 0,
    0 -> 4 -> f -> b -> 0.                                (4)

One checks their right almost split property on the displayed complete
list: every nonisomorphism from an indecomposable to `1` factors through
`a -> 1`; every such map to `b` factors through `f -> b`.
The maps are right minimal, so `tau(1)=2` and `tau(b)=4`.
Both `1` and `b` are tau-rigid, by the same Hom calculation.

Put

    V=J(1)=add{a,3,4},
    W=J(b)=add{1,3,c,f}.                                 (5)

For the first equality, `Hom(1,X)` excludes `1`, and
`Hom(X,2)` excludes `2,b,c,f`. For the second,
`Hom(b,X)` excludes `2,a,b`, and `Hom(X,4)` excludes `4`.
All remaining Hom spaces in these tests vanish. This verifies (5)
without a numerical rank inference.

The category `V` is semisimple of rank 3. The simples of `W` are
`1,3,c`, with the remaining indecomposable in the sequence

    0 -> 3 -> f -> c -> 0.

Thus `W` also has rank 3. Their intersection is `add(3)`.

Both categories have a unique defining g-cone. Indeed, a cone defining
a rank-3 wide has dimension 1. Each positive module ray is gen-minimal,
and claim 42's bijection makes its perpendicular category determine it
uniquely. A negative projective ray gives a Serre subcategory. Neither
category in (5) is Serre: `V` contains `a` without `1,2`, and `W`
contains `c` without `2,4`. Therefore their only defining rays are
`g(1)` and `g(b)`, respectively. There is no alternative cone choice
at these two outer restrictions.

The semistable reductions are

| Input | `1` | `2` | `3` | `4` | `a` | `b` | `c` | `f` |
|---|---|---|---|---|---|---|---|---|
| `F_V` | `0` | `0` | `3` | `4` | `a` | `3` | `4` | `3 direct-sum 4` |
| `F_W` | `1` | `0` | `3` | `0` | `1` | `0` | `c` | `f` |

For the first row, the largest submodule in `^perp(2)` is the
whole module for `1,3,4,a`, zero for `2`, and the radical for
`b,c,f`; quotienting by the trace of `1` then removes `1`.
For the second row, the largest submodule in `^perp(4)` is the
whole module except at `4`, where it is zero. Quotient by the trace
of `b` kills `2,b`, replaces `a` by `1`, and fixes `1,3,c,f`.
This proves the table over any field.

## 4. Failure of simultaneous strictness and of functoriality

Use source Newton basis `(z_1,z_2,z_3,z_4,z_a,z_b,z_c,z_f)`.
The target degree-one bases are `(z_a,z_3,z_4)` for `V` and
`(z_1,z_3,z_c,z_f)` for `W`. The reduction table gives

    r_V = [0 0 0 0 1 0 0 0]
          [0 0 1 0 0 1 0 1]
          [0 0 0 1 0 0 1 1],

    r_W = [1 0 0 0 1 0 0 0]
          [0 0 1 0 0 0 0 0]
          [0 0 0 0 0 0 1 0]
          [0 0 0 0 0 0 0 1].                            (6)

The Newton polytope of `3 direct-sum 4` is the sum of their two
coordinate segments, which explains the last column of `r_V`.

Solving the seven equations in (6) gives

    ker r_V intersect ker r_W = Q z_2.

Indeed the last four equations force the coefficients of `z_c,z_f,z_3`
to vanish and those of `z_1,z_a` to be opposite. The first equation
then kills both of the latter, and the next two kill `z_b,z_4`.

By (1), on the other hand,

    gr ker r_V intersect gr ker r_W = span{z_2,z_b}.

Thus (3) fails. The combined map has rank 7, while its leading
variable projections have rank 6. Each map separately is strict;
their direct sum into `H^1(V) direct-sum H^1(W)` is not strict.

There is also an unavoidable failure of composition. We have

    r_V(z_b)=z_3,        r_W(z_b)=0.

Every further toric restriction from `V` to `add(3)` fixes `z_3`,
because this brick already belongs to the target. Every restriction
from `W` sends zero to zero. Therefore the two composites from `A`
to `add(3)` disagree on `z_b`, whatever defining cones are selected
for the inner restrictions. Together with uniqueness of the outer
cones, this excludes a functor on the wide-inclusion poset obtained
by choosing one of these toric restrictions for every inclusion.

This statement concerns ordinary star-fan pullbacks. It does not
exclude a different construction with additional data or corrections,
nor imply a Hall deficiency for this algebra.

## 5. Exact computation and sources

The [certificate manifest](../../../results/wide-sperner/newton_restriction_kernels.md)
records a QPA calculation over `Q`, checking the eight named modules,
their endomorphism spaces, the two Auslander--Reiten translates, both
perpendicular categories, and all sixteen entries of the reduction
table. It also verifies a rational inverse of a 7-by-7 minor of (6).
The verifier uses QPA rejects only after checking their membership in
the required perpendicular torsion class; a reject is not identified
with that torsion radical without this check.

This is a fresh exact rational calculation. The validity over `C`
comes from the classification and reductions proved above, not from
extending an `F_2` calculation or assuming invariance of a finite census.

The geometric inputs are those checked in claim 44's note. In particular,
Aoki--Higashitani--Iyama--Kase--Mizuno, *Fans and polytopes in tilting
theory I: Foundations*, [arXiv:2203.15213v4](https://arxiv.org/abs/2203.15213v4),
local source `arxiv-source.tex`, lines 1424--1451, identifies the
reduction category and its subquotient functor; lines 2138--2153 give
the integral star-fan identification; lines 3298--3347 give the Newton
face formula. Toric pullback as a translated face is Burgos
Gil--Philippon--Sombra, [arXiv:1105.5584v3](https://arxiv.org/abs/1105.5584v3),
local `toric_varieties.tex`, lines 1408--1430. The lattice and
intersection normalizations are unchanged from claim 44.

## Canonical implications

Record the strict filtered restriction theorem and its intrinsic
simultaneous obstruction. The main conjecture remains open. Its missing
Hall inequality cannot be deduced by assuming that individual strict
restrictions glue functorially or that their kernels satisfy (3).
The separate two-shadow operator remains an open route.
