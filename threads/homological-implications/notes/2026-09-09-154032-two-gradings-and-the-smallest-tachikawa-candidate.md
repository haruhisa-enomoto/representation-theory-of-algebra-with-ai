# Two gradings and the smallest Tachikawa candidate

Date: 2026-09-09T15:40:32+09:00
Agent: /root
Status: proved/agent, with the cited one-grading theorem proved/literature
Provenance: /root/fresh_arc_route supplied the simultaneous-grading proof
and bivariate Hilbert argument. /root supplied the Ext-strand identification
and generated-or-cogenerated test. /root/fresh_gsc_route independently
checked the written proof and supplied the top/socle restrictions.
The lead independently checked the complete argument below.

Let k be algebraically closed of characteristic two, let A have basis
1,a,b,c,w_0,w_1 with ac=ba=w_0, bc=ca=w_1 and all other radical
products zero, and put B=T(A)=A⋉DA. Use finite left modules. This is
the 12-dimensional symmetric algebra in the [Euler note](2026-09-09-152931-graded-euler-restrictions-for-tachikawa-ii.md).

Suppose dim X=12 and Ext_B^i(X,X)=0 for every i>0. We reduce the
remaining projectivity question to explicit modules over the six-dimensional
algebra A. The reduction is necessary, not a proof of projectivity or
the construction of a counterexample.

## 1. Simultaneous gradability

Every finite rigid module over a finite-dimensional Z²-graded algebra R
over an algebraically closed field admits a compatible Z²-grading.
This statement holds in every characteristic.

Choose finitely many homogeneous algebra generators. Let C be the maximum
absolute first coordinate of their degrees, let d be the module dimension,
and choose an integer N>dC, N>0. Coarsen the grading by (a,b)↦a+Nb.
The checked Amiot–Oppermann theorem gives a module grading for this
Z-grading; see arXiv:1010.1129v1, `source/arxiv-source.tex`, lines
264 and 446–496, and Section 2 of the Euler note.

Make a multigraph whose vertices are the nonzero module weight spaces.
Each nonzero generator action is an edge labeled by its original
bidegree. There are at most d vertices. Around a simple cycle, with
backward traversals counted negatively, the projected label sum is zero
and the absolute first-coordinate sum is at most dC<N. Thus both
coordinates of the sum vanish. This includes loops and parallel edges;
every closed walk decomposes into such cycles and immediate reversals.

Choose a bidegree lifting one vertex's weight in each connected component
and propagate along a spanning tree. Zero cycle sums make the result
well-defined. Assign these bidegrees to the original weight spaces.
Every generator action respects them, and they coarsen to the original
weights. This is the desired simultaneous grading.

## 2. The bivariate Hilbert polynomial

Give B the bidegrees

    deg A_j=(j,0),       deg D(A_j)=(−j,1).

The second coordinate is the dual-ideal degree. The positive grading in
the Euler note is total degree a+3b. We have

    H_A(s)=1+3s+2s²,
    H_B(s,t)=H_A(s)+tH_A(s^−1)
            =(1+s)[1+2s+t s^−2(2+s)].                 (1)

The B-socle has bidegree (0,1). The Euler argument works in two
variables because minimal projective generators go to infinity in
positive total degree. Therefore

    H_End(X)(s,t)=H_X(s,t)H_X(s^−1,t^−1)/H_B(s^−1,t^−1).  (2)

The two factors of (1) are distinct irreducibles over Q[s^±1,t^±1]
and reciprocal up to units. For the second, multiply by s²: the
coefficients of the t-linear polynomial s²(1+2s)+(2+s)t are coprime.
Reciprocity also follows from H_B(s^−1,t^−1)=t^−1 H_B(s,t).
As in the univariate proof, (2) forces H_B to divide H_X. Gauss's lemma
gives an integral Laurent quotient R.

Apply the minimum-dimension theorem of claim 76 to the total grading
induced by this new bigrading. After shifting, H_X(z,z³)=H_B(z,z³).
Minimum and maximum total weights in a product add, since their extremal
homogeneous components multiply nontrivially in a domain. Thus every
monomial of R has total weight zero. The total-degree-zero component of
H_X is then exactly R, because that component of B is k. Its coefficients
are nonnegative and sum to one. Consequently R is a single monomial.
After a bidegree shift,

    H_X(s,t)=H_B(s,t),       H_End(X)(s,t)=H_B(s,t).     (3)

No uniqueness-of-gradings assertion is needed here.

## 3. An Ext calculation over A

Equation (3) makes X the direct sum of its dual-ideal degree-zero and
degree-one components U and V, with a left A-linear action map

    f: DA⊗_A U → V,
    H_U(s)=1+3s+2s²,
    H_V(s)=2s^−2+3s^−1+1.                             (4)

DA acts by zero on V. Conversely such a map defines a B-module, since
DA²=0. This description does not assert that an arbitrary such map is
self-orthogonal.

Take a minimal graded B-projective resolution P of X. Its generator
dual-ideal degrees are nonnegative. The degree-zero strand is an
A-projective resolution of U: a B-projective generated in degree zero
contributes A, while those generated above zero contribute nothing.
Exactness is componentwise. A B-linear map from P raising dual-ideal
degree by one is determined exactly by an A-linear map from this strand
to V. Higher-degree generators have no possible target. This is an
identification of Hom complexes, hence

    Ext_B^q(X,X)_(dual-ideal degree +1)=Ext_A^q(U,V)

for every q≥0, retaining the first-coordinate grading. Thus

    Ext_A^q(U,V)=0 for q>0,
    H_Hom_A(U,V)(s)=2s^−2+3s^−1+1.                    (5)

The numerical conclusion dim Hom_A(U,V)=6 alone is weaker than (5).

## 4. Two alternatives for the action map

By (3), X has no endomorphism of negative dual-ideal degree. Every
linear map from top(X) to soc(X) induces a B-linear endomorphism.
There cannot therefore be both a nonzero degree-one part of top(X)
and a nonzero degree-zero part of soc(X). It follows that at least one
of the following holds:

    DA·U=V;
    U→Hom_A(DA,V),   u↦(g↦gu), is injective.           (6)

For the first alternative, zero degree-one top means that V/im f has
zero A-top, so Nakayama's lemma makes it zero. For the second, the
kernel of the displayed adjoint is an A-submodule of U. If it were
nonzero, its A-socle would give nonzero degree-zero B-socle.

Vector-space duality exchanges these alternatives over the opposite
algebra. One must retain that change of side. Here soc(_A A)=kb⊕W has
dimension three, whereas soc(A_A)=W has dimension two. Thus A is not
self-opposite, even though B is symmetric.

## 5. Top and socle in the total grading

More generally let X be a projective-free self-orthogonal module with
the forced minimum-dimension Hilbert vector (1,d,d,1), d=2n+1. Its
degree-zero endomorphisms are k and its negative-degree endomorphisms
vanish. Every linear map top(X)_a→soc(X)_b induces an endomorphism
of degree b−a. Thus b<a is impossible. Equality would give a nonzero
noninvertible degree-zero endomorphism, also impossible. Therefore

    max supp top(X) < min supp soc(X).

Top degree zero and socle degree three each have dimension one. If the
top were only degree zero, a surjection B→X would be an isomorphism
by dimensions. If the socle were only degree three, X would embed in
its injective hull B and again be isomorphic to B. It follows that

    supp top(X)={0,1},        supp soc(X)={2,3}.

Write r=dim top(X)_1 and s=dim soc(X)_2. The top-to-soc maps in
degrees one and two respectively imply

    r,s>0,       rs≤d,       r+s≤d.                    (7)

For the present host, d=5. Its possibilities are (1,1),(1,2),(1,3),
(1,4),(2,1),(2,2),(3,1),(4,1). The minimal projective cover and
injective envelope further give

    H_(ΩX)=rzH_B,       H_(Ω^−1 X)=sz^−1 H_B.

These are one-step statements. They do not bound the entire syzygy orbit
or imply periodicity.

## Canonical implications

Claim 77 records simultaneous gradability and this two-module reduction.
Classification of the triples (U,V,f) satisfying all these necessary
conditions remains open at this checkpoint. In particular a compatible
Hilbert vector or a finite list of vanishing Ext groups is not yet a
Tachikawa II witness. No computation is used in this note.
