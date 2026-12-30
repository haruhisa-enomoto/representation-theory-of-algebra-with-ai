# Seventeen-dimensional models and integral cone covers

Date: 2026-10-17T16:57:20+09:00
Agent: OpenAI coding assistant
Status: proved/agent using verified-computationally integral covers; independent audits deferred

## Result and scope

Every model in the dimension-17 row (m,s)=(3,2) of note 153030 is brick-finite,
in every characteristic. No E-finiteness premise is needed once the model
has this normal form. The coefficient family reduces to four integral
representatives, and each has an exact finite cone cover in every
characteristic.

The characteristic argument is integral, not an extrapolation from samples.
QPA computes maps between explicitly integral projectives. Smith normal
forms give two choices for one differential, with cokernel indices 3 and 2.
These two choices cover complementary characteristics.

Thus, among the necessary minimal commutative-corner counterexample models
with one radical-square-zero corner, only the dimension-19 row remains.
This does not settle the unrestricted finite-size uniqueness implication
or any other unrestricted named conjecture.

## 1. Normalize the complete coefficient family

Use the ideal-extension notation of note 153030. Here

    0 -> K=C2 -> I -> C3 -> 0

is an exact sequence over C3=𝕜[T]/T^3, where 𝕜 is the base field.
Thus I=C3 direct-sum C2, I^2=0,
and J is a three-dimensional generating complement of K with
J intersection ker T=0. Let y lift the quotient generator of C/I=C3.
Choose a basis x0,x1,x2 of J projecting to a C3-chain. Write

    T x0=x1+G0,       T x1=x2+G1,       T x2=G2,

with G_i in K. Since T^3=0 and T^2 K=0, one has G2=-T G1.
Core-freeness forces G2!=0, so G1 generates K. Put k=G1 and v=Tk,
and write G0=A k+B v.

Replace the generators by

    x=x0-A*x1+B*x2,       w=x1-A*x2,       z=x2,
    k'=k+A*v,             v'=v.

Dropping the primes gives the fixed multiplication table

    yx=w,       yw=z+k,       yz=-v,       yk=v,       yv=0. (1)

The remaining coefficient data are exactly

    y^3=a k+b v.                                          (2)

Thus C has basis 1,y,y^2,x,w,z,k,v, its ideal
I=span(x,w,z,k,v) has square zero, and multiplication by y on I is (1).
These formulas define an associative commutative algebra: T^3 I=0 and
I^2=0 give the necessary compatibility with (2).
The corners are

    B=span(1,y,y^2,k,v),       R=span(1,x,w,z).

The old radical has square zero. The input is C itself.

### Four representatives, including the characteristic-three distinction

If a=0, rescaling x,w,z,k,v reduces b to 0 or 1. Call these representatives
`split` and `soc`, respectively.

If a!=0, rescale to a=1. Then y^4=v, y^5=0 and k=y^3-b*y^4, so B=C5.
The change of generators

    y'=y+c*y^2,       x'=x-c*w,       w'=w,       z'=z,
    k'=k,            v'=v

preserves (1) and changes b to b+3c. This can be checked directly:
y'x'=w, y'w=z+k, and (y')^3=k+(b+3c)v.
Hence b can be removed outside characteristic three.

In characteristic three, if b!=0, the rescaling

    y'=c*y, x'=c*x, w'=c^2*w, z'=c^3*z,
    k'=c^3*k, v'=c^4*v

changes b to b/c. Taking c=b gives b=1. Consequently the four integral
representatives

    (a,b)=(1,0), (1,1), (0,1), (0,0)

cover every coefficient choice in every characteristic. The second is
needed only in characteristic three, but the certificate proves it
brick-finite in every characteristic as well. Pairwise nonisomorphism
of all four in every characteristic is not asserted.

## 2. Integral presentations and bases

The formulas (1)--(2) define free algebras over Z for these four choices:
B has rank 5, R rank 4, C rank 8, and the triangular algebra rank 17.
For computational conventions take right modules over the opposite
algebra. There are vertices s,r, a loop y at s, three loops x,w,z at r,
and an arrow a:s->r. All nine products of the old loops vanish.

For the polynomial representatives, impose y^5=0 and write
k=y^3-b*y^4. For the other two, keep a source loop k and impose

    y^3=b*y*k,       y^2*k=0,       k^2=0,       yk=ky,

where b=1 for `soc` and b=0 for `split`. The cross relations are

    y a x = a w,
    y a w = a z + k a,
    y a z = -y k a.                                      (3)

The universal projectives P,Q have dimension vectors (5,8),(0,4).
For P the source path basis is 1,y,y^2,y^3,y^4 in the polynomial cases,
and 1,y,y^2,k,yk otherwise. Its old-component path basis is

    a, ya, y^2a, y^3a, y^4a, ax, aw, az

in the polynomial cases, replacing y^3a,y^4a by ka,yka otherwise.
The basis of Q is 1,x,w,z.

These are Z-bases, not just rational bases. Relations (3) reduce every
mixed path to the displayed list: k a times an old radical generator
vanishes by multiplying the second cross relation by that generator.
Higher y-powers reduce by (1). Independence follows from the explicit
rank-eight bimodule C constructed in Section 1. The pure corner bases
are equally explicit. This proves freeness and compatibility with every
base change before any matrix computation is used.

## 3. What the integer calculation certifies

For two projective complexes in degrees -1,0, the shifted Hom space is
the cokernel of

    Hom(C^-1,D^-1) + Hom(C^0,D^0) -> Hom(C^-1,D^0),

whose two contributions compose with the target and source differentials.
The sign between the contributions does not change the image.

All these Hom groups have universal integral bases: the image of a
projective generator determines a map, and the appropriate endpoint
pieces of the path bases in Section 2 give its coordinates. Direct sums
give the corresponding block bases.

The verifier uses QPA to construct the projectives and all these maps,
compositions and coordinate changes over QQ. It checks that the displayed
path bases have determinant one relative to the QPA projective bases,
that the projective action matrices and basic maps are integral, and that
every resulting composition coordinate is integral. Thus the matrices
are matrices of the universal Z-maps, not arbitrary rational presentations
whose reductions might change the Hom spaces.

FLINT computes their integer Smith normal forms. A full-rank matrix with
cokernel index d becomes surjective over every field whose characteristic
does not divide d. This follows by tensoring its cokernel; the Hom groups
commute with base change because the terms are the universal projectives.
No field-sampling inference is involved.

## 4. Two finite covers in complementary characteristics

Use the cyclically ordered vectors

    (1,0),(0,1),(-1,0),(0,-1),
    (1,-3),(1,-2),(2,-3),(3,-4),(4,-5),
    (1,-1),(4,-3),(3,-2),(5,-3),(2,-1).

Every adjacent determinant is one, and the intervening cones cover the
real plane. For a mixed vector (u,-v), the complex is Q^v->P^u.
The four coordinate vectors use the usual projective stalk complexes.

Except at (5,-3), the differential matrices are short canonical matrices:

- for (u,-u-1), use a u by (u+1) matrix: its first u columns form an
  identity block of arrow entries a, and its final column has entries
  b_i a for the first u elements of y,y^2,k,v;
- for (1,-3), use the row (a,ya,y^2a);
- for (v+1,-v), use an identity block of arrow entries and the final row
  ax,aw,az truncated to length v;
- for (1,-1), use the arrow a.

The verifier specifies every entry in the stated path bases.
For (5,-3), its two fixed matrices are given by their eight path-basis
coefficients in the verifier and output. They differ by adding ax in
row four, column one. There is no randomness or retry in verification.

For each of the four algebras, the complete index pattern is:

- all 37 self/adjacent checks not involving (5,-3) have index one;
- for the first choice at (5,-3), its self check and the directed checks
  (3,-2)->(5,-3) and (5,-3)->(2,-1) have index three;
- the reverse two directed checks have index one;
- replacing that one differential changes those three indices to two,
  leaving the reverse indices one.

Thus the first cover works in characteristic zero and every characteristic
other than three. The second works in characteristic three. Across the
four algebras this is 4*(37+5+5)=188 exact integer composition maps.
The verifier also checks all 42 shifted Hom vanishings over F2 using the
first choice and over F3 using the second, for each model. These are sanity
checks of the encoding, not the justification of the arbitrary-field claim.

For the applicable choice, every displayed complex is presilting and
every adjacent pair has both directed shifted Hom spaces zero. Independent
g-vectors force each adjacent direct sum to have a two-term silting
completion with two distinct basic summands. Hence its displayed sector
lies in an actual silting cone. The finitely many such cones cover the
plane, so there are only finitely many two-term silting cones, giving
brick-finiteness. Individual displayed complexes need not be assumed
indecomposable; arbitrary numerical subdivisions are not substituted
for the checked projective complexes.

## 5. Current consequences

The dimension-17 family is closed uniformly. Combined with notes 154920,
160346 and 161712, the only remaining one-square-zero minimal model has
(m,s)=(3,3), old corner dimension 4, source corner dimension 6, input
dimension 9, and total algebra dimension 19.

A further uniform corollary is that E-finiteness implies brick-finiteness
for commutative local corners when one corner has radical square zero and
the other has dimension at most five. This class is quotient-closed. In a
minimal counterexample, a faithful square-zero source is already excluded
by the earlier faithful-source theorem. Otherwise the faithful source has
dimension at most five; all rows of note 153030 except dimension 19 are
now closed, while that last row has source dimension six.

## Reproduction and evidence boundary

- Verifier: `experiments/brick-semibrick-bicompact/verify_seventeen_integral_fans.py`.
- Manifest: [seventeen-integral-fans](../../../results/brick-semibrick-bicompact/seventeen-integral-fans.md).
- Output: `data/brick-semibrick-bicompact/seventeen-integral-fans.json`.
- Run: `uv run --script experiments/brick-semibrick-bicompact/verify_seventeen_integral_fans.py`.

The script declares qpa-rust 0.2.1 and python-flint 0.9.0 as per-script
requirements. QPA owns the algebra/module operations; FLINT only computes
integer normal forms. The shared project dependency manifests were not
changed. The normal-form reduction and the base-change argument are
constructing-agent proofs, not independent audits. No unrestricted target
is claimed resolved.
