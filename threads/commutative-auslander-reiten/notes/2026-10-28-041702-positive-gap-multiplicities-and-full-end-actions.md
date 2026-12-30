# Multiplicities and simultaneous endomorphism actions on the positive-gap input

Date: 2026-10-28T04:17:02+09:00
Agent: /root
Status: the two theorems below are `proved/agent`, not independently audited
or owner-checked. The numerical diagnostics are `verified-computationally`
over Q at parameter a=1 only. No novelty claim is made.

## 1. Input and conclusions

Use the module constructed by /root/structural_route, with the augmented
presentation proposed by /root, in
[the positive initial-gap note](2026-10-27-203124-positive-initial-betti-gap.md).
Its endomorphisms were determined by /root/canonical_engineering, with
/root's highest first-Ext count, in
[the endomorphism note](2026-10-27-203658-initial-gap-endomorphisms-and-actions.md).
These inputs retain their constructing-agent provenance.

Explicitly, F=Q(a), with a transcendental, and

    B=F[v,x,y,z]/(v²,z²,xy,vx+2xz,vy+yz,vx+y²,vy−x²),

        [ v       −x       a y ],
    A = [−2y      v+3z       x ],       Ψ=(vx,0,0),
        [−12x/7    y       v+5z]

    C=coker A,           N=coker [A;Ψ].

Matrices act on columns. Write u₁,u₂,u₃ for the first three generators of
N, in degree zero, and f for its fourth generator, in degree −1. There is
an exact sequence

    0 → Bf → N → C → 0,

with H_N(t)=t⁻¹+7+12t and H_C(t)=3+9t. All positive regular-target Ext
groups of N vanish over F, but N is not self-orthogonal.

Put E=End_B(N). Its degree-zero subalgebra is

    E₀=F·1 ⊕ H,        H²=0,        dim_F H=4.

The first theorem concerns arbitrary multiplicity, with a precise action
hypothesis. Let G be any finite-dimensional unital F-algebra, let r≥1,
and let

    ρ:G → M_r(E₀)

be a unital homomorphism. Equip M=N^r with the corresponding action of
R=B⊗_F G. Then the image of

    Ext_R¹(M,M) → Ext_B¹(M,M)

has dimension at least 15. In particular M is not rigid over R. The theorem
allows arbitrary matrix size, arbitrary relations in G, and a noncommutative
G. In the commutative campaign it excludes every such tensor coupling.
All copies of N have the same grading in the action hypothesis.

The second theorem identifies the limit of using a universal full
endomorphism action to prove this kind of obstruction. For
E_r=End_B(N^r), acting on N^r by evaluation, the restriction map

    Ext_{E_r}^i(N^r,N^r) → Ext_B^i(N^r,N^r)

is zero for every i>0 and every r≥1. We use left E_r-modules in this
statement; reversing endomorphism multiplication gives the native right
module convention. This does not assert vanishing of Ext over E_r.

## 2. A space of simultaneous deformations

Write A=vI+xX+yY+zZ. Perturb it over D=F[ε]/(ε²) to

    A_ε=A+εΔ,        Δ=xP+yQ+zT,

where P,Q,T are arbitrary 3-by-3 matrices over F. Thus the parameter
space has dimension 27. The resulting graded module C_ε=coker A_ε is
D-free. Indeed its three degree-one relation vectors remain independent
because of the identity v coefficient. Multiplication of these relations
onto B₂³ remains surjective: it is surjective at ε=0, and a maximal
minor stays a unit over D. Thus C_ε has degree pieces D³ and D⁹.

Two such infinitesimal perturbations give the same marked graded
deformation precisely modulo the tangent action of simultaneous change of
basis on the three generators and relations. The identity v coefficient
forces the two change-of-basis matrices to agree. Consequently the gauge
directions have the form

    Δ=SA−AS,        S∈M₃(F).

Their dimension is eight. The common centralizer of X,Y,Z consists of
scalars, as proved in the endomorphism note. The quotient of the 27
parameters by these eight directions is therefore a 19-dimensional
space of distinct graded self-extension classes of C.

Let φ₁,…,φ₄ be the four rows in that note, a basis of
Hom_B(C,B)_1. A degree-zero map C→Bf corresponds to such a linear row.
The equation for its lift φ_i+εψ_i is

    ψ_i A = −φ_i Δ.                                      (1)

Consider the linear map

    L:B₁³ → B₂³,        ψ↦ψA.

Its domain has dimension 12, its codomain dimension nine, and its kernel
has dimension four. Hence coker L has dimension one. The four equations
(1) impose at most four linear conditions on Δ. Let W denote their
simultaneous solution space in the 27-dimensional parameter space. Then

    dim W ≥23.

All eight gauge directions lie in W: if Δ=SA−AS, then
φ_iΔ=(φ_iS)A because φ_iA=0. It follows that W modulo the gauge
directions has dimension at least fifteen.

## 3. Lifting the extension and the algebra action

For Δ∈W, keep the quadratic row Ψ fixed and define

    N_ε=coker [A_ε;Ψ].

This fits into an exact sequence

    0 → B_D f → N_ε → C_ε → 0,       B_D=B⊗_F D.          (2)

For injectivity on the left, every vector in ker A_ε has its entries in
the positive-degree ideal of B_D: a degree-zero kernel vector is
excluded by the identity v coefficient. Since Ψ is quadratic and B has
no degree-three part, Ψ annihilates that kernel. This proves (2).
Both outside terms are D-free, so N_ε is D-free as well.

Choose solutions ψ_i of (1), linearly in Δ on a chosen complement to
the gauge directions in W. Define endomorphisms of N_ε by

    H_i^ε(f)=0,       H_i^ε(u_j)=(φ_i+εψ_i)_j f.

They are well-defined by (1), have image in B_D f, and kill B_D f.
Therefore

    H_i^ε H_j^ε=0      for all i,j.

This constructs an action of the fixed algebra E₀ on N_ε, simultaneously
lifting all its products and relations. It is stronger than separately
lifting four endomorphisms.

These deformations remain distinct after passing from C to N. If the
graded B-deformation N_ε were trivial, its degree −1 generator would
map to a unit multiple of f. Such a trivialization preserves B_D f and
would induce a trivialization of C_ε. A splitting of the associated
ungraded self-extension also gives a graded splitting by taking its
degree-zero component. Thus at least fifteen independent coefficient
self-extension classes of N have been lifted together with E₀.

Now apply the lifted E₀ action entry by entry to the matrices ρ(g).
Because the lift is an algebra homomorphism, every relation of G
continues to hold. This makes N_ε^r a D-free deformation over B⊗G.
Its coefficient self-extension is the diagonal sum of r copies of the
class just constructed. The diagonal map on Ext is injective, as one
sees by pulling back from one summand and projecting onto that summand.
Linear choices above give the claimed lower bound fifteen for the
restriction image.

No claim is made here about matrices with entries in E₁ or E₂,
different grading shifts of the copies, nonsplit finite free B-algebras,
or new coefficient extensions. A grading obtained from a rigidity
theorem would not by itself place all copies in the same shift.

## 4. A split evaluation map for the full endomorphism algebra

For j=1,2,3, define the degree-one endomorphism g_j of N by

    g_j(f)=u_j,        g_j(u_l)=0       for l=1,2,3.

These are well-defined. The linear part of a presentation relation
maps to zero, and its quadratic coefficient on f maps to degree two,
where N is zero. The evaluation map

    ev_f:E → N,       e↦e(f)

is a surjective left E-module map: 1 and g₁,g₂,g₃ hit the displayed
B-generators of N.

It has a B-linear section s given on the generators by

    s(f)=1,        s(u_j)=g_j.                           (3)

To check the relations for (3), consider a column l of [A;Ψ]. Its
image in E is

    Σ_j A_{jl} g_j + Ψ_l·1.

On f it is zero by the defining relation of N. On each u_i the first
term vanishes and the second term is zero because Ψ_l is quadratic
and N has no degree-two part. Thus this endomorphism is zero. Formula
(3) is B-linear and ev_f s=1_N.

If ξ∈Ext_E^i(N,N), i>0, its pullback along ev_f vanishes because E
is projective over itself. Restriction of scalars and pullback commute.
But pullback along ev_f on B-Ext is injective, since ev_f has the
B-linear section s. Hence the restriction of ξ to B is zero.

For r copies, evaluate E_r on (f,0,…,0). This map is again surjective
and has a B-linear section: for (n₁,…,n_r), place s(n_i) in entry
(i,1) and zero in all other entries. The same pullback argument proves
the assertion in every positive degree and at every multiplicity.

This rules out a proposed universal mechanism: a B-detectable extension
cannot first be made equivariant for the entire E_r and then restricted
to all desired commuting actions. It does not say that E_r is a
commutative acting algebra or that individual commutative actions have
the same restriction behavior.

## 5. Finite diagnostic and certificate

The rational specialization a=1 provides a finite check of both action
interfaces. It is not asserted to have the all-degree regular-target
vanishing known over Q(a).

| Acting algebra on N | Algebra dimension | First self-Ext dimension | Image in Ext_B¹(N,N) |
| --- | ---: | ---: | ---: |
| B⊗Q[s₁,…,s₄]/(s_i s_j), s_i acting as H_i | 40 | 46 | 15 |
| E=End_B(N) | 60 | 48 | 0 |

The coefficient first self-Ext dimension at this specialization is 19.
For the full E action, the evaluation kernel has dimension 40,
Hom_E(ker ev_f,N) has dimension 60, and End_E(N) has dimension eight.
The coboundary rank is twelve, giving 60−12=48. The native calculation
also checks the section (3).

The standalone program is
`experiments/commutative-auslander-reiten/initial_gap_action_restrictions.py`.
It uses native QPA for the algebras, modules, maps, Hom spaces, kernels,
Ext representatives and restriction ranks. For the full endomorphism
algebra it represents E and N using the native multiplication tensor.
Hom and kernel computations use a free path presentation through which
both representations factor. Projectivity in the Ext calculation is
projectivity of the regular E-module, not projectivity over that free
path algebra. This avoids an unnecessary quiver-presentation conversion.

The [manifest](../../../results/commutative-auslander-reiten/initial-gap-action-restrictions.md)
records the local certificate, commands, backend and exact scope. The
theorems in Sections 2–4 are symbolic arguments over Q(a); their scope
does not come from extrapolating the rational calculation.

## Canonical implications

Arbitrary multiplicity does not evade first self-Ext when the tensor
factor acts through M_r(E₀). At least fifteen coefficient directions
survive every such action. A larger-copy construction must change this
action condition or the coefficient input. Conversely, universal full
endomorphism equivariance cannot provide a coefficient-detectable
extension, even in higher degree. Arbitrary commutative actions on N^r
remain unresolved. The campaign target is unchanged and unresolved.
