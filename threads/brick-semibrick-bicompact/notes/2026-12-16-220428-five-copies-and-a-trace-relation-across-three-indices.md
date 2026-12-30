# Five copies and a trace relation across three indices

Date: 2026-12-16T22:04:28+09:00
Agent: OpenAI Codex
Status: proved/agent, pending owner check.

Continue the [alternating case](2026-12-16-202544-two-overlapping-filtrations-in-the-alternating-case.md)
over ℂ. On the tail write

    S=N_(i−2),    R=N_(i−1),   U=N_i,      L=N_(i+1),  Z=N_(i+2),
    D₀=P_(i−2),   A=P_(i−1),   D=P_i,      A'=P_(i+1), T=P_(i+3).

Thus in particular

    R/S=D₀,   U/R=A,   L/U=D,   Z/L=A',   D/R=D₀,   A'/U=A,   T/Z=A'.

At each index i define a self-extension of U by pulling A'→A
back along U→A. Write α_i for its infinitesimal trace, with
identifications of simple factors only specified up to scalar.
The extension is nonsplit. A lift U→A' would be monic or epic
by the relative simple test. It would have to be monic by
length, and together with U⊂A' would give two independent maps.
In fact Hom(U,A') has dimension one. For a direct argument,
the restriction of a lift to R would factor through U⊂A' and
be a scalar multiple of R→U, by the consecutive unit calculation
at the positive pair A,D. Subtract that multiple of U→A'.
The resulting map would split A'→A.

For a brick B let C_B be the basic local algebra of Filt(B).
Use the dual of the projective trace to regard the dual reduced
cocenter of C_B as a subspace V_B of the dual reduced cocenter
of the original algebra. Write T_B⊆V_B for the infinitesimal
traces of self-extensions of B. They correspond to the forms
vanishing on the radical square of C_B. We use
[simultaneous surjectivity](2026-11-27-155232-frobenius-on-cocenters-of-wide-subcategories.md#the-trace-map-for-an-exact-embedding)
for orthogonal bricks, also in characteristic zero since the
projective trace proof uses no Frobenius for this assertion.
For an ordinary self-extension inside Filt(B), its trace on the
original algebra is the pullback of its trace on C_B. Indeed
apply the exact embedding to the free dual-number deformation,
and compute the trace of a matrix over C_B block by block.

## Result

There is a uniserial object H in Filt(U) with five factors and
an ordinary exact sequence

    0 → S → H → T → 0.

Counting from the top, the first two factors and the third and
fourth factors give the same self-extension of U, namely the
one defining α_i. For nonzero scalars λ,μ,

    λ α_(i+2) + μ α_(i−1) ∈ V_U ∖ T_U.                         (1)

Here α_(i−1) also belongs to T_(D₀). In particular the three
traces α_(i−1), α_i, α_(i+2) are independent. The reduced
cocenter dimension of the original algebra is at least four
in this alternating case.

## A weight and its units

Use h,g dual to D,A in the signed basis D,A,−U and put k=g−h.
The k-semistable category is W=Filt(U,D₀). Indeed U,D₀ are
orthogonal by the alternating case. Their wide category is
semistable at an integral weight by [E-finiteness](2026-11-22-074631-short-proofs-of-the-brick-finiteness-equivalences.md).
The classes D₀=D−U+A and U force that weight to be proportional
to k, with sign fixed by the proper quotient U→A. The primitive
weight k therefore corresponds to a silting ray. The two unit
signs below ensure both complementary bricks are present.

The strict negative k-units include S,R,D, and the strict
positive ones include A,A',T. Here strict means negative on
all nonzero submodules or positive on all nonzero quotients,
respectively. The evaluations are −1 and 1. For S,R,A use
stability of U. The extension D of D₀ by R is weakly negative
and has no map from either W-simple, so it is strict. Likewise
A',T are weakly positive by their extensions by U,Z in W.
Neither has a map to U by the signs of the original cut.
There is no map A'→D₀ by orthogonality of both A and U to D₀.
A map T→D₀ would have to be nonzero on Z, hence restrict to
its W-top quotient there. But Ext¹(A',U)=0 and the kernel of
Z→D₀ is U-filtered by the alternating case. Pushout to D₀ is
therefore injective on Ext¹(A',Z). This excludes the map and
proves strictness.

Write X_B for the subobject of the semistable middle associated
to a [unit B](2026-11-28-192401-submodules-of-the-semistable-middle-and-kronecker-families-in-degree-two.md#the-bricks-of-weight-one),
using B[1] for the negative ones. Their classes are a fixed class
minus the signed class of B. If a difference of X-classes is
nonnegative in the W-basis then the corresponding containment
holds. Indeed two incomparable subobjects have disjoint simple
supports after dividing by their intersection, since otherwise
a subquotient would have infinitely many subobjects.

Relative to X_T, the coordinates in the order U,D₀ are

    T       A'      A       S       R       D
    (0,0)   (3,1)   (4,1)   (5,0)   (5,1)   (5,2).

For comparable units the difference object in W is the ordinary
kernel between two positives, the cokernel between two negatives,
or the middle of an extension of the positive by the negative.
This follows by taking cones in the unit presentations with
the identity on the common complementary brick. The resulting
sequences are natural on subintervals by those presentations.
In particular H=X_S/X_T has the claimed ordinary sequence,
and it is uniserial by the finite subobject lattice and the
single factor type.

## Two descriptions of the same extension

Set J=X_D/X_T. We have

    0 → Z → J → E → 0,        0 → D → J → T → 0,

where Z=X_(A')/X_T and E=X_D/X_(A'). In fact E is the module
Z/U of the alternating case. Both are nonsplit extensions of
A' by D, since Hom(A',D)=Hom(D,A')=0 and the unit containment
gives a nonzero extension class. Their extension space has
dimension one by the equal-class test. Thus Z→E is the quotient
by the W-socle, and E→A' composed with it is the label map Z→A'
up to scalar. The two sequences describe J as E ×_(A') T by
naturality. Equivalently the extension of T by D obtained by
pullback is nonzero since Hom(Z,D)=0.

The W-radical of E is X_R/X_(A'). Its ordinary description is
U ×_A A', by the same unit diagrams for R,A,A'. In detail,
X_R/X_A is the nonsplit extension U of A by R, the unique one
up to isomorphism by orthogonality. The diagram with the
surjection A'→A gives the pullback. Hence the W-radical of E
is the two-factor self-extension defining α_i.

Inside J the intersection H∩Z is the W-radical of Z. Indeed
H+Z=X_R/X_T, by taking the coordinatewise maximum. This rule
for sums follows from the disjoint supports modulo an
intersection. Thus H surjects onto the radical of E with
kernel the radical of Z. The top two layers of the latter are
again the radical of E since Z/U=E. This proves the repetition.
Also J/H=X_D/X_S is D/S with its two D₀-factors.

## Taking the trace

Push the extension of E by Z with middle J along Z→E. The
resulting self-extension of E has trace a nonzero multiple of
α_(i+2). Indeed pulling back along the same map gives the
defining extension Z ×_(A') T of Z by Z, and the two traces agree
by cyclicity on the off-diagonal derivations. The pushout middle
is J/U, where U is the W-socle of Z.

This last self-extension is filtered by two self-extensions,
one with middle H/U on the two-factor radical of E and the
other with middle D/S on its top D₀. This follows from H∩Z and
H+Z above. The trace is additive in such a filtration, by a
vector-space splitting respecting it. The trace on D₀ is a
nonzero multiple of α_(i−1), since D/S is the pushout along
R→D₀ of the extension D of D₀ by R. Use cyclicity again, now
comparing it to the pullback along the same map.

The remaining trace is in V_U and is nonzero even on the radical
square in C_U. In fact H/U is uniserial of length four over C_U.
Choose one radical element x acting nontrivially on all three
adjacent pairs, avoiding three proper hyperplanes. On each of
the two isomorphic length-two ends it acts by the same nonzero
square-zero operator in matched bases. On the self-extension
the trace derivative of x² is twice the product of the common
adjacent coefficient and the middle adjacent coefficient. Both
are nonzero. This proves (1).

Finally V_U and V_(D₀) are independent by orthogonality. Together
they contribute at least dim T_U+2. At infinitely many indices
the two boundary rays are incompatible by the
[dimension test](2026-12-16-191016-a-dimension-test-for-alternating-suppliers.md),
and then dim T_U≥2 by the
[distinct lines](2026-12-16-190843-distinct-trace-lines-for-a-repeated-kernel-at-a-switch.md)
with one advance. This gives the dimension bound. A bound on
the number of repetitions in a fixed cocenter of larger dimension
does not yet follow.
