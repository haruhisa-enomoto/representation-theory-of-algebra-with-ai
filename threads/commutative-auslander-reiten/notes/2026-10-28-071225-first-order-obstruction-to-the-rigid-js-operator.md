# The rigid JS operator is obstructed in every first-order lift

Date: 2026-10-28T07:12:25+09:00
Agent: /root
Status: proved/agent for the first-order and coefficient statements;
verified-computationally for the two displayed rational instances.
Not independently audited or owner-checked. Novelty is unassessed.

Use the JS ring G and module U with generators p,q from the
[rigidification note](2026-10-28-065303-commuting-rigidification-of-the-js-fiber.md).
Let E=End_G(U) and C=image(G→E)=Z(E). Over a characteristic-zero
field k, E has graded dimensions (1,12,4), C has dimensions
(1,5,4), and Ext_G¹(U,U) is nine-dimensional, entirely in internal
degree zero.

Write D=k[ε]/ε² and let G̃ be the A-direction deformation of G:
replace the relation w²+2ut−vt=0 by

    w²+2ut−vt−εw=0.                                       (1)

All the other defining relations of G are unchanged. The polynomial
normal form of claim 48 makes G̃ free of rank twelve over D.

## 1. The endomorphism image is independent of the module lift

Let Ũ be any G̃-module free of rank twelve over D, with a chosen
identification Ũ/εŨ≅U. There is an endomorphism-lifting obstruction

    ob_Ũ : End_G(U)→Ext_G¹(U,U),                          (2)

whose kernel is the image of End_G̃(Ũ) under reduction. For this
particular G,U and ring deformation, (2) is independent of Ũ.

Here is the general first-order argument. Identify two free module
lifts with D⊗_k U as D-modules. Their action matrices differ by
ε times a module-deformation cocycle δ. Its class lies in
Ext_G¹(U,U); changing the identification adds a coboundary. For an
endomorphism f of U, the difference between its two lifting
obstructions is, up to the common sign convention,

    f[δ]−[δ]f.                                             (3)

This follows directly by substituting f+εf₁ into the intertwining
equations. The failure to intertwine is a one-cocycle, and changing
f₁ adds a coboundary. The ring-deformation terms commute with f
because f is G-linear.

In the present case E₀=k and E₊ consists of positive-degree maps.
Multiplication by E₊ on either side of Ext_G¹(U,U) raises internal
degree, so is zero. Scalars act equally on both sides. Therefore
(3) is zero for every f and every δ. This proves the asserted
independence, including for ungraded module lifts.

## 2. The missing direction is explicit

The following seven degree-one maps, specified on p,q, complement
C in E:

| Map | Image of p | Image of q |
|---|---|---|
| a₀ | tp | 0 |
| a₁ | −zq | 0 |
| a₂ | zp−tq | 0 |
| a₃ | wp−2uq | 0 |
| a₄ | vp | 0 |
| a₅ | uq | −tp/2 |
| a₆ | 0 | vp−zq |

The native certificate checks that these seven maps together with
the ten-dimensional center span E. Equivalently, they form a
basis of E/C. Use the reference lift

    Ũ₀=coker [[u,w],[z,v]] over G̃.                        (4)

It is D-free of rank twelve. Every scalar action from G̃ lifts
the corresponding element of C. Each of a₀,a₁,a₂,a₃,a₄,a₆ also
lifts by the same formulas in the table. To check this, apply
the candidate map to up+zq and wp+vq. Both images vanish. The
only correction involving (1) occurs for a₃; there

    w²p−2wuq=(vtp+εwp)−(vtp+εwp)=0.

For a₅ the first relation still maps to zero, but the second maps
to

    wuq−vtp/2=εwp/2.                                      (5)

The obstruction is consequently the class represented on the two
linear syzygy generators by (0,wp/2). This is nonzero: up to sign
and the nonzero scalar 1/2, it is the self-extension obtained by
varying c in coker [[u,cw],[z,v]] at c=1.

For completeness, nontriviality can be seen in its degree-zero
presentation comparison. If the variation of the w entry were a
boundary, it would arise from constant changes of the two free
generators and two relations. Comparing the u and v coefficients
forces both changes diagonal. The z coefficient then forces
their two diagonal values equal, leaving zero variation in the
w entry. This contradicts the prescribed nonzero variation.
Higher-degree changes cannot affect its degree-zero class.

Thus, for every Ũ as in Section 1,

    image(End_G̃(Ũ)→E)
       = E′ := C+span_k(a₀,a₁,a₂,a₃,a₄,a₆),              (6)

and dim E′=16. In the standard ordered basis

    p,q; vp,wp,zp,tp,uq,wq,zq,tq; uzp,vtp,

E′ consists precisely of the maps for which the coefficient of
tp in f(q) is zero. Positive-degree-two maps and scalar maps do
not affect this coefficient.

The rigidifying operator from claim 83 is H=a₂+a₅. It is outside
E′ and therefore cannot lift to any D-free G̃-module with fiber U.
Changing the module lift does not repair this operator.

The finite calculation over Q verifies that the reference Ũ₀
has dimension 24, its endomorphism algebra has dimension 33,
and the reduction map has image dimension sixteen with exactly
the missing direction above. The argument, rather than a finite
sample, gives independence from the module lift and extends the
conclusion to every characteristic-zero field.

## 3. Consequence for arbitrary coefficient actions

Let (B,m,k) be commutative Noetherian local with a characteristic-zero
coefficient field. Let N be finite faithful with local endomorphism
ring F=End_B(N), radical J, and F/J=k compatibly with k. Put

    I=B∩J²,

and choose b∈m\I. Let R be the rank-twelve polynomial A-direction
algebra over B with ε replaced by b. Suppose an R-module M has
M_B≅N¹², and that its multiplicity module, obtained by reducing
Mat₁₂(F) modulo J, is the displayed U over G.

Then reduction on endomorphisms satisfies

    image(End_R(M)→End_G(U)) ⊂ E′.                         (7)

Indeed the first-order descent of claim 81 constructs a central
B-algebra retraction F→B/I. Applying it entrywise to the R-action
and its commuting endomorphisms gives an R/IR-module free of rank
twelve over B/I, with fiber U. Here m²⊂I. Since b is nonzero in
the square-zero radical m/I, choose a k-linear functional m/I→k
taking b to one. It gives a k-algebra map B/I→D sending b to ε.
Base change produces a D-free lift over G̃. Every lifted
endomorphism of M reduces through the image (6), proving (7).

This statement concerns every R-action meeting these hypotheses,
not only the three-parameter JS presentation. In particular, the
rigidifying H cannot be induced by an additional operator
commuting with such an R-action.

The rational positive-gap coefficient has I=m² and its displayed
linear b is outside I, so the criterion applies. It also applies
to the transcendental model under the same coefficient hypotheses.
No claim is made that every commutative subalgebra of E′ acts
nonrigidly on U. Such a conclusion does not follow from (6) or (7).

## 4. Exact image for the 240-dimensional example

For the particular rational coefficient N(1/6859), take the
parameters C=1+g₁, J=H₄, K=g₂ from the
[End-valued construction](2026-10-28-062108-endomorphism-valued-seeds-and-scalar-extensions.md).
The resulting M has dimension 240 over the 96-dimensional R.
The native calculation gives

    dim End_R(M)=973,
    dim Hom_R(M,K)=957,                                    (8)

where K is the kernel of the multiplicity quotient M→U and has
dimension 228. The quotient is constructed from N/JN, with
dim JN=19, and its kernel is fully invariant under coefficient
endomorphisms. Therefore the reduction image has dimension
973−957=16, so equality holds in (7) for this M.

The program also checks each a_i and H directly, without constructing
973 dense endomorphism matrices. The test is a Hom calculation in
a three-vertex quiver. Both representations have vertices M,U,k
and the arrow π:M→U. The twelve arrows k→U in the source are
the rows of the identity; in the target they are the rows of the
prescribed endomorphism h. A morphism has a scalar λ at k and
is forced to have λh at U. Its map F at M obeys

    πF=(λh)π

in ordinary function-composition notation. When λ=0, its space
is Hom_R(M,K). The Hom dimension is therefore 958 if h lifts
and 957 otherwise. This is a native module Hom test, not a
separate hand-coded system solver.

The returned dimensions are 958 for a₀,a₁,a₂,a₃,a₄,a₆, and
957 for a₅ and H. This finite calculation supplies equality in
(7) for this fixed example; the first-order argument supplies
the unrestricted inclusion.

## Canonical implications

Add claim 84. The rigidification in claim 83 is real, but its
particular operator cannot be attached unchanged to the present
A-direction coefficient architecture when b survives modulo
B∩J². Altering the module lift inside that architecture cannot
remove this obstruction.

An action change may still use a different operator in E′, change
the multiplicity module, alter the coefficient restriction, or
change the ring deformation. The exact all-commuting-action
restriction in claim 83 narrows a hypothetical rigid fiber image
to C plus one line in E′/C; it does not decide that remaining
family. The ARC campaign remains unresolved.
