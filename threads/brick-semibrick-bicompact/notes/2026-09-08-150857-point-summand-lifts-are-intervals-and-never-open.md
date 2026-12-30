# Point-summand lifts are intervals and never open

Date: 2026-09-08T15:08:57+09:00
Agent: codex
Status: proved/agent

## Classification and exclusion

Use the infinite-order Sklyanin algebra S over C and the finite
algebras A and C=A/(e_1,e_2) of Claim 108. Let Z_p, p in E,
be the C-point modules of dimension (1,1,1), indexed by the smooth
elliptic point curve. Define rho(p) by the point relation below.

Every A-brick whose underlying C-module is a finite direct sum
of these point modules has, for unique p and n>=1, underlying
C-module

    Z_p direct-sum Z_(rho^(-1)p) direct-sum ...
        direct-sum Z_(rho^(-(n-1))p).

Its e-arrows connect consecutive summands nontrivially, and the
brick is unique up to isomorphism over this C-module. Denote it
by I(p,n); its dimension vector is (n,n,n).

None of the I(p,n) has an open A-orbit. For each fixed n, they
contain an infinite semibrick through any prescribed member.
Consequently none can be a canonical label of a bicompact pair.
This excludes all finite sums and e-arrow gluings of point modules,
including arbitrary lengths. It does not cover nonsplit extensions
of point modules over C or other underlying C-modules.

## The point correspondence has no finite orbit

As in the [point-curve note](2026-09-08-144235-bicompact-boundaries-cannot-split-the-sklyanin-point-curve.md),
put

    R_(a,b)(p)=[c p_x, a p_z, b p_y;
               b p_z, c p_y, a p_x;
               a p_y, b p_x, c p_z].

At p in E this matrix has rank two. Define q=rho(p) by its
one-dimensional kernel. The same bilinear equations can be written

    R_(a,b)(p) q=0  iff  R_(b,a)(q) p=0.

The determinant for the second matrix is the same elliptic cubic.
Thus q belongs to E, and its inverse image p is uniquely and
algebraically determined by the second kernel. This proves that
rho is an automorphism. This definition fixes the left-module
convention without needing to identify rho with a chosen convention
for sigma or its inverse.

There are no finite rho-orbits. Suppose p_0,...,p_(m-1) formed one,
with rho(p_i)=p_(i+1) cyclically. Choose nonzero homogeneous vectors
for these points. On the vector space with basis v_0,...,v_(m-1),
define an S-representation by

    x v_i=p_(i,x) v_(i+1),
    y v_i=p_(i,y) v_(i+1),
    z v_i=p_(i,z) v_(i+1),

with cyclic subscripts. Its quadratic relations are exactly the
displayed point relations, so this is a finite-dimensional S-module.
At each step choose a generator whose coordinate is nonzero.
Their cyclic product takes v_0 to a nonzero scalar multiple of
itself, and every power of that product remains nonzero on v_0.
The augmentation ideal therefore does not act nilpotently.

This contradicts Walton's infinite-order theorem: every finite-
dimensional S-module has all composition factors equal to the
augmentation module and is augmentation-nilpotent. The exact source
and hypotheses were audited in
[Claim 108's construction](2026-09-08-141219-a-one-simple-open-wide-category-without-approximations.md),
using arXiv:1107.2953v2, source lines 476--486. No finite-order
parameter computation from that paper is used here.

## The e-arrows form an oriented chain problem

Write the underlying C-module as

    R=direct-sum_(p in E) Z_p tensor_k W_p,

where only finitely many multiplicity spaces W_p are nonzero.
The Z_p form a semibrick, so

    End_C(R)=product_p End_k(W_p).

For an e-arrow block from the summand at p to the summand at r,
the commutation equations of Claim 109 read

    rho(r)_j E_1 = p_j E_2       for j=x,y,z,

after choosing homogeneous representatives. If p!=rho(r), the
two projective vectors are independent and both blocks vanish.
If p=rho(r), one block determines the other by a nonzero scalar.
Consequently there is one independent linear map

    W_p -> W_(rho^(-1)p)

for each consecutive pair. Changes of bases are the independent
GL(W_p) actions. The full problem is therefore that of finite-
support representations of the disjoint oriented integer chains
given by the rho-orbits. There are no oriented cycles, by the
previous argument, and no further e-arrow relations.

## A quadratic identity classifies the brick lifts

Let m_i be the multiplicities along one orbit, extending the
finite-support sequence by zeros in both directions. For the
whole module, sum over all its finitely many occupied orbits.
The two dimensions in Claim 109 are

    r=sum_i m_i^2,       h=sum_i m_i m_(i+1).

For a nonzero finite-support sequence,

    sum_i m_i^2 - sum_i m_i m_(i+1)
          = (1/2) sum_i (m_i-m_(i+1))^2 >= 1.

The inequality uses nonnegative integer multiplicities. A brick
lift requires h>=r-1 by Claim 109, so equality must hold, with
exactly one occupied orbit. The sum of squared differences is
then two: there is one jump from zero to one, one jump back to
zero, and no other jumps. Thus the multiplicities are one on
a single finite interval and zero elsewhere.

Every link of that interval must be nonzero; a zero link would
split the A-module into two nonzero summands. Rescaling bases
normalizes all links. Conversely the resulting interval has only
scalar endomorphisms. This proves the classification without
requiring a classification theorem for general C-modules.

One concrete description chooses representatives
p_i=rho^(-i)(p) for -1<=i<=n-1. At each vertex use a basis
v_0,...,v_(n-1). The first-stage x,y,z matrices are diagonal
with entries p_0,...,p_(n-1), and the second-stage matrices are
diagonal with entries p_(-1),...,p_(n-2). Both e-arrows send
v_i to v_(i+1) and kill v_(n-1). Commutation and the quadratic
relations follow from rho(p_i)=p_(i-1).

## Varying the starting point

For fixed n, these formulas give algebraic families on open charts
of E: choose homogeneous representatives for the finitely many
iterates rho^(-i)(p) on those charts. Different choices produce
isomorphic interval modules.

Distinct starting points give nonisomorphic I(p,n). An isomorphism
would identify their underlying C-summands. A finite interval in
a nonperiodic rho-orbit has a unique starting vertex, so equality
of those summand sets forces equality of the starting points.
The inverse image of a fixed orbit in this curve family is thus
a singleton, which is not open. No I(p,n) has an open A-orbit.

If the two finite point sets underlying I(p,n) and I(q,n) are
disjoint, there are no C-maps between them in either direction,
and hence no A-maps. After finitely many choices of starting
points, only finitely many new points would give an overlapping
interval: they are among finitely many rho-iterates of previous
choices. Recursively avoiding those points gives an infinite
semibrick for each n, containing any chosen I(p,n).

## Canonical implications

All these fibres satisfy the equality h=r-1 of Claim 109. Their
brick orbit is open inside its fixed fibre, yet never open in
the full representation variety. Base variation is therefore
essential even for arbitrarily long interval bricks.

Claim 100 excludes this whole class from canonical bicompact
boundaries. A remaining label built from the point curve must
involve nonsplit structure over C, or another kind of C-module;
adding e-arrows between semisimple point summands cannot suffice.
The construction is not a resolution of any campaign target.
No algebra computation or data files were used.
