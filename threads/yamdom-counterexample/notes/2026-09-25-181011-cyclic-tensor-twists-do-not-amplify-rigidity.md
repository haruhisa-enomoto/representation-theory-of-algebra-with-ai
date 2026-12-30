# Cyclic tensor twists do not amplify the new rigid family

Date: 2026-09-25T18:10:11+09:00
Agent: /root
Status: proved/agent

The characteristic-two family in claim 3 suggests a possible amplification:
tensor many rigid modules, choose different annihilator phases in different
factors, and twist the tensor-product algebra by cyclic permutation. The
construction stays local, so a growing rigidity window would keep the
endomorphism algebra's number of simples equal to two. The calculation below
rules out this precise amplification for every tensor length.

## Statement and conventions

Fix a field k of characteristic two and an even integer a>=2. Let A=A_a
and N=N_a be the algebra and module from
[the cyclic-functional construction](2026-09-25-174004-cyclic-functional-rigid-family-in-characteristic-two.md).
Grade N so its generator has degree zero, and put L=a+1. Let
sigma(x)=x+y, sigma(y)=y and write N_0=N, N_1=N_sigma, where a subscript
automorphism denotes restriction of the action: m*b=m sigma(b).
Both modules have one-dimensional graded pieces in degrees 0,...,L.

For r>=1 and a binary word b=(b_0,...,b_(r-1)), set

```
R = A tensor ... tensor A       (r factors),
M_b = N_(b_0) tensor ... tensor N_(b_(r-1)).
```
Use the ordinary tensor-product multiplication and total grading. Let tau
cyclically permute the r algebra factors. Form the graded twist B=R^tau:

```
u * v = u tau^(deg u)(v)
```
for homogeneous u. Its module T_b=M_b^tau has action
m*v=m tau^(deg m)(v). All Ext groups in the conclusion forget the grading.
Then

```
phi_B(T_b) = 1 if b is nonconstant,
phi_B(T_b) = 3 if b is constant,                    (1)
```
where phi is the first positive degree with nonzero self-Ext.
In particular the connected basic two-simple algebra End_B(B+T_b) has
dominant dimension two or four, respectively.

This result concerns the displayed equal-parameter tensor factors and the
cyclic permutation twist. It is not a statement about arbitrary graded
twists or arbitrary tensor-product modules.

## The graded Hom and Ext pieces that survive

An internal-degree j map sends degree d to degree d+j. The explicit
resolution and actions in claim 3 give the following supports, with a
one-dimensional vector space in each listed degree:

| Group | Internal degrees |
| --- | --- |
| Hom_A(N_s,N_s) | 0, L |
| Hom_A(N_s,N_t), s!=t | L-1, L |
| Ext_A^1(N_s,N_t), s!=t | -1, L-1 |
| Ext_A^3(N_s,N_s) | -L-1, -1 |

In addition Ext_A^1(N_s,N_s)=Ext_A^2(N_s,N_s)=0.
Here s,t belong to {0,1}. The degree-L Hom in every pair is the map from
the simple top to the simple socle.

To check the cross terms directly, use N_0's basis u_0,...,u_L from claim 3.
The first two maps in the resolution of N_1, obtained by applying sigma
to that of N_0, are left multiplication by x and f. Indeed sigma(f)=g
and sigma(g)=f: in degree a all words with at least two y's vanish, and
sigma exchanges the even and odd positions of the single y. On N_0,
f acts as zero, while right multiplication by x has image
span(u_1,...,u_a) and kernel span(u_a,u_L). Thus the cross Hom degrees
are a,L, and the first cohomology is N_0/(N_0 x) with the source shift
one. Its representatives u_0,u_L have internal degrees -1,L-1.
Applying sigma gives the reverse cross terms. The same quotient occurs
in the third self-cohomology with source shift a+2=L+1, giving -L-1,-1.
These computations also show N_0 and N_1 are nonisomorphic: their graded
cross Hom has no degree-zero component, and they are generated in degree
zero, so an ungraded isomorphism would induce an invertible degree-zero
map on their simple tops.

## Passage through the twist

Let F denote the graded twisting equivalence. With the convention
M(j)_d=M_(d+j), one has

```
F(M)(j) = F(M(j)_(tau^j)).
```
This follows directly from the actions: both sides use tau^(d+j) on an
element in shifted degree d. Consequently

```
Ext_B^i(F(M),F(M))_j = Ext_R^i(M,M_(tau^j))_j.       (2)
```
The ungraded Ext group is the direct sum of the internal-degree pieces;
all modules and each term of a finite stage of their resolutions are
finite-dimensional. The graded Kunneth formula computes the right side
of (2) from the factors over A.

Suppose b is nonconstant and take j=rL-1. Since tau^r=1,
tau^j=tau^(-1). Restriction by this automorphism rotates the word b by
one place, so at least one factor changes from N_s to N_t with s!=t.
At one such factor choose the degree-(L-1) cross Ext^1 class. At every
other factor choose the degree-L Hom class, which exists whether or not
the corresponding bits agree. Their Kunneth tensor is a nonzero class
of cohomological degree one and internal degree

```
(L-1)+(r-1)L = rL-1 = j.
```
Equation (2) gives Ext_B^1(T_b,T_b)!=0.

If b is constant, every M_b restricted by tau^j is graded-isomorphic to
M_b. The factorwise vanishing of first and second self-Ext gives the same
vanishing over B. In degree three, take the internal-degree -1 class in
one factor and the degree-zero identities in all others. Equation (2)
with j=-1 gives nonzero third self-Ext. This proves (1).

## Algebra hypotheses and finite consistency check

The algebra R is graded local Frobenius, with its Frobenius functional in
top degree r(2a+1). The same top-degree functional is Frobenius on B:
for fixed homogeneous u, replacing the complementary factor v by
 tau^(deg u)(v) preserves nondegeneracy of the pairing. B is therefore
local self-injective. T_b has simple top, so it is indecomposable with
endomorphism division quotient k, and it is nonprojective because

```
dim T_b=(a+2)^r < ((a+1)(a+2))^r=dim B.
```
Mueller's formula now gives the asserted dominant dimensions. There are
two simple modules, and the nonzero off-diagonal Hom spaces make the
endomorphism algebra connected. Its finite dominant dimension proves
that it is not self-injective.

A source-faithful QPA scratch check at a=2,r=2 constructs B directly from
the twisted homogeneous relations. It gives dim B=144, dim T_b=16,
self-Ext dimensions [0,0,8] through degree three for b=(0,0), and first
self-Ext dimension four for b=(0,1). This is a consistency check, not the
proof of the uniform assertion. The disposable program is
`.research-scratch/yamdom-counterexample/2026-09-25-resume/tensor_zhang_probe.py`.
No durable computational certificate is claimed for that scratch run.

## Canonical implications

- Cyclically twisting tensor powers of the two annihilator phases cannot
  lengthen the initial rigidity window in claim 3.
- A proposed amplification must remove this specific top-to-socle
  self-extension or use a different construction. Merely permuting more
  of these factors cannot produce a Yamagata counterexample.
