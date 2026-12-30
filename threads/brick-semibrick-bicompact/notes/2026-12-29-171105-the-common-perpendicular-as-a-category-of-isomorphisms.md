# The common perpendicular as a category of isomorphisms

Date: 2026-12-29T17:11:05+09:00
Agent: OpenAI Codex, campaign lead
Status: proved/agent. No independent audit or owner check.
Provenance: This uses the geometry agent's [triangular comparison](2026-12-29-171105-a-local-comparison-with-a-triangular-algebra-by-extension-classes.md)
and [cotilting argument](2026-12-29-171105-cotilting-over-the-endomorphism-ring-of-relative-injectives.md). The two functors together,
the module interpretation of the triangular algebra and the
common perpendicular are the assertions here.

Use B, θ, t,f and the other pair T,F with A=t∩F and D=f∩T
in the [projection setup](2026-12-29-171105-linear-multiplicities-on-both-sides-of-an-opposite-torsion-pair.md). Let P be a basic
generator of the relative projectives of A, I a basic generator
of the relative injectives of D. We use composition as
multiplication and write * for ordinary k-duality. Put

    L = End_B P,      R = End_B I,        V = Ext¹_B(P,I)*,
    Γ = [ L  V ]
        [ 0  R ].

As in the triangular comparison use right Γ-modules. Other
modules are left unless specified. Write H_g for the finite
tilted heart at any nearby full chamber with integral point g.
Its projective generator is the classical tilting module M_g.
We also use the limiting heart h=f[1]∗t.

## The two exact functors

For X a finite right L-module and Y a finite left R-module put

    Ψ(X) = X⊗ᴸ_L P,               Φ(Y) = RHom_R(Y,I)[1].

Use the commuting B-actions. Both functors take values
simultaneously in h and every nearby H_g and are exact and
faithful, the second being contravariant. On A and D we have

    Ψ(Hom_B(P,A₀)) ≅ A₀,          Φ(Hom_B(D₀,I)) ≅ D₀[1].         (1)

Indeed in H_g the objects P and I[1] belong to the heart by
uniformity. Test by RHom_B(M_g,−). On P and I[1] this gives

    Hom_B(P_g,P),                  Hom_B(I,I_g)*

in degree zero by the torsion decomposition and Nakayama
pairing. These are a projective generator over L and an
injective cogenerator over R. The calculation on the two
functors is therefore

    X⊗_L Hom_B(P_g,P),             Hom_R(Y,Hom_B(I,I_g)*).         (2)

It can be made with ordinary projective resolutions of X,Y:
M_g is perfect, so testing commutes with the indicated total
complexes. The tilting equivalence and its inverse have bounded
amplitude and the answers are finite modules in degree zero,
giving the assertions in H_g. At h, take the same fixed
ordinary cohomology modules and let the directions tend to θ.
The strict cut makes the weak numerical tests at θ equivalent
to the strict tests. Exactness follows from the same triangles
once all three terms are in h. For (1), the evaluation and
coevaluation maps give isomorphisms upon testing by M_g,
by (2), P_g∈add P and I_g∈add I. In particular (1) is natural.

## All modules over the triangular algebra

The category of finite right Γ-modules is equivalent to the
category of triples

    (X,Y,φ),             φ : Ψ(X) → Φ(Y) in h.

Morphisms use X→X′ and Y′→Y with the resulting square
commuting. Indeed the two diagonal parts are X,Y* and the
structure map is X⊗_L V→Y* over R. Equivalently this is a
bilinear map X×Y→Ext¹_B(P,I) respecting both actions.
For X=L and Y=R these are exactly the maps P→I[1].
The assertion passes to summands of sums and then to all
modules by projective presentations in the two variables:
each of the two descriptions is left exact contravariantly
in both variables. Exact sequences are detected on the
diagonal parts.

For a nearby full g take the two-term complex Z_g of the
triangular comparison. Its terms are the projectives for
I_g and P_g, in degrees −1,0 respectively, and the differential
is the functional on Ext¹(P_g,I_g) given by the Nakayama
trace via M_g→P_g and I_g→N_g. Evaluating this differential
contravariantly on (X,Y,φ) gives precisely the map

    Hom(M_g,φ) : Hom(M_g,Ψ(X)) → Hom(M_g,Φ(Y)),                   (3)

using derived Hom on this line. The term identifications are
(2). To check the map, first take X=L,Y=R. An element
u:P_g→P is sent to the functional on v:I→I_g evaluating
the differential on v_*u^*φ. This is exactly composition
with φ under the two-term Nakayama pairing. The equality
extends by naturality, using free modules surjecting onto
X and Y (pull back the structure map along both).
The same proof works for a summand on any covered face,
with its own M and N, by additivity.

Consequently the perpendicular module categories for **all**
nearby full B-chambers, computed over Γ, equal the one
category of triples for which φ is an isomorphism. Indeed (3)
is invertible exactly then, by the projective generator of
H_g. More generally the three conditions on (3) of injectivity,
surjectivity and invertibility are the three corresponding
conditions on φ in H_g. The isomorphism condition alone
requires no choice between these hearts. The common
perpendicular has rank

    #ind(P) + #ind(I) − rank B

by the covered face rank formula and the indecomposable
correspondence. Here #ind counts distinct indecomposable
summands. No full-dimensional coverage of Γ is assumed.

## The ordinary extensions

Every C∈D∗A has a canonical sequence

    0 → T C → C → F C → 0.

It gives an object of mod Γ by the arrow F C→(T C)[1] and
(1). This is fully faithful on D∗A. The restricted Yoneda
functors in (1) are fully faithful there on A,D respectively,
using the projective and injective presentations in their exact
categories. For example resolve any A₀ by a right exact sequence
P₁→P₀→A₀ with projectives from A and with each step an admissible
epimorphism onto the corresponding kernel. This gives the projective
presentation test with Hom(P,−). Maps C→C′ induce maps on the
two terms by functoriality. A commuting square of arrows lifts
to a map of extensions by the equality of the two Yoneda
classes, and the lift is unique by Hom(A,D)=0. The cone of
the arrow shifted by −1 recovers C.

## When F is supported at positive simples

Suppose T=Fac(Be) where e omits only positive vertices and
at least one of them supports the right socle. Then F=A is
the full module category supported on the omitted vertices.
In particular the functor Ψ is the ordinary inclusion up to
Morita equivalence. The common perpendicular identifies with

    {Y∈mod R : RHom_R(Y,eI)=0}ᵒᵖ.                               (4)

Indeed that test means e annihilates both cohomologies of Φ(Y).
Its negative cohomology lies in f, so if supported only at
positives this cohomology is zero. The other cohomology is in A.
Thus the choices of X and of the isomorphism have no effect
on (4), by full faithfulness of Ψ.

Also the surjection of the triangular comparison

    Hom(R_g,R_l) → Hom(Z_g,Z_l)

is now an isomorphism for all nearby g,l. A map in its kernel
induces N_g→N_l zero on I_g, hence factors through F N_g∈A.
There are no such nonzero maps to N_l by uniformity. Use the
Nakayama equivalence on the projective resolutions.

Dually one can start with T supported on negative vertices,
including a support vertex of the left socle. The same
conclusion follows from the maps on M, and one uses Ψ in
the dual perpendicular test.
