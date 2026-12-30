# A nine-dimensional corner with compatible Tor tails

Date: 2026-10-08T00:57:08+09:00
Agent: /root
Status: proved/agent; constructing argument

Follow-up: the [finite-prefix obstruction](2026-10-08-012803-tor-tests-obstruct-the-quantum-packet-prefix.md)
proves that the specific X and Y below cannot have the bridge coresolutions
required for this construction. The Tor formulas remain valid; the
realization problem identified here has a negative answer for this packet.

## What this constructs

Over Q put

    R=Q<x,y>/(x³,y³,xy-2yx).

There are explicit three-dimensional right modules U,Y and left modules
V,X such that, for every n>0,

    dim Tor_n^R(U,V)=2,
    Tor_n^R(U,X)=Tor_n^R(Y,V)=Tor_n^R(Y,X)=0.                 (1)

All four modules have infinite projective dimension. Their resolutions
have one copy of R in each degree, and their even syzygies move through
pairwise nonisomorphic three-dimensional modules.

Thus this ordinary finite-dimensional complementary corner supports both
an infinite bridge Tor tail and all three Tor vanishings required of the
opposite escaping tails in Claim 24. This overcomes the particular Tor
obstruction in Claim 98, where the two regular quantum-exterior bridges
necessarily had bounded Tor.

It does not construct the ambient algebra A or its simple module. In
particular, the finite U- and V-coresolutions in Claim 24 and their origin
in an actual minimal resolution of a looped simple are not supplied here.
Those are the remaining construction problem, not a consequence of (1).

## The modules

Use bases indexed by 0,1,2. For both right modules, x shifts the basis to
the right: u_i x=u_(i+1) and y_i x=y_(i+1), with index-three terms zero.
Their y-actions are

    U: u_0 y=u_2,       u_1 y=u_2 y=0;
    Y: y_0 y=y_1,       y_1 y=2 y_2,       y_2 y=0.

For both left modules, x also raises the index, so x v_i=v_(i+1) and
x xi_i=xi_(i+1). Their y-actions are

    V: y v_0=2 v_2,     y v_1=y v_2=0;
    X: y xi_0=6 xi_1,   y xi_1=3 xi_2,     y xi_2=0.

These matrices satisfy x³=y³=0 and xy=2yx. The distinction between left
and right actions matters: the successive nonzero y-coefficients of Y
are 1,2, whereas those of X are 6,3.

The monomials y^i x^j, 0<=i,j<=2, form a basis of R. Extracting the
coefficient of y²x² gives a nondegenerate associative bilinear pairing:
each monomial has a complementary monomial whose product is a nonzero
scalar multiple of y²x². Hence R is Frobenius and therefore self-injective.
It is local, of dimension nine. The four three-dimensional modules are
nonprojective, so they have infinite projective dimension on their
respective sides.

## Two explicit resolutions

For a nonzero scalar lambda define

    F_lambda = y-lambda x²,
    G_lambda = y²+16 lambda yx².

Multiplication in R gives

    F_lambda G_lambda=0,       G_lambda F_(64 lambda)=0.      (2)

The right-module maps given by left multiplication by F_lambda and
G_lambda have image dimensions six and three, respectively. For the
first, R/F_lambda R has basis 1,x,x² and the indicated quadratic y-action.
For the second, G_lambda, G_lambda x, G_lambda x² are a basis of the
image: G_lambda y=64 lambda G_lambda x² and their leading terms are
y²,y²x,y²x². Thus (2) and dimension counting prove exactness of

    ... --F_4096--> R --G_64--> R --F_64--> R
        --G_1--> R --F_1--> R -> U -> 0.                     (3)

For a nonzero scalar rho put

    H_rho = y-rho x,
    K_rho = y²+4 rho yx+8 rho² x².

Here

    H_rho K_rho=0,       K_rho H_(8 rho)=0.                  (4)

The first product is y³-8 rho³ x³ before applying the defining relations.
The second product is y³-64 rho³ x³. Again the two image dimensions are
six and three: R/H_rho R has basis 1,x,x²; and K_rho, K_rho x, K_rho x²
span the second image, with K_rho y=8 rho K_rho x. Consequently

    ... --H_64--> R --K_8--> R --H_8--> R
        --K_1--> R --H_1--> R -> Y -> 0                     (5)

is exact. All displayed differentials are radical maps, so these are
minimal resolutions.

More explicitly, the odd differentials of (3) are F_(64^j) and the even
differentials are G_(64^j), for j>=0. Those of (5) are H_(8^j) and K_(8^j).
The even syzygies of U and Y are respectively R/F_(64^j)R and
R/H_(8^j)R. These parameters distinguish the modules: an isomorphism
commuting with the single size-three x-block has a nonzero constant
coefficient, and the y-action on its cyclic generator then forces equality
of the parameters. Thus neither resolution is eventually periodic.
The left-module analogues use R^op and the scaling factors 1/64 and 1/8,
which give the same nonperiodicity conclusion for V and X.

## Tensoring with the proposed bridges and tails

On a three-dimensional left module write J for the operator x. It has
rank two and J² has rank one.

On V, y=2J². Thus in (3) the operators F_(64^j) have rank one, since

    F_(64^j)|V = (2-64^j)J²,

and every G_(64^j) is zero. The coefficient never vanishes for j>=0.
The homology in every positive degree therefore has dimension two.
This proves the first part of (1).

On X, the operator F_lambda takes xi_0 to 6 xi_1-lambda xi_2 and xi_1
to 3 xi_2, so it has rank two for every lambda. The operator G_lambda
is 18J², of rank one. The complex condition from (2), together with
these ranks, makes the tensor complex exact in every positive degree.
Hence Tor_n^R(U,X)=0.

For (5) tensored with V, the operators are

    H_rho|V = 2J²-rho J,       K_rho|V=8 rho² J².

They have ranks two and one for rho=8^j. This proves Tor_n^R(Y,V)=0.

Finally, on X the two successive nonzero coefficients of H_rho are
6-rho and 3-rho. Neither is zero when rho=8^j, j>=0. Also

    K_rho|X=(18+12 rho+8 rho²)J².

Its coefficient is positive over Q. The alternating ranks are again two
and one, so Tor_n^R(Y,X)=0. This completes the all-degree proof of (1).

The same calculation allows replacement of V by V_mu with y=mu J².
For every rational mu, Tor_n^R(U,V_mu) remains nonzero in every positive
degree, and Tor_n^R(Y,V_mu)=0. Away from mu=64^j the first Tor dimension
is always two; a resonant zero differential only increases it. In
particular mu=1/64 is available when corner-pairing compatibility requires
that parameter.

## Computation and the remaining realization problem

The QPA verifier checks all four Tor dimensions for degrees 1 through 12,
using Ext with the right duals of V and X. It also checks the alternating
three- and six-dimensional source syzygies and their cyclic tops. The
[computation manifest](../../../results/extension-conjecture-proof/quantum-nine-tor-packet.md)
records the exact matrices, command, and local output. The finite check
supports the encoding; (2)--(5) and the rank calculation prove the
unbounded statement.

To obtain an Extension counterexample from this corner, it is still
necessary to construct a finite marked corner, compatible actions and
pairings, and the actual finite resolution prefix of its simple. The
prefix must lead to X and Y, or to other tails with the same required
properties. Arbitrary algebra attachments do not do this automatically.

The explicit package gives a concrete alternative to the quantum-exterior
regular-bridge route. It separates the infinite Tor between U and V from
the exact tensor complexes against X and Y, inside one small ordinary
algebra. It does not settle the Extension Conjecture.

## Canonical implications

- Record the explicit compatible Tor package as Claim 99.
- Continue the refutation campaign at the finite-prefix realization step;
  the infinite bridge Tor and opposite-tail vanishings need not be sought
  in the excluded four-dimensional regular corner.
- Keep the campaign goal active and the conjecture open.
