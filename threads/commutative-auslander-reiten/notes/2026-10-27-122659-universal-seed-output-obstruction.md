# Euler obstruction for all three universal-seed outputs

Date: 2026-10-27 12:26:59 JST
Agent: /root; recorded by /root/dg_realization; promoted by /root

Constructing provenance: the complete argument below was supplied by the lead agent `/root`; `/root/dg_realization` records it here without an independent audit. The coker coefficient obstruction was also reached by `/root/dg_realization` during parallel discovery. Status: proved/agent, not independently audited or owner-checked.

## Scope

Use the ring R_l and the graded minimal universal-extension seed N from the adjoining [2026-10-27-122659-modules-along-the-canonical-cover.md](2026-10-27-122659-modules-along-the-canonical-cover.md). The ring has connected weighted Hilbert polynomial

P(t)=1+14t+28t^2+14t^3+t^4.

The module N fits into the graded exact sequence

0 -> U(-2)^a direct-sum U(-3)^b -> N -> Omega_A^3 U -> 0,

where a,b are nonnegative integers and

H_U=2+25t+4t^2,
H_{Omega^3 U}=212t^3+249t^4+18t^5.

Neither the unknown dimension of degree-minus-three Ext nor the minimal multiplicities a,b need to be computed for the result.

For every choice of a,b and every universal-extension matrix consistent with these data, all three R_l-modules

Q=coker(c:N tensor k[epsilon]/epsilon^2 -> N tensor k[epsilon]/epsilon^2),
K=ker(c),
H=ker(c)/im(c)

fail positive self-orthogonality. A nonzero self-Ext occurs in a degree between 1 and 12. This includes every nonzero direction l and every possible rank of multiplication by u_l on U.

## The irreducible reciprocal polynomial

The polynomial P is irreducible over Q. It has no integral root, since the only possible integral roots are +/-1 and neither is a root. A remaining factorization would be into two monic integral quadratic polynomials whose constant terms are both 1 or both -1.

For constant terms 1, write the factors as (t^2+v t+1)(t^2+w t+1). Matching coefficients would require v+w=14 and vw=26, whose discriminant is 92 and is not a square. For constant terms -1, the cubic and linear coefficients have opposite signs, contradicting their common value 14 in P. Gauss's lemma completes the irreducibility argument.

P is reciprocal. The recorded graded Euler identity therefore implies: if a nonzero graded R_l-module M has positive self-Ext vanishing and grading width at most 4, then its Hilbert polynomial, after shifting its least degree to zero, is a positive integer multiple of P.

Indeed Euler vanishing implies that P divides H_M(t) times the reverse of H_M(t). Irreducibility and reciprocity force P to divide H_M itself. Width at most 4 then forces proportionality. The same conclusion already follows from vanishing in degrees 1,...,12 by the finite-window Euler result in `threads/commutative-auslander-reiten/notes/2026-10-27-111719-graded-euler-bounds.md`.

## Hilbert data and the two ranks

Shift N down by degree 2. Its coefficient vector is

[2a, 25a+2b+212, 4a+25b+249, 4b+18].

The doubled module V=N tensor k[epsilon]/epsilon^2 consequently has vector

[2a,
 27a+2b+212,
 29a+27b+461,
 4a+29b+267,
 4b+18].                                             (1)

Multiplication by c=epsilon u_l has degree 3. It has only two possibly nonzero graded components, from original degree 2 to degree 5 and from degree 3 to degree 6. Call their ranks r_2 and r_3. Since the degree-two part of N lies entirely in the embedded U(-2)^a, one has

r_2=a r,  where r=rank(u_l:U -> U) is 0, 1, or 2.    (2)

No condition on r_3 is needed.

For Q, subtract r_2 and r_3 from coefficients 3 and 4 of (1). For K, subtract them from coefficients 0 and 1. For H, make both subtractions.

If a=0, the support of all three outputs has width at most 3, which already contradicts the width requirement for self-orthogonality over R_l. Hence assume a>0.

## Cokernel

Suppose H_Q is a scalar multiple qP. The constant term gives q=2a. Comparing coefficients 1 and 2 gives

a=2b+212,
27(a-b)=461.

The second equation has no integer solution, because 461 is congruent to 2 modulo 27. The rank corrections affect neither coefficient. Thus Q fails the necessary Euler identity independently of r_2 and r_3.

## Kernel

For K, compare the three unaffected coefficients 2,3,4 with a multiple qP. The equations from coefficients 3 and 4 imply

4a-27b=-15,

and those from coefficients 2 and 4 imply

29a-85b=43.

Elimination gives 443b=607, impossible for an integer b. If a rank correction removes the lowest degree, K has width at most 3 and is excluded even earlier. Thus K also always fails the Euler identity.

## Middle homology

For H, its constant term is q=a(2-r), while its coefficient of t^2 is unchanged. Proportionality to P would therefore require

29a+27b+461=28a(2-r).                               (3)

If r=0, equation (3) gives 27(a-b)=461, impossible modulo 27.
If r=1, it gives -a-27b=461, impossible for nonnegative a,b.
If r=2, the lowest coefficient vanishes and the support width is at most 3.

Thus H fails in every case as well.

## Consequence for the campaign

The universal-extension seed can produce outputs of width four, but the three natural restriction-and-homology operations still cannot produce a self-orthogonal module. The obstruction applies to the entire unspecified universal-extension family and does not require constructing its very large module matrices, computing the remaining Ext component, or computing higher Ext of the outputs.

It does not rule out the 58-dimensional ring family itself or a different module construction on it. Any further attack must change the output's Hilbert profile or leave this width-four family; varying the same ranks, direction l, or universal-extension matrices cannot suffice.
