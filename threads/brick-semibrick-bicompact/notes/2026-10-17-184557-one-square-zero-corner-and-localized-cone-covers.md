# One square-zero corner and localized cone covers

Date: 2026-10-17T18:45:57+09:00
Agent: OpenAI coding assistant
Status: proved/agent with a finite symbolic computation certificate; not independently audited or owner-checked

## The class theorem

Let k be algebraically closed of arbitrary characteristic, let B,R be
finite-dimensional commutative local k-algebras, and let M be any
finite-dimensional R-B-bimodule. For

    Lambda=[[B,0],[M,R]],

if at least one of rad B, rad R has square zero, then

    Lambda E-finite  =>  Lambda brick-finite.               (T)

In particular finite-size semibrick uniqueness implies brick-finiteness
for this class. No bound on either corner dimension or on M is imposed.
The unrestricted finite-size conjecture and the other authorized targets
remain open.

Here E-finiteness means integral-point coverage by the actual two-term
silting fan. The new computation proves a finite actual cover, a stronger
property, for the remaining nonresonant normal forms. It does not use
numerical ray subdivision as a substitute for complexes.

## 1. What remained after the previous reductions

The [square-zero-old reduction](2026-10-17-153030-small-corners-and-four-square-zero-old-models.md)
reduces a least-dimensional counterexample to (T) to four coefficient
families, of dimensions 13,15,17,19. The smaller rows were settled in
[154920](2026-10-17-154920-six-source-types-and-the-thirteen-dimensional-models.md),
[160346](2026-10-17-160346-fifteen-dimensional-family-and-the-generation-cone.md),
[161712](2026-10-17-161712-exceptional-stable-pencil-and-small-square-zero-corners.md)
and [165720](2026-10-17-165720-seventeen-dimensional-models-and-integral-cone-covers.md).

In dimension 19, [174533](2026-10-17-174533-graded-cores-and-primitive-extension-covers.md)
settles the entire unit-G1 branch. In the other branch the models are

    C=k[x,y]/(x^2,xy^3,y^6),       B=k[y]/y^6,
    R=span(1,x,xy-y^3-u*y^4-v*y^5,xy^2-h*y^4-ell*y^5),     (1)

with h!=0 and arbitrary u,v,ell. The h=1 models have a uniform stable
pencil. The [excess-kernel pencil](2026-10-17-180910-excess-kernel-resonance-in-the-nineteen-dimensional-family.md)
settles the other resonances h^2-h+1=0, uniformly in u,v,ell: those models
are E-infinite and fail U.

Put Delta(h)=h^2-h+1. It therefore suffices to prove unconditional
brick-finiteness of (1) when h(h-1)Delta(h)!=0. The weights deg y=1,
deg x=2 give the flat isotrivial family

    (u,v,ell) -> (t*u,t^2*v,t*ell).

A finite presilting cover at its graded special fibre persists on an open
set, by the composition-rank argument in note 174533, Section 1. Every
nonzero fibre is isomorphic to the original model. Thus only u=v=ell=0
needs a finite cover. This implication does not claim that E-finiteness
passes to specialization.

## 2. Universal free bases, before specializing the parameter

Work first over Z[h]. Set

    C=Z[h][x,y]/(x^2,xy^3,y^6),
    B=span(1,y,...,y^5),
    w=xy-y^3,       z=xy^2-h*y^4,
    R=span(1,x,w,z).

The C-basis is 1,y,...,y^5,x,xy,xy^2. Replacing xy,xy^2 by w,z is a
triangular change with diagonal entries one. R has square-zero radical.
Thus the triangular algebra is free of rank 19 over Z[h].

For computation use right modules over the opposite algebra, row actions,
traversal-order paths, and cochain degrees -1,0. The projectives P,Q have
vertex ranks (6,9),(0,4). At the old vertex all pairwise products of x,w,z
vanish; at the source y^6=0. For a:s->r the cross relations are

    y a x=a w+y^3a,
    y a w=a z+(h-1)*y^4a,
    y a z=-h*y^5a.                                        (2)

The source basis of P is 1,y,...,y^5; its old basis is

    a,ya,y^2a,y^3a,y^4a,y^5a,ax,aw,az.                    (3)

Q has basis 1,x,w,z. These are universal free bases, not bases inferred
from generic ranks. Indeed (2) further gives

    y^2 a x=a z+h*y^4a,       y^3 a x=0,
    y^2 a w=-y^5a,           y^3 a w=0,       y^2 a z=0.

They span all paths, and their images in the explicit triangular model
are independent over Z[h]. No parameter or integer is divided out.

Consequently projective Hom has universal bases of ranks

    Hom(P,P):6,  Hom(Q,P):9,  Hom(P,Q):0,  Hom(Q,Q):4.

They are the path-image maps with the words just listed. All 142 basic
composition products have coordinate polynomials of degree at most one
in h: corner products are constant, while mixed products are exactly
multiplication in C, with the reductions above. This proved degree bound
is important. QPA computes the products over QQ at h=0 and h=1, and exact
linear interpolation reconstructs the universal tensors. This is not an
extrapolation of Hom dimensions from field samples. A third evaluation at
h=2 is only an encoding check.

QPA's internal projective basis need not be an integral basis: at h=2 its
change-of-basis determinant for P is -1/2. Coordinates are transported to
(3) before use. Integral freeness comes from the explicit model above,
not from QPA's internal lattice or the determinant of a sampled basis.

## 3. The localized row certificates

Use the ring

    S=Z[h,1/(h(h-1)Delta(h))].                              (4)

For two projective complexes C,D, the first shifted Hom is the cokernel of

    Hom(C^-1,D^-1) direct-sum Hom(C^0,D^0)
        -> Hom(C^-1,D^0),
    (alpha,beta) -> d_D alpha + beta d_C.                  (5)

The verifier assembles (5) on direct sums using QPA's universal basic Hom
bases and composition tensors. It computes no replacement module category.

The grading deg y=1, deg x=2, deg w=3, deg z=4, deg a=0 splits these
matrices into smaller integer-polynomial blocks. Internal shifts are
recorded for every projective summand; they organize the calculation but
are forgotten for the ordinary presilting assertion.

Row elimination is allowed to divide only by an element certified to be
plus or minus a product of h, h-1, Delta(h), with integral exponents.
Starting with Z[h]-entries, every row operation therefore takes place in S.
All unpivoted residual rows are checked to be zero. If the resulting rank
is the target rank, (5) is surjective over S and after every specialization
S->k. For a nonzero free cokernel, the unpivoted original coordinate
vectors give an S-basis. This also justifies base change for the extension
representatives used below.

Although the implementation stores fractions in QQ(h), it never inverts
a nonunit of S. In this run every pivot was one of

    +/-1, +/-h, +/-(h-1), +/-h(h-1), +/-Delta(h).

In particular no prime characteristic is omitted by an integer denominator.
The largest full target rank is 2835, but the largest graded target block
has rank 442.

## 4. Fixed complexes and the four gaps

Start with the fourteen-vector skeleton

    (1,0),(0,1),(-1,0),(0,-1),
    (1,-3),(1,-2),(2,-3),(3,-4),(4,-5),(5,-6),(1,-1),
    (4,-3),(3,-2),(2,-1).

A mixed vector (u,-v) uses a differential Q^v->P^u. The four coordinate
vectors use stalk complexes. For the mixed vectors choose:

- (1,-3): the row (a,ya,y^2a);
- (u,-u-1), 1<=u<=5: an identity block of arrow entries a, followed by
  the column ya,y^2a,...,y^u a;
- (v+1,-v), 1<=v<=3: an identity block of arrow entries a, followed by
  the row consisting of the first v of ax,aw,az;
- (1,-1): the arrow a.

All self-shifted Hom spaces vanish over S. All directed adjacent spaces
vanish except the following four forward groups. In the table, a map
(j,i,path) goes from source summand j to target summand i; summands are
numbered from one. The displayed generators are a free S-basis.

| From | To | Rank | Representatives |
|---|---|---:|---|
| (1,-2) | (2,-3) | 2 | (2,2,y^3a), (2,2,y^4a) |
| (2,-3) | (3,-4) | 2 | (3,3,y^4a), (3,2,y^4a) |
| (3,-4) | (4,-5) | 1 | (4,4,y^5a) |
| (3,-2) | (2,-1) | 1 | (2,2,az) |

Each reverse group is zero. The rank-one cases give ordinary extension
complexes of vectors (7,-9) and (5,-3).

For either rank-two pair C,D, use its ordered basis f1,f2. Form the
universal extension U and coextension V:

    D -> U -> C^2 -> D[1],       D^2 -> V -> C -> D^2[1],

with off-diagonal differentials (f1,f2) and its column version respectively.
The internal degrees of f1,f2 are 1,2. Shift the two C copies by 1,2 for U,
and the two D copies by -1,-2 for V, so all differentials are homogeneous.
The vectors are

    g(U)=2g(C)+g(D),       g(V)=g(C)+2g(D).

For the first pair these are (4,-7),(5,-8); for the second they are
(7,-10),(8,-11). The universal constructions are presilting and compatible
with their outer endpoints: the identities on the two copies surject onto
the rank-two shifted Hom in the triangle's long exact sequences.

In each case Hom(U,V[1]) is free of rank three. Choose the degree -3
representative

    first pair:  (4,5,y^3a),
    second pair: (10,8,y^2a).

Its extension E, with block differential [[d_U,0],[f,d_V]], has vector
3(g(C)+g(D)). Shift U internally by -3 when writing this block complex.
The representatives, summand order, all coefficients and internal shifts
are fixed explicitly in the verifier; there is no search or retry.

For completeness the final certificate checks every self and both directed
adjacent shifted Hom maps for the completed cover, including those for U,V,E.
Thus no uncomputed cyclicity assertion about their endomorphism actions is
needed for the result.

## 5. Actual coverage and the all-coefficient conclusion

The twenty-two primitive ray directions are the four coordinate rays and

    (1,-3),(1,-2),(4,-7),(3,-5),(5,-8),(2,-3),
    (7,-10),(5,-7),(8,-11),(3,-4),(7,-9),(4,-5),(5,-6),
    (1,-1),(4,-3),(3,-2),(5,-3),(2,-1).

The complexes on directions (3,-5) and (5,-7) have actual g-vectors
(9,-15) and (15,-21). Dividing by three here only names their directions;
it does not replace them by hypothetical primitive complexes. Every
adjacent pair is an actual presilting sum, by the 66 zero-cokernel checks.
The directions are cyclically ordered, have consecutive primitive
determinants one, and cover the plane.

Each adjacent presilting sum has a two-term silting completion. Its displayed
sector lies in that actual silting cone. The finite collection covers the
plane, so the fan intersection property excludes any additional maximal
cone not already in the collection. Hence there are finitely many basic
two-term silting complexes, and the algebra is brick-finite.

This proves unconditional brick-finiteness of the graded model for every
h(h-1)Delta(h)!=0 and every characteristic. Section 1 transfers it to all
higher coefficients u,v,ell. The h=1 and Delta(h)=0 models are E-infinite
by the two existing uniform pencils. Thus the entire dimension-19 row is
excluded from a least-dimensional E-finite brick-infinite counterexample.

All four necessary square-zero-old rows are now closed, while the faithful
square-zero-source branch was already closed. The minimal-counterexample
reduction therefore proves (T). In rank two U implies E-finiteness: by the
standing fixed-weight stable-family equivalence, E-infinitude would give
distinct stable bricks forming a nonordinary two-element semibrick. Thus
(T) supplies the stated finite-size uniqueness corollary.

## Evidence and remaining frontier

The [computation manifest](../../../results/brick-semibrick-bicompact/nineteen-localized-cover.md)
records the regeneration command and exact scope. The tracked verifier is
`experiments/brick-semibrick-bicompact/verify_nineteen_localized_cover.py`;
the output is `data/brick-semibrick-bicompact/nineteen-localized-cover.json`.
It checks 76 distinct composition presentations: the 66 final cover maps
and ten additional construction maps. QPA also checks every entry of two
assembled matrices at h=2, of target ranks 36 and 315.

The stable-spectrum bridge, faithful-branch reduction and normal forms keep
their inherited proved/agent provenance. Symbolic and software checks here
are not independent proof audits.

The current class theorem no longer has a corner-dimension restriction.
The next commutative-corner obstruction must involve two corners whose
radicals both have nonzero square, with at least one not truncated-polynomial;
two truncated-polynomial corners were already settled. General
noncommutative corners, nontriangular algebras and higher-rank semibrick
replacement remain open. No unrestricted named conjecture has been resolved.
