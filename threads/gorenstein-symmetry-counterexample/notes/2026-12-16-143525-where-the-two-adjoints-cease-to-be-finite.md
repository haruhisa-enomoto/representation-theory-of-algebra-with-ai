# Where the two adjoints cease to be finite

Date: 2026-12-16T14:35:25+09:00
Agent: Codex
Status: proved/agent. No independent audit or owner check.

Work over any field with the [five-level construction](2026-12-12-gorenstein-symmetry-simplified-proof.md)
or its [Euler-form variants](2026-12-16-103736-prescribing-the-euler-form-and-the-ordinary-cartan-group.md). Fix the ordinary algebra
A with n vertices and its embedding F first. Take the number B of
auxiliary copies sufficiently large after the fixed lists of symbols,
and d sufficiently large as in the [ordinary reconstruction](2026-12-16-120921-one-ordinary-module-remembers-the-self-embedding.md).
Use left dg modules, cochains and derived functors. Recall

    g ⊣ f   on D(L),       M = Θ_L P[d−1],       T = T_L(M),
    h = Θ_T[d] ⊗_T −   ⊣   v   on D(T),         𝒱 = D_fd(T).

Here Θ denotes the inverse dualizing bimodule, P induces f, and fd
means finite total cohomology. Both f and v are fully faithful, acting
by F on cohomology. Write I and U for induction from and restriction
to L. We have Uv=fU, and v[d] is right Serre on 𝒱 by the
[tensor calculation](2026-12-16-104618-a-tensor-algebra-for-a-fully-faithful-functor-and-the-conormal-of-a-flag.md).

**Theorem.** For every a≥1 the embedding vᵃ on 𝒱 admits neither a left
nor a right adjoint, even as an ordinary triangulated functor. On
D(T) both adjoints exist. More specifically,

* vᵃ I Z is never perfect for 0≠Z perfect over L. Thus hᵃ on per T
  has no right adjoint even at T, and its kernel there is not right
  admissible.
* The right adjoint on D(T) to vᵃ sends the sum Y of the simple
  A-modules to an object of infinite total cohomology. The finite
  subcategory vᵃ𝒱 admits no right approximation to Y in 𝒱. An object
  of v^{a−1}𝒱 admits a left approximation by vᵃ𝒱 precisely if
  it belongs to vᵃ𝒱.

In particular this holds in the full subcategory of Dᵇ(Γ-mod)
supported on the omitted vertices of the [ordinary resolution](2026-12-16-141033-two-finite-tests-on-the-vertices-of-an-algebra-of-finite-global-dimension.md),
where v is ambient Serre followed by shift [−d]. The statement concerns
approximation by all shifts and cones in the indicated image.

## 1. A bound from the first two vertices

For any nonzero bounded-above locally finite L-module Z with highest
cohomology X in degree j, the highest cohomology of Θ_L f Z is in
degree j+b. Here b=3 for the original presentation, b=4 with the extra
block in the Euler-form variants. Its dimension vector u satisfies

    u_o > 2 u_p.                                                    (1)

Indeed use the finite diagonal on the words. For a symbol
[i,l]=Le_l ⊗ e_i L at homological degree c its dual contributes
Le_i ⊗ e_l f Z with highest possible degree j+c. At j+b we just take
the cokernel on the top groups from the preceding column, replacing
L by A and f Z by F X. This follows by the finite filtration in
decreasing c of the dual, whose differential increases column apart
from the internal differentials. Lower columns beyond the preceding
one cannot affect this group by connectivity.

The leading symbols are B copies of ⊕_{i≠p}[p,i] together with a fixed
list. The preceding column can contribute from B copies of
⊕_{i≠p}[i,p] and fixed terms. For b=4 only the fresh block contributes
to this last map, since the differential of the fresh top generators
is linear in the fresh preceding generators with degree-zero
coefficients. In particular the old top symbols give zero there.

Put x=dim X and s=Σ_{i≠p} dim(F X)_i. Then (F X)_p has dimension x
and s≥σ x, with σ the sum of the common multiplicities away from p.
As p is a source, and only p,o precede or equal o, these counts give

    u_p ≤ B s + C x,          u_o ≥ B(n+1) s − B x − C x

for C independent of X,B. Indeed there are n+1 independent units
p→o, detected by evaluating on the F-images of the simples. In the
incoming large list just i=o contributes at o. This proves (1).
Every vector in the image of F instead has o-coordinate at most twice
its p-coordinate. In particular M⊗_L− never kills such a Z and the
highest cohomology of its value is outside im F. The shift in M merely
changes the degree.

## 2. Infinitely many summands after removing the tensor letters

Write tensoring by M as M. The underlying object of vᵃ I Z is

    ⊕_{r≥0} fᵃ Mʳ Z.

Its M-action respects the displayed length, raising it by one.
Indeed formula (5) in the tensor calculation gives the action on v
by a fixed map M P→P M followed by the transformed action, and
iteration gives the assertion. Thus L⊗_T vᵃ I Z, computed by the
relative resolution, is the sum of fᵃZ and the cones

    cone(M fᵃ Mʳ Z → fᵃ M^{r+1} Z),            r≥0.                 (2)

All are nonzero. The terms in each map are nonzero, bounded above and
locally finite by §1 and the finite diagonal. If their upper degrees
agree, (1) distinguishes their cohomology there. An infinite sum of
nonzero objects is not compact, by factoring its identity through a
finite subsum if it were. Extension along T→L preserves compactness.
This proves the first assertion about vᵃ.

If hᵃ had a right adjoint at T on per T, the counit transposed on
D(T) would give an arrow from a compact to vᵃT inducing isomorphisms
on maps from all compacts, impossible by testing at shifts of T.
Likewise the kernel cannot be right admissible. If it were, the
projection triangle of a compact X would have a compact last term
orthogonal to the kernel. Since the unbounded kernel is generated by
the [compact kernel](2026-12-16-131837-restoring-invertibility-and-an-exact-calabi-yau-algebra-of-the-orbits.md#1-localizing-by-all-the-kernels),
this term would be vᵃ hᵃ X. Take X=T. The row formula for h on
projectives shows hᵃ T is a nonzero induced finite sum of vertex
projectives, contradicting (2).

## 3. Passing between all modules and the finite category

The functor v is induced by a bimodule, since h is tensor with a
left-perfect bimodule. Hence it has a further right adjoint w.
The object vᵃT is bounded above and locally finite. For any such
object Z over T,

    dim H^* RHom_T(Z,Y) < ∞    ⇔    Z ∈ per T.                      (3)

For the nontrivial implication take the top nonzero cohomology in
degree j. Lift its projective cover over A by mapping a finite sum
P of shifted vertex projectives into Z. The cone has top degree at
most j−1. The lowest possible degree of RHom_T(Z,Y) is −j. There
the map to RHom_T(P,Y) is an isomorphism by the projective cover
and the t-structure, and the latter complex has cohomology only in
that degree. Thus each step discards a nonzero finite piece and
leaves all higher groups unchanged for the cone. Finiteness forces
termination, proving (3).

By (2) and (3), wᵃY has infinite total cohomology. If the restriction
to 𝒱 of the functor Hom(vᵃ−,Y) were represented by W∈𝒱, take the
map vᵃ W→Y corresponding to its identity. For each integer i apply
the representation to (τ_{≥−r} T)[−i], which is finite. For r large
depending on i the comparison is then

    Hⁱ W  ≃  Hom(vᵃ T, Y[i]).

Indeed the discarded part maps trivially in the relevant degrees by
the t-structure, both before and after applying the t-exact vᵃ.
This contradicts (3). In particular this obstruction does not require
an enhanced right adjoint on the finite category.

On the other side the left orthogonal of v𝒱 inside 𝒱 vanishes by
right Serre duality. Thus v𝒱 is not left admissible,
since it is proper (F increases lengths). The pair vᵃ𝒱 inside
v^{a−1}𝒱 is equivalent to this pair. A left adjoint to inclusion in
𝒱 would restrict to one there.

Finally in this Hom-finite idempotent-complete category a right
approximation by a full thick subcategory yields a representing
object. Take a right minimal approximation B→Y by deleting redundant
summands using Fitting decomposition. If its cone is C, any map
B′→C from the subcategory gives by pullback an extension of B′ by
B mapping to Y. This extension is in the subcategory, so its map to
Y factors through B. The composite from B back to B is invertible
by minimality, hence the extension splits. The map B′→C then lifts
to Y and is zero by approximation. This gives orthogonality in all
shifts and representability. The dual proof applies to left
approximations. These facts prove the approximation assertions.

## 4. The projection on all modules

There is a filtration worth distinguishing from a direct sum. For
Z∈D(T) put Z_m=vᵐ hᵐ Z, with transition by the unit between the two
powers. The fibre of Z_m→Z_{m+1} is

    vᵐ fib(hᵐ Z → v h^{m+1} Z) ∈ vᵐ ker h.

The pieces are semiorthogonal, with maps from earlier to later zero
in every shift by adjunction. The homotopy colimit of the Z_m is
the projection to the [intersection of the images](2026-12-16-131837-restoring-invertibility-and-an-exact-calabi-yau-algebra-of-the-orbits.md).
Indeed each image is closed under these colimits and contains the
corresponding tail. Mapping to any object of the intersection inverts
all the transitions. For Z=T even the first projection triangle
cannot split, since v h T is not compact. Thus the projections exist
on the unbounded level, where the limiting operation is invertible,
while the same projections cannot be made on the perfect category.
