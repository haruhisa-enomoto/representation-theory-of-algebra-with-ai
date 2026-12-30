# Coupling the alternating summands and the fourth extension obstruction

Date: 2026-11-18T11:21:35+09:00
Agent: Codex /root
Status: proved/agent, without independent audit or owner check.

The [2996-dimensional mixed-weight construction](2026-11-18-112050-an-alternating-mixed-weight-construction-and-the-graded-cartan-test.md) has
alternating summands iK_i⊗DP_i in its square-zero ideal. We change
both coefficient extensions and both maps to the new right columns
so that the sections giving these summands cease to exist. The
result has the same dimension and integral regular Euler classes.
Each new right projective still has infinite injective dimension.
This time the obstruction is visible in degree four for every
iterate without extracting either original bimodule summand.

## A test on arbitrary mixed weights

Consider the diagonal pullback with any finite list of weights
and nonzero β_j at every new vertex. Use F=X⊗_B^L−, G=J'⊗_B^L−,
P_j=Bf_j and h_j=DP_j⊗_B^L− as in the [general construction](2026-11-18-111855-point-attachments-at-any-weight-on-the-reflected-chain.md).
If Ext⁴_B(U_i,P_i)≠0, the new right projective f_i R has infinite
injective dimension. The inflated right DP_i also has infinite pd.

First, Ext⁵_B(U_j,P_b)=0 for every j,b. The left triangular
presentation has first term iL_{s_j} and middle term iU_{0j}⊕P_j.
In degree five the Ext group in question is the cokernel of
Ext⁴_Γ(U_{0j},L_{s_b})→Ext⁴_Γ(L_{s_j},L_{s_b}).
By old Serre duality its dual is the kernel of composition with β_j
on Hom_Γ(L_{s_b},L_{s_j}). For unequal weights the source is zero.
For equal weights the source consists of scalars, and β_j≠0 makes
the map injective. All h_j have homological amplitude at most five
because the triangular base has global dimension at most five.

By the same triangular presentation on an arbitrary left module M,
G(M) has cohomology only between −2 and 0. Indeed G(iY)=i(J⊗^L Y)
has amplitude at most one by the old right projective presentation
of J, and G(P_j)=iT_j is an ordinary module. Truncating a bounded
complex with lowest cohomology degree b therefore puts G of that
complex in degrees at least b−2.

Now C=iV_{0i} has h_i(C) nonzero in degree −4 by β_i and old Serre
duality. Each h_j(C) has lowest possible degree −4 since C is old.
The triangle

    ⊕_j U_j⊗ₖ h_j(C) → F(C) → G(C) →

shows that the lowest cohomology of F(C) is in degree −4 and is a
direct sum of U_j containing U_i. Suppose the lowest cohomology of
a later iterate C' is in degree b and has this same form. The
spectral sequence for h_j(C') has terms
Tor_p^B(DP_j,H^q(C')) in total degree q−p. All terms below b−4
vanish by the bound p≤5 and the preceding degree-five calculation
on the bottom cohomology. For j=i the term p=4,q=b is nonzero by
Ext⁴_B(U_i,P_i)≠0. It survives, since incoming differentials
start in columns p≥6 and outgoing differentials land below row b.
Thus h_i(C') has nonzero degree b−4. As G(C') starts at b−2, the
lowest cohomology of F(C') again is a direct sum of U_j containing
U_i, now in degree b−4.

It follows that Fⁿ(iV_{0i}) has nonzero bottom cohomology in
degree −4n for every n≥1. The cone for f_i R is iV_{0i}[1], proving
the asserted infinite injective dimension. Also h_i Fⁿ(iV_{0i})
never vanishes. Therefore the derived right X powers on DP_i never
vanish, which proves its infinite pd after inflation.

For deciding this fourth Ext group one can use only old modules.
The same presentation of U_i gives, by Serre duality, that
Ext⁴_B(U_i,P_i)=0 precisely when

    Hom_Γ(L_{s_i},L_{s_i}) → Hom_Γ(L_{s_i},U_{0i}) is surjective,
    Ext¹_Γ(L_{s_i},L_{s_i}) → Ext¹_Γ(L_{s_i},U_{0i}) is injective.

Both maps are induced by β_i. This follows from the cokernel in
degree three and the kernel in degree four in the triangular long
exact sequence. The source of the first map has dimension one.

More generally, on the new indices draw an arrow j→i when
Ext⁴_B(U_j,P_i)≠0. A directed cycle forces infinite id at every
new vertex on that cycle. Start its regular kernel with the
corresponding U_j in degree −4. The same surviving term p=4,q=b
carries that summand to a copy of U_i in degree b−4 whenever the
arrow j→i is present. Iterating along the cycle proves the assertion.

## The changed algebra

Retain N_i,D_i,K_i,N'_i,T_i,θ_i and the attaching weights 0,1
from the [explicit mixed-weight example](2026-11-18-112050-an-alternating-mixed-weight-construction-and-the-graded-cartan-test.md). Replace both
thin B_i by T_e, supported on 4 and 3 with e=1 and all other
arrows zero. Every N'_i and L_{s_i} maps onto T_e by a top
functional annihilating E V_m, where E is the raising operator.
Define a nonsplit extension 0→T_e→W_i→N'_i→0 as follows.

For i=0 pull back a self-extension of T_e along N'_0→T_e. Its e
arrow is the two-by-two identity, s has only an upper off-diagonal
entry 1 and all other arrows vanish. A lift of the top functional
would force it to vanish by the s equation, because the source has
trivial sl₂ action and the target z action is zero.

For i=1 use instead the self-extension with e the identity, f the
single upper off-diagonal entry 1, and all other arrows zero. The
functional ℓ takes the lowest-weight vector v₁ to 1 and kills v₀.
If the quotient from N'_1 lifted, its other top functional a would
satisfy aE+ℓF=0, where F is the lowering operator on V₁. Evaluating
at v₀ gives 1=0. These two lift obstructions prove nonsplitting.

Put V_{0i}=K_i⊕W_i. Use the quotient L_{s_i}→T_e as β_i into W_i.
For the map π_i:V_{0i}→T_i take on W_i the composite through N'_i
and on K_i a nonzero map ε_i to the socle of T_i at vertex 3.
Such ε_i exist. For i=0 the vertex-4 component of K_0 is zero
and its vertex-3 component has dimension three. For i=1 the two
dimensions are one and seven, and the five arrow images from its
vertex-4 component span at most five dimensions. A nonzero
functional annihilating those images supplies ε_i. In both cases
set all other components of ε_i to zero. Let U_{0i}=ker π_i and
use its canonical inclusion in V_{0i}. The image of β_i lies in
the kernel because it is in T_e⊂W_i.

The old columns are still nonsplit. A lift of θ_i to V_{0i} has
zero projection to K_i⊂N_i and to N'_i, since the old central
characters differ from that of L_{s_i+1}. Its image under π_i
would therefore be zero. Also U_{0i} has no section over the
specified direct factor K_i of V_{0i}. Such a section would
lift −ε_i to W_i and hence to N'_i. For i=0 every map K_0→N'_0=N_0
is a scalar multiple of its original inclusion and dies under the
projection to T_0. For i=1 there are no maps K_1→N'_1. Indeed
Ext¹_Γ(D_i,N'_i)=0 by old Serre duality and the two-term complex
computing RHom(N'_i,D_i). Applying Hom(−,N'_i) to K_i→N_i→D_i
then gives the asserted surjectivity from End(N_0)=k in the first
case and vanishing in the second case by distinct central characters.
This removes the sections that supplied the two specified alternating
bimodule summands.

The dimension vectors of V_{0i} and T_i are unchanged, so the algebra
again has dimension 2996 and passes both ideal-graded regular Euler
tests. But β_i kills the cohomology class of z⊗id in
Ext¹_Γ(L_{s_i},L_{s_i}). The class is nonzero because the central
element acts by a scalar. In the old resolution its image under β_i
is the cochain sending a top vector to the z-arrow applied to its
image in T_e. That arrow is zero there. Consequently the fourth
Ext obstruction is present at both vertices. Each new regular cone
has nonzero iterates in all the degrees just calculated.

## Keeping the degree-one class while removing the same sections

There is also a modification which retains the two original thin
B_i, with z acting as the identity. Use V_{0i}=B_i⊕K_i⊕N'_i from
the [alternating example](2026-11-18-112050-an-alternating-mixed-weight-construction-and-the-graded-cartan-test.md) and the projection
π_i=ε_i+π_{N'_i} above. The absence of sections over K_i is proved
by exactly the same Hom calculation. Now Ext⁴_B(U_i,P_i)=0 for
each i. Indeed all maps L_{s_i}→V_{0i} land in B_i, since K_i and
N'_i embed in or are old modules of different central character.
Hom(L_{s_i},B_i) is the single weight line defining β_i, and this
line lies in U_{0i}. The central degree-one class maps nontrivially
to Ext¹_Γ(L_{s_i},B_i) because z acts by the identity and the
weight functional has nonzero class in the cokernel of the
diagonal differential for B_i.

For s_i=0,1 this central class spans Ext¹_Γ(L_{s_i},L_{s_i}).
This follows directly from the old Lie cochain complex. The sl₂
part has no degree-one cohomology with trivial coefficients since
sl₂ is perfect. For End(V₁)=k⊕sl₂ its extra one-cocycles are
derivations of sl₂, which are inner. Indeed, after subtracting an
inner derivation one can make the image of the weight element H a
multiple of H. The equation [H,E]=2E forces this multiple to be
zero. The images of E,F are then multiples of E,F with opposite
coefficients by [E,F]=H. This remaining derivation is inner as
well. The central element contributes the one-dimensional invariant
space of End(V_{s_i}).

With the amended π_i the summand B_i still splits off inside V_{0i}
and π_i kills it. Thus the full bimodule contains
Z_i=(B_i,k_i,β_i)⊗DP_i as a direct summand. For its left factor
U'_i one has Ext²_B(U'_i,P_i)=Ext¹_Γ(L_{s_i},L_{s_i})≠0. The
adjacent Ext¹_Γ(B_i,L_{s_i}) and Ext²_Γ(B_i,L_{s_i}) terms vanish
by old Serre duality and the two-term calculation for B_i. Hence
Z_i powers on iV_{0i} are nonzero at every length and both new
projectives still have infinite id. This variation attains the
two diagonal fourth-Ext vanishings, retains the graded Euler
classes, and removes the original alternating sections. The
degree-two self-extension of each remaining split factor detects
the failure.

## Canonical implications

In a different-weight construction with finite right regular side,
every β_i must span Hom(L_{s_i},U_{0i}) and must preserve the
degree-one self-extension space injectively. This restriction
persists after the original alternating summands have lost their
sections. It is compatible with, and independent in its derivation
from, the ideal-graded Cartan criterion.
