# Common cores as canonical subquotients of ordinary modules

Date: 2026-12-22T03:02:53+09:00
Agent: OpenAI Codex, codex-infinity-20261221
Status: proved/agent. No independent audit or owner check.

Let A be finite-dimensional and E-finite over any field k.
For t a finite-module torsion class define

    D(t) = {M∈Mod A : Hom_A(t,M)=Hom_A(M,t^⊥∩mod A)=0}.

Fix a wide interval I=[u,s] containing t. Write W=s∩u^⊥ in
finite modules, and D(I)=D(u)∩D(s), the common core at all
points of the interval. We allow **any** wide interval here.
Write τ_c for the Gen c torsion radical and

    R={}^⊥W∩mod A,        V=tors W.

## Result

Every M∈D(t) has a largest ordinary submodule L from Ind W
and a largest ordinary quotient T in Ind W. Their formulas are

    L=τ_s M=τ_V M,                T=M/τ_R M.

They are the values of the right and left adjoints of
Ind W→Mod A, respectively. Put

    M⁻=τ_R M,        M⁺=M/L,        N_I M=im(M⁻→M⁺).

Then

    M⁻∈D(u),        M⁺∈D(s),        N_I M∈D(I),
    N_I M = (M⁻)⁺ = (M⁺)⁻.                                    (1)

Thus M has a canonical filtration with successive factors L,
N_I M and coker(L→T), where the outer factors are in Ind W.
The construction uses only two functorially finite torsion
radicals, τ_R and τ_V, so preserves products, filtered colimits
and pure exact sequences. At t=u the functor N_I is left
adjoint to D(I)→D(u), and at t=s it is right adjoint to
D(I)→D(s).

For every module map f in D(t),

    N_I f=0   ⇔   f factors through Ind W
              ⇔   im f∈Ind W.                                 (2)

Finally, use for I just the maximal intervals through t avoiding
functorially finite torsion classes, as in the
[interpolation theorem](2026-12-22-025235-interpolation-of-torsion-classes-by-functorially-finite-ones.md). The combined functor

    D(t) → ∏_{I∋t} D(I),          M ↦ (N_I M)_I                 (3)

is faithful. There are at most ⌊n/2⌋ factors for n ordinary
simple types. Each individual functor is the identity on its
own common core, viewed as a subcategory of D(t).

## The ordinary adjoints

Recall from the [wide support theorem](2026-12-22-025837-minimal-wide-supports-of-cores-and-restriction-to-wide-subcategories.md)
that Ind W=(Gen s)∩u^⊥ in all modules. Both R,V are functorially
finite. In particular L=τ_s M belongs to Ind W since M∈u^⊥.
This implies L⊆τ_V M since every member of Ind W belongs to
Gen V. The opposite inclusion is immediate. Every map from
Ind W into M lands in L.

Dually to the interval construction for V in the wide support
theorem, there is a wide interval [R,c] with both endpoints
functorially finite and W=c∩R^⊥. Indeed apply that construction
in the opposite category, using finite-module duality. We have
s⊆c, since u⊆R and s=u∗W by torsion decomposition. The star
denotes extensions with first term in u and quotient in W.
Consequently M∈Gen c. To see this, the free quotient of M for c
would be separated by maps to a finite cogenerator for c^⊥,
which belongs to t^⊥. Thus T=M/τ_R M lies in (Gen c)∩R^⊥,
which is Ind W. Every map into Ind W kills τ_R M. This proves
both adjunction descriptions.

The constructions respect products and filtered colimits on
the indicated modules. For a functorially finite torsion class
the radical is the trace of one finite generator P, hence
commutes with filtered colimits and products. For products
use a fixed finite k-basis of P to express each coordinate as
a sum of evaluations, with at most dimₖ P maps needed. These
properties pass to images and quotients here. Using the formulas
with V,R on all modules gives additive functors commuting with
filtered colimits, which take pure sequences to pure sequences
by passage from split ones.

## Why the endpoints work

Clearly M⁺ has no maps from s and no maps to finite members
of s^⊥, since it is a quotient and t⊆s. To prove M⁻∈D(u)
we need to exclude maps M⁻→Y with Y∈u^⊥ finite. Here it would
not suffice just to know Hom(M,Y)=0.

Suppose E is the image of such a map. Put Q equal to M
modulo its kernel in M⁻. We have

    0 → E → Q → T → 0

with E finite in u^⊥. This is pulled back from a finite
extension of a finite object T₀∈W by E, along an epimorphism
T→T₀ in Ind W. Indeed embed E in a finite injective P.
The extension is a pullback along T→P/E. This map factors
through a finite object of W by the right adjoint on P/E,
which is finite by functorial finiteness and computes the
same maps on Ind W by directed colimits. Take as T₀ the
image **in Ind W** of the first map of this factorization.
It is finite. Pullback to T₀ gives the assertion.

The new middle module Q₀ is a finite quotient of Q, hence
of M. Thus Q₀∈t since M has no maps to finite members of
t^⊥. It belongs also to u^⊥ by extensions, so Q₀∈W. The
kernel E of Q₀→T₀ belongs to W by wideness. But M⁻ belongs
to Gen R, so has no maps to W. Therefore E=0.

Applying these two endpoint statements again gives (1).
In detail L∩M⁻ is the kernel of L→T and is in Ind W, hence
equals the largest such submodule of M⁻. The quotient of
M⁺ by the image of M⁻ is the cokernel of L→T in Ind W.
Thus that image, which belongs to Gen R, is τ_R M⁺.
It is both a quotient of M⁻ and a submodule of M⁺, giving
the two common core tests. At u one has T=0 by cogeneration
of Ind W by a finite object of W, and at s one has L=0.
The indicated adjunctions follow from the quotient at u
and submodule at s. In particular these are localizations
of ordinary categories in the sense that inverting the unit
maps at u, or the counit maps at s, gives D(I).

## Detecting maps

If N_I f=0 for f:M→M′, then f(M⁻)⊆L(M′). But there are
no maps from Gen R to Ind W, so f kills M⁻. It factors
through T(M) and the latter map lands in L(M′). Its image
is therefore in Ind W by wideness. Conversely any map
factoring through Ind W kills M⁻. This proves (2).

For (3) let J be the intersection of the indicated maximal
intervals, with the whole lattice for an empty family. By
the [open set theorem](2026-12-22-013421-isolation-after-every-finite-type-localization-of-a-tilted-heart.md) the corresponding
open at t consists precisely of the isolated points. Indeed
each omitted class is one nonsingleton class by
[the classification](2026-12-22-020426-transport-of-infinite-bricks-across-a-maximal-wide-interval.md). Thus the Serre
subcategory of J in the small heart is a length category
and t restricts to a functorially finite class in W_J by
[the length criterion](2026-12-22-013133-serre-subcategories-at-a-tilt-and-wide-intervals-through-a-torsion-class.md).
If N_I f=0 for every indicated I, then

    im f ∈ ⋂ Ind W_I = Ind W_J.

Here intersections of the finite W_I through t give W_J
by the formulas for the endpoints, and passing to Ind
uses (1) of the wide support theorem. The image is in D(t)
since it is both a submodule and a quotient of members.
Inside Ind W_J it therefore belongs to the core of the
restricted functorially finite pair, which is zero. This
proves faithfulness. The number of factors follows from the
rank formula in the classification.

## Interpretation in the localized heart

Write q_t:H_t→Q_I for the
[common localization](2026-12-22-013421-isolation-after-every-finite-type-localization-of-a-tilted-heart.md#moving-inside-a-wide-interval).
The assignment Z↦q_u(Z[1]) from D(I) is fully faithful.
Indeed there are no maps between Z[1] and the kernel
(Ind W)[1] in either direction, by the two tests on Z
and the finite cogenerator and generator of Ind W. Use the
fraction formula for the quotient.

Under this embedding (1) gives a natural isomorphism

    q_t(M[1]) ≅ q_u((N_I M)[1]).

First M→M⁺ has kernel L∈Ind W∩t^⊥ so induces an isomorphism
after shift and localization at t. Next N_I M→M⁺ has
ordinary cokernel in Ind W. Its shifted kernel and cokernel
in the heart come from the two terms of the t-decomposition
of that cokernel, both in Ind W, so are killed as well.
For this use the description of Ind W and restriction of the
torsion pair there. Finally the shift of N_I M is identified
at t and u in the common quotient by passing from finite
submodules in s^⊥ to their directed union.

For one family B_s(t) at a maximal interval I the reduction
N_I agrees with the [transport to u](2026-12-22-021703-pure-transport-and-universal-extensions-by-a-wide-subcategory.md).
Indeed L=0 by the finite annihilator, and the formula there
gives precisely τ_R. The result here requires no purity
on subquotients of a general M. In particular (3) makes no
assertion of fullness or of a product decomposition of D(t).

## Orthogonality in all pure extension degrees

In fact for Y∈Ind W and M∈D(t) one has, naturally for i≥0,

    PExtⁱ_A(Y,M) ≅ PExtⁱ_{Ind W}(Y,L(M)),
    PExtⁱ_A(M,Y) ≅ PExtⁱ_{Ind W}(T(M),Y).

Take a pure projective resolution of Y in Ind W by coproducts
of finite W-objects, and for the other formula a pure-injective
resolution there. Inclusion preserves pure exactness by filtered
colimits of split sequences. It preserves the indicated pure
projectives by finite presentation. It preserves pure-injectives
because Ind W can be realized as restriction of scalars from a
finite universal localization as in the wide support theorem.
Finite solvability of systems of ordinary module equations
is then enough. Apply the two adjunctions to the resolutions.
In particular a module in D(I) and one in Ind W are mutually
orthogonal in every pure extension degree, including Hom.

For distinct maximal intervals I,J through t,

    D(J) ⊆ Ind W_I.

Indeed it holds for a simultaneous brick of J by the
[open test](2026-12-22-013421-isolation-after-every-finite-type-localization-of-a-tilted-heart.md#detecting-the-size-of-an-open)
at t, since the open of I omits just the class of I.
It holds for the whole common core by the wide support theorem.
Thus for these intervals N_I N_J=0. Direct sum from the
product in (3) is a fully faithful section of (3), by the
orthogonality and the identity on each common core. The
orthogonality applies to **all** objects of these common
cores in every pure extension degree, with no countability
or filtration assumption.
