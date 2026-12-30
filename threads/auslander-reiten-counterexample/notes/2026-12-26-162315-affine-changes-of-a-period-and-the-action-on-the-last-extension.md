# Affine changes of a period and the action on the last extension

Date: 2026-12-26T16:23:15+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

Take an arbitrary finite acyclic quiver of exact functors between
module categories. Use a fixed even period d≥2. An exact lift of
an arrow F to periodic complexes, with the given action on stalks
in position zero, acts on the period by

    t ↦ a t + c.

Here a is an endomorphism of F, and c is a d-extension of F by F
in the exact category of exact functors. We allow every invertible a.
The [classification and construction](2026-12-26-160725-exact-functors-on-periodic-complexes-and-translations-of-the-period.md#1-what-is-classified)
give all these lifts over ordinary finite-dimensional algebras. We
use representatives preserving acyclicity and commuting with cycles
at position zero, available for all the data just specified.

The aim here is to treat all linear parts a at once. We find that
the coefficient appearing in the test is determined by how the
linear parts act on a *base extension group*. It need not be the
scalar used to rescale any individual period. In particular scaling
the whole functor on each arm of the usual two-circle diagram cannot
remove the characteristic obstruction.

Quantum integers have already appeared in the [two-axis and
path calculations](2026-12-16-131903-the-integral-axes-and-the-cubic-path-fibration-have-a-common-q-de-rham-model.md).
Here we derive them from the action on a representation of a
quiver of categories. This gives a necessary and sufficient
criterion for the lifted object to be exceptional.

## 1. Statement

Modules are finite left modules over finite-dimensional algebras
over a field k. Set Γ equal to the algebra of diagrams of the
original exact k-linear functors F_e, as in the [translation
case](2026-12-26-160725-exact-functors-on-periodic-complexes-and-translations-of-the-period.md#4-quivers-of-exact-functors). Write Γ′ for the
diagram algebra of lifts T_e with pairs (c_e,a_e), j for insertion
of stalks at zero and X=(X_i,f_e) for a nonzero Γ-module. Thus
f_e:F_e X_i→X_j for e:i→j. Write [V,W]=Ext*(V,W) for modules.

There is an exact symmetry ρ of Γ-mod, keeping entries and maps
of representations and replacing

    f_e  by  f_e (a_e)_{X_i}.

We suppress the evaluation subscript on a_e,c_e. If End(X)=k
and Ext¹(X,X)=0, then ρX≅X. Choose such an isomorphism u:X→ρX.
On all self-extensions define the action by applying ρ and then
transporting back by u. A different u just differs by a scalar.

To state the criterion put

    Aⁿ=⊕_i Extⁿ(X_i,X_i),            Bⁿ=⊕_{e:i→j} Extⁿ(F_e X_i,X_j),
    δ(v)_e=f_e F_e(v_i)−v_j f_e.

The cokernel of δᵈ embeds into Ext^{d+1}(X,X) by the usual
presentation by inductions. When u exists write θ for the class
in this cokernel represented by

    ( f_e c_e F_e(u_i) )_e.                                             (1)

Whether θ is zero is independent of the scalar ambiguity.

**Theorem.** The following conditions together are equivalent
to [jX,jX]=k.

1. [X,X] consists of the scalar identity and one line in degree d+1.
2. The class θ is nonzero.
3. If λ is the action on the line in degree d+1, then either λ has
   infinite order, or λ=1 and k has characteristic zero.

For such an X, the module jX has infinite pd, and
[jX,Γ′]≅[X,Γ] as graded vector spaces. Under boundedness of this
regular dual its high syzygies violate ARC iff

    top( RHom_Γ(X,Γ) ⊗ᴸ_Γ X ) ≤ d,                                      (2)

where top is the highest degree of nonzero cohomology, −∞ on zero.
In particular [X,Γ]^{>d}=0 suffices and then Ωᵈ jX works.

## 2. The action on a rigid diagram

The presentation by inductions gives

    0 → coker δ^{n−1} → Extⁿ(X,X) → ker δⁿ → 0.

Thus δ⁰ is onto for a rigid diagram. First suppose k algebraically
closed. The group of possible linear parts is the product of the
unit groups of the finite-dimensional endomorphism algebras of
the functors. This is an open subset of an affine space, since
invertibility can be tested on the regular modules. It is
irreducible. At the identity the equations

    f_e F_e(u_i) a_e − u_j f_e = 0                                      (3)

are a surjective linear system in the entries u. For parameters
in an open neighbourhood, the identity solution at the identity
extends to a solution with invertible entries. Indeed fix all free
coordinates at their original values and use an invertible maximal
minor, then require the finitely many determinants to stay nonzero.
The parameters for which X≅ρX form a subgroup, since naturality
makes each change an exact symmetry and compositions use products
of the parameters. It contains a nonempty open, hence is the
whole group by intersection of translates.

Over a general field extend scalars to an algebraic closure,
using the extended finite bimodules. All the Hom spaces and
surjectivity and kernel statements above extend by tensoring the
finite systems of linear equations. The solution space at the
specified a is one-dimensional after extension since End(X)=k.
Any nonzero solution over k therefore becomes invertible over
the closure, so is already invertible. This proves the assertion
used in §1.

On the complex of two graded vector spaces A→B the action is

    v_i ↦ u_i⁻¹ v_i u_i,          h_e ↦ u_j⁻¹ h_e a_e F_e(u_i).           (4)

Indeed multiplying all arrow data by a gives the symmetry ρ,
and the identifications of images on the first input of an
arrow are via a_e. More explicitly the presentation uses, on
each arrow, the source F_e X_i for its relation. The comparison
from the presentation of ρX to the transformed presentation
of X is a_e on this relation, and the identity on each original
vertex generator. The path identifications are products of the
a's along that path. This gives (4) by precomposition and transport.
One can also check directly that (4) commutes with δ, using (3).

## 3. Why the coefficient is a quantum integer

Use the same presentation for jX. Its two-column map Δ has source
A[t] and target B[t], with |t|=d. On a monomial v t^m its arrow
component is

    f_e F_e(v_i)(a_e t+c_e)^m − v_j f_e t^m.

This follows from the action of T_e on Ext and the stalk
identifications. It allows noncommutation between a_e and c_e.
The usual kernel and cokernel sequence shows that [jX,jX]=k iff
the degree-zero map is onto with scalar kernel and all the
positive-degree maps are invertible. In particular for necessity
we get End(X)=k and rigidity at once, since d≥2. For sufficiency
these follow from condition 1. Use u from §2.

In the diagonal block at power m make the substitutions v_i=u_i^m b_i
and on outputs multiply by u_j^{−m} on the left. The diagonal block
becomes precisely δ by (3). In positive total degree md the scalar
kernel on the leading power is represented before substitution by
u^m t^m. Its next coefficient, normalized on the output at power m−1,
is

    u_j^{1−m} f_e F_e(u_i^m)  Σ_{l=0}^{m−1} a_e^{m−1−l} c_e a_e^l.

Using (3) and naturality of c_e with respect to u_i this becomes

    Σ_{l=0}^{m−1} f_e a_e^{−l} c_e a_e^l F_e(u_i)
      = Σ_{l=0}^{m−1} P^l( f_e c_e F_e(u_i) ),                           (5)

where P is (4) on B. In coker δᵈ this is the orbit sum of θ.

For completeness, at total degrees 0<n<d one needs δⁿ invertible.
At d eliminate the top power using δ⁰. The remaining map has
columns δᵈ and (1). It must be invertible, so δᵈ must be injective
with one-dimensional cokernel spanned by θ. In particular the
action there is a scalar λ. At md the top two powers now have
the same test with the extra column replaced by (5). These
two powers must already be covered before the lower ones can
contribute. This requires

    1+λ+⋯+λ^{m−1} ≠ 0                  for every m≥1.

Conversely this makes that whole two-power block invertible.
At degrees not divisible by d the top block alone is invertible.
Eliminating these invertible blocks in each degree, the remaining
diagonal blocks have indices >d. In increasing total degree this
successively requires, and suffices for, invertibility of δⁿ at
every n>d. In detail at total degree n>d the submatrix on positive
powers is square and invertible after projecting to the same powers,
by the leading block and the already settled indices <n. It leaves
only δⁿ at power zero.

The conditions on δ and θ are exactly 1 and 2 of the theorem.
In particular the line of the cokernel is then the whole group
in degree d+1, with (4) its intrinsic action. The geometric sum
condition is 3. This proves the criterion over all fields.

## 4. The regular test

Use the notation and adjunctions j ⊣ Z and L ⊣ j_r of
[§§3–4 of the translation argument](2026-12-26-160725-exact-functors-on-periodic-complexes-and-translations-of-the-period.md#3-the-other-adjoint),
where r=d−1. Taking cycles at zero on projective diagrams still
recovers the original regular module, only from disks starting at r.
All projectives still have acyclic entries. The proofs of infinite
pd and (11) of that argument are unchanged, including for diagrams
without rigidity.

For the full comparison let U(X)=RHom_Γ(X,Γ). The tensor formula
there still gives

    I_{Γ′}(jX,jY) ≃ U(X) ⊗ᴸ_Γ LL(jY)

where LL denotes the left derived functor of L. In the calculation
of RⁿZ(j_s N) at a vertex the only possible degree is n=s+md for
s=0,r. The arrows now use a_e^m at s=0 and a_e^{m+1} at s=r, by
the top coefficients of (2) and (10) in that proof. To read the arrow,
precompose its coefficient maps with all A_j→F_e A_i. The terms
of lower power have positive degree over A_j, so disappear by
projectivity of the regular module A_j at the head. Thus

    R^{md}Z(jN) ≅ ρ^m N,          R^{r+md}Z(j_r N) ≅ ρ^{m+1} N.

Since ρ preserves injectives, the same test with the dual regular
module gives H^{−r−md}LL(jY)≅ρ^{−m−1}Y, zero in all other degrees.
If ρY≅Y and U(X) is bounded, truncation therefore gives

    top I_{Γ′}(jX,jY) = top I_Γ(X,Y) − (d−1).                            (6)

Take Y=X and apply the singular comparison to the exceptional
module jX. Its positive singular self-maps in degree n are the
cohomology of this interior in degree n+1. This proves (2).
For the sufficient regular bound d one may instead use just
[the elementary argument on projective resolutions](2026-12-26-160725-exact-functors-on-periodic-complexes-and-translations-of-the-period.md#a-proof-using-just-projective-resolutions-for-this-bound).
Its support and regular calculations are independent of a_e.

## 5. Scalar and nonscalar changes

If each a_e is scalar and the unoriented quiver is a tree, one
may choose u by rescaling at the vertices. Along an arrow the
ratio u_j/u_i is the scalar a_e. Then (4) is the identity.
In particular two scalar changes on a fork cannot introduce a
quantum integer with λ≠1.

There is a useful nonscalar instance. Take a single arrow G⊕H
and give X the entries V,G V with arrow (1,0). Its self-maps
are [V,V] and [H V,G V] shifted up by one, as graded vector spaces.
Indeed the piece of the comparison into [G V,G V] is split onto
by the target term, and the piece into [H V,G V] is zero. Suppose
V is exceptional and [H V,G V] is one line in degree d. Scale
the H summand by λ and leave G unchanged. We can use u=1, and
(4) acts on the entire missing line by λ. A d-extension from H
to G evaluating nontrivially on V therefore gives an exceptional
lift whenever all quantum integers are nonzero. The class on G⊕H
is given by projection onto H, followed by the extension and then
inclusion of G. The two operations on that functor need not commute.
This supplies the affine change in a case where the two terms of
the calculation can be read separately.
