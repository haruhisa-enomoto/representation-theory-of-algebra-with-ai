# Tor tests obstruct the quantum packet's finite prefix

Date: 2026-10-08T01:28:03+09:00
Agent: /root
Status: proved/agent; constructing argument

## The missing compatibility fails

Keep the algebra and four modules in the
[nine-dimensional construction](2026-10-08-005708-a-nine-dimensional-corner-with-compatible-tor-tails.md):

    R=Q<x,y>/(x³,y³,xy-2yx),
    U: right quadratic parameter 1,
    V: left quadratic parameter 2,
    Y: right linear parameter 1,
    X: left linear parameter 6.

Their Tor identities remain valid. However, neither finite bridge
coresolution required by Claim 24 exists. In fact,

    X is not in thick(R direct_sum V) in D^b(R-mod),
    Y is not in thick(R direct_sum U) in D^b(mod-R).          (1)

Here thick denotes closure under finite sums, direct summands, shifts,
and cones. Thus this particular package cannot be completed by choosing
a marked corner and its pairings: the proposed tails are already
incompatible with the proposed bridges.

## A general test for finite bridge coresolutions

Suppose a left module X has an exact sequence

    0 -> X -> E_N -> ... -> E_0 -> 0,

where each E_i is a sum of copies of a fixed left module V and projective
modules. Every right module W with Tor_n(W,V)=0 for all n>0 must then
have Tor_n(W,X)=0 for all n>0. Indeed, all E_i are W-acyclic, and repeated
long exact Tor sequences, starting at the right end, give the assertion.
The analogous statement holds with module sides reversed.

There is a stronger test for thick membership. Let (W_m) be any family
of right modules for which Tor_n(W_m,V)=0 for every m and every n>0.
Every fixed object E of thick(R direct_sum V) has a bound L_E such that

    H_n(W_m derived_tensor_R E)=0 for every m and n>L_E.      (2)

This follows directly from the definition of thick: the property of
having such a uniform bound contains R and V and is closed under shifts,
cones, finite sums, and direct summands. A family with arbitrarily late
nonzero Tor against X therefore proves nonmembership in the thick
subcategory, not merely failure of a particular finite coresolution.

## Explicit detecting families

Write T(rho) for the right module with basis t_0,t_1,t_2 and actions

    t_i x=t_(i+1),  t_0 y=rho t_1,  t_1 y=2rho t_2,

where actions leaving the indicated basis range are zero. Write L(sigma)
for the left module with basis l_0,l_1,l_2 and actions

    x l_i=l_(i+1),  y l_0=sigma l_1,  y l_1=(sigma/2) l_2.

For m>=0 put

    W_m=T(6*8^(-m)),              Z_m=L(8^m).

Then for every n>0,

    Tor_n(W_m,V)=0,              Tor_n(U,Z_m)=0,              (3)

while both Tor_n(W_m,X) and Tor_n(Y,Z_m) have dimension

    1 if n is in {2m,2m+1}, and 0 otherwise.                 (4)

In (4) degree zero is excluded. In particular m=0 gives a nonzero first
Tor on both sides, enough to obstruct the finite coresolutions. Letting
m grow and applying (2) gives the two assertions in (1).

## Proof of the all-degree formulas

The right linear module T(rho) has a minimal resolution with odd and
even differentials, respectively,

    H_(rho*8^j)=y-rho*8^j x,
    K_(rho*8^j)=y²+4rho*8^j yx+8(rho*8^j)²x²,   j>=0.

Exactness was proved by multiplication and image dimensions in the
preceding construction. On X the two successive coefficients of H_r
are 6-r and 3-r. For r=6*8^(j-m), the first vanishes exactly when j=m,
and the second never vanishes. Thus H_r has rank one at j=m and rank
two otherwise. Meanwhile

    K_r|X=(18+12r+8r²)J²

has rank one for every one of these positive rational parameters.
Each rank drop of the differential in degree 2m+1 contributes one
dimension of homology in degrees 2m and 2m+1, proving the first formula
in (4). On V the same differentials have ranks two and one for every
nonzero r, proving the first vanishing in (3).

For Y the odd parameters are r=8^j. On Z_m the two successive
coefficients of H_r are 8^m-r and 8^m/2-r. Only the first can vanish,
and it vanishes precisely at j=m. The coefficient of K_r on J² is

    (8^m)²/2 + 2r*8^m + 8r² > 0.

This proves the second formula in (4). Finally, the alternating
differentials in the resolution of U are

    F_lambda=y-lambda x²,
    G_lambda=y²+16lambda yx²,       lambda=64^j.

On every Z_m, F_lambda has rank two and G_lambda has rank one, since
y²=(8^m)²J²/2 and yx²=0. Their tensor complex is exact in every
positive degree, proving the remaining assertion in (3).

The same witnesses exclude X from thick(R direct_sum V_mu) for every
rational quadratic left parameter mu: H_r still has rank two and K_r
rank one on V_mu. Thus changing that parameter to improve a Morita
pairing does not remove this obstruction.

## Exact finite check

The expanded [verifier and manifest](../../../results/extension-conjecture-proof/quantum-nine-tor-packet.md)
check (3)--(4) for m=0 through degree 2 and m=4 through degree 10,
in addition to the original four Tor identities through degree 12.
All 96 dimensions match the assertions over Q. These finite checks
validate the encoded modules; the explicit resolutions and rank argument
above prove the unbounded statements.

## Canonical implications

- Strengthen Claim 99 to distinguish its valid opposite Tor identities
  from the impossible finite-prefix compatibility of these specific
  modules. Retain the example as a reusable obstruction to sufficiency
  of the Tor identities alone.
- Apply the finite-coresolution test before designing further corner
  pairings. A new proposal must also explain how its tails are built
  from the bridges and projectives.
- The Extension Conjecture and the refutation campaign remain open.
