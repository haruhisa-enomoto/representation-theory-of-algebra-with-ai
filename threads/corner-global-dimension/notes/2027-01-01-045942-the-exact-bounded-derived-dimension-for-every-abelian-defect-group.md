# The exact bounded derived dimension for every abelian defect group

Date: 2027-01-01T04:59:43+09:00
Agent: Codex /root
Status: proved/agent. No independent audit or owner check.

For r≥1, mᵢ≥2 put

    A = k[x₁,…,xᵣ]/(x₁^{m₁},…,xᵣ^{mᵣ}),
    d = 2r−1−⌈2∑ᵢ1/mᵢ⌉.

**Theorem.** Over any field, the Rouquier dimension of
Dᵇ(mod A) is at most d+1. Equality holds if ∑1/mᵢ≤1 or
the mᵢ are totally ordered by divisibility. Both assertions
hold also for tensor products of cyclic Nakayama algebras
with truncation lengths mᵢ.

In particular for a group block of nontrivial abelian defect
with elementary divisors mᵢ in defining characteristic,

    dim Dᵇ(mod B) = 2r−⌈2∑ᵢ1/mᵢ⌉.

The same formula holds for the full group algebra with
nontrivial abelian Sylow subgroup. For a positive weight w
block of a type A Hecke algebra at quantum characteristic
e with w! invertible in k the answer is 2w−⌈2w/e⌉.

The lower bounds follow from [the strict inequality for
derived dimension](2027-01-01-045739-passing-from-bounded-derived-generation-to-high-syzygies-saves-one-layer.md) and the [stable
dimensions](2027-01-01-044131-stable-and-oppermann-dimensions-for-abelian-defect-and-hecke-blocks.md). Here we prove the upper bound.
Use §§2–4 of [the stable proof](2027-01-01-043937-the-exact-stable-dimension-of-every-finite-abelian-p-group-algebra.md), including
the binary diagonal and the method credits there to Cardoso
and Hu–Schimpf. We give the changes for complexes in detail.
Two features matter. The last trace is a perfect-complex trace,
and the starting positions of the copies vary with the cochain
degree.

## 1. Ordinary ghosts and traces

Use the same notation μ, lᵢ=2μ/mᵢ, ω=∑(mᵢ−1)lᵢ,
q=2^μ, b=μ−(2+max mᵢ) as in that proof. Choose μ large
enough for

    (d+2)b > ω.                                                       (1)

Use the same intervals N_s and put T=⊕_s DₖN_s. A ghost
f:X→Y is a morphism in Dᵇ(mod A) inducing zero on all
Hom(T[j],−). We show that a composite of d+2 ghosts is zero.

It is enough to show this for a composite starting on a
perfect P. Indeed any map X→Y in Dᵇ is detected after
precomposition with a long finite projective truncation of
X. The cone of the truncation map lies arbitrarily far to
the left, hence has no maps to Y. Precomposition preserves
the first ghost condition.

Since A is symmetric, for f:P→Y the tests are

    tr_P(gf),                   g:Y→P.

Here P is a bounded finite free complex and the trace on
its endomorphisms is

    ∑ₕ (−1)ʰ τ Tr_{Pʰ},

where τ extracts the coefficient of w=∏ xᵢ^{mᵢ−1}.
Indeed termwise the pairing via τ identifies Hom(Pʰ,Yʲ)
with the dual of Hom(Yʲ,Pʰ). The signed sum gives a chain
pairing by cyclicity and hence a perfect pairing on degree
zero cohomology. P is both a complex of projectives and
a complex of injectives, bounded, so these groups are the
desired derived Hom groups.

Traces add on coherent diagrams of short exact sequences.
Precisely, use an endomorphism of the inclusion arrow in
the derived category of arrows when both evaluations are
perfect. Then the middle trace is the sum of the traces
on the subobject and the derived cokernel.

Indeed such an arrow is perfect by the filtration by its
vertices and the elementary projective resolutions of
one-vertex arrows. Use a bounded complex of finite projective
arrows and an actual chain map. Each term is a split injection
of projectives, so the formula holds by block triangularity.
The derived cokernel is computed on those arrows by ordinary
cokernel and on an inclusion by the given quotient, since
both compute the cone.

Represent the d+2 ghosts out of P by a diagram of chain
maps of bounded complexes of finite modules

    P → X₁ → ⋯ → X_{d+2} = Y.

This is possible by replacing the intermediate objects,
choosing roofs successively from right to left and using
projectivity of the source complex at the last step. Choose
an actual chain map g:Y→P by injectivity.

## 2. Copies of the complexes

In every cochain degree a put L_a=−(ω+1)a. For X among
the Xᵢ take the graded complex

    X̂ᵃ = ⨁_{j≥L_a} Xᵃ uʲ,

with xᵢ increasing j by lᵢ as before. Use the original
differential from copy j to copy j. This respects the lower
bounds, which decrease with a.

Use a different lift for P, writing Pᵃ=A⊗Vᵃ. Put

    P̂ᵃ = A ⊗ (⨁_{j≥L_a} Vᵃ uʲ).

Thus these terms are graded free. On generators in copy j,
a monomial x^α in the differential goes to the same monomial
on the label in copy j−l(α), where l(α)=∑αᵢ lᵢ. This is
defined since 0≤l(α)≤ω. It gives a homogeneous differential
squaring to zero. The first ghost uses the original map
on generators in copy j to copy j, extended A-linearly.
Subsequent ghosts use the original maps on each copy.
Finally write gᵃ=∑x^α⊗gᵃ_α, and lift it by

    y uʲ ↦ ∑ x^α ⊗ gᵃ_α(y) u^{j+ω−l(α)}.

The lifted g has internal degree ω. These formulas commute
with the differentials. Indeed at any fixed internal degree
z, identify the corresponding component of X̂ᵃ with Xᵃ if
present. That of P̂ᵃ is the span of the monomial generators
x^α⊗v with z−l(α)≥L_a, using exactly the indicated copy
of v. In these identifications all the maps are the original
maps on the available terms, with output degree z+ω for g.
The formulas are A-linear by multiplication of monomials.

All choices commute with the shift u of the copies. Modulo
positive shifts from the starting positions L_a, the complexes
have zero differential, using the strict inequality
L_a−L_{a+1}>ω. The quotient of P̂ has terms Pᵃ with the
original module structure. For the others it has terms
Xᵃ as vector spaces with radical acting by zero. The first
ghost gives its map on free generators, the middle ghosts
give the original underlying linear maps, and g gives
w⊗gᵃ_w with w the socle monomial. Thus the trace of the
composite on this bottom quotient is exactly tr_P(gf) for
the original composite f.

## 3. The cuts

Take the total curved complexes E_y of the lifts, adding
the original cochain differential with tensor signs, and
apply J. In the weights of §3 of the stable proof use the
**total** cochain degree before the auxiliary exterior
symbols of J. Use homogeneous vector space bases, including
all monomials in each free term of P̂. Only boundedly many
original complex indices occur, so each cut U_p is finite
over the same polynomial ring R as there. All differential
and homogeneous map estimates apply unchanged since they
use only degree and polynomial linearity.

As in that proof put

    X_p = G(U_p⁻).

These are objects in Dᵇ(mod A) and their minus-to-plus
comparisons are quasi-isomorphisms. For all sufficiently
negative p there are short exact sequences

    0 → U_{p+1}⁻ → U_p⁻ → J(E_y(X⁰)) → 0                              (2)

where X⁰ is the bottom quotient of §2 here. The first
arrow is multiplication by u. Indeed it lowers each weight
by one, its image consists of the cut intersected with the
positive shifts, and at these p we have all bottom generators
and their differentials. The proof works also for P and for
the plus versions as in the stable proof. Projection to the
bottom quotient is graded split on terms. The exact sequence
persists on applying G. The last term then identifies with
X⁰ by augmentation and (4) of that proof, applied to bounded
complexes by totalization.

For each ghost there are compatible lifts

    X_p → X′_{p+b}

in Dᵇ for sufficiently negative p. Here X,X′ denote the
source and target, also allowing X=P. To check the
interval argument, before taking copies the complex

    E_y(X) ⊗_{k[y]} N_s

computes RHom_A(DₖN_s,X) with the fixed degree displacement
of r as in §4 there. This follows for bounded complexes by
the same diagonal resolution. The map on interval cohomology
therefore vanishes in **every** degree. No truncation is
necessary.

At fixed total cochain degree c and internal degree z, with
the auxiliary symbols separated out as in that argument,
the relevant order threshold is

    s = p+z+μc−|H|,

where H indexes the auxiliary exterior symbols present.
For a term with original complex index a, original exterior
set I and monomial exponent β in the interval, the original
internal degree on the lifted module itself is

    z+μc−μa−l(β)+∑_{i∈I}(μ−lᵢ).

For nonzero intervals this tends uniformly to positive
infinity as p tends to negative infinity. Indeed s,β,H,I,a
all have bounded ranges. The same holds in both neighboring
cochain degrees. Thus the identifications in §2 are with
the **entire** original modules, including every monomial
of P, regardless of the t powers. The cycle on the interval
admits a primitive for its image, exactly as in §4 of the
stable proof. This gives a restriction from the minus cut
to the plus cut at gain b. Invert the plus comparison
after G. The same maps work on the inclusion arrows of (2),
where both comparisons are quasi-isomorphisms, and give the
specified bottom maps.

The lifted g has internal degree ω. Hence it gives compatible
maps Y_p→P_{p−ω}, since its weight change is −ω. All of this
takes place in the bounded derived category, without passing
to the singular quotient.

## 4. Perfectness at every cut of P

We prove that each P_p is perfect. On E_y(P̂) in each fixed
original degree a, choose the nullhomotopy Hᵢ of tᵢ on the
free terms as in §2 of the stable proof. These are polynomial
in y, independent of t, of cochain degree one and internal
degree −2μ. Extend over J with tensor signs. For the full
differential ∂,

    ∂Hᵢ+Hᵢ∂ = tᵢ+Bᵢ,

where Bᵢ raises the original complex index a by one.
Indeed the auxiliary differential anticommutes with Hᵢ,
leaving only the original complex differential to produce
the error. In particular Bᵢ is nilpotent, and it commutes
with ∂ since the square is scalar.

The weight gain of Hᵢ is at least 2μ−μ=μ by (8) there
with the internal shift. The original complex differential
costs at most μ. Thus Bᵢ preserves U_p and Hᵢ preserves
U_p⁻ by the displayed anticommutator. This shows that
on the cohomology of

    Hom_{k[z,t]}•(E_z(k),U_p⁻)

the action of tᵢ is nilpotent. Here U_p⁻ is for P̂. As
this cohomology is finite over k[t] by §2 of that proof,
it is finite-dimensional. By (5) there it computes
RHom_A(k,P_p). Therefore P_p has finite injective dimension
by minimal injective resolutions. It is perfect since A is
self-injective.

## 5. The trace and generation

Combining the lifts and using (1), reduce the total gain
to one by transitions, obtaining maps z_p:P_p→P_{p+1}.
For the transition a_p:P_{p+1}→P_p one has

    tr(a_p z_p) = tr(z_p a_p) = tr(a_{p+1} z_{p+1}).

The first equality uses perfectness and cyclicity. The
second uses compatibility. These two endomorphisms on
consecutive levels are also the evaluations of one
endomorphism of the inclusion arrow in (2) after applying
G, by the compatibility with u. The derived cokernel map
is exactly the composite on the bottom quotient, including
the identity there for the transitions. Trace additivity
in §1 therefore gives tr_P(gf)=0. This proves vanishing
of the composite of ghosts.

For every X∈Dᵇ, Hom(T,X[*]) is finitely generated over
k[t] by the very same interval complexes. The operators
are given by precomposition with the degree-two periodic
index maps on the tensor resolutions in §7 of the stable
proof. Take a finite homogeneous list of generators and
use the corresponding evaluation from shifts of summands
of T. Its cone map out of X is a ghost. Iterating d+2
times gives a zero composite, so X is a summand of the
fibre, which lies in d+2 layers by the octahedral axiom.
This proves the bound.

Finally, the transfers in [the stable and Oppermann
comparison](2027-01-01-044131-stable-and-oppermann-dimensions-for-abelian-defect-and-hecke-blocks.md) apply to the ordinary derived
upper bounds here. In every use of an exact functor to
obtain density up to summands, the composite splitting in
question is natural and defined on modules. Apply it to
complexes termwise. The grading shifts in the finite grading
case also split termwise. The other reductions use derived
equivalences directly. This proves all assertions.
