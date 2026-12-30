# Nonmonomial conductors in a four-level monomial host

Date: 2026-11-19T16:15:49+09:00
Agent: /root/transport
Status: proved/agent, not independently audited or owner-checked.

## An arbitrary-ideal transfer

Let A have two vertices and four arrow spaces, in order U<Y<V<R.
The spaces U,V point from 1 to 2 and Y,R from 2 to 1. The normal
paths are all strictly increasing composable words. This quadratic
monomial algebra has global dimension at most four: the kernel of
the minimal cover of a principal arrow ideal is the direct sum of the
right ideals of the forbidden next arrows, whose levels strictly
decrease. Write E for the vertex algebra, J for the radical. If I
is any two-sided ideal contained in J, *without a homogeneity
assumption*, B=E+I is isomorphic to a positively graded algebra
with degree-zero part E.

Here are two elementary reductions. First, every choice of Peirce-linear
substitutions a↦a+h(a) of the primitive arrows, with arbitrary h(a)
of path length three, defines an automorphism of A. A cubic correction
to a forward arrow is a combination of UYV paths. There is no surviving
letter on their left, and the only possible letter on their right is
in R, which can follow either original forward level. A reverse
correction is a combination of YVR: no positive letter can follow,
and only U can precede, legally at either original reverse level.
Thus every forbidden adjacent product remains zero; two corrections
already have length six. This defines a filtered endomorphism inducing
the identity on associated gradeds and hence an automorphism.

In the off-diagonal parts only lengths one and three occur. For a basis
of the projection of I onto primitive arrows choose actual lifts
a+h(a) in I and extend h linearly on all arrows. After applying the
inverse of this automorphism the off-diagonal subspaces of I are
homogeneous. In the diagonal parts the only remaining mixing is
between lengths two and four. Therefore I and its path-length
initial homogeneous ideal I_0=gr I have the same image modulo J⁴
and equal Peirce dimensions.

Second, suppose I,I_0⊂J have these two properties modulo any
Peirce-stable subspace S⊂J killed by J on both sides. Matching
representatives differ by terms in S and therefore their products
are literally equal in A. This proves I²=I_0²=:T as actual subspaces.
There is a Peirce-linear isomorphism I→I_0 inducing the identity
modulo S and fixing T pointwise: first fix T, then match complements
of T∩S in I∩S and I_0∩S, and finally match lifts of a complement to
the image of T in their common projection modulo S. This linear
isomorphism preserves multiplication by the equality of products.
Apply this with S=J⁴ in the straightened coordinates. The resulting
isomorphism of unitizations B≅E+I_0 proves the claim. Over a split
host with a common coefficient field D it also restricts to the
unitizations with pure vertex subfields K_j⊂D, since the constructed
isomorphism respects both D-actions on the Peirce components.

If B has finite global dimension, det C_B=1 by the graded Cartan
argument: graded finite minimal resolutions make the polynomial
graded Cartan matrix invertible over the polynomial ring and its
constant term is the identity. In particular at this height one
must change the host, not just tune coefficients of the conductor,
to obtain a finite negative sign.

## A negative conductor whose ambient quotient is intrinsically ungradable

Work over Q and give (U,Y,V,R) dimensions (3,3,5,3). Choose a
distinguished active basis arrow in each space. Put their two-sided
ideal into I, leaving complementary arrow spaces U',Y',V',R' of
dimensions 2,2,4,2 in the quotient. Write Z=Y'⊗V', with a path
basis z_1,…,z_8, and choose ordered bases u_1,u_2 and r_1,r_2 of
U',R'. Additionally put the following elements in I and take their
two-sided ideal:

* all U' z_s and z_s R' for s=1,2,
* all U' z_s R' for s=3,…,7,
* the four elements u_i r_j−δ_(i1)δ_(j1) u_i z_8 r_j.

The first family also forces U' z_s R' at s=1,2. The five
remaining families of quartic paths and the four displayed binomials
require no further completions: their terms are all killed by J
on both sides, as U' has earliest type and R' latest type.

For four ordered dimensions m,l,n,h, the ordinary Cartan entries in
row order are 1+ml+mh+nh+mlnh, m+n+mln, l+h+lnh, 1+ln.
Thus the host has [[169,53],[51,16]] and deleting just the four
active arrows gives [[49,22],[20,9]]. The ideal of the active arrows
alone therefore gives unitization Cartan [[121,31],[31,8]]. The
first additional family contributes four on each cross block and
eight to diagonal 1; the second contributes twenty more on diagonal 1.
The four final generators are independent modulo everything prior to
them by the u_i r_j terms. The resulting B has

    C_B = [[153,35],[35,8]],     det C_B=−1.

Its radical I has nonzero fourth power, witnessed by the path of
all four active arrows. Its simple resolution is infinite even
without invoking the grading theorem. The four binomial-family
generators are in the two-sided socle and linearly independent
modulo I². Indeed the u_i r_j components of a product of two
members of I vanish because no inactive primitive u_i or r_j can
occur in the tangent part of I. Choose a complement to these four
lines in e_1 I containing e_1 I², split into vertex components.
It is a right B-submodule since all radical products land in e_1 I².
Thus Ω_B S_1=e_1 I contains S_1^4 as a direct summand and
Ω_B^t S_1 contains at least 4^t copies of S_1 for every t.

Despite the positive grading on the unitization, A/I itself admits
no positive grading with semisimple degree zero. In particular no
grading of the host can make I homogeneous with those conditions.
Here is an intrinsic argument, accounting also for nonlinear changes
of arrow coordinates.

Write H=A/I, N=rad H. In its tangent spaces U' is the left annihilator
of all reverse tangent arrows under the product into N²/N³, and
R' is the right-annihilating reverse subspace (elements killing all
forward tangent arrows on their right). These descriptions follow
from the surviving independent Y'V' products. The middle space
Z is therefore intrinsically identified with (T_21/R')⊗(T_12/U')
where T_ij=e_i(N/N²)e_j. Fourfold multiplication defines

    U' ⊗ Z ⊗ R' → N⁴ = U' ⊗ L ⊗ R',

where L=Z/span(z_1,…,z_7) has dimension one: all four u_i z_8 r_j
survive independently. This presentation of L is intrinsic since
its defining subspace is exactly the set of middle tensors annihilated
by all u,r in the fourfold product. The choices of lifts of U',R'
in N have products in N⁴ by the four defining binomials. The resulting
map U'⊗R'→N⁴ has a canonical class in

    (End(U')/Q·1) ⊗ L ⊗ (End(R')/Q·1).

Indeed changing a lift of U' changes it by an off-diagonal element
of N², hence of N³. Multiplying it by the terminal R' leaves the
last basis arrow untouched and gives a map in End(U')⊗L⊗Q·1.
Changing a lift of R' instead gives a map in Q·1⊗L⊗End(R');
two cubic corrections have zero product. In the chosen coordinates
the class is [E_11]⊗[z_8]⊗[E_11], where E_11 denotes projection to
the first basis line at each end.

A positive grading would yield a connected grading torus preserving
these data (conjugate homogeneous vertices to the given vertices).
The simple tensor is invariant, so its three factor lines are stable.
On End(Q²)/Q·1 use the canonical trace-zero representative. The
representative of [E_11] is diag(1/2,−1/2). A torus acting by
conjugation can only carry it to a scalar multiple with the same
spectrum, hence with scalar one by connectedness. The weights of
both outer factor lines are therefore zero. Invariance forces weight
zero on L. But L is a nonzero quotient of two tensor factors from the
positive radical tangent, so all its weights would be strictly positive.
This contradiction proves the claimed ambient obstruction.

The dimension bound on this transfer concerns the four ordered arrow
levels, not the dimensions of these spaces. At a fifth level it is
already false that all cubic substitutions are ambient automorphisms:
for U<Y<V<R<W, replacing a lowest arrow u by u+v r w turns the forbidden
product yu into y v r w≠0. A construction at that height would need
to determine whether the resulting defect survives multiplication in
the conductor unitization.
