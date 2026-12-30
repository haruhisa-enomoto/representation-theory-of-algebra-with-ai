# A finite source diagonal resolution: obstruction and coherent repair

Date: 2026-10-24T05:57:33+09:00
Agent: /root/geometric_orientation; recorded by /root
Status: proved/agent; not independently audited or owner-checked.
All arguments work over every field. No universal construction is claimed.

## 1. The source diagonal resolution is already finite

Use the five-dimensional cyclic algebra from the [selective-repair note](2026-10-24-053139-selective-rees-repair-and-necessary-terminal-torsion.md):

    A=kQ/(ab),   a:0->1,   b:1->0,   c=ba!=0,

where products are compositions. Its basis is e_0,e_1,a,b,c. The product
ab and all paths of length three vanish. As previously constructed,
`rad(Ae_0) ~= Ae_1` and `rad(Ae_1) ~= S_0`; hence gldim A=2.
Put E=k e_0 direct_sum k e_1.

Here is an explicit finite A-bimodule resolution of the diagonal:

    0 -> Q_2 --d_2--> Q_1 --d_1--> Q_0 --mu--> A -> 0,

where

    Q_0=(Ae_0 tensor e_0A) direct_sum (Ae_1 tensor e_1A),
    Q_1=(Ae_1 [a] e_0A) direct_sum (Ae_0 [b] e_1A),
    Q_2=Ae_1 [ab] e_1A.

All tensors in this display are over k. Brackets denote formal bimodule
generators, not elements of A. The maps are

    mu(x tensor y)=xy,
    d_1(x[v]y)=xv tensor y-x tensor vy,   v=a,b,
    d_2(x[ab]y)=x[a]by+xa[b]y.                     (1)

Each term is A^e-projective. Their dimensions are

    dim Q_2=4,    dim Q_1=12,    dim Q_0=13.

For completeness, exactness follows directly. The relations d_1 impose
the arrow-balancing identities, so moving the arrows in a path across a
tensor shows `Q_0/im d_1 ~= A`. Thus d_1 has rank eight. The equation
d_1 d_2=0 follows by cancellation and ab=0. For x in {e_1,b} and y in
{e_1,a}, the [a]-components of d_2(x[ab]y) are

    [a]b,    b[a]b,    [a]c,    b[a]c.

They are four distinct basis vectors of the [a]-summand. Hence d_2 is
injective. Dimension comparison proves exactness in Q_1 as well.

Thus the stronger proposed input—a finite source A^e-projective
resolution with its maps—is available here, not merely finite simple
resolutions or a list of ordinary syzygies. As a right A-module
resolution of the projective module A it splits, so tensoring it with
any left A-module also gives a finite source projective resolution.

## 2. A source boundary moves one filtration degree deeper

Give a,b filtration depth one and c depth three:

    F^1 A=span(a,b,c),
    F^2 A=F^3 A=span(c),    F^4 A=0.

Let R=R_F(A), with t of degree -1, and write

    alpha=a/t,    beta=b/t,    gamma=c/t^3.

Then beta alpha=t gamma and alpha beta=0. Use the convolution
filtration on the bimodule coefficients, assign [a],[b] degree one
and [ab] degree two, and form the Rees version of (1). Its terms are
projective over `R tensor_(k[t]) R^op`; tensor products below are over
k[t]. The differential uses alpha,beta in place of a,b.

Consider the homogeneous elements

    z=beta[a]+[b]alpha,                            degree 2,
    w=gamma tensor e_0-e_0 tensor gamma,            degree 3.

Direct substitution in (1) gives

    d_1 z=t w.                                    (2)

The middle terms cancel:

    d_1(beta[a])=t gamma tensor e_0-beta tensor alpha,
    d_1([b]alpha)=beta tensor alpha-e_0 tensor t gamma.

Equation (2) is the exact filtration defect. Its ordinary specialization
at t=1 is a legitimate boundary in the finite source resolution. It is
not a boundary at the same degree after passing to the special fibre.

Indeed B=R/tR has radical square zero, with radical basis alpha,beta,gamma
in degrees 1,1,3. The initial class of z is a cycle in degree two. It is
not an image of d_2: the only degree-two relation generator [ab] is at
vertex 1, while z is at vertex 0, and degree-zero multipliers cannot
change those endpoints. The initial class of w is a nonzero cycle in
Q_0, since multiplication sends it to zero. It is not in im d_1:
degree-three elements of Q_1 have radical coefficients on both sides
of a degree-one generator, and both products in d_1 then vanish.

Thus the source complex already has explicit special-fibre homology in
two adjacent homological degrees. No missing ordinary source module or
missing source map explains it: z,w and equation (2) are present in the
finite source diagonal data.

## 3. Why unrestricted cone attachment loses the source order

At the fixed bad filtration, a natural saturation step adds a degree-three
generator [c] to Q_1 with differential d_1[c]=w. To keep the next chain
equation, one must then kill the new relation

    z-t[c],

which lies in homological degree one and internal degree two. Its
special-fibre boundary is beta[a]+[b]alpha: the new initial relation
is ba=0. The old relation ab=0 remains. Their alternating overlaps have
no bounded length. The radical loop gamma supplies further such words.

This statement can be made independent of a chosen rewriting algorithm.
For the augmented algebra B with semisimple part E, the normalized
relative bar complex computing Tor_B(E,E) has terms

    J_B tensor_E ... tensor_E J_B,

with n factors in degree n. Every bar differential multiplies adjacent
radical factors and is zero because J_B^2=0. Composable alternating
alpha,beta tensors exist in every degree, as do gamma tensors. Therefore

    Tor_n^B(E,E)!=0 for every n>=1.                 (3)

No finite projective strictification of the diagonal complex can exist
at this fixed special fibre. If it did, reduction modulo t would give
a finite B^e-projective resolution of B. As a right B-module resolution
of B it splits; tensoring with any left B-module would then bound that
module's projective dimension, contradicting (3).

Consequently, a finite source diagonal resolution alone cannot supply
an acyclic order on the required filtered corrections. A new correction
can occur at the same source homological degree and create arbitrarily
high special-fibre dependencies. Adding the ordinary images of the
finitely many source differentials does not address equation (2).

## 4. A coherent depth change repairs the whole diagonal complex

There is nevertheless a finite repair in this example. Replace F by G:

    G^1 A=span(a,b,c),
    G^2 A=span(b,c),
    G^3 A=span(c),    G^4 A=0.

Write S=R_G(A). Keep alpha,gamma and set beta'=b/t^2, so

    beta=t beta',    beta'alpha=gamma,    alpha beta'=0.

For the new diagonal complex, give [a] degree one, [b] degree two,
and [ab] degree three. Define

    d_1[a]=alpha tensor e_0-e_1 tensor alpha,
    d_1[b]=beta' tensor e_1-e_0 tensor beta',
    d_2[ab]=[a]beta'+alpha[b].                      (4)

These are the same finite source maps with compatible new weights. They
form an exact diagonal resolution: S is isomorphic to A tensor k[t]
using the homogeneous arrow copies alpha,beta', and (4) is exactly the
resolution (1) extended to k[t]. All its terms are k[t]-free, so its
specialization at t=0 is also exact.

The formerly missing boundary is now obtained with no t factor:

    d_1(beta'[a]+[b]alpha)
       =gamma tensor e_0-e_0 tensor gamma=w.       (5)

Both sides of (5) have degree three. No new [c]-generator or extra
relation generator is necessary. This is a simultaneous repair of all
simple resolutions through the diagonal, not only the earlier selected
simple calculation.

## 5. Explicit comparison and its finite torsion correction

Basechange the old Rees complex to S on both sides. There is a chain map
from this old basechanged complex to the good complex (4), equal to

    identity on Q_0,
    [a]_old |-> [a]_good,
    [b]_old |-> t[b]_good,
    [ab]_old |-> t[ab]_good.                       (6)

All maps in (6) have degree zero. For the second differential,

    [a]_old beta+alpha[b]_old
       |-> t([a]_good beta'+alpha[b]_good),

so (6) really is a chain map; it also commutes with d_1 because
beta=t beta'. Each term map is injective.

Its cokernel complex has just two nonzero terms: the good relation
summand modulo t in homological degree two and the good [b]-summand
modulo t in degree one. The induced differential is

    x[ab]y |-> x alpha[b]y.                        (7)

The [a]-component vanishes in the cokernel because the comparison on
that summand is the identity. Map (7) is injective: the left-module map
`B_G e_1 -> B_G e_0`, x|->x alpha, sends the basis e_1,beta' to the
independent elements alpha,gamma. Tensoring over k with e_1 B_G
preserves injectivity. The remaining cokernel is

    S_0 tensor_k e_1 B_G <2>,

with the tensor carrying its inherited internal grading. Thus the
change is controlled by an explicit finite torsion correction. It is
not obtained merely by appending all special-fibre cycles at the old
weights; the b-column and its relation column have been rescaled
coherently so that (5) replaces (2).

## 6. Exact residual obligation for a source-based auxiliary construction

This example distinguishes the useful source input from the missing
construction. Finite global dimension supplies finite ordinary
resolutions, and in this case even the finite diagonal complex (1).
Their maps do not supply decreasing filtrations after degeneration:
equation (2) generates the correction cycle described in Section 3.

The successful operation is a coordinated change of filtration degrees
and projective-generator shifts that preserves the chain equations and
restores the saturated image in (5). A general construction from a
finite source diagonal resolution would need to produce such coordinated
changes, or finite cone corrections with an independently decreasing
order, while controlling the new defects introduced in adjacent maps.
Source homological degree does not supply that order: the explicit
degree-two correction creates dependencies in every higher target degree.

For [Claim 86](2026-10-24-053139-finite-correction-criterion-with-auxiliary-lattices.md) specifically, one must turn these correction modules into
actual filtrations by earlier auxiliary lattices and their t-truncations,
including the maps. The finite source resolution and its ordinary image
modules do not by themselves provide those filtrations. No universal
construction achieving that step is proved here. The good filtration
shows why the fixed-filtration obstruction is not a prohibition on
selective repair.

No computation or data output is used.

The [source-minor criterion](2026-10-24-055733-source-minors-certify-strict-weighted-degeneration.md) expresses simultaneous strictness as finite linear conditions; it does not assert their universal feasibility.
