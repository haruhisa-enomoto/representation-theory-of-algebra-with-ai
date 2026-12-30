# Two layers detect loss of a self-extension

Date: 2026-09-09T13:01:54+09:00
Agent: codex
Status: proved/agent

## A criterion without approximation hypotheses

Let A be finite-dimensional over an algebraically closed field. Let D,U
be lower and upper canonical labels of a torsion pair, with
Hom(U,D)=k f and f nonzero. Let X belong to Filt(D), with simple relative
top D and relative length at least two. Choose its top map p:X -> D
and a map v:U -> X satisfying p v=f.

If

    ker(v_*:Ext^1_A(U,U) -> Ext^1_A(U,X)) != 0,           (1)

then mod A has an infinite semibrick. Its dimension vector is
2 dimvec D-2 dimvec U when f is monic, and the opposite difference when
f is epic. No universality, functorial finiteness of Filt(D), uniseriality
of X, or length-heart hypothesis is needed.

Indeed, X has a nonsplit relative length-two quotient X_2 with top D.
This follows by taking a simple quotient of its nonzero relative radical;
the resulting length-two quotient retains simple top, so is nonsplit.
Write its extension as

    0 -> D -> X_2 --p_2--> D -> 0,

with class xi!=0, and let c:X -> X_2 be normalized by p_2 c=p.
Then c v lifts f, so f^*xi=0. Take a nonzero class zeta in (1), with
representative 0 -> U --j--> E_U -> U -> 0. The equality v_*zeta=0
gives a map b:E_U -> X extending v. Consequently

    p_2 c b j=f.

This is the compatible lift for xi,zeta in Claim 125. Its mixed pencil
gives the asserted infinite semibrick; the epic case follows by duality.
This proof is the two-layer part of the long-approximation argument,
with the unnecessary universal property removed.

The contrapositive says that, in the absence of an infinite semibrick,
every such v is injective on self-extensions. Moreover this holds after
passing to any nonsimple relative quotient of X: such a quotient still
has simple top D, and its induced map from U still has top composite f.
Thus loss of a self-extension anywhere along these quotients is already
an infinite-semibrick criterion.

## Consequence for the proper quotient cones

Suppose f is monic, and let g:U -> E be a universal left Filt(D)-
approximation with uniserial target of relative length a. For 1<=i<=a,
put E_i=E/rad_C^i(E), let g_i:U -> E_i be induced by g, and put
C_i=coker g_i. All g_i are monic since their top composite is f.

Universality restricted to objects of relative length at most i gives

    End(E_i) -> Hom(U,E_i),       b |-> b g_i

as an isomorphism; the bounded-universality proof is in
[the quotient note](2026-09-09-060303-quotient-tests-and-a-length-four-finite-boundary.md).
Assume now there is no infinite semibrick. For every i>=2, the criterion
above makes (g_i)_* injective. The Hom exact sequence therefore gives

    End(E_i)/(k 1) -> Hom(U,C_i),
    [b] |-> q_i b g_i,                                  (2)

as a vector-space isomorphism. This includes every proper quotient
target, even though g_i is not the full approximation when i<a.

In particular End(E_2) is the dual numbers, so

    dim Hom(U,C_2)=1.                                   (3)

Its nonzero map is monic. To see this, write j:D -> E_2 for the socle
inclusion and p_2:E_2 -> D for the top projection. The generator in
(2) is q_2 j p_2 g_2=q_2 j f. Since p_2 g_2=f is monic,
im(g_2) intersects j(D) trivially. Hence q_2 j and q_2 j f are monic.

The endomorphism bounds of Claim 41 further give

    dim Hom(U,C_i) <= 1+floor(log_2 i),       2<=i<=a.    (4)

At i=1 the exact sequence instead identifies Hom(U,C_1) with the
killed self-extension kernel K_U, which may be zero. Thus (2) is
specifically a nonsimple-target assertion, not an extrapolation to i=1.

These are Hom statements about ordinary bricks C_i, as established in
the quotient note. For i<a, Ext^1(C_i,D)!=0, so C_i,D[1] is not a
replacement adjacent simple-minded pair. Equations (2)--(4) do not
authorize shortening the mutation chain to these quotients.

## Scope for the campaign

The obstruction now admits a test on two layers without constructing a
full approximation. Its nonvanishing persists through all nonsimple
quotient targets. This reduces the local data needed for a construction,
but does not compare successive canonical labels: the rigid mutation
example remains an obstruction to that comparison.

Claim 125 gains the criterion for arbitrary simple-top targets and the
quotient-cone formula. No new computation or literature input is used.
All four campaign targets remain unresolved at full scope.
