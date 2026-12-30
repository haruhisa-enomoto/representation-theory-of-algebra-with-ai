# Durable claims: Yamagata counterexample campaign

The exact target and Morita reduction are owned by
`homological-implications:65`.

### 1. First self-Ext of a cyclic module over a local Frobenius algebra

Status: proved/agent

Statement: Let `R` be a finite-dimensional local Frobenius algebra, let
`w` belong to its radical, and let `M=R/wR` be a nonprojective right module.
Writing `ann_r(w)={a in R:wa=0}`, there is a vector-space isomorphism
`Ext_R^1(M,M) = {v in R:v ann_r(w) subset wR}/(Rw+wR)`.

Evidence:

- [Cyclic-module calculation](notes/2026-07-21-215908-orbit-covers-modulus-obstruction-trivext-reduction.md)

Dependencies: none

### 2. Uniform bound and exact self-Ext support for pure-power cyclic covers

Status: proved/agent

Statement: Over any field k, let R=k<x,y>/(x^s,y^t,yx-qxy), with
s,t>=2 and q nonzero, and give R any Z/r grading with x,y homogeneous.
For its grading cover B and the degree-zero-generated lift M of R/x^a R,
1<=a<s, the first positive nonzero self-Ext degree satisfies phi(M)<=2r-1.
For s=r+1, a=1 or r, deg(x)=1 and deg(y)=0, the nonzero positive degrees
are exactly 0 and -1 modulo 2r, each of dimension t. If the cover is
connected, End_B(B+M) has r+1 simple modules and dominant dimension
phi(M)+1<=2r; equality holds for the displayed family.

Evidence:

- [Exact formulas, uniform bound, and correction of the earlier sign gap](notes/2026-09-25-171708-pure-power-cover-bound-and-sign-correction.md)

Dependencies: `homological-implications:65` (Mueller's formula).

### 3. An infinite characteristic-two family with a four-periodic rigid module

Status: proved/agent

Statement: Over every field of characteristic two and for every even a>=2,
the cyclic-functional algebra A_a and module N_a defined in the evidence
note are local symmetric and indecomposable nonprojective, respectively,
with dimensions (a+1)(a+2) and a+2. The module has period four,
End(N_a)=k[eta]/(eta^2), and its positive self-Ext groups vanish exactly in
degrees 1 and 2 modulo 4; every other positive group has dimension two.
The connected basic algebra End_Aa(A_a+N_a) has two simples, dimension
(a+2)(a+3)+2, and dominant dimension four.

Evidence:

- [Construction, annihilators, and complete resolution](notes/2026-09-25-174004-cyclic-functional-rigid-family-in-characteristic-two.md)
- [Finite QPA verification for a=2,4,6,8](../../results/yamdom-counterexample/characteristic-two-rigid-family.md)

Dependencies: `homological-implications:65` (Mueller's formula).

### 4. Cyclic tensor twists do not amplify the characteristic-two family

Status: proved/agent

Statement: Let A_a,N_a be as in claim 3, set N_0=N_a and
N_1=(N_a)_sigma for sigma(x)=x+y, sigma(y)=y, and normalize both modules
to be generated in degree zero. For r>=1, let tau cyclically permute the
factors of R=A_a^(tensor r), let B=R^tau be its graded twist, and twist
M_b=N_(b_0) tensor ... tensor N_(b_(r-1)) by the same rule, for a binary
word b. The first nonzero positive self-Ext degree of M_b^tau over B is
one when b is nonconstant and three when b is constant. Accordingly,
End_B(B+M_b^tau) has two simples and dominant dimension two or four.

Evidence:

- [Graded Ext calculation and the surviving top-to-socle class](notes/2026-09-25-181011-cyclic-tensor-twists-do-not-amplify-rigidity.md)

Dependencies: `yamdom-counterexample:3`; `homological-implications:65`.

