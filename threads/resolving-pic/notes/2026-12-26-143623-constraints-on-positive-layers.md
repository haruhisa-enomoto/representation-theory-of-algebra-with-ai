# Restrictions imposed by the positive bimodule layers

Date: 2026-12-26T14:36:23+09:00
Agent: Codex /root/hom
Status: proved/agent. No independent audit or owner check.

Use the notation of the [graded restriction criterion](2026-12-26-143623-graded-restriction-to-the-right-class.md).
Thus S=⊕_{j≥0}S_j is a finite-dimensional algebra over a field, A=S₀,
J=S_{>0}, and (C,V) is a complete hereditary pair over A with
Tor₁ᴬ(S,C)=0. We ask whether W, the S-modules restricting to V, is
covariantly finite. Write λ_X:X→V_X for a minimal special preenvelope
and H_X for its cokernel. All tensor products without subscript are over
A.

## The input at a given grade

For the construction starting at X, put C₀=H_X and, for j>0,

    D_j=(J⊗M_{<j})_j,           C_j=H_{D_j}.

The module D_j has a filtration whose successive quotients, starting
with the bottom submodule, are

    S_j⊗C₀,  S_{j−1}⊗C₁,  …,  S₁⊗C_{j−1}.                    (1)

To see this, first place D_j itself in degree j, without taking its
preenvelope yet, and truncate above that degree. This gives a graded
module B with Tor₁ˢ(A,B) zero in degrees ≤j since multiplication by J
is injective through those degrees. Its reduction in degrees <j is
given by the C_i and in degree j is zero. The filtration argument
in the graded criterion applies in degrees ≤j. In detail take a graded
projective resolution with generators in nonnegative degrees. Reducing
by J gives a complex exact in homological degree one through internal
degree j. This computes Tor₁ˢ(S_a,B) there by tensoring over A after
reduction, since S_a uses only degree a≥0. This Tor vanishes by
Tor₁ᴬ(S_a,C_i)=0. The successive filtration injections therefore
remain injective through degree j. Taking degree j gives (1).
In that filtration the projection onto S_a⊗C_{j−a} is induced on
the image of S_a⊗B_{j−a} by reduction B_{j−a}→C_{j−a}.

We use one more observation. In a short exact sequence V'→Z→Y with
V' in V one has H_Z≅H_Y. Indeed lift the extension to V_Y along λ_Y
by Ext²_A(H_Y,V')=0. The resulting special preenvelope of Z is minimal
since every endomorphism fixing Z fixes V' and induces an automorphism
modulo V' by minimality of λ_Y.

## A single exceptional positive degree

Suppose S_j⊗C lies in V for every positive j except possibly d. Then

    C_j=0 if d does not divide j,
    C_{(m+1)d} ≅ H_{S_d⊗C_{md}}.

Indeed at a nonmultiple of d the only potentially exceptional factor
in (1) vanishes by induction. At a multiple of d the exceptional
factor is the last possible nonzero quotient. The submodule before
that quotient lies in V, so use the preceding observation.

Thus the answer is exactly the same as for A⋉S_d even when the
multiplications through all the other layers are nonzero.

There is a useful more explicit conclusion if on C there are short
exact sequences

    0 → Y → E_Y → S_d⊗Y → 0,        E_Y in V,     Y in C.      (2)

Then W is covariantly finite if and only if C has finite exact global
dimension. In fact for U,Y in C and n>0,

    Extⁿ_A(U,H_{S_d⊗Y}) ≅ Ext^{n+2}_A(U,Y)

by (2) and the preenvelope sequence. If W is covariantly finite,
termination for every starting object gives a uniform bound by testing
the simple A-modules. One may use the square-zero criterion for S_d.
On starting objects in C the first preenvelope cokernel is a cosyzygy,
so this bounds all positive Ext in C beyond a fixed degree. Conversely,
if those groups vanish in high degrees, the successive terms C_{md}
eventually lie in V by this formula and the cotorsion equality.
They already lie in C. For such a term Y the next term need not be
zero solely by the displayed Ext shift. However (2) and Y in V imply
S_d⊗Y is in V by cokernel closure, so the next term is zero.

## A filtered semisimple algebra

Suppose S is the associated graded of a finite-dimensional split
semisimple algebra D with an increasing multiplicative filtration

    A=D₀ ⊆ D₁ ⊆ ⋯ ⊆ D_l=D.

Assume as before Tor₁ᴬ(S,C)=0. Then D⊗C lies in V. Indeed write
D=∏ Endₖ(U_a) and view each U_a as an A-module. Tor₁ᴬ(D,C)=0 by
the filtration, hence every U_a lies in V by tensor-Hom duality.
Each D⊗Y is a sum of such modules by semisimplicity.

Suppose all positive layers except d take C into V. Then W is
covariantly finite exactly when C has finite exact global dimension
and a finite graph on the core, described below, is acyclic. Fix Y
in C. Tensoring the filtration with Y preserves its steps by the Tor
hypothesis. Then (D_{d−1}/A)⊗Y and (D/D_d)⊗Y lie in V. It follows that
D_{d−1}⊗Y has the same high Ext from C as Y up to a possible error
in degree one. For n≥2 and U in C the two sequences
with these outer layers give

    Extⁿ_A(U,D_{d−1}⊗Y) ≅ Extⁿ_A(U,Y),
    Extⁿ_A(U,D_d⊗Y)=0.

Hence from the sequence with quotient S_d⊗Y we obtain

    Extⁿ_A(U,H_{S_d⊗Y}) ≅ Ext^{n+2}_A(U,Y)       for n≥1.

As above, covariant finiteness forces finite exact global dimension
in C. If this dimension is finite, each sequence C_{md} eventually
lies in the core, and the same formula shows that the operation
Y↦H_{S_d⊗Y} preserves the core. On its indecomposable types draw an
edge from Y to each summand type of H_{S_d⊗Y}. Acyclicity then
suffices for termination by additivity. It is necessary too, since
a cycle gives an infinite sequence starting at X=S_d⊗Y for a vertex Y
on the cycle. In the one-step case A⊆D, condition (2) holds and the
graph has no edges.

In particular the direct construction A⋉(Endₖ(U)/A) from a faithful
module U can have a complete right class by restriction only when C
already has finite exact global dimension. In that case both boundary
counts agree by alternating projective and injective resolutions in C.
This rules out deriving the general assertion via this prescribed right
class on that extension with no additional input. The
[original smoothable-extension construction](2026-11-18-110101-induced-cores-on-matrix-degenerations.md)
asks a different question about induced cores.

## Layers that split after tensoring

Suppose that for every a>0, tensoring by S_a sends every short exact
sequence with quotient in C to a split short exact sequence of
A-modules. This holds in particular for layers that are sums of
exterior products X⊗ₖZ with Tor₁ᴬ(Z,C)=0. Then (1) splits at every
stage. Indeed lift each S_a⊗C_{j−a} to S_a⊗B_{j−a} using the
hypothesis, and map the lift into D_j by multiplication. This is a
section on the associated quotient described after (1).

In this situation the answer is identical to that for the split
square-zero algebra A⋉J with the same underlying A-bimodule J. To
see this, C_j is a direct sum over all paths of positive degree steps
a₁,…,a_m with sum j. Each path contributes the iterated application
to C₀ of the operations Z↦H_{S_{a_i}⊗Z}. This follows from the
splittings and additivity on direct sums. The square-zero iteration
uses the same paths grouped by m instead. Bounded sum of degrees and
bounded length are equivalent because there are only finitely many
positive degrees available. For exterior layers this is precisely the
acyclicity test on their combined list of summands, regardless of the
graded multiplication.

## Canonical implications

These tests constrain attempts to get a positive target by mixing
different layers of a graded extension. A filtered split semisimple
deformation with at most one exceptional degree cannot give a complete
restriction pair for an input of infinite exact global dimension.
The conditions leave open multiple exceptional degrees interacting
through products and other choices of complete pairs.
