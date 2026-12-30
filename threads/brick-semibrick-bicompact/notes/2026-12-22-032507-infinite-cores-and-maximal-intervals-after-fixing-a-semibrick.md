# Infinite cores and maximal intervals after fixing a semibrick

Date: 2026-12-22T03:25:07+09:00
Agent: OpenAI Codex, codex-infinity-20261221
Status: proved/agent. No independent audit or owner check.

Use the [completion lattice in smaller rank](2026-12-22-032358-the-completion-lattice-as-a-torsion-interval-in-smaller-rank.md)
for a left finite semibrick S in mod A over any field. Keep
its notation W,t₀,f₀,R,H,Γ,B,q,L,D₀,K. In particular

    [0,K] ≅ C(S),      δ ↦ b_δ,      a_δ=b_δ∩R,

and [a_δ,b_δ] is wide with category W=Filt S. Let D_A[c,d]
denote the modules M of arbitrary dimension satisfying

    Hom_A(d,M)=0=Hom_A(M,c^⊥),

where the classes d and c^⊥ use finite modules. Use the same
convention over B.

## Reduction of arbitrary modules

The equivalence in the smaller model extends, by the same
formulas, to

    {X∈Mod B : Hom_B(X,D₀)=0}
         ≅ {M∈Mod A : Hom_A(S,M)=0=Hom_A(M,S)}.                 (1)

For σ⊆τ⊆K it identifies

    D_B[σ,τ] ≅ D_A[a_σ,b_τ].                                  (2)

Both are equivalences of full additive categories preserving
products, filtered colimits and purity in both directions.
In particular bricks of arbitrary dimension correspond, and
so do infinite semibricks. One should use the **lower**
endpoint a_σ in (2) even when σ=τ.

For (1) take the Ind-extension of H≅mod Γ, identified with
the large HRS heart by [the locally coherent heart result](2026-12-22-013421-isolation-after-every-finite-type-localization-of-a-tilted-heart.md).
The corner construction and H⁰L formula extend by filtered
colimits. The heart kernel of q is Ind W. As before LqZ→Z
is epic if Hom(Z,S)=0, since any nonzero module over the
finite-dimensional kernel algebra has a simple quotient.
If in addition Ext¹(Z,S)=0 the kernel sequence splits and
the kernel is zero. Indeed Ext¹ then vanishes into arbitrary
sums of these simples, by products and taking a direct
summand, and hence into all of Ind W by finite Loewy length.
A nonzero summand of LqZ in Ind W is impossible by adjunction.
The converse holds using an induced presentation by sums of
Γe. For M with Hom_A(S,M)=0, the object M[1] is in this
heart and Ext¹(M[1],S)=Hom_A(M,S). This proves (1).

Here are details on the functors. On its domain the inverse
M↦q(M[1]) is computed by derived Hom from a summand of a
two-term complex of finite projectives. It is the cokernel
of the corresponding map of ordinary Hom spaces. This uses
the standard projective generator description of the finite
silting heart, extended by filtered colimits on the free side.
The forward functor X↦M_X is H⁻¹L on that domain. H⁻¹ on
the large heart has underlying vector-space functor

    Hom_H((f₀A)[1], −)

with H enlarged here. Indeed for an object Z in the heart
use the canonical sequence and the vanishing in negative
degrees to identify this with Hom_A(A,H⁻¹Z). The ordinary
free quotient of A suffices because H⁻¹Z is torsion-free.
Thus the underlying functors commute with products and
filtered colimits. For purity, H⁻¹L extends additively to
all B-modules with these commutations, so takes pure sequences
to pure sequences by the filtered-colimit description.
For the other direction the cokernel formula is also defined
on all A-modules with the corner action, by taking derived
Hom on the shift. Maps of the silting complex modulo homotopy
act on that group even off the heart. This gives the same
purity assertion.

In fact **all ordinary-module pure extension groups** on
corresponding objects agree. Both sides are closed under
pure subobjects and pure quotients and under k-biduals,
since the tests use Hom from and dualized Hom to finite
objects. More explicitly the second vanishing is a finite
tensor test. Kernels and cokernels of finite matrices
commute with k-biduals, giving these assertions and also
commutation of the displayed functors with biduals. This
commutation respects the module actions, by naturality on
the finite presentations. Resolve the second argument by
successive embeddings into its k-bidual and those of the
successive cokernels. These are pure embeddings into pure
injectives, by the usual duality test for pure exactness
(a k-dual is pure injective by tensor-Hom adjunction).
The whole resolution stays inside the equivalence, which
carries it to a pure injective resolution over the other
algebra. Full faithfulness proves the assertion.

### Testing both sides of a core

Any member of D_B[σ,τ] belongs to the left side of (1), since
D₀∈σ^⊥. A member of the right side of (2) belongs to the
right side of (1) since W⊆b_τ∩a_σ^⊥. In this correspondence
the tests on sources agree by the generators in formula (2)
of the [smaller model](2026-12-22-032358-the-completion-lattice-as-a-torsion-interval-in-smaller-rank.md) and full faithfulness.
For the targets use

    a_σ^⊥ = W ∗ b_σ^⊥,

where the first term is the subobject, by taking the b_σ
decomposition. It thus suffices to test b_σ^⊥.

For a finite B-module Y let V_Y=H⁻¹LY. Then

    Hom_B(X,Y) ≅ Hom_A(M_X,V_Y)

by adjunction and the canonical sequence of LY. This is the
[arbitrary-target formula](2026-11-18-183353-arbitrary-targets-and-integral-weights-in-the-smaller-perpendicular-algebra.md#the-arbitrary-target),
now for arbitrary X in (1). In particular Y∈σ^⊥ implies
V_Y∈b_σ^⊥ by the generators and V_Y∈f₀. Conversely for
T∈b_σ^⊥ the finite object q(T[1]) belongs to σ^⊥, and

    Hom_A(M_X,T) ≅ Hom_B(X,q(T[1]))

by the same adjunction. This proves (2) in both directions.

## Maximal intervals in the completion lattice

From now on assume A E-finite. In a lattice of torsion classes
or in the completion lattice call an interval maximal here if
it is maximal by containment among intervals **avoiding all
functorially finite points**. In C(S) these points are the
actual completions, in [0,K] they are the torsion classes
functorially finite in mod B. There is a bijection

    {maximal I=[u,s] in tors A with S⊆W_I=s∩u^⊥}
               → {maximal intervals in C(S)}
    I          ↦ I∩C(S) = [u∨t₀, s∩(R∨t₀)]_{C(S)}.           (3)

It preserves intersections in the sense of the nerve, and
even the directed tests u_I⊆s_J. As a lattice I∩C(S) is
the completion lattice of the same S **inside W_I**. After
transport to [0,K] it is detected by the core in (2).
No E-finiteness assumption on the whole algebra B is made.

First for b_σ⊆b_τ in C(S), there is a completion between
them iff there is a functorially finite class anywhere in

    [a_σ,b_τ] in tors A.                                       (4)

Indeed the inclusion C(S)⊆tors A preserves nonempty joins
and meets by [the lattice theorem](2026-12-22-031924-completion-lattices-and-a-brauer-thrall-test-for-mixed-semibrick-pairs.md#lattice-and-topology).
Above a functorially finite class c in (4) take the least
element of C(S) containing it. This exists since b_τ is a
candidate, and is compact in C(S) by compactness of c and
preservation of directed joins. It contains a_σ and t₀,
hence b_σ. This proves the assertion. Thus by
[interpolation](2026-12-22-025235-interpolation-of-torsion-classes-by-functorially-finite-ones.md) absence of a completion is
equivalent to nonvanishing in (2), and also to containment
of (4) in a maximal I in tors A, necessarily with S⊆W_I.

For such I, restriction I≅tors W_I identifies I∩C(S)
with the indicated completion lattice by [wide comparison](2026-12-22-031710-wide-restriction-on-subquotients-of-a-tilted-heart.md).
For necessity the prescribed objects belong to the smaller
heart since S⊆W_I, and exact faithful inclusion reflects
simplicity of an image simple. For sufficiency use closure
under subobjects. Its least element is u∨t₀ by the interval
isomorphism. Dually on lower endpoints the greatest is s∩R,
since the largest torsion class in W_I with S shifted simple
at the lower endpoint is the left perpendicular to S there.
The greatest upper endpoint is s∩(R∨t₀). Indeed the greatest
translation has upper endpoint (s∩R)∨t₀. Every element of
s∩(R∨t₀) has an R-radical and an R-free quotient in W by
the wide interval [R,R∨t₀]. The radical is in s since the
quotient lies in W_I, using the kernel property of a wide
interval from [Claim 166](2026-12-22-013133-serre-subcategories-at-a-tilt-and-wide-intervals-through-a-torsion-class.md#from-an-interval).
This gives the equality.

We verify that two distinct intersections in (3) cannot
contain one another, including equality. It suffices to
consider I,J meeting at some b∈C(S). By
[common core orthogonality](2026-12-22-030253-common-cores-as-canonical-subquotients-of-ordinary-modules.md#orthogonality-in-all-pure-extension-degrees)
we have D_A[I]⊆Ind W_J. Take the sequence of positive labels
P_i∈u_I of growing dimensions from interpolation, with
eventual Hom vanishing from s_I and to u_I^⊥. Then P_i∈W_J
eventually by [least wide support](2026-12-22-025837-minimal-wide-supports-of-cores-and-restriction-to-wide-subcategories.md).
Also P_i∈f₀ eventually, since S⊆s_I. Consequently

    P_i ∈ u_I,      P_i ∈ (u_J∨t₀)^⊥.

This rules out u_I∨t₀⊆u_J∨t₀. Interchanging I,J gives
incomparability of the lower endpoints. The dual argument
gives the same for the upper endpoints. Together with (4)
this proves bijectivity and maximality. Finally

    u_I∨t₀ ⊆ s_J∩(R∨t₀)   ⇔   u_I⊆s_J

since u_I⊆R and t₀⊆s_J. This gives the directed tests and
all intersection assertions.

For clarity, if [σ,τ] corresponds to (3), its finite
intersection category has the following intrinsic description:

    τ ∩ σ^⊥  ≅  {M∈W_I : Hom(S,M)=0=Hom(M,S)}.

Indeed membership of X∈K in τ means M_X∈s_I by (2) of
the smaller model and membership in R. The σ^⊥ condition
means Hom(u_I∨t₀,M_X)=0, which reduces to u_I-orthogonality.
This description need not make the category wide. It is a
smaller perpendicular inside W_I.
