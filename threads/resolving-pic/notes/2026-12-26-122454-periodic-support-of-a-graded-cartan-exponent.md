# A periodic cyclic class with nonzero shift is necessary for a Cartan exponent

Date: 2026-12-26T12:24:54+09:00
Agent: Codex /root/winding
Status: proved/agent. No independent audit or owner check.

Let D be split basic over a field, finite dimensional of finite global dimension,
graded by the integers with chosen homogeneous vertices of weight zero.
Present it by homogeneous arrows and relations. Form the path category M modulo
the congruence equating the paths in each individual relation. Retain monomial
zero paths as words without imposing any relations from them. Thus path weight
w is defined on M. D is M-graded (the defining ideal is homogeneous). This is
a version of the associated-monoid construction of the Cartan sign thread,
[associated monoid](../../cartan-determinant-proof/notes/2026-07-24-052525-noncommutative-associated-monoid-k1-boundary.md) and [resolution support](../../cartan-determinant-proof/notes/2026-07-24-054121-resolution-specific-monoid-k1-boundary.md). The necessary condition below keeps the
actual Cartan and inverse supports and uses noncommutative Frobenius.

A cyclic class is an equivalence class of endomorphisms of M under ab ~ ba
whenever both products make sense. Powers L^m are well defined by this rule.
The lifted path category has vertices (i,n), with n an integer. Lift each
path a starting at height n to one ending at height n+w(a), using the same
relations.

Suppose det C_D(t)=±t^e with e nonzero. Then there is a cyclic class L of
nonempty paths satisfying all of the following.

1. It is represented by ab, where a occurs in the radical of D, b in the
   M-graded Euler support of Tor^D(S,S), S the vertices. In fact the
   coefficient in the current defined below is nonzero.
2. It has total weight zero for every additive weight function M→ℤ.
   It is periodic under positive powers, L^m=L for some m>1.
3. Some nonzero deck translation preserves a cyclic class lifting L. More
   strongly, in the finite graph of actual factorizations below there is a
   cycle of nonzero weight. This uses only actual pairs from the two finite
   supports, without any arbitrarily long formal factorizations.
4. The finite set of classes with nonzero current at weight zero is permuted,
   preserving its integer coefficients, by raising to the pth power for every
   sufficiently large prime p.

## The current

In the integral category algebra R=ℤ[M] (undefined products zero), write
G=Σ g_a a recording each dimension of D in M-degree a, and similarly
H=Σ h_b b with signed coefficients the alternating dimensions of the
M-graded Tor spaces above. Then GH=HG=1. Indeed a minimal graded left
resolution of S exists by choosing homogeneous lifts of bases of tops and
assigning the corresponding right degree shifts to the projectives. Shifts
may merge distinct M-degrees, which simply means taking direct sums of those
components. The radical is homogeneous, all syzygies are graded and
termination follows after forgetting degrees. Euler dimensions of the
resolution give GH=1. The right-module argument gives a left inverse,
necessarily H. The degree shifts are also obtained by tensoring the left
resolution with S since minimal differentials then vanish.

Let δ(a)=w(a) a, a derivation. In R/[R,R], which is free on cyclic classes
(non-endomorphisms vanish by the vertex commutator), project HδG to its
weight-zero part σ=Σ σ_L L. Sending paths to the matrix units of their
endpoints times t to their weight and taking trace shows

    Σ σ_L = [t^0] tr(C_D(t)^{-1} t C_D'(t)) = e.

Thus its finite support E is nonempty and lies among the products in (1).
The identity paths are isolated and have zero coefficient because δ kills
them and all defining relations use only nonempty paths.

## Frobenius

Reduce R modulo a prime p and adjoin u with ux−xu=δ(x), the usual differential
operator extension with basis in powers of u on the right. We have
[u^p,x]=δ^p(x)=δ(x), so u^p−u is central. Set A=HδG. Then u+A=HuG and

    (u+A)^p−u^p=A.

For a central variable z the derivative with respect to z of (u+zA)^p equals

    ad(u+zA)^(p−1)(A)

in characteristic p by expanding both sides and using the binomial
coefficients modulo p. The right side has coefficients in R modulo p, and
their weight-zero cyclic images vanish. Indeed the outer bracket is either
an ordinary commutator in that ring or δ of a coefficient in that ring.
Dividing by the degrees 1,...,p−1 shows that every mixed coefficient of
(u+zA)^p has vanishing weight-zero cyclic image. Hence A and A^p have the
same such image.

The cyclic image of A^p is obtained from that of A by pth powers of classes.
This follows by rotating factors of each word in the expansion, since all
mixed orbits have p elements. A noncomposable or noncyclic product contributes
zero, and pth powers of nonzero weights still have nonzero integer weight.
Thus σ ≡ Σ σ_L L^p modulo p. For p>2Σ |σ_L| this is an equality over the
integers by bounding each coefficient. Each class of E must receive an input
from E, forcing a permutation. This proves (4) and hence periodicity (2).
Any additive weight is constant on a cyclic class and multiplies by m on its
mth power, so periodicity also implies total weight zero for all such weights.

## Actual factorizations

For a class L in E use vertices the individual endomorphisms ab and ba of M
arising with g_a h_b nonzero and ab in L. Give each edge ab→ba signed
multiplicity g_a h_b. The sum of outgoing multiplicities and the sum of
incoming multiplicities each vanish at every vertex by GH=HG=1. Consequently
this is an integral circulation. The signed sum of weights w(a) over these
edges, with multiplicity, is σ_L≠0. Reverse negative edges and give them
opposite weight, then decompose into directed cycles. One has nonzero
total weight. Reading a cyclic product with the rightmost letter first, a
rotation ab→ba changes the starting height of the lifted loop by w(b)=−w(a).
Composing along the cycle proves the deck assertion.

## Canonical implications

The [graded reduction](2026-12-14-110311-cartans-of-an-unequal-pair-and-a-graded-exponent.md) supplies such an exponent if resolving PIC fails over ℂ.

The associated category can contain periodic classes from zero-composition
words even at finite global dimension, as in the Cartan sign thread. An
idempotent obtained from a high power of a resolution shift does not by
itself satisfy the support and nonzero-current tests here. I have no proof
that the genuinely supported periodic circulations with nonzero weight
are impossible. This does not decide the exponent or resolving PIC.
