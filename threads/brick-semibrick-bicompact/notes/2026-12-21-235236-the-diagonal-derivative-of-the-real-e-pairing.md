# The diagonal derivative of the real E-pairing

Date: 2026-12-21T23:52:36+09:00
Agent: OpenAI Codex, codex-infinity-20261221
Status: proved/agent. No independent audit or owner check.

Fix a finite-dimensional E-finite algebra A over any field.
Use the [continuous E-pairing](2026-12-21-233710-a-continuous-e-pairing-on-real-weights.md),
the [torsion operations](2026-12-21-235042-torsion-radicals-on-module-profiles-and-submodule-faces.md)
on the cone K of unnormalized module profiles, and the numerical
classes at a real weight x. Write H_z(h) for the support of the
submodule body P(h) at z, and B_z(h)=H_z(h)−z[v(h)] for the
support of its quotient body Q(h)=v(h)−P(h) at −z. For a finite
module Z, H_z(Z) and B_z(Z) have these same meanings on its
ordinary profile. Modules and dimensions are over k.

## A common face

Define module profiles m_x,n_x by prescribing

    m_xᵒ(Z)=H_x(Z),       n_x(Z)=B_x(Z).

For integral x these are the profiles of M_x,N_x from the
two-term presilting complex at x. Existence for every x follows
by taking scaled limits, which are bounded in mass locally in x.
Uniqueness follows since either variance determines both.
By continuity

    E(x,y) = B_x(m_y) = H_y(n_x).

Put p=p_{T_x,T_x⁺}, a=p(m_x), b=p(n_x). The following compact
convex bodies **coincide**:

    D_x = Q(m_x) ∩ x^⊥ = P(n_x) ∩ x^⊥
        = Q(a)   ∩ x^⊥ = P(b)   ∩ x^⊥.                           (1)

In particular v(a)=v(b), the coordinatewise largest point q_x
of D_x. Write σ_x for the support function of D_x. Then

    σ_x(u) = lim_{t↓0} E(x−tu,x)/t = lim_{t↓0} E(x,x+tu)/t.       (2)

More generally for any real α≤β,

    lim_{t↓0} E(x+tαu,x+tβu)/t = (β−α) σ_x(u).                   (3)

Moreover q_x=0 if and only if E(y,z)=o(‖y−z‖) as both distinct
arguments tend to x. This holds throughout the ordinary fan.
The statements identify the composition vectors, without
assuming a=b as full module profiles.

## Proof of the differential formulas

Taking a one-sided derivative of a support function gives the
support of its exposed face. Indeed test first on the original
face, then take cluster points of maximizers for the perturbed
direction. Thus the limits in (2) are the supports of the first
two bodies in (1), using E(x,x)=0. For fixed s>0 and t>0,

    E(x,x+tu) ≤ t E(x−su,x+tu)/(s+t)

by convexity in the first variable and vanishing on the diagonal.
Divide by t, let t decrease to zero, then s decrease to zero.
The second limit in (2) is at most the first. Interchanging
variables and reversing direction proves equality. Equality
of support functions gives equality of the bodies.

For the other two descriptions apply the
[face formula](2026-12-21-235042-torsion-radicals-on-module-profiles-and-submodule-faces.md#faces-at-arbitrary-real-weights).
The upper torsion-free piece of m_x is zero, since m_xᵒ vanishes
on F_x. Likewise the lower torsion piece of n_x is zero. Thus
the minimum point of the first face for **quotients** and that
of the second for **submodules** are both zero. The corresponding
upper endpoints are v(a) and v(b). This proves (1).

Here are details for (3). Write G(c,d)=E(x+cu,x+du) and σ=σ_x(u).
By convexity in the first variable and G(d,d)=0, for fixed s>0
and small t>0,

    G(tα,tβ) ≤ t(β−α) G(−s,tβ)/(s+tβ).

The resulting upper limit after division by t is at most
(β−α)σ on sending s to zero. For 0≤α≤β apply

    (s+tα) G(0,tβ) ≤ tα G(−s,tβ) + s G(tα,tβ)

and take the same limits to get the reverse bound. For α≤β≤0
reverse the order and the direction. If α<0<β use convexity
in the second variable between tγ and tβ, with α<γ<0. It gives

    (β−γ) G(tα,0) ≤ β G(tα,tγ) − γ G(tα,tβ).

The two terms with second argument ≤0 have known limits after
division by t, giving the lower bound also across zero.

For y≠z let v=(z−y)/‖z−y‖. For s>‖z−y‖ one has

    E(y,z)/‖z−y‖ ≤ E(z−sv,z)/s.

Along a subnet with v→u and y,z→x take an upper limit and
then s↓0. This gives the bound σ_x(u), attained with z=x.
Thus the sharp upper limit of the ratio is the largest norm
of an element of D_x in the dual norm. This proves the
little-o assertion. On the ordinary fan m_x,n_x are finite
nonnegative combinations of profiles of ordinary modules
in T_x and F_x, respectively. Indeed the strict classes of
each summand are contained in those of x. Their middle
operations vanish.

## Variational description

Consider the following two sets of profiles, using inequalities
on **all fixed modules**.

    K₁ = { h∈K : w_x(h)=0,  hᵒ(Z)≤H_x(Z) for all Z },
    K₂ = { h∈K : w_x(h)=0,  h(Z) ≤B_x(Z) for all Z }.

Here w_x(h)=2H_x(h)−x[v(h)] is the total support deficit.
Then

    q_x = max {v(h):h∈K₁} = max {v(h):h∈K₂}                     (4)

for coordinatewise order. More precisely

    D_x = ⋃_{h∈K₁} (Q(h)∩x^⊥) = ⋃_{h∈K₂} (P(h)∩x^⊥).

Indeed a∈K₁ since its fixed-stage construction is by quotients
of m_x, the upper piece already being zero. Similarly b∈K₂ by
submodules of n_x. Both have zero deficit by the range of p.
For h∈K₁ test the inequality on N_g at integral g. It gives

    B_g(h)=hᵒ(N_g) ≤ H_x(N_g)=E(g,x).

By continuity in g this implies Q(h)⊆Q(m_x). Dually h∈K₂ gives
P(h)⊆P(n_x) by testing M_g. Both bodies for such h have v(h)
on the x-zero face. Formula (1) now proves the union identities
with a single attaining profile in either family and gives (4).
In particular for a strict cut the zero derivative is equivalent
to the absence of a nonzero profile on its torsion face dominated
in outgoing Hom by H_x. The equivalent incoming test uses B_x.

## Sums and finite parts

When x and y have a common maximizing submodule on every finite
module, the profiles m and n add at x+y by their definitions.
Then

    D_{x+y} = (D_x∩y^⊥) + (D_y∩x^⊥).

Indeed x,y are nonnegative on both quotient bodies by the four
vanishings of E. The face at zero for the sum consists of the
indicated Minkowski sum. In the
[decomposition into finite and residual parts](2026-12-21-234111-finite-presilting-summands-and-the-quotient-without-simples.md)
x=g+r this reduces to D_x=D_r∩g^⊥. It leaves open whether
D_r must vanish outside the ordinary support.
