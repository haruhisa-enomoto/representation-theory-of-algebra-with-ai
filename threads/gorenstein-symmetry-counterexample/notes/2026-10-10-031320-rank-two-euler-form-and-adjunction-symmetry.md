# Rank-two Euler forms and symmetric eventual adjunction tests

Date: 2026-10-10T03:13:20+09:00
Agent: /root/adjoint_construction
Status: proved/agent; new proof development, not independently audited or
owner-checked. No computation, canonical edit, or ordinary GSC refutation.

Provenance: /root proposed the parity decomposition, the two-dimensional
Euler filter, and its rational anisotropy during the constructing exchange.
The minimal-model conventions are those established in the previous
adjoint construction notes. The argument with actual adjoint values,
the entire category of mortal objects, and the resulting symmetry
theorem below is new work by /root/adjoint_construction. It does not
infer object vanishing from a numerical class or a numerical ray.

The result closes the requested mixed-kernel eventual-adjunction route
on the70-dimensional coefficient. It also applies to the whole
derived category of any ordinary wild Kronecker algebra. Arbitrary
fixed objects without an eventual adjunction test remain outside the
conclusion and may still be ingredients in a larger category.

## 1. The categorical statement

Let D be an idempotent-complete k-linear triangulated category with
finite total Hom spaces. Thus D is Krull–Schmidt, and its Euler
pairing is defined. Suppose:

1. K0(D)⊗Q has dimension2.
2. Every nonzero indecomposable has nonzero class in K0(D)⊗Q.
3. The rational quadratic form q(x)=χ(x,x) is anisotropic: q(x)=0
   implies x=0.

Let F⊣G be exact endofunctors of D, with their actual unit and counit

    η:Id→GF,       ε:FG→Id.

Then the following conditions are equivalent:

    F^a ε is invertible for some a≥0;
    G^b η is invertible for some b≥0.                      (1)

There is a sharper dichotomy. If either condition holds, then either
F and G are both actually nilpotent, or

    F ε and G η are invertible,
    ker(F^n)=ker(F),       ker(G^n)=ker(G)   for all n≥1.   (2)

In particular the finite lifetimes of objects are uniformly bounded.
In the nonnilpotent case every nonzero finite lifetime is one.

“Actually nilpotent” means a zero functor power, not a nilpotent
matrix on K0. There is no hypothesis that F_* or G_* is nonzero.
Thus the statement includes numerically zero functors and functors
with nilpotent numerical action.

## 2. The actual consequence of a one-dimensional orthogonal

For any nonzero indecomposable C, its right orthogonal

    T=C^perp={Y : Hom*(C,Y)=0}

has no orthogonal pair of nonzero objects. More explicitly, if
Y,Z∈T are nonzero, then Hom*(Y,Z)≠0.

To prove this, put c=[C]≠0. The linear form χ(c,−) is nonzero:
if it vanished identically, then q(c)=0. Its kernel is therefore a
one-dimensional rational line. Every indecomposable summand of an
object of T has its nonzero class on that line. Choose a nonzero
vector ρ spanning the line. If Y_i,Z_j are nonzero indecomposable
summands of Y,Z, write [Y_i]=uρ, [Z_j]=vρ with u,v∈Q nonzero.
Then

    χ(Y_i,Z_j)=uv q(ρ)≠0.                                (3)

Hence some Hom degree between these actual summands is nonzero, and
so Hom*(Y,Z)≠0. This argument does not assert conservativity of
arbitrary functors on a numerical ray. Its sole conclusion is the
absence of actual orthogonal pairs inside the full category T.

The analogous assertion holds for left orthogonals. Equivalently,
the hypotheses and this argument apply in D^op: its Euler pairing
is the transpose of the original pairing, with the same q.

## 3. From an eventual counit to the actual opposite unit

Assume F^a ε is invertible.

If F^N=0 for some N, then G^N=0 by adjunction: every Hom into
G^N(Y) is a Hom out of F^N(X)=0. Both eventual tests then hold,
with exponent N. This is the nilpotent case of the theorem.

Suppose F is not nilpotent. Every F^n and G^n is then a nonzero
functor. If ker(F)=0, F is conservative. Consequently F^a ε
invertible implies ε invertible. The triangle identity
ε_(FX)∘F(η_X)=Id_(FX) gives Fη invertible, and conservativity
gives η invertible. Thus F and G are inverse equivalences in this
case.

It remains to consider ker(F)≠0. Choose a nonzero indecomposable
C∈ker(F), and set T=C^perp. Adjunction gives

    Hom*(C,GY)=Hom*(FC,Y)=0,

so Im(G)⊂T. In particular Im(G^n)⊂T for every n≥1.

Every F^n is conservative on T. Indeed, if 0≠X∈T and F^nX=0,
choose Y with G^nY≠0. Both X and G^nY lie in T, so section2
gives Hom*(X,G^nY)≠0. Adjunction identifies this Hom space with
Hom*(F^nX,Y)=0, a contradiction.

Now define the full category of objects with finite F-lifetime:

    K=union_(n≥1) ker(F^n).

The preceding paragraph proves the actual intersection statement

    K∩T=0.                                               (4)

The eventual counit makes G preserve K. If F^nX=0, applying F^n
to the isomorphism F^(a+1)GX≅F^aX gives

    F^(a+n+1)GX=0.

Thus GX∈K. But GX∈T as well, so(4) gives

    G(K)=0.                                              (5)

Finally consider the actual unit triangle

    X --η_X→ GFX → D_X → X[1].

Apply F^a to the triangle identity
ε_(FX)∘F(η_X)=Id_(FX). Since F^a ε_(FX) is invertible,
F^(a+1)η_X is invertible. Hence D_X∈ker(F^(a+1))⊂K.
Equation(5) gives G(D_X)=0. Therefore

    Gη is invertible.                                    (6)

This is the required opposite test, already with exponent1. The
argument used actual adjunction isomorphisms and actual Hom spaces
at every vanishing step; it did not use the numerical matrix of F.

## 4. Symmetry and the sharp lifetime bound

Apply the preceding one-sided argument in D^op to

    G^op ⊣ F^op.

Its counit is η^op and its unit is ε^op. Consequently an eventual
G^bη implies an eventual F^aε. This proves equivalence(1).

In the nonnilpotent case, once section3 gives Gη invertible,
the opposite argument gives Fε invertible as well. If either
adjoint is conservative, section3 or its opposite already gives
an equivalence. Otherwise equation(5) applies to the whole category
K of F-mortal objects. For X∈K the map

    F(ε_X): F²GX → FX

is an isomorphism whose source is zero, since GX=0. Hence FX=0.
Therefore K=ker(F), so ker(F^n)=ker(F) for every n≥1. The
opposite argument proves the corresponding equality for G.

This completes both the equivalence and the dichotomy. In
particular a mixed perfect kernel on a category satisfying the
hypotheses cannot have one eventual intrinsic adjunction test
without the other, nor can it retain arbitrarily long finite
lifetimes once either test holds.

## 5. Application to the two-object70-dimensional coefficient

Let H have idempotents a,b and radical-square-zero degree2 arrows

    α:a→b,       β_1,...,β_s:b→a,       s>1.

Set D=Perf(H), with right representables P_a,P_b. Properness and
idempotent completeness hold. Every perfect module has a finite
minimal graded-projective model, including retracts: cancel scalar
differential isomorphisms, lift homotopy idempotents through the
square-zero radical ideal, and split the resulting finite graded
projective. This finite-retract argument is given explicitly in the
[reverse-arrow localization note](2026-10-10-023119-reverse-arrow-localization-and-matrix-cones.md), section1.

If a generator of P_a or P_b has degree i, its differential can
only land in the other projective type in degree i−1. Color

    P_a generators of even degree and P_b generators of odd degree

one color, and give the other generators the other color. The
differential preserves color. Thus every minimal model is a strict
direct sum of its two colored parts. A nonzero minimal colored
part is not contractible, since its identity cannot be a radical
homotopy boundary. Every nonzero indecomposable is therefore
represented by a single color.

Writing a,b now for its total generator multiplicities of the two
types, its class is

    ±(a[P_a]−b[P_b]),       a,b≥0,       a+b>0.             (7)

The Euler matrix in the representable basis is

    E = [[1,1],[s,1]].                                    (8)

The two basis classes generate K0 by the finite minimal models and
are independent: any rational relation pairs trivially with both
representables, while det(E)=1−s≠0. Thus K0(D)⊗Q has dimension2,
and(7) is nonzero for every nonzero indecomposable.

The rational quadratic form is

    q(x,y)=x²+(s+1)xy+y².

Its discriminant is (s+1)²−4=(s−1)(s+3). For every integer s≥2,

    s² < (s−1)(s+3) < (s+1)²,

so the discriminant is not a rational square. Hence q is
anisotropic over Q. All hypotheses of section1 hold over every
field k. In particular they hold for s=67.

Therefore every exact compact adjunction on Perf(H), including
one represented by a genuinely mixed perfect complex or bimodule,
has symmetric eventual counit/unit tests and the lifetime dichotomy
of(2). This includes all numerical-zero and numerically nilpotent
cases that the earlier numerical matrix filter left open.

The root's proposed interior-slope filter also follows. If an
indecomposable C has class ±(a,−b) with 1<a/b<s, then both its
left and right compact orthogonals are zero: its pairing with
every class ±(u,−v), u,v≥0, u+v>0, has the same strictly nonzero
sign within the relevant orientation. Consequently no nonzero
compact adjunction can kill such a C. The theorem above is
stronger for the eventual-test question and does not rely on
that special slope interval.

## 6. Application to every ordinary wild Kronecker source

Let K_r be the path algebra of the r-arrow Kronecker quiver, r≥3,
over any field. Its bounded derived category is proper, has
rational K0 of dimension2, and every indecomposable is a shift of
an indecomposable module because the algebra is hereditary. Such
a module has a nonzero dimension vector, so hypothesis2 holds.

The Euler quadratic form is

    q(x,y)=x²+y²−rxy.

Its discriminant r²−4 is strictly between (r−1)² and r² for
r≥3, hence is not a rational square. The theorem applies.
Therefore the whole wild Kronecker category, without a prescribed
killed point or a common projective-image coefficient, has symmetric
eventual adjunction tests for every compact adjunction. This is
strictly outside the normalization assumed by the earlier
fixed-coefficient obstruction.

This application does not prove that arbitrary numerically zero
functors have no fixed or periodic objects. Such an object without
an eventual counit is not covered. It may still be transported to
an enlarged category that does not satisfy the hypotheses.

## 7. Construction boundary

The proposed mixed return on the70-dimensional coefficient cannot
produce the required intrinsic asymmetry. A successful continuation
of that mechanism must change the ambient category so that at
least one hypothesis fails—for example by having higher numerical
rank, an isotropic Euler direction, or a nonzero indecomposable
with zero rational class. Merely adding more complicated mixed
differentials on this same source does not evade the theorem.

This is not a theorem about all ordinary algebras obtained through
unspecified enlargements. An ordinary transfer can have additional
stage seeds, and its exact regular-dimension tests must still be
retained. The result concerns the actual intrinsic adjunction
tests and mortality mechanism on the stated categories.

## Canonical implications

Claim47 excludes intrinsic asymmetry for every compact adjunction on the
70-dimensional coefficient and every ordinary wild Kronecker category,
including mixed kernels and numerically zero functors. Extra seeds of an
ordinary enlargement still require their own exact tests.
