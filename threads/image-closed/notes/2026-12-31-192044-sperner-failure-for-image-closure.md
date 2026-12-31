# Failure of Sperner and strong Sperner for image closure

Date: 2026-12-31T19:20:44+09:00
Agent: Codex (constructing agent)
Status: proved/agent, no independent audit or owner check

**Theorem.** Over every field there are representation-finite
finite-dimensional algebras A for which L_I(A) is not Sperner.
Strong Sperner already fails among direct products of equioriented
paths and a three-vertex bound quiver with a loop.

This refutes S-I (Claim 25) in its stated generality. The proof gives
an asymptotic family. It uses disconnected algebras. It makes no
assertion of nonunimodality.

For a graded finite poset P write F_P(t) for the polynomial counting
elements by rank, and for an upset U write

    p_U(t) = F_U(t)/F_P(t),     t>0,

using the ranks in P throughout. This is the probability of U when
points have weights t to the power of their ranks.

## 1. From two weighted probabilities to an antichain

Write μ_F(t) for the weighted mean rank tF'(t)/F(t), σ_F(t) for
the standard deviation, and define

    H_F(t) = log F(t) − μ_F(t) log t.

We use natural logarithms. In logarithmic coordinates θ=log t,
the first and second derivatives of log F(exp θ) are μ_F and σ_F².
Thus μ_F is strictly increasing for a nonconstant rank distribution
and the derivative of H_F with respect to θ is −θσ_F².

**Product test.** Suppose P and R are image lattices of
representation-finite algebras over the same field and F=F_R has
positive coefficients in degrees 0 and 1. Suppose an upset U in P
and two numbers 0<q<1<v satisfy

    H_F(q) = H_F(v),          p_U(q) > p_U(v) > 0.                 (1)

Then a product P^s × R^M fails strong Sperner, and its product with
a suitable finite chain fails Sperner.

Products are realized by products of algebras, since subcategories
and image closure decompose componentwise. We prove the test in detail.

For a fixed nonzero polynomial D with nonnegative coefficients,
a fixed t>0, and integers b=Mμ_F(t)+O(1), we have

    [z^b] D(z) F(z)^M
       = D(t) exp(M H_F(t)) t^(−(b−Mμ_F(t)))
          / (σ_F(t) sqrt(2πM)) · (1+o(1)).                       (2)

Indeed for D=1 divide the coefficient by F(t)^M t^(−b). The result
is the Fourier integral of φ(x)^M exp(−ibx) over [−π,π] with measure
dx/(2π), where i²=−1 and φ(x)=F(t exp(ix))/F(t).
Its modulus away from zero decays exponentially in M because
the distribution includes 0 and 1. At zero,

    log φ(x) = i μ_F(t)x − σ_F(t)² x²/2 + O(|x|³).

On setting x=y/√M the bounded rank displacement drops out of the
limit, and near zero an integrable bound exp(−c y²) follows from
the same expansion. Gaussian integration gives (2), uniformly for
bounded displacements. Summing over the finitely many terms of D
proves the formula as written.

Choose s so that (p_U(q)/p_U(v))^s > v^4. Write a_i for the rank
sizes of P^s × R^M and b_i for the sizes of its upset U^s × R^M.
Take

    j = floor(Mμ_F(q)),       δ = j−Mμ_F(q),
    B = (F_P(v)/F_P(q))^s σ_F(q)/σ_F(v),
    k = floor(Mμ_F(v) + log_v(B q^δ) − 1).

The displacement of k from Mμ_F(v) stays bounded, and j<k for
large M. Formula (2) with D=F_P^s and the entropy equality in (1)
give

    a_k/a_j = B q^δ v^(−(k−Mμ_F(v))) · (1+o(1)).

The factor before the error lies in [v,v²). In particular
1 < a_k/a_j < v³ for all large M. Applying (2) also to D=F_U^s
gives b_j/a_j → p_U(q)^s and b_k/a_k → p_U(v)^s. Hence

    a_j < a_k,                    b_j > b_k.                     (3)

Take all rank levels of size at least a_j except level j, say m
levels. This is a choice of the m largest levels and includes k.
Replace their upset points at k by the upset points at j. The new
family is strictly bigger by (3). A chain on m+1 points in it
would have to use both j and k and would go from inside the upset
to outside it. Thus strong Sperner fails.

For clarity, this also gives the required antichain. In the product
with a chain on m elements, assign each point of this larger family
the chain coordinate m minus the maximum length, in points, of a
chain in the family ending there. The coordinates lie between 0 and
m−1 and decrease strictly on comparable pairs. This antichain beats
the largest product rank since that rank has size at most the sum of
the m largest original levels. For m≥2 the chain is the image lattice
of k[x]/(x^(m−1)), whose closed supports are the initial segments
in indecomposable length order. For m=1 omit this factor.

## 2. The two sides of the rank distribution of a path

Let R_n=L_I(k(1→⋯→n)), with rank polynomial F_n and N=n(n+1)/2.
We will show for 0<w<1 that

    lim H_(F_n)(w²)/n = lim H_(F_n)(1/w)/n
      = −2 log(1−w) − 2w log(w)/(1−w).                            (4)

Consequently the unique v_n>1 with H_(F_n)(v_n)=H_(F_n)(w²)
tends to 1/w. Indeed, H_(F_n) decreases strictly on (1,∞) from
its maximum to zero because the top level is a singleton. The
right side of (4) increases strictly in w, its derivative being
−2 log(w)/(1−w)². Values on either side of 1/w therefore bracket
v_n for large n.

Here are elementary rank estimates proving (4). Use the equioriented
interval model and the safe-start construction of
[type-a-pretorsion-combinatorics:1](../../type-a-pretorsion-combinatorics/notes/2026-08-11-211908-second-kind-q-gandhi-image-closed-theorem.md).
We recall the argument to specify the transfer. The indecomposables
are the intervals [a,b]. An interval is generated when a selected
interval has the same left end and reaches at least as far, and
cogenerated by the dual condition at its right end. These tests follow
from the simple top and socle and the maps of intervals. Thus the
closed supports are the families closed under nonempty intersection.

### High ranks

For 0<t<1 we have

    lim (1/n) log(t^N F_n(1/t)) = −2 log(1−t).                    (5)

In the triangular array (a,b) first remove from each row the suffix
after its last selected cell, or the whole row if it is empty. In
each column the remaining missing cells form an initial segment of
the surviving rows. Otherwise the intersection of an earlier selected
interval in that column and a selected interval reaching far enough
in the later row would fill the gap. Thus the support is encoded by
2n nonnegative integers summing to the number of missing cells.
The weighted count is at most (1−t)^(−2n).

For a fixed D and n>2D, in each row D<a≤n−D remove independently
0 through D cells from the right end. In each column D<b≤n−D remove
independently 0 through D cells from the top. These changes use
disjoint cells. They give distinct intersection-closed families
since a surviving pair certifies the necessary row and column
bounds for its intersection. The count is at least
(1+t+⋯+t^D)^(2(n−2D)). Take n to infinity and then D to infinity.

### Low ranks

For 0<t<1 we claim

    lim (1/n) log F_n(t) = −2 log(1−√t).                          (6)

For a family on [m] a start a in [m+1] is safe when every selected
[b,c] containing a also has [a,c] selected. The intervals ending at
m+1 can be added at any subset of the safe starts, and only there.
The new point m+2 is safe. If the subset is nonempty, the old safe
starts lost are exactly those omitted after the first chosen start.
The empty choice loses none. Thus the number h of safe starts,
initially 1, moves to h+1−d with weight

    w_d(h) = 1_(d=0) + ∑_(b≥0, b+d≤h−1) binom(b+d,d)t^(1+b).

Here b and d count the chosen and omitted starts after the first
choice. For fixed d the weights increase to
w_d=1_(d=0)+t/(1−t)^(d+1). Write

    Φ(z) = ∑ w_d z^d = 1 + t/(1−t−z).

Since the total loss over n steps is at most n, the count is at
most (Φ(z)/z)^n for 0<z<1−t. The minimum occurs at z=1−√t and
equals (1−√t)^(−2) before taking the nth power.

For the reverse bound fix H≥3, take H initial empty steps, and
put Φ_H(z)=∑ w_d(H)z^d. Consider the remaining l=n−H losses with
sum l. Every such sequence can be cyclically rotated so that each
prefix has total loss at most its length, by starting after a maximum
of the partial sums of d−1. These rotated sequences keep the height
at least H, so their weights are at least the products of the
w_d(H). Cyclic invariance of these products gives the lower bound

    F_n(t) ≥ [z^l] Φ_H(z)^l / l.

The lth root of the numerator tends to min_(z>0) Φ_H(z)/z by
(2) at the unique tilt of mean one. Such a tilt exists since the
polynomial has all degrees 0 through H−1. These minima converge
to Φ(1−√t)/(1−√t). Indeed on compact subintervals of (0,1−t) the
polynomials and their derivatives converge to Φ and Φ′. The signs
of zΦ′(z)−Φ(z) on either side of its zero therefore bracket the
minimizers of the polynomials. This proves (6).

Apply (5) and (6) with θ=log of the rank weight. The normalized
logarithms are convex functions of θ, subtracting Nθ/n on the
positive side. Their derivatives converge to those of the displayed
limits, since left and right secant slopes trap the derivative and
the limits are differentiable. Subtracting θ times the derivative
cancels the linear correction and gives (4).

## 3. A three-vertex component and its upset

Let B_r have quiver

    a --α--> c --β--> b,       with a loop x at c,

and kill x^r, α followed by x, and x followed by β. The path from
a through c to b is allowed. In module coordinates the central space
is a nilpotent operator X, with X^r=0, Xα=0 and βX=0.

The indecomposables are S_a, S_b and four families V_l,W_l,Y_l,T_l
for 1≤l≤r. Each has one central Jordan chain of length l. The optional
left space is one-dimensional and maps to the bottom vector. The
optional right space is one-dimensional and receives the top
coordinate. In order the families have neither end, just the left,
just the right, or both ends.

To see this, split off the kernel of α and a complement to the image
of β at the leaf vertices. The remaining data on a central space E
are subspaces in ker X and E/XE, the image of the incoming map and
the kernel of the induced outgoing map. Grade these two ambient
spaces by lengths of Jordan blocks. A shear from a shorter block to
a longer one induces the elementary shear from its socle to the
longer socle and is invisible on tops. In the reverse direction
one can shear tops without changing socles. Explicitly, map the
shorter generator to X to the power of the length difference times
the longer generator, or map the longer generator to the shorter
generator, and add the resulting off-diagonal map to the identity.
Thus we can independently make each subspace graded. For the
socles, project first to the shortest length and shear away the
longer components of a lifted basis of the projection, then proceed
on the kernel. For the tops use the reverse order. At each fixed
length identify top with socle by X^(l−1) and choose a common
adapted basis for the two subspaces, starting with their intersection.
This splits the representation into the stated blocks. Their
endomorphisms are polynomials in X, with any leaf maps determined by
the constant term, so all are indecomposable. This also proves
representation finiteness over every field.

Take P=L_I(B_r) and let U consist of supports containing T_1.
The leaf simples are independent choices. Indeed S_a is injective,
S_b projective and neither can contribute to generating a top or
detecting a socle of the other indecomposables. Their common
factor (1+t)² thus cancels from p_U(t).

### Closed supports on the four families

Let a_0,p be the least and greatest lengths of selected W or T
blocks, and let b_0,q_0 be the analogous bounds for Y or T.
An empty side has maximum 0 and its interval is empty. Below, the
two maxima are written p and q_0 to distinguish the latter from
the rank weight in (1).

The complete rules are the following.

* V_l is forced by any longer block or by W_l and Y_l together.
* The W indices include [a_0,p) and the Y indices include [b_0,q_0).
* The T indices include (max(a_0,b_0), min(p,q_0)] when both
  sides are present.

Here and throughout endpoints defined from the support must actually
be attained. In particular T indices automatically lie in the
intersection of the two closed intervals.

To prove the rules, test a missing block by Gen ∩ Cogen. A sum of
maps generates exactly when it covers each simple top coordinate.
A map into a sum is monic exactly when it detects each simple socle
coordinate. Each relevant coordinate has multiplicity one. For
central Jordan chains, reaching the top requires source length at
least the target length and detecting the socle requires target
length at least the source length. At equal length both tests amount
to an isomorphism of central chains. At unequal lengths the proper
quotient kills the bottom and the proper inclusion misses the top.

For a missing V_l any longer block therefore gives both tests.
At equal length generation requires Y_l and cogeneration requires
W_l. For a missing W_l, its left top needs a left-equipped source
of length at most l. Its central socle needs a left-equipped target
of length strictly greater than l, since T_l at equal length has
a nonzero outgoing map. Such a longer block also generates the
central top if present. This gives the half-open interval rule and
duality gives the Y rule.

For a missing T_l its left top needs a strictly shorter left-equipped
source, since a source of equal length would have to carry the right
map too. Its right socle dually needs a strictly shorter right-equipped
target. For l>1 the central top needs a right-equipped source of
length at least l, and the central socle a left-equipped target of
length at least l. The obvious central projections and inclusions with
the indicated leaf maps suffice in all cases. For l=1 the strict
shorter conditions are impossible. This proves precisely the third
rule.

## 4. Computing the two limiting probabilities

Let A_r(t) count all closed supports with the leaf choices omitted
and A_r^*(t) those containing T_1. In intermediate series a star
always means that T_1 is required. For m≥1 let K_m(t) count the
choices of W,Y,T satisfying their interval rules with max(p,q_0)=m,
and D_m(t) those choices also containing W_m and Y_m together.
Use K(y,t)=∑_(m≥1) y^m K_m(t), and similarly D,K^*,D^*.

A choice at maximum m forces V_1 through V_(m−1). One can take
the V prefix up to any length from m through r. Stopping at m−1
is possible precisely for the choices outside D_m. When both sides
are empty take any V prefix. Summing over r≥0, with A_0=1 and
A_0^*=0, gives

    (1−z) ∑ A_r(t) z^r
       = (1+K(zt,t))/(1−zt) + (K(zt,t)−D(zt,t))/t.               (7)

For the starred formula put stars on A,K,D and remove the 1 in
the numerator. These are ordinary formal generating functions.

The needed rational functions are short. Put

    C = yt / ((1−y)(1−yt)),
    L = y(1+yt) / ((1−y)(1−yt)),
    J = (1+t)² + 2yt·t(1+t)/(1−yt).

Then

    K   = 2C + 2C² + L [ t²(1+yt)/(1−yt) + J t(1+yt²)/(1−yt³) ],
    D   = L t²(1+t)/(1−yt³),
    K^* = y J t/(1−yt³),
    D^* = y t³/(1−yt³).                                         (8)

Here is a derivation. One nonempty side gives 2C by summing nonempty
intervals by right endpoint and size. Two disjoint nonempty intervals
give 2C², translating the higher interval down by the end of the lower
one. For overlapping intervals use symmetry to take p≥q_0, counting
strict inequality twice. Put

    d=max(a_0,b_0),       h=q_0−d,       e=p−q_0.

The W,Y indices below the two maxima contribute
t^(2h+e+|a_0−b_0|), and the T indices strictly above d contribute
t^h. The remaining choices concern W_p, Y_(q_0), and T_d. The
factor y^p is y^(d+h+e). Summing y^d t^|a_0−b_0| over the two
minima gives

    ∑_(d≥1) y^d (1+2t+⋯+2t^(d−1)) = L.

Here the parenthesis is 1 for d=1. When T_(q_0) is absent, h=0,
T_d is absent and both endpoints are compulsory. This gives
t²(1+yt)/(1−yt) after summing e with the symmetry multiplicity.
When T_(q_0) is present the endpoint choices have weight (1+t)²
for e=0 and t(1+t) for e>0, giving J. For h=0 one must choose T_d,
while for h>0 it is optional, giving

    t + (1+t)∑_(h≥1)(yt³)^h = t(1+yt²)/(1−yt³).

This proves K. For D take e=0, force both endpoints and leave T_d
optional for every h. For the starred versions take d=1 with both
minima 1, require T_d and sum h≥0. This proves (8).

### A weight below one

At 0<t<1 all terms on the right of (7) have radius of convergence
in z greater than one. Taking z=1 there gives the limit of A_r(t),
since its coefficients before dividing by 1−z are the successive
differences. Substitution in (8) and cancellation yield

    lim A_r(t)   = (1+t−2t²+3t³+6t⁴−4t⁵+t⁶) / ((1−t)^5(1+t)²),
    lim A_r^*(t) = t(1+2t−t²)(1−t+t²) / ((1−t)³(1+t)(1+t²)).

### A weight above one

At t>1 the unique possible nearest pole of the generating functions
for A_r and A_r^* is the simple pole z=t^(−4), coming from
1−yt³ at y=zt=t^(−3). It really occurs. In the starred series
K^* has positive numerator at this point, as does K^*−D^* because
J>t². The ratio of the pole coefficients of K and K^* is

    (L/y)(1+yt²) = (L/y)(1+t^(−1))     at y=t^(−3).

The ratio for D and D^* is identical. Thus the same ratio applies
to the full series in (7). Subtracting the simple pole leaves
a rational function of strictly larger radius, so the limit of the
starred to unstarred coefficient ratio is its reciprocal. With
w=1/t this gives

    lim p_U(1/w) = (1−w)(1−w³)/(1+w²).                            (9)

## 5. Conclusion

Take w=4/5. From the low-weight formulas and (9),

    lim p_U(16/25) = 1422751824/23076756301
                    > 61/1025 = lim p_U(5/4).

Both limits are in the loop length r. Fix any sufficiently large
r so that the strict inequality holds already for B_r. Now take n
large. By (4) the equal-entropy weight v_n for the path R_n at
q=16/25 tends to 5/4. Continuity of the fixed polynomial ratio for
B_r gives p_U(16/25)>p_U(v_n). This proves (1).

In particular, after fixing r,n in that order, choose s as in §1.
For all sufficiently large M the direct product of s copies of B_r
and M copies of the path algebra k(1→⋯→n) fails strong Sperner for
image closure. Adjoining the single local factor determined by (3)
when m>1 gives a counterexample to S-I over the same field. All
factors are representation-finite. The construction uses only
strict limiting inequalities and a prescribed choice of ranks.
No numerical search bound or width computation is required.

## Canonical implications

S-I and universal strong Sperner are refuted. The earlier positive
finite-census statements keep exactly their recorded scope. The
unimodality question U is unaffected.
