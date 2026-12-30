# Three kinds of regular orthogonality in one singularity category

Date: 2026-12-24T03:46:31+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

Let A be a finite-dimensional algebra over a field k and let
g=id(_A A)<∞. Use left modules. Write D for k-duality and

    C = D_sg(A),      q : Dᵇ(A-mod) → C,
    U = qDA,          V = q(A/rad A),
    T = thick(U) in C.

Here C is Hom-finite and T is characterized by eventual vanishing
into positive shifts of each of its objects from every fixed source,
as in the [reconstruction theorem](2026-12-24-033514-one-singularity-category-determines-syzygy-growth-on-both-sides.md).
Use a nonnegative integer w. A complex of width ≤w will be shifted
to have cohomology in [−w,0]. Write |X| for total cohomology
dimension and define

    h(X) = |DA⊗ᴸ_A X|,       δ_w = inf h(X)/|X|,

taking the infimum over nonzero complexes of finite modules of
width ≤w. The right module DA has projective dimension g. Thus
h(X) is finite for these inputs. A complex of arbitrary modules is
called orthogonal here if DA⊗ᴸ_A X=0, equivalently RHom_A(X,A)=0
by duality. See the [earlier width problem](../../gorenstein-symmetry-proof/notes/2026-12-04-161749-finite-complex-ext-bounds-and-the-truncation-of-a-compact-object.md)
for this notation and the effect of a positive δ_w.

## 1. The same two vanishing conditions

**Theorem.** In each of the following three rows impose

    value at V[−1] = 0,       values at U[i] = 0 for i outside [0,w].   (1)

On a functor use vanishing of the corresponding spaces. On a rank
use its values on identities. All functors here are covariant
k-linear homological functors on C. R is the pointwise closed cone
of ranks of such functors with finite-dimensional values, equivalently
the closed cone of f↦rank Hom_C(f,Z) for Z∈C by the
[composition theorem](2026-12-24-033845-reading-the-two-approximation-tests-from-compositions-in-one-category.md).

* A nonzero functor with finite-dimensional values satisfying (1)
  exists exactly when there is a nonzero **finite** orthogonal
  complex of width ≤w.
* A nonzero ρ∈R satisfying (1) exists exactly when **δ_w=0**.
* A nonzero functor with arbitrary k-spaces as values satisfying (1)
  exists exactly when there is a nonzero **arbitrary** orthogonal
  complex of width ≤w.

In the middle row one can restrict to the closed cone of the
composition ranks with Z∈T. One imposes the vanishing only after
passing to the limit. An equivalent criterion for δ_w>0 uses finite
spaces alone. There must exist m>w and K>0 such that, for all Z∈T,

    Σ_{i=0}^w dim Hom_C(V[i],Z)
     ≤ K (dim Hom_C(V[−1],Z) + Σ_{j=w+1}^m dim Hom_C(U[j],Z)).          (2)

It is equivalent to ask for this with Z∈C. No equality of the
three rows is assumed.

Existence at **some** finite width in any given row is intrinsic
to the k-linear triangulated category C. For a prescribed width the
display uses the named objects. In particular small normalized regular
defect in any fixed finite window forces detection by normalized
limits of the failure of right approximation by finite-pd modules on
the right. This last implication is proved in Section 6.

## 2. Projective resolutions and the finite row

For X as in the finite row take a minimal projective resolution P
with P^i=0 for i>0. Then I=DA⊗_A P is an acyclic complex of injectives
by orthogonality and

    F(qM) = D Hom_K(M,I)

is homological on C. Indeed use bounded finite complexes M. Maps from
bounded acyclics to complexes of injectives are null-homotopic, and
acyclicity of I gives vanishing on perfects. As Hom_A(DA,I)=P by the
Nakayama equivalence on projectives and injectives,

    F(U[i]) ≅ D H^{−i}(P),       F(V[i]) ≅ D Hom_A(A/rad A,I^{−i}).     (3)

The second formula uses minimality. Thus F is nonzero and satisfies
(1). Conversely the [finite-value theorem](2026-12-24-012600-what-pointwise-finite-homological-functors-remember.md)
represents the functor by a minimal acyclic complex Q of finite right
projectives, F(qM)=H⁰(Q⊗_A M). Use P=Q* with degree reversal and
I=DQ. Now (3) applies. The negative shifts of V all give zero from
the single one at −1. Indeed composition series give vanishing on
all modules in that shift, and further negative shifts are syzygies.
So P is bounded above by degree zero, and (1) bounds its cohomology
below by −w. It is nonzero in the derived category since the top
nonzero term of a bounded-above minimal complex has nonzero cokernel.
The resolution P represents the desired X.

## 3. Passing through the rank quotient

For ρ∈R take the corresponding right orbit and a minimal acyclic
complex Q in the [coefficient category](2026-12-24-031930-realizing-a-whole-syzygy-orbit-by-one-acyclic-complex.md)
realizing it. Use P=Q* again. We have the numerical counterparts of
(3),

    ρ(V[i]) = size(Q^i⊗_A A/rad A),       ρ(U[i]) = size H^{−i}(P).     (4)

We write ρ(Y) for the value on 1_Y. These follow from the reconstruction
by Tor₁ and the projective evaluation Q⊗_A M≅Hom_A(P,M) on finite
targets, taking cohomology at i. In particular P^{−i} has size
bounded above and below by fixed positive multiples of ρ(V[i]).
Conversely any such Q gives an orbit and (4). This use of the
reconstruction requires g<∞.

Suppose ρ≠0 satisfies (1). Thus Q^{−1}=0, and the preceding terms
vanish by acyclicity and minimality. For example the profiles along
the corresponding forward syzygies are all zero. Hence P is bounded
above. It has nonzero cohomology, again by the top of its highest
nonzero term, and its cohomology is in [−w,0]. Replace it by its
good truncation to this interval in the category of A-modules in
the rank quotient. A bounded diagram of A-modules with consecutive
products zero lifts to an actual family of bounded complexes of
finite A-modules with the same interval. Indeed such diagrams are
modules over A tensored with the radical-square-zero algebra of a
finite directed line. Apply the finite-basis correction of the
[rank quotient note](2026-12-20-154933-ring-epimorphisms-and-faces-of-matrix-ranks.md)
to this finite-dimensional algebra.

The total cohomology size of this family is positive, while the size
after DA⊗ᴸ_A− is zero. To check the latter assertion use a fixed
bounded projective resolution of the right DA. It preserves the
truncation quasi-isomorphism under tensor, and on P gives the same
cohomology as DA⊗_A P by projectivity and finite diagonals. This
last complex is DQ and is exact. Thus the lifted finite complexes
have h(X)/|X| tending to zero along the ultrafilter. Faithfulness of
size on the coefficient category is essential here.

Conversely suppose δ_w=0. Take finite complexes X_i with cohomology
in [−w,0] and h(X_i)/|X_i| tending to zero. Use the denominators
|X_i|. Minimal projective resolutions P_i have a uniform bound on
the size of each fixed term with these denominators. Indeed a term's
top is bounded in dimension by the sum of the cohomology in that
degree and the next term's dimension, by minimality. Start at degree
zero. Pass to P in the rank quotient and take Q=P*. Its cohomology
vanishes since componentwise duality identifies DQ with the termwise
tensor by DA on the P_i. Then (4) gives a nonzero ρ with (1).
By [repairing a finite resolution](2026-12-24-034454-repairing-a-resolution-that-is-short-in-normalized-dimension.md), the single
zero at V[−1] puts ρ in R_b, the closed cone using just Z∈T.

## 4. Why a finite inequality suffices

Condition (2) on T excludes every such nonzero ρ by (4). We show
that failure on C produces one. For increasing m choose composition
ranks with the left side normalized to one and the parenthesized
quantity tending to zero. Each fixed ρ(V[i]) stays bounded. For
i<−1 use the uniform linear bound on forward syzygies starting at
the term read by V[−1]. In particular these earlier values tend to
zero. For i>w use the estimate on the top of P^{−i} from Section 3
and induction upwards in i, with (4).

Every fixed object of C is in the thick closure of V, so its ranks
are bounded by a fixed finite sum of these bounds by triangle
inequalities. Maps are bounded by the ranks on their endpoints.
Taking a pointwise ultralimit now gives an element of R satisfying
(1), nonzero by the normalization. This proves both assertions on
(2).

## 5. Arbitrary dimensions

The construction of F in Section 2 from an orthogonal X still works
for arbitrary modules. Use projective covers over the artin algebra.
Minimal bounded-above projective resolutions exist also in this case.
One can take a bounded-above projective resolution and split off disks
on the tops from the top degree downwards, lifting the decompositions
by projective covers. Nilpotence of the radical makes an isomorphism
on tops between projectives an isomorphism. Nakayama equivalence here
uses arbitrary sums of the finitely many finite projectives and of
the corresponding injectives, and Hom_A(DA,−) commutes with sums.

For completeness we give the representability argument needed in the
opposite direction. Pull the given F back to B=Dᵇ(A-mod), and write
i:B→K(Inj A) for bounded-below injective resolutions inside all
complexes of arbitrary injectives. These are compact there. Indeed
maps into any injective complex can be computed from the bounded
representative by the null-homotopy argument, hence commute with
sums. The functor i is fully faithful. Define a contravariant
cohomological functor on K(Inj A) by

    J(Y)=D ( Hom_K(i(−),Y) ⊗_B F ).

Here the tensor over the small category pairs a contravariant and a
covariant functor by the usual balanced direct sum. It is exact in
the first functor for this F. Indeed F is a filtered colimit of
covariant representables. For x∈F(M), use Hom_B(M,−)→F given by x.
Sums give common successors, and if f,g:N→M have F(f)y=F(g)y for
y∈F(N), the fibre triangle L→N→M of f−g gives a
lift of y to F(L), equalizing the two transformations. The same
argument kills every element mapping to zero. This proves the colimit
claim. Thus J is cohomological, sends sums to products, and satisfies
J(iM)=D F(M).

Here is the telescope argument. Start with a sum Y₀ of copies of iM
over all M in a skeleton and x∈J(iM), taking the element y₀∈J(Y₀)
with these components. At stage n take the cone Y_{n+1} of the map
to Y_n from the sum over all arrows iM→Y_n killing y_n. Exactness
gives y_{n+1} restricting to y_n. Form I as the telescope of Y_n in
K(Inj A), by the triangle for one minus the shift on their direct sum.
Compatibility gives y∈J(I) restricting to all y_n. By compactness
and the kernel killing at the next stage, pullback of y gives

    Hom_K(iM,I) ≅ D F(M)

on every bounded finite M. No representability assertion about F
itself is needed.

Split off disks to make I minimal by Section 1 of the finite-value
theorem, which allows arbitrary terms here. Vanishing on qA in all
shifts makes I acyclic. As before the values at negative shifts of
V show I is bounded above by zero. Take P=Hom_A(DA,I) termwise.
It is a bounded-above minimal projective complex, with DA⊗_A P≅I
and H^{−j}(P)=D F(U[j]). It is nonzero and has the required support,
so represents a nonzero orthogonal object. This proves the third row.

## 6. Forgetting the width and passing to growth

The conditions in (1) up to shifting and some finite w require
vanishing in sufficiently negative shifts of V and in all but finitely
many shifts of U. Indeed if vanishing at V[i] holds for i<b it holds
there on all modules, so the same lower cutoff applies at U.
These conditions are independent of the chosen thick generators of
C and T by long exact sequences, or their dimension inequalities.
This proves the intrinsic assertion for all three rows.

Finally take a nonzero ρ in the middle row. Let d_j be its right
orbit, so all d_j belong to the closed finite-pd cone. In (4) the
top size at V[i] is the top size of d_{−i}. Write

    γ = limsup_{i→∞} ρ(V[i])^{1/i}.

All sufficiently large terms are nonzero, since a zero forces all
earlier terms to vanish. The term sizes have a uniform exponential
lower bound by the syzygy estimate. They have a uniform exponential
upper bound by the term estimate of Section 3 and vanishing at U[i]
for i>w. Thus 0<γ<∞. This argument with real sizes does not prove
γ≥1. The positive averaging argument applied to the backwards sequence
d_{−i} produces a nonzero profile d with Sᵣ d=γ^{−1}d. In detail, sum
a^{−i}d_{−i} from i=0 to n with 0<a<γ. The shift relation has only
the last term as error after multiplying by a, since d₁=0.
For any b>γ there are arbitrarily large n such that the partial mass
through n+1 is ≤b/a times the partial mass through n, by the limsup
root bound. Use the sum through n+1 then. Its relative last term
is at most 1−a/b. Take a up and b down to γ with diverging partial
mass and normalize. Each fixed initial segment disappears.

By (1) and (4) the sizes of Ext¹ into A on d_{−i} are zero for
i sufficiently large. This passes to the limit. By the eigenvalue
identity it holds for all higher Ext, so also for Ext¹ into all
finite-pd modules. The profile is reduced by the
[inversion theorem](2026-12-24-032113-when-the-limit-detects-failed-approximation-syzygy-is-invertible.md). It gives the asserted
right approximation test, and [projective duality](2026-12-24-033331-projective-duality-of-complete-syzygy-orbits.md)
gives the left profile at γ. This extends the
[orthogonal complex argument](2026-12-24-034049-an-orthogonal-complex-forces-two-reciprocal-growth-rates.md) to vanishing
relative defect.
