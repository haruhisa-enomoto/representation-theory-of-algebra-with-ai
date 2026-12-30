# Rational positive-gap inputs from a 19-adic invariant region

Date: 2026-10-28T05:18:08+09:00
Agent: /root
Status: `proved/agent`, not independently audited or owner-checked.
The native calculation has its explicitly stated finite scope.
No ARC counterexample or novelty claim is made.

## 1. An input over Q

Let ν be the 19-adic valuation on Q, normalized by ν(19)=1. For every
rational a with ν(a)≤−3, put

    B=Q[v,x,y,z]/(v²,z²,xy,vx+2xz,vy+yz,vx+y²,vy−x²),

          [ v       −x       a y ],
    A₀ =  [−2y      v+3z       x ],       Ψ=(vx,0,0),
          [−12x/7    y       v+5z]

    C=coker A₀,             N(a)=coker [A₀;Ψ].             (1)

Matrices act on columns. Then N(a) is a projective-free, absolutely
indecomposable B-module with

    dim_Q N(a)=20,         radical layers (4,13,3),
    Betti sequence (4,3,3,…),
    Ext_B^i(N(a),B)=0 for every i>0.                       (2)

With the first three generators in degree zero and the fourth in
degree −1, its Hilbert series is t⁻¹+7+12t. In particular

    a=1/6859=19⁻³                                          (3)

is an explicit rational input with all-degree regular-target Ext
vanishing. The conclusions persist under every field extension of Q.
This module is not self-orthogonal: the native calculation at (3)
gives dim_Q Ext_B¹(N(a),N(a))=19.

The ring, presentation and linear syzygy chart come from
/root/structural_route's [positive-gap construction](2026-10-27-203124-positive-initial-betti-gap.md),
with /root's augmented row Ψ. That proof establishes the result for
a transcendental parameter. The new argument below proves an
infinite rational specialization family by a valuation induction.
It uses the earlier [linear chart](2026-10-27-200203-central-coefficient-matrix-charts.md)
and universal-extension interface with their original provenance.

## 2. Coordinates that remain valid when q vanishes

Write a cyclic matrix as A=vI+xX+yY+zZ, where

    X e_i=x_i e_(i−1),   Y e_i=y_i e_(i+1),
    Z=diag(z₁,z₂,z₃),

with indices modulo three. The chart uses

    u_i=1−z_i/2,  v_i=1−z_i,
    w_i=1+z_i/2,  h_i=1+z_i,
    D_i=u_(i−1)v_(i+1)+x_(i−1)y_(i+1),

and sends the coefficients to

    x_i′=(−w_i x_i v_(i+1)−h_i y_i y_(i+1))/D_i,
    y_i′=( w_i x_i x_(i−1)−u_(i−1)h_i y_i)/D_i,
    z_i′=−z_i.                                             (4)

If all D_i are nonzero at every step, these matrices form a linear
free resolution with every rank equal to three and every image of
dimension twelve.

At an even step Z=diag(0,3,5). Whenever x₂,y₂ are nonzero, diagonal
conjugation normalizes both to one. Define the invariant coordinates

    p=x₂y₁,       q=x₃y₂,       r=x₁y₃,
    k=x₁x₂/y₂,   h=1/r,         c=k/p.                      (5)

The chart is equivariant under this simultaneous conjugation. It
changes coordinates for analyzing each iterate, without changing
the ranks or the existence of the original resolution.

The normalized coefficient vectors are

    x=(k,1,q),             y=(p,1,1/(hk)).                  (6)

We will keep p,k,h nonzero. There is no requirement that q be
nonzero. In particular k is defined directly as x₁x₂/y₂, not by
dividing the older product invariant l by q. This matters because
the residue orbit below contains zero.

For the initial matrix (1), these invariants are

    p₀=2,  q₀=1,  k₀=12/7,  c₀=6/7,
    h₀=−7/(12a),            ν(h₀)=m:=−ν(a)≥3.              (7)

## 3. The two-step map

Apply (4) twice to (6), then normalize again. The resulting rational
map, in coordinates p,q,h,k, is

    p′=LJ/(2AD),       q′=ET/(AC),
    h′=hCD/(UV),       k′=kUL/(2ED),                       (8)

where the auxiliary scalar polynomials are

    A=14hk²q+5hkpq+36hkp−6hkq−18hk+12k−6p,
    D=35hk²q+224hkp−56hkq−112hk+4kp+28k−96p,
    L=35hk²q+60hkp−56hkq−30hk+30k−24p−36,
    J=28hk²pq+42hk²q+42hkp²−28hkpq−21hkp+96kp−48p²,
    E=5hk²q+5hk²+5hkp−8hkq−24hk+4k−2p,
    T=56hk²q²+84hkpq−21hkq²−63hkq+48kq−36pq−36p,
    C=20hk²q+30hkp−20hkq−60hk−3kq+15k−12p,
    U=10hk²q+15hkp−16hkq−128hk+40hp+32k−16p,
    V=−175h²k²q+70hk²q+180hkp−42hkq−240hk+60k−72p.

These letters denote scalars only in this section and the next.
They are unrelated to the matrix A₀ and module C in (1).
The original, unnormalized second-step coefficients satisfy

    x₂″=−h(q+3)L/((4h−1)A),
    y₂″=−h(2p−1)E/((4h−1)A).                              (9)

Equations (8)–(9) are exact rational identities obtained from (4).
The standalone symbolic certificate checks all four invariants and
both normalization coordinates without performing module operations.
Because these formulas do not divide by q, they also apply at q=0
whenever their displayed denominators are nonzero.

## 4. Valuation estimates for the map

Work in the valuation ring of Q at 19. Consider the region

    p≡2 mod 19²,       k≡12/7 mod 19²,
    ν(h)≥3,            q integral.                         (10)

At p=2,k=12/7,h=0 the factors in (8) have the values

    A=60/7,       D=−912/7,       L=−228/7,
    J=960/7,      E=20/7,         T=72(q−7)/7,
    C=12(1−3q)/7, U=160/7,        V=−288/7.                (11)

Consequently A,J,E,U,V are units throughout (10), and D,L have
valuation exactly one. If q≠1/3 modulo 19, C is a unit as well.
All errors in the displayed base values have valuation at least two.
It follows immediately that

    ν(h′)=ν(h)+1.                                         (12)

Reduction of the q map modulo 19 gives

    q′=(2q−14)/(1−3q) mod 19.                              (13)

There are two further estimates. First,

    c′−c = k(pUA−EJ)/(pEJ),       c=k/p.                   (14)

The integer polynomial pUA−EJ is divisible by h. The denominator
in (14) is a unit in (10), so

    ν(c′−c)≥ν(h).                                         (15)

Second, let p′(0) be the p map in (8) with h set to zero, keeping
p,k,q fixed. In terms of c=k/p,

    p′(0)−2=2(7c−6)(2p−1)/(cp+7c−24).                    (16)

The finite-h error satisfies

    ν(p′−p′(0))≥ν(h)−1.                                  (17)

Here is the divisibility behind (17). Write A₀,D₀,L₀,J₀ for the
four scalar polynomials with h=0, and set

    W=(LJ A₀D₀−L₀J₀ AD)/h.

This is an integer polynomial. The exact difference is

    p′−p′(0)=hW/(2AD A₀D₀).

The denominator has valuation two in (10). At the base point,

    W(2,q,0,12/7)=−47278080(1104q+2417)/2401.

Its coefficients are divisible by 19 in the valuation ring.
Condition (10) therefore makes W divisible by 19 as well, proving
(17). This is a polynomial divisibility argument for the entire
region, not a finite orbit computation in Q.

## 5. The invariant region after the first step

Starting at (7), the first two-step iterate has the exact formulas

    p₁−2=−3h₀(14858h₀−3521)/[4(82h₀+5)(85h₀−19)],

    c₁−6/7=30h₀(14858h₀−3521)
             /[7(102h₀−35)(119h₀+40)],

    h₁/h₀=2(50h₀−7)(85h₀−19)
             /[(2h₀−1)(25h₀−4)(527h₀−140)].              (18)

Because ν(h₀)=m≥3, every constant factor in (18) is a unit except
−19, whose valuation is one. Thus

    ν(p₁−2)=m−1,       ν(c₁−6/7)=m,
    ν(h₁)=m+1.                                           (19)

The complete residue orbit of (13) starting at q₀=1 is

    1,6,18,15,10,7,0,5,3,1.                              (20)

It avoids −3, −2 and 1/3 modulo 19, namely 16,17,13.

We now prove, for every n≥1,

    ν(h_n)=m+n,
    ν(p_n−2)=m−1,
    ν(c_n−6/7)=m,
    q_n follows (20) modulo 19.                           (21)

The initial step is (18)–(20). Suppose (21) holds at n. Since
k_n=c_np_n, it implies (10). All map denominators are nonzero
by (11) and the excluded residue 1/3. Equation (12) gives the
next h valuation. By (15), the increment in c has valuation at
least m+n>m, so c retains its distance of valuation m from 6/7.
The denominator cp+7c−24 in (16) has valuation one: its base
value is −114/7, and its perturbation has valuation at least
m−1≥2. Therefore p′(0)−2 has valuation m−1. Its error in (17)
has valuation at least m+n−1≥m, so p′−2 has the same valuation
m−1. Finally (13) advances the closed orbit (20).

Formula (9), together with (11) and q+3 being a unit, gives

    ν(x₂″)=ν(h)+1,           ν(y₂″)=ν(h).

Both normalization coordinates are nonzero. Thus the normalized
map in the induction is realized by the original matrix recurrence
at every stage, rather than by a rational map divorced from it.

## 6. Original and dual ranks in every degree

It remains to verify the actual chart and transpose conditions.
At an even step the three original denominators are

    q+3,             r−4,             p−1/2.

They are nonzero: the first and third are units, while r=1/h has
negative valuation. This also holds at the initial step.

For the intervening odd step, the invariants p_o,q_o,r_o satisfy

    p_o≡−(4q+7)/(q+3) mod 19²,
    q_o≡−4/3 mod 19²,
    ν(r_o)=−ν(h).                                         (22)

These assertions follow directly by substituting (6) in one step
of (4). For example the exact expressions are

    p_o=−(2−5kh)(2kq+3p)/[k(q+3)(1−4h)],
    q_o=(8−5k)(7kqh+12p)/[2k(2p−1)(1−4h)],
    r_o=−(p−2k)(7kqh+6)/[hk(2p−1)(q+3)].

All denominators other than h are units in (10); p−2k is also
a unit. The odd original denominators are

    14+q_o,          6+r_o,            5/2+p_o.

The first has valuation one, since 14−4/3=38/3. The second has
negative valuation. The third has the nonzero residue
(1−3q)/[2(q+3)]. Thus every step of the original linear resolution
has image dimension twelve.

For the transposed degree-one map, the sufficient two-by-two
determinants from the original construction are, at an even step,

    p−2,             q+2,             r−3/2.

For every even step after the initial one they are nonzero by (21)
and (20). At an odd step they are

    p_o+4,           q_o+15,           r_o+7/2.

The first two have respective nonzero residues 5/(q+3) and 41/3;
the third has negative valuation. Therefore all transposed maps
after A₀ have the required rank.

At A₀ the initial transposed defect is exactly one, as in the
explicit calculation in the original construction. The determinant
p₀−2 is zero, the third equation in that two-variable block also
vanishes, and the other two blocks are injective. The detecting
functional (e₁,e₂,e₃/7) evaluates to one on Ψ. None of these
initial identities requires a transcendental parameter.

It follows that C has its constant-rank linear resolution,
Ext_B¹(C,B)≅Q in internal degree one, and Ext_B^i(C,B)=0 for i≥2.
The augmented presentation gives

    0 → Bf → N(a) → C → 0,

whose connecting map onto Ext_B¹(C,B) is nonzero. The long exact
sequence proves every regular-target vanishing in (2).
The same presentation gives the stated Hilbert series, radical
layers and Betti numbers. There is no free summand: a surjection
N(a)→B would express Ψ as a coboundary, contrary to its nonzero
class. These are the original universal-extension deductions,
now with an all-degree rational input.

For absolute indecomposability, the degree-zero endomorphisms of C
are scalars: a simultaneous centralizer of X and the diagonal Z
already consists of scalars, since X has its three original
nonzero cyclic entries. A degree-zero endomorphism of N preserves
Bf. Its scalar actions on Bf and C must agree because the extension
class is nonzero. The remaining ideal factors C→Bf and squares to
zero. Thus End_B(N)₀ is local. Negative-degree endomorphisms vanish
by projective-freeness and the generator degrees; positive-degree
ones form a nilpotent ideal. The same argument works after every
field extension, proving absolute indecomposability.

## 7. Certificate and construction consequences

The standalone program
`experiments/commutative-auslander-reiten/initial_gap_rational_specialization.py`
checks (8), (9), (14), (16), (18), the error-numerator divisibility,
and the full residue cycle (20) by exact scalar arithmetic. It also
rejects a control obtained by adding one to the p map.

Separately, native QPA over Q constructs (1) at a=1/6859 and checks
dimension 20, layers (4,13,3), End dimension 60, first self-Ext
dimension 19, Betti numbers through degree three, and regular-target
Ext vanishing through degree three. The symbolic identities and
valuation induction establish the all-degree assertion; the finite
native calculation alone does not. The [manifest](../../../results/commutative-auslander-reiten/initial-gap-rational-specialization.md)
records the local data, versions, hash and successful replay.

The rational input changes an important construction constraint.
Claim 80 uses the nonzero derivation d/da of Q(a). It does not exclude
actions on this fixed rational N(1/6859): every Q-derivation of Q
is zero. This is not a contradiction of that theorem. It reopens
fixed nonsplit coefficient algebras for powers of the rational input.
A nonzero infinitesimal coefficient deformation still exists, but
an arbitrary acting algebra need not admit a compatible lift of it.

The recorded coupling theorems stated for the transcendental model
retain that scope. This note does not automatically specialize their
rank certificates or assert that all those obstructions disappear.
The immediate task is to recompute the needed coupling conditions
at the exact rational input, using its now-established infinite
regular-target vanishing. ARC itself remains unresolved.

## Canonical implications

Claim 62 now includes the rational specialization family (2), with
the transcendental model kept distinct in subsequent coupling claims.
The fixed-ring connection obstruction is no longer a reason to
discard rational positive-gap inputs. No successful self-orthogonal
coupling, counterexample or universal proof has been obtained.
