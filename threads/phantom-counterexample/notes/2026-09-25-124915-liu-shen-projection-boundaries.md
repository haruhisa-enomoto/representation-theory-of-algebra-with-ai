# Explicit objects and realization obstructions in the Liu--Shen phantom

Date: 2026-09-25T12:49:15+09:00
Agent: codex /root
Status: `proved/agent`, using the exact rational module calculations in the
linked certificate. Those finite calculations are `verified-computationally`
over Q; scalar extension gives the stated characteristic-zero scope. The
paper's pairwise non-Morita-equivalence theorem is not audited here.

The named-conjecture targets remain open. This note establishes an elementary
nonvanishing witness for the new phantoms, excludes all homogeneous single
cones of their ungraded projected projective generator from the Boundedness
construction, and excludes the first small deformation candidates from the
Extension construction. It makes no claim about all objects of a phantom.

## Algebra, notation, and target

Let k have characteristic zero. Use the 25-dimensional algebra A of
Liu--Shen, *Phantom categories on 3-vertex directed DG quivers*,
[arXiv:2609.27191v1](https://arxiv.org/abs/2609.27191v1), with quiver

    1 --a_1,...,a_4--> 2 --b_1,...,b_5--> 3

and their seven quadratic relations. The exact presentation and the matrices
of their exceptional modules E, F, G are embedded in the verifier below.
Modules in the mathematics are paper-left column representations. The
verifier transposes the matrices and uses traversal-order paths to encode
these as QPA right representations. In particular the paper's b_j a_i
becomes the binding's a_i*b_j.

Write P_i=Ae_i, S_i for the vertex simples, and

    P = <E,F,G>^perp in D^b(A-mod),
    pi : D^b(A-mod) -> P

for the left projection. The simple projective dimensions are 2,1,0.
The modules E,F,G have dimension vectors (3,2,1), (1,1,1), (1,2,4).
Their self-Ext is k in degree zero, their backward Ext vanishes, and

    Ext^2(E,F)=k^5,  Ext^2(E,G)=k^31,  Ext^2(F,G)=k^7

are their only forward Ext groups. Thus E+F[2]+G[4] is a three-summand
presilting object with right orthogonal P. Over an algebraically closed
characteristic-zero field, finding a nonzero presilting object in P
would give an oversized presilting object and hence a counterexample
to Enomoto's Boundedness Conjecture by the
[rank-defect transfer](../../boundedness-counterexample/notes/2026-08-24-124452-oversized-presilting-transfer.md).

The primary conjecture is Enomoto, arXiv:2301.13498v2, source lines
999--1001: a self-orthogonal module has at most as many nonisomorphic
indecomposable summands as the algebra has simples. The September 25
forward-citation query completed both Semantic Scholar and OpenAlex and
returned seven deduplicated records; Chang--Tang's already recorded
full-rank completion counterexample was the relevant recent item. This
does not certify exhaustive scholarly coverage or settle Boundedness.
The parked old Boundedness campaign is background; the present investigation
is the owner's renewed allocation inside the phantom thread.

## Projection calculation

The exceptional projection has a finite bar filtration. To compute
RHom(pi X,pi Y), use the adjunction RHom(X,pi Y). Besides RHom(X,Y), its
associated graded has a term for each increasing chain i_0<...<i_r in
(E,F,G):

    RHom(X,E_i0) tensor RHom(E_i0,E_i1) tensor ...
        tensor RHom(E_ir,Y)[r+1].                         (1)

The bracket is cohomological shift: a class whose unshifted degree is q
lies in degree q-r-1. This is the usual finite exceptional-projection
filtration, obtained by composing L_E L_F L_G. It uses neither formality
nor a vanishing assumption on higher multiplications.

For X=Y=S_i the two endpoint degrees sum to two, independently of the
exceptional vertex. The chain with r internal arrows is therefore in
bidegree (-(r+1),2r+2), total degree r+1. No differential connects the
three occupied positions or the degree-zero ambient term. The same is
true for X=Y=P_i. The exact profiles, in degrees 0,1,2,3, are

| X | dim Hom(pi X,pi X[n]), n=0,1,2,3 |
|---|---|
| S_1 | 1, 31, 100, 70 |
| S_2 | 1, 78, 287, 210 |
| S_3=P_3 | 1, 19, 53, 35 |
| P_1 | 1, 391, 1020, 630 |
| P_2 | 1, 118, 327, 210 |

All other degrees vanish. For example, if a_i=dim Hom^*(X,E_i) and
b_i=dim Hom^*(E_i,X), the positive dimensions are

    sum_i a_i b_i,
    5 a_E b_F + 31 a_E b_G + 7 a_F b_G,
    35 a_E b_G.

Every row has alternating sum zero. Every row also satisfies

    4 dim Ext^2(pi X,pi X) < (dim Ext^1(pi X,pi X))^2.     (2)

The complete Golod--Shafarevich argument of
[P21](2026-08-05-034135-formal-hull-golod-shafarevich-obstruction.md)
therefore makes H^0(RHom(pi X,pi X)^!) infinite-dimensional, regardless
of the higher products. None passes the necessary finite-local-quotient
condition for an ordinary-simple Extension counterexample.

Each row is a nonnegative brick with a positive self-Hom. The
[highest-Hom theorem](../../boundedness-counterexample/notes/2026-09-08-173026-highest-hom-obstructs-presilting.md)
also excludes nonzero presilting objects from thick(pi X), separately
for each X. It does not exclude the category generated by several rows.

## All homogeneous single cones of the projected projectives

Put Q_i=pi P_i and Q=Q_1+Q_2+Q_3. Then Q generates P. For every integer p,
every X,Y in add(Q), and every map f:X->Y[p], no nonzero direct summand of
cone(f) is presilting.

Here add(Q) allows arbitrary multiplicities, but no internal shifts among
its summands. The theorem does not concern arbitrary maps between sums
whose individual summands have different shifts.

The computed endpoint table is

    dim Hom(P_i,(E,F,G)) = (3,1,1), (2,1,2), (1,1,4),

    dim Ext^2((E,F,G),P_j) =
        (119,28,6), (50,12,3), (12,3,1),

with all these endpoint Homs concentrated in the indicated degrees. Thus
the pairwise groups of Q are supported in degrees 0 through 3,
Hom(Q_i,Q_j)=Hom(P_i,P_j), and

    dim Hom(Q_i,Q_j[3]) = 35 u_i v_j,
    u=(3,2,1), v=(6,3,1).                               (3)

Every entry in (3) is positive.

For p<0 the map is zero and the claim follows from the split cone. For
p=1 the shifted cone is an extension of X and Y; their extension closure
has no negative pairwise Homs. Every nonzero summand then has positive
self-Hom, since its Euler self-pairing in P is zero.

For p>=2, the cone triangle and the degree-three upper bound give a
surjection

    Hom(cone(f),cone(f)[p+2]) -> Hom(Y,X[3]).              (4)

If both endpoints are nonzero, (3) makes the target nonzero. The argument
also applies to every nonzero summand: negative-Hom vanishing induces
unique endpoint idempotents from a cone idempotent, and these split its
triangle into cones with endpoints in add(Q). A zero endpoint leaves a
shifted summand of Q. The detailed two-long-exact-sequence proof of (4)
and the idempotent splitting are the abstract parts of the
[one-cone argument](../../boundedness-counterexample/notes/2026-09-08-173916-projected-generator-one-cone-obstruction.md).

For p=0, lift f uniquely to a map of sums of the P_i. Cancel invertible
diagonal blocks. The remaining directions are P_3->P_2, P_3->P_1,
P_2->P_1. Split off zero source P_1 blocks and zero target P_3 blocks.
The remaining matrix has sources P_3^a+P_2^b and targets P_2^c+P_1^d.
Split from its source P_2^b the common kernel of the four coefficient
matrices for P_2->P_1. In the residual two-term complex, a degree-minus-one
endomorphism could only run from target P_2^c to source P_2^b. Its image
would lie in that common kernel, now zero. There are no more negative
degrees. The residual cone C_0 is therefore nonnegative in self-Hom.

Moreover RHom(C_0,E_i) is supported in degrees 0,1 and
RHom(E_i,C_0) in degrees 1,2. Formula (1) has no negative-degree terms,
so pi C_0 has no negative self-Hom either. Every nonzero summand has
zero Euler self-pairing and hence some positive self-Hom. The split stalk
pieces are shifts of Q_i and satisfy the same conclusion. This proves
the assertion for p=0 and completes the theorem.

## A smaller brick and a four-parameter deformation family

Define a thin module H by

    dim H=(1,1,1),
    a=(1,1,0,0), b=(1,1,0,0,0).

It is exceptional and has the same Grothendieck class as F, but
Ext^2(F,H)=Ext^2(H,F)=k. Thus F+H cannot be made presilting by shifting
its two summands: the two degree-two groups impose incompatible shifts.

There is a monomorphism H->E with vertex matrices

    (0,-1,0), (-1,0), (1).

Its cokernel C has dimension (2,1,0). After changing bases its four arrow
rows from k^2 to k are

    a_1=(1,0), a_2=(2,0), a_3=(0,0), a_4=(0,1),

and all b arrows vanish. Consequently pi C=pi H[1]. The endpoint table is

| Pair | dim Hom, Ext^1, Ext^2 |
|---|---|
| C,E | 0,0,1 |
| C,F | 0,0,4 |
| C,G | 0,0,24 |
| E,C | 1,5,0 |
| F,C | 0,1,0 |
| G,C | 0,0,0 |
| C,C | 1,4,0 |

In (1), the single E term contributes one class in degree 1 and five
in degree 2; the single F term contributes four in degree 2; the E,F
chain contributes five in degree 3. Their bidegrees and the ambient
degrees 0,1 allow no differential. Therefore

    dim Hom(pi H,pi H[n]) = (1,5,9,5), n=0,1,2,3,        (5)

and there are no other degrees. This brick passes the necessary numerical
inequality used in (2), but fails the actual finiteness condition.

Indeed C has the explicit formal four-parameter family

    a_1=(1,0), a_2=(2+s,t), a_3=(u,v), a_4=(0,1),        (6)

over k[[s,t,u,v]], with zero third vertex. All algebra relations hold
identically. The normalization of a_1,a_4 leaves only simultaneous scalar
automorphisms, so the four parameters give independent tangent classes;
they exhaust Ext^1(C,C)=k^4.

The map induced by projection

    Ext^1(C,C) -> Ext^1(pi C,pi C)

is injective. To see this, write B_C->C->pi C for the projection triangle.
The bar filtration of RHom(C,B_C) has its lowest possible degree two:
its endpoint degrees are 2 and at least 0, and each extra internal arrow
adds degree two and one bar shift. Thus Hom(C,B_C[1])=0. The long exact
sequence gives the injection, followed by projection adjunction.

Apply the fixed exceptional projection to the family (6), using finite
relative projective resolutions. This gives a formal deformation of pi C
with four independent tangent classes. The completed Maurer--Cartan hull
of RHom(pi C,pi C) therefore maps continuously onto k[[s,t,u,v]]: its map
on cotangent spaces is surjective, and successive lifting in the maximal
ideal filtration makes the continuous map surjective. Equivalently, the
noncommutative hull has a commutative quotient of formal dimension at
least four. In particular it is infinite-dimensional.

This uses the usual deformation interpretation of the completed Koszul
dual, as in Booth, arXiv:2009.01590v2, source/part1.tex lines 771--784 and
the derived deformation discussion around lines 1200--1215. A single
nonconstant formal curve in (6) already suffices for infinitude.

The vanishing conditions Hom^{0,1}(C,E_i)=0 persist on a nonempty open
neighborhood of C in the normalized four-Kronecker family. On that open
neighborhood the same argument gives nonnegative projected bricks with
an injective four-dimensional deformation tangent space. The deformation
obstruction thus concerns a family, not an isolated failed candidate.

## Nonvanishing and regrading

The nonzero identity in (5) gives a short proof that P is nonzero. The
dimension vectors of E,F,G form a unimodular matrix, of determinant one.
Together with the two exceptional collections of length three, additivity
gives K_0(P)=0 and HH_*(P)=0. Smoothness and properness follow from
admissibility. Thus the explicit witness pi H proves that P is a phantom
without the inverse-Serre and Hochschild-cohomology calculation used for
nonvanishing in the paper.

Give H internal degree zero at every vertex. Its inclusion into E is
homogeneous of degree zero. The paper's regrading sends bidegree (p,w)
to p+2mw and commutes with the exceptional projection. The identity of
pi H has bidegree (0,0), so it proves nonvanishing of every P_m as well.
This does not prove that the different P_m are non-Morita-equivalent.

Regrading does not make these initial objects presilting. For projected
simples, the weight-zero subspaces of third self-Hom have dimensions

    20, 52, 11, respectively.

For checking these numbers, the two endpoint characters in the length-three
chain are

    Hom^*(S_i,E): q+q^2, 1+q+q^2, 1;
    Hom^*(G,S_i): 1, 1+q, q,

in their already specified cohomological degrees. Multiply these with the
paper's characters f_EF and f_FG and take the constant coefficient.
All the resulting classes stay in positive degree three for every m.
Similarly Ext^1(pi H,pi H) has character 2+2q^-1+q^-2; its two
weight-zero classes stay in degree one for every m. These conclusions
hold for all integer regradings, not a bounded sample of m.

The ambient regraded algebra A_m also cannot simply be replaced by an
ordinary algebra via a derived Morita equivalence when m!=0. The paper
computes nonzero HH^{2,-4}(A) and HH^{2,3}(A), which give negative
Hochschild cohomology in degree 2-8m for m>0 and 2+6m for m<0.
An ordinary algebra has no negative Hochschild cohomology. This excludes
that equivalence, not fully faithful embeddings with extra complements.

## Remaining gap and exact computational scope

No named conjecture is settled. Boundedness still requires a nonzero
presilting object in a phantom and an ordinary-algebra realization of its
ambient setting. For P_0 the ambient algebra is already ordinary; the
object-existence problem is the missing step. The theorem above closes
arbitrary single cones with a common shift, including all their summands,
but leaves mixed shifts and iterated cones open.

There is a finite-depth description of the remaining search: since
rad(A)^3=0, the radical filtration of any bounded module complex has three
semisimple-complex layers. Each layer splits as a finite sum of shifted
simples. Hence every object of P_0 is built from pi S_1,pi S_2,pi S_3
by two successive extensions, allowing arbitrary individual shifts and
multiplicities. This is a construction bound, not a presilting criterion.

A scratch extension probe also tested 17 rational extensions of C by the
thin modules H, J=(a=(1,-1,0,0),b=(0,0,0,0,1)), and
M=(a=(0,0,0,1),b=(0,0,0,0,1)). The H extension recovers E. Every tested
J or M extension has nonzero first self-Ext (dimension 7 or 9). This is
only an exploratory finite sample, with no family-wide exclusion claimed;
it is not a load-bearing input above.

The durable verifier checks 59 rational Hom/Ext triples, global dimension,
the H->E cokernel, the projection arithmetic, and the weight-zero counts.
It does not construct the whole projected DG algebra, calculate its higher
products, or perform a search through all phantom objects. See the
[computation manifest](../../../results/phantom-counterexample/liu-shen-projection-boundaries.md).

## Canonical implications

- The small Liu--Shen model is an available, checked source of phantom
  objects. Its existence has the explicit nonvanishing witness pi H.
- The ungraded projected-projective single-cone construction is excluded
  at arbitrary multiplicity and common shift.
- Projected simples, projectives, and the brick pi H do not provide the
  proposed Extension counterexample. The last has a surviving formal
  four-parameter family despite passing the numerical relation test.
- Regrading the displayed simples or H preserves specified positive
  self-Homs. Mixed-shift and iterated-cone constructions remain open.
