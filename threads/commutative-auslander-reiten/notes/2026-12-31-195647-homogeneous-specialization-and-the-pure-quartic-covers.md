# ARC by a homogeneous one-parameter deformation and the pure quartic covers

Date: 2026-12-31T19:56:47+09:00
Agent: Codex /root/magnitude (constructing agent)
Status: proved/agent. No independent audit or owner check.

## Result

Let A be a commutative connected nonnegatively graded finite-dimensional
Gorenstein k-algebra over a field. Suppose that A is the special fiber
of a commutative graded finite free k[T]-algebra H with T homogeneous
of positive degree. If the generic algebra H⊗_{k[T]} k(T) satisfies ARC,
so does A. This conclusion covers ungraded modules. It imposes no
uniform rank condition on the different generic components.

In particular **every pure quartic ring R_l of Claim 18 satisfies ARC**,
over every field of characteristic two and for every input with Hilbert
function (1,e,e,1) as in that claim. This settles all modules over all
[58-dimensional pure quartic covers](2026-10-27-122659-canonical-kernel-extensions-and-quartic-covers.md)
in the recorded family. The application uses the existing
[parameter-space certificate](../../../results/commutative-auslander-reiten/quartic-canonical-extensions.md)
for the assertion that those fourteen directions exhaust all pure quartic
parameters of that input.

This resolves the [evaluation-saturation issue](2026-10-27-203334-formal-lifting-and-evaluation-saturation.md)
in the homogeneous Gorenstein setting. The proof uses both the grading
and the Gorenstein hypothesis. In particular no conclusion for the mixed
nongradable 58-dimensional rings is inferred from their associated graded
rings.

## The evaluation map in a homogeneous family

Write D=k[T], K=k(T), d=deg T>0. Let M₀ be self-orthogonal over A.
By the [rigid gradability and restriction argument](2026-10-27-101830-graded-twist-transport.md#rigidity-grading-and-descent)
using Amiot–Oppermann, a finite direct sum of copies of M₀ is gradable
over k. We can replace M₀ by that sum. It remains self-orthogonal and
its projectivity implies projectivity of the original module.

Choose homogeneous lifts of a k-basis of A, including 1. These give a
D-basis of H by graded Nakayama and freeness. We first lift M₀ to a
graded H-module M on D⊗_k M₀. Here is the homogeneous form of the
lifting argument. Suppose an action has been constructed modulo Tⁿ,
starting with n=1, and lift its action matrices homogeneously and
linearly modulo T^{n+1}, still sending 1 to the identity. Divide the
multiplicativity defect

    ρ(a)ρ(b)−ρ(ab)

by Tⁿ and reduce modulo T. This is a normalized two-cochain
A⊗A→End_k(M₀) of degree −nd. Associativity gives the Hochschild
cocycle equation by expanding the defect on three inputs. The normalized
Hochschild cochains with these coefficients compute Ext_A^*(M₀,M₀)
by applying Hom to the bar resolution of M₀. Since Ext² vanishes, a
one-cochain of the same degree has this coboundary. Subtracting Tⁿ
times that correction gives an action modulo T^{n+1}. All matrix
entries are homogeneous of fixed degrees in D, so this process yields
polynomials. There are no infinite series in a fixed degree.

For N=M or H, multiplication by T on N and the long exact sequence
of Hom_H(M,−) show

    Ext_H^{>0}(M,N)=0,
    Hom_H(M,N)/T ≅ Hom_A(M₀,N/TN).

Indeed a graded free resolution of M reduces to a resolution of M₀
since M is free over D. Positive Ext to N/TN vanishes by the hypotheses
and Gorensteinness of A. The displayed conclusions follow by graded
Nakayama on the finite bounded-below Ext modules. Thus M_K is
projective by generic ARC. Write

    B=End_H(M),     C=M⊗_H Hom_H(M,H).

The evaluation C→B is an isomorphism over K. The target B is D-free
as a finite torsionless module over the PID D. Denoting reduction by a
subscript 0 we have

    B₀=End_A(M₀),     C₀=M₀⊗_A Hom_A(M₀,A).

Let s denote the socle degree of A and use the grading where maps of
degree j raise degree by j. The graded Frobenius pairing of A gives
Hom_A(M₀,A) ≅ D_k M₀ shifted up by s. Tensor-Hom adjunction therefore
gives

    H_{C₀}(z)=z^s H_{B₀}(z⁻¹).

The [graded Euler identity](2026-10-27-111719-graded-euler-bounds.md#a-scalar-euler-identity)
of Claim 12 gives

    H_{B₀}(z)=H_{M₀}(z⁻¹)H_{M₀}(z)/H_A(z⁻¹)
             =z^s H_{B₀}(z⁻¹).

The last equality uses the palindromic Hilbert function of A. Thus
**the special source and target have identical graded dimensions**.

In particular dim C₀ equals rank_D B, which is rank_D C by generic
projectivity. Homogeneous lifts of a basis of C₀ generate C over D,
and their number is the rank. They form a D-basis since the kernel of
the resulting free presentation is torsionless of rank zero. The same
holds for B, with the same basis degrees. In these bases the evaluation
map has a nonzero determinant homogeneous of degree zero, hence a
nonzero constant. It follows that evaluation is surjective on the
special fiber as well. The identity of M₀ factors through a finite
free A-module, proving the theorem.

## A different canonical-kernel presentation of the quartic covers

For this section let G denote the short algebra called A in Claim 18.
It is standard graded Gorenstein with Hilbert function (1,e,e,1).
The cover R_l is formed in G[ε]/ε² by retaining the subalgebra with
constant coefficient of the ε-part equal to l on the degree-one G-part,
then killing σ+εu, with σ a socle generator and yu=l(y)σ for y∈G₁.
The [original presentation](2026-10-27-122659-canonical-kernel-extensions-and-quartic-covers.md#3-tensor-subalgebra-and-socle-quotient-realization)
gives graded pieces of dimensions (1,e,2e,e,1).

For l=0 the cover is the split canonical idealization of G/soc G.
It has radical fourth power zero, so ARC follows from the existing
[short Gorenstein theorem](../../homological-implications/notes/2026-09-13-061034-tachikawa-for-all-short-commutative-gorenstein-algebras.md)
(classical-conjecture-campaign:85, proved/agent).

For l≠0 choose x∈G₁ with l(x)=1 and a basis y₁,…,y_{e−1} of ker l.
Write X=x+ε, W_i=y_i and h=εx in R_l. The homogeneous ideal

    I=G₂ ⊕ (R_l)₃ ⊕ (R_l)₄

is square-zero because G₂G₂=0 in G. Its dimension is 2e+1, half
the length of the ring. The perfect socle pairing identifies it with
the k-dual of the quotient, shifted up by four. In the quotient the
images of 1, X, W_i, XW_i, h form a basis. Indeed XW_i maps to εy_i,
whereas X²=x² lies in G₂ in characteristic two. Thus the quotient is

    S=k[X,(W_i),h]/(X², W_i W_j, Xh, W_i h, h²),

where i,j include repetitions. The variables X,W_i have degree one
and h degree two. In particular the kernel differs from the one obtained
by projection to G/soc G in the original construction.

## Splitting the quotient and lifting its canonical extension

Over D=k[T], deg T=1, use the polynomial ring P=D[X,(W_i),h] and put

    f=X²−TX,      J=(f, W_i W_j, Xh, W_i h, h²),      S_D=P/J.

The indicated monomial basis of S remains a D-basis. We need to lift
the functional on the conormal module that records the extension by I.

First reduce P modulo T and map the polynomial variables to the chosen
elements of R_l. Let χ₀ be the functional extracting the socle coefficient
of the image, zero on the other weighted pieces. It kills the square of
the defining ideal of S since I²=0. It kills all multiples of h² since
(εx)²=0. It has degree −4.

The quotient P/(J²,h²) is D-free on a homogeneous monomial basis.
To see this, fix a monomial in h and the W_i and consider its coefficient
in D[X]. For h-exponent zero or one the coefficient rings are as follows,
with r the total W-degree and entries giving the ideal in D[X].

| h-exponent | r=0 | r=1 | r=2 | r=3 | r≥4 |
| --- | --- | --- | --- | --- | --- |
| 0 | (f²) | (f²) | (f) | (f) | (1) |
| 1 | (Xf) | (f) | (X) | (1) | (1) |

These follow by multiplying the listed generators of J in pairs. For
example the hW_iW_j channel contains XhW_iW_j from Xh·W_iW_j,
and f is divisible by X. Each nonzero coefficient ring has the basis
of powers of X below the degree of its monic defining polynomial.
Therefore χ₀ lifts to a D-linear functional χ of degree −4 on P/(J²,h²)
by keeping its values on the lifted basis.

Write U_D=Hom_D(S_D,D) shifted up by four and define

    φ:J→U_D,       φ(j)(s)=χ(j s̃)

for any lift s̃ of s to P. The formula is independent of the lift and
P-linear, with kernel containing J². Form the graded graph extension

    H=(P⋉U_D)/{(j,−φ(j)):j∈J}.

This gives a square-zero extension of S_D by U_D and is finite free
over D. Its special fiber is precisely R_l. Indeed map the polynomial
variables to the chosen lifts and identify I with D_k S shifted up
by four via the socle pairing. A relation j then maps to the element
of I whose pairing with s is χ₀(j s̃), exactly the graph relation.
This gives a surjection of equal-dimensional algebras.

Over K the two roots 0,T split S_D into

    K[(W_i),h]/((W_i),h)²      and      K[(W_i)]/((W_i))².

For the second factor X=T forces h=0. Both factors have radical square
zero. Their idempotents lift through the square-zero kernel in H_K,
and each resulting local ring is a canonical extension of the
corresponding quotient. It is Gorenstein by the
[canonical-kernel argument](2026-10-27-122659-canonical-kernel-extensions-and-quartic-covers.md#1-regular-target-ext-transports-through-any-semidualizing-kernel-extension)
and has radical fourth power zero since the square of the radical lies
in the square-zero kernel. Thus both generic factors have ARC by the
short Gorenstein theorem, proving ARC for R_l. At e=14 the two generic
lengths are 30 and 28.

## The proper semidualizing family

The [174-dimensional proper semidualizing family](2026-10-27-130220-proper-semidualizing-kernels-and-flat-coupling.md)
over k[p,q]/(p,q)² also satisfies ARC for every choice of the fourteen
quartic coefficients in that base. Its closed fiber is one of the pure
quartic covers above. The [all-module relative Frobenius equivalence](2026-10-27-133330-nonfree-coefficient-modules-and-frobenius-reduction.md#1-the-radical-square-zero-coefficient-family-is-closed-for-all-modules)
applies since the radical is square-zero of dimension two and the family
is finite free with Frobenius fiber. This also covers any commutative
finite free split local extension of a split radical-square-zero base of
type at least two having one of the pure quartic covers as its closed
fiber.
