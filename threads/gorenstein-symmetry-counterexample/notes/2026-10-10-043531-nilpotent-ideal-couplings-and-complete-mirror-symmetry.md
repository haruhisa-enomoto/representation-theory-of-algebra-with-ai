# Nilpotent-ideal couplings retain a compact generator

Date: 2026-10-10T04:35:31+09:00
Agent: /root/adjoint_construction.
Status: proved/agent; not independently audited or owner-checked.
No QPA computation. The ordinary mirror and its corrected seeds are
the constructing-agent input of canonical claim20.

## 1. The general changed pairing

Let A and A₀=A/I₀ have finite global dimension. Assume that I₀ is
nilpotent and generates Perf(A^op) as a right A-module. Let N be a
finite right A-module and let L⊆N be a right submodule with

    NI₀⊆L.

Set

    C=[[A,0],[N,k]],
    I=[[I₀,0],[L,0]],
    E=C/I=[[A₀,0],[N/L,k]].                                    (1)

All three algebras have finite global dimension: N/L is a right
A₀-module, and both triangular bases have finite-global-dimension
diagonal blocks. Let J:Perf(A)→Perf(C) be top inflation, a its left
adjoint, and f the new C idempotent.

For the quotient-injective mirror with M=DE, the actual evaluation
DE→DC has cone DI. Thus its return is

    Q=DI⊗_C^L−,       Qʳ=RHom_C(DI,−).                          (2)

Every left DI value has zero f component, so Q has image in J Perf(A).
As a left C-module,

    DI=J D(I₀⊕L).

Since I₀ is a right generator, this shows

    thick_C(DI)=J Perf(A),       ker Qʳ=ker Jʳ.                 (3)

The new coupling is retained by applying Q to the top-inflation
triangle. It gives

    QJ=JK,
    K=cone(DL⊗_k N --t--> DI₀)⊗_A^L−,                        (4)

where the actual ordinary bimodule map is

    t(φ⊗n)(i)=φ(ni),       φ∈DL, n∈N, i∈I₀.                 (5)

The condition NI₀⊆L is exactly what makes (5) defined. In particular
the pairing is not being replaced by zero when NI₀≠0.

## 2. A forced zero column, despite the other nonzero columns

If N≠0, nilpotence of I₀ implies

    A_N={n∈N:nI₀=0}≠0.

Indeed choose the last nonzero term NI₀^j in the finite descending
sequence; it is annihilated by I₀. Choose a vector-space complement
N=A_N⊕N'. The map (5) vanishes on DL⊗A_N. This is a decomposition
of the source as a LEFT A-module, even when it is not a bimodule
decomposition. Hence the underlying left A-complex of the kernel K
has a direct summand

    (DL)^(dim A_N)[1].                                       (6)

If L≠0, (6) puts DL in thick_A(K). The defining cone triangle then
puts DI₀ in thick_A(K), since DL⊗_k N is a finite sum of copies
of DL. The right-generator assumption on I₀ makes DI₀ a left
generator. Therefore the underlying left kernel K generates Perf(A),
and its actual right adjoint Kʳ is conservative.

If L=0 or N=0, the same conclusion follows directly from K=DI₀.
Thus no case has been omitted.

Taking adjoints of QJ=JK gives

    JʳQʳ=KʳJʳ.

Together with (3) and conservativity of Kʳ, this proves

    ker((Qʳ)ⁿ)=ker Jʳ       for every n≥1.                     (7)

This is a kernel-filtration statement for the actual adjoint, not
only a numerical cancellation criterion.

## 3. Passage to the whole ordinary mirror

Let B=[[C,0],[DE,E]] be the mirror's triangular base, and use a_C,J_C
for its top restriction and top inflation. Put

    F=J_C a_Cν_B,       R_F=Fʳ=ν_B⁻¹J_C J_Cʳ.

The actual iterates are

    Fʰ=J_C Q^(h−1)a_Cν_B,
    R_Fʰ=ν_B⁻¹J_C(Qʳ)^(h−1)J_Cʳ       for h≥1.              (8)

Since ν_B⁻¹J_C is fully faithful, (7) shows

    ker(R_Fʰ)=ker(QʳJ_Cʳ)       for all h≥2.                   (9)

This conclusion needs only the nilpotence and right-generation
assumptions on I₀. It does not require I to generate on the left.

Now additionally assume that the actual left C-module I generates
Perf(C). Then Q is conservative, because
D(QX)=RHom_C(X,I). The first formula in (8) gives

    ker(Fʰ)=ker(F)       for every h≥1.                        (10)

Thus both complete mirror functors, not merely their compressed
returns, have uniformly bounded mortal filtrations.

For clarity, the actual adjunction implication used here is the
following. If an adjunction T⊣R has
K=union ker Tⁿ=ker Tᴺ and Tᵃε invertible, then R preserves K.
For X∈K, RᴺX∈K, and

    Hom(RᴺX,RᴺX)=Hom(TᴺRᴺX,X)=0.

Hence Rᴺ kills K. The cone of the actual unit belongs to K by the
triangle identity, so Rᴺη is invertible. The dual implication uses
the bounded mortal filtration of R.

Apply this to (9)–(10). The eventual counit and unit tests for F⊣R_F
are equivalent. By the complete square-zero mirror criterion, the
ordinary algebra End_(T(C))(T(C)⊕DE) therefore satisfies Gorenstein
symmetry. This is a conclusion about the complete regular evaluation
tests, including ordinary-realization defects.

Without the additional left-generation assumption on I, (9) still
proves that an eventual R_F-unit implies an eventual F-counit. In
the side convention of claim20, finite left regular injective
dimension then implies finite right regular injective dimension.
The reverse implication has not been established under those weaker
assumptions: it would require a bound on the F-mortal filtration.

## 4. Both corrected seeds remain in the statement

Let f_E select the E block in B. The seeds have not been discarded:

    W=a_Cν_B²(Bf_E),
    Z=J_Cʳν_B⁻¹(Bf_E)=ν_Ca_Cν_B⁻²(Bf_E).

The exact side tests remain

    id(R_R)<∞ ⇔ QⁿW=0 for some n,
    id({}_R R)<∞ ⇔ (Qʳ)ⁿZ=0 for some n.

Equation (7) reduces the latter test to JʳZ=0. Under left generation
of I, the former reduces to W=0. Sections2–3 prove their equivalence
through the whole F-adjunction and its actual unit/counit, rather than
assuming that a symmetry theorem for K or Q alone decides the seeds.

## 5. An explicit nonzero coupling over A10

Use A=A10 in traversal order, with arrows a₁,a₂:U→V and
b₁,b₂:V→U and relations bⱼaᵢ=0. Let

    I₀=ker(A→k(U --a₁→V)),
    N=P_V=e_VA,       L=N.

Here NI₀=k b₁⊕k b₂ is nonzero. The algebras in (1) have
dim C=14, E=A₀×k of dimension4, and the ordinary mirror has
dimension40.

Left generation of I is explicit. Its old U column is (Ce_V)².
Its old V column splits as J S_U⊕Cf, since multiplication by a₂
on N is zero. Thus I contains Ce_V,Cf,J S_U. The first two give
J(Ae_V), and J(Ae_V),J S_U generate J Perf(A) by the old
S_U-projective resolution. Together with Cf they generate Perf(C).
As always I f=0 on the right, so the ideal generates on exactly one
side.

The pairing (5) is genuinely nonzero. On the basis e_V,b₁,b₂ of N,
it vanishes on DL⊗span(b₁,b₂), while on DL⊗e_V it records the
two values φ(b₁),φ(b₂). Its rank is2. In particular this example
is not the previous zero-coupling36-dimensional construction.

The E summand k at the new vertex is isolated, and its corresponding
right C-injective is S_f=D(Cf). For that individual bottom projective,
the corrected right-seed formula has no derived-end correction:
DE⊗_C Cf=DE f=k maps isomorphically to the matching DE-component.
Its right seed is therefore ν_C(Cf), a nonzero object. Since Q is
conservative, the right regular dimension is infinite. The complete
symmetry argument above then forces the left regular dimension to be
infinite as well.

The result closes changes of the coupling over this fixed nilpotent
A10 ideal under the stated directional-generation hypothesis. It
does not cover a nonnilpotent ideal I₀: the nonzero annihilator
A_N supplying (6) can then disappear. That is a precise changed
construction boundary, not a claim that such a change supplies a
finite regular side.
