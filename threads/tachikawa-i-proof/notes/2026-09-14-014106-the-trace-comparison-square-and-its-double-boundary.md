# The trace comparison square and its double boundary

Date: 2026-09-14T01:41:06+09:00
Agent: /root
Status: proved/agent

Let A be finite-dimensional over any field k. Write

    W=DA, I=tr_(Aop)(W,A), J=tr_A(W,A),
    K=D(A/I), U=W/K=DI, Q_L=A/J, E=Hom_A(W,A).

Use the canonical bimodule structures and the exact sequences

    0 -> K --iota-> W -> U -> 0,
    0 -> J -> A --pi-> Q_L -> 0.                       (1)

The [two-sided trace calculation](2026-09-14-012244-the-two-sided-trace-tensor-and-its-first-tor.md)
shows that every map W->A kills K and has image in J. It also
gives two independent contributions to Ext_A^1(U,J). Here the
whole comparison square identifies how those contributions, and
the higher groups, fit together. Ext and Hom below are over A.

## 1. A derived comparison valid before imposing vanishing

Set

    B=RHom(W,A), X=RHom(K,A),
    Y=RHom(W,Q_L), Z=RHom(K,Q_L).

Restriction and postcomposition give a commutative derived square

    B ----> X
    |       |
    v       v
    Y ----> Z.

Let S be its lower-right homotopy pullback, so there is a triangle

    S -> X direct_sum Y --F-> Z -> S[1],
    F=(pi_*,-iota^*).                                (2)

The square has its natural map B->S and its total fiber is
RHom(U,J). Thus

    RHom(U,J) -> B -> S -> RHom(U,J)[1].              (3)

One can check (3) by taking fibers first in the horizontal
direction: they are RHom(U,A) and RHom(U,Q_L), whose comparison
has fiber RHom(U,J). Taking the two fibers in the other order
gives the same total fiber. Use ordinary projective and injective
complex models for these operations; no abstract choice of a
functorial cone is required.

All of X,Y,Z have cohomology in nonnegative degrees. The same
is true of S, and (2) identifies

    H^0(S)=ker[Hom(K,A) direct_sum Hom(W,Q_L)
                    --(pi_*,-iota^*)-> Hom(K,Q_L)].    (4)

In particular H^0(S) embeds in H^0(X) direct_sum H^0(Y).
The map H^0(B)->H^0(S) is zero: its two components are the
zero restriction to K and the zero quotient to Q_L, respectively.

If Ext^{>0}(W,A)=0, then B=E is an ordinary module. A morphism
from an ordinary module to a nonnegative complex is determined
by its map to degree-zero cohomology, by the standard t-structure.
Consequently B->S is zero, and (3) splits:

    RHom(U,J) ~= E direct_sum S[-1].                 (5)

This identifies the previously unspecified positive-degree
summand explicitly. It is an existence statement for a splitting,
not a canonical choice of splitting. Equations (2)--(5) hold in
the derived category of A-bimodules: use bimodule resolutions
whose restrictions are projective or injective on the required
side. Forgetting the outer actions also gives the same statements.

## 2. First Ext is a fiber product already under first-Ext vanishing

For this section assume only Ext^1(W,A)=0. The long exact
sequence of (3), together with the zero degree-zero map just
proved, gives

    Ext^1(U,J) ~= H^0(S).

Thus there is a natural vector-space isomorphism

    Ext^1(U,J)
      ~= {(h,g) in Hom(K,A) direct_sum Hom(W,Q_L)
                         : pi h = g iota}.           (6)

The two coordinates can also be read directly from an extension
of U by J. Push it out to an extension by A, and pull it back
to an extension of W. The boundary isomorphisms

    Hom(K,A) ~= Ext^1(U,A),
    Hom(W,Q_L) ~= Ext^1(W,J)

give h and g. Both are isomorphisms because Ext^1(W,A)=0
and the two ordinary maps out of Hom(W,A) are zero. With
compatible Yoneda signs their relation is exactly pi h=g iota.

The two summands in the preceding note are the pairs (h,0)
with h landing in J, and (0,g) with g factoring through U.
The remaining quotient is the common image
im(pi_*) intersect im(iota^*). Formula (6) therefore recovers
the earlier dimension formula and makes its compatibility
condition explicit. It does not assert that these maps lift
through W->A or that their extension classes vanish.

## 3. The double boundary detects maps modulo projectives and injectives

Continue to assume only Ext^1(W,A)=0. Let

    T_0 = Hom(K,Q_L) /
          (pi_* Hom(K,A) + iota^* Hom(W,Q_L)).

There is a natural monomorphism

    T_0 -> Ext^2(U,J).                               (7)

For an explicit description, let alpha:U->K[1] and
beta:Q_L->J[1] be the connecting morphisms of (1).
For f:K->Q_L the map is the double Yoneda boundary

    f |-> beta[1] f[1] alpha.                        (8)

Its kernel is exactly the denominator in T_0. To check the
nontrivial containment, suppose (8) is zero. By the source
long exact sequence, beta f in Ext^1(K,J) is the restriction
of some xi in Ext^1(W,J). First-Ext vanishing makes
Hom(W,Q_L)->Ext^1(W,J) onto, so xi=beta g for a map g:W->Q_L.
It follows that beta(f-g iota)=0. The target long exact
sequence now gives f-g iota=pi h for some h:K->A.
The reverse containment follows by composing consecutive
maps of either triangle in (1). This proves (7) independently
of the derived splitting and without assuming Ext^2(W,A)=0.

The denominator has an intrinsic interpretation. A map K->Q_L
that factors through a finite projective P lies in its first
summand: lift P->Q_L through the epimorphism A->Q_L. A map
factoring through a finite injective H lies in its second
summand: extend K->H across the monomorphism K->W. Conversely,
the displayed summands factor through A and W, respectively.
Therefore

    T_0 = Hom(K,Q_L) / [add(A direct_sum W)](K,Q_L),  (9)

where the denominator means maps factoring through finite
direct sums and summands of A direct_sum W. This is a quotient
of the ordinary Hom space, not an assertion that K and Q_L
belong to a Frobenius category or are Gorenstein-projective.

Equivalently, (7) identifies T_0 with the intersection of the
kernels of pullback and pushout

    Ext^2(U,J) -> Ext^2(W,J),
    Ext^2(U,J) -> Ext^2(U,A).                        (10)

Indeed a class in the first kernel is the source boundary of
some chi in Ext^1(K,J). If it is also in the second kernel,
the image of chi in Ext^1(K,A) is zero: the source boundary
Ext^1(K,A)->Ext^2(U,A) is injective under Ext^1(W,A)=0.
Then chi is the target boundary of a map K->Q_L, as required.

## 4. The all-degree cancellation sequence

Now assume Ext^{>0}(W,A)=0. Taking cohomology of (2) and
using (5) gives a long exact sequence beginning

    0 -> Ext^1(U,J)
      -> Hom(K,A) direct_sum Hom(W,Q_L)
      -> Hom(K,Q_L)
      -> Ext^2(U,J)
      -> Ext^1(K,A) direct_sum Ext^1(W,Q_L)
      -> Ext^1(K,Q_L)
      -> Ext^3(U,J) -> ... .                        (11)

For every r>=0 the repeated portion is

    Ext^r(K,A) direct_sum Ext^r(W,Q_L)
      --F_r-> Ext^r(K,Q_L)
      -> Ext^(r+2)(U,J)
      -> Ext^(r+1)(K,A) direct_sum Ext^(r+1)(W,Q_L),

with F_r again postcomposition minus restriction. The middle
connecting map is the corresponding double Yoneda boundary.
In degree zero it is (8), up to the uniform convention for
connecting-map signs.

In particular the higher trace groups can persist through
these comparison maps while all positive Ext(W,A) is zero.
Nonzero Ext(U,J) cannot be pushed through (11) as though its
neighboring terms vanished. Formula (9) gives an actual new
detection space for second Ext, but does not by itself make
that space nonzero for every hypothetical counterexample,
and second Ext(U,J) is not the original target Ext(W,A).

## Canonical implications

Claim 4's positive trace summand is the shifted homotopy
pullback (2), with its entire cohomology controlled by (11).
The fiber-product description (6) and the injection (7)--(9)
require only first-Ext vanishing, a strictly smaller input
than the full Tachikawa hypothesis.

This distinguishes surviving trace extension classes from
classes in Ext(W,A). It leaves a precise obstruction to the
current route: one must control the comparison maps F_r or
their source and target groups, not merely exhibit nonzero
mixed trace Ext. No such universal control is established
here, and Tachikawa I remains open in this campaign.

No computation engine or data files were used.
