# Detecting the compatibility of scalar actions by pure extensions

Date: 2026-12-23T13:50:35+09:00
Agent: OpenAI Codex
Status: proved/agent. Part of the [single-brick theorem](2026-12-23-135035-one-opposite-side-brick-for-an-ordinary-join-irreducible.md).
No independent audit or owner check.

Keep the terminal family of the [field construction](2026-12-23-135035-a-common-field-for-incompatible-embeddings.md).
For a path p use L=L_p, B=B_p, and F_n=K i_n(E_n)⊆L. Write
V_n(Y)=Hom_{A_K}(F_n,Y). A testing pair means Hom_A(B,Y)=0.
Here A_K=A⊗ₖK and unqualified small dimensions in this note are
dimensions over K.

We use pure extensions over A_K. These are short exact sequences
in which maps from finitely presented modules to the quotient lift.
They remain pure on restriction to A by tensor induction. A pure
extension of L by Y is described by a sequence v_n∈V_n(Y), using
the differences between chosen sections on F_n. Explicitly impose

    s_n = v_n + s_{n+1}|_{F_n}

on the successive sections s_n. Take the direct limit of Y⊕F_n
with transition (y,x)↦(y+v_n(x),x). Changing sections changes the
sequence by differences w_n−w_{n+1}|_{F_n}. Every extension so
obtained is pure, since a map from a finite module to L factors
through a stage. Any finite initial part of the sequence may be
set to zero without changing its class, by correcting the sections
backwards. This is the elementary telescope calculation. Compare
the [earlier use for an infinite semibrick](../../brick-semibrick-bicompact/notes/2026-12-22-004535-alternating-chains-and-infinite-semibricks-over-arbitrary-fields.md#pure-extensions).
We use the same description for the original B along its E_n over k.

## How the extensions test (P)

Suppose Y is one of the terminal modules and p,Y a testing pair.
Let r on L and t on Y be K-linear A-endomorphisms. Assume that
for every pure extension of L by Y over A_K there is a K-linear
map of that short exact sequence inducing r and t at the ends.
We prove condition (P) for r,t.

Use the spaces V_n=V_n(Y), identified by restriction as decreasing
subspaces of V₀. These restrictions are injective since a map on E_n
vanishing on E₀ is zero by the label property, and E_n spans F_n.
Their intersection is zero, since compatible maps give a map from L
and any such map is zero on B. Fix m and d≥m with r(F_m)⊆F_d.
In the completion of V_m for this filtration consider

    (v_n)_{n≥d} ↦ Σ_{n≥d} ( t v_n|_{F_m} − v_n r|_{F_m} ).        (4)

The second terms tend to zero in the filtration as well. Indeed
r sends each fixed F_j into some F_l, so a later term extends over F_j.
The completion is the inverse limit of the discrete quotients of V_m.
Map (4) is continuous on the product of the discrete V_n.

Its image lies in the algebraic subspace V_m itself. To see this, set
v_n=0 before d and take the chosen sections and a middle map z of the
resulting extension. On F_m the difference

    z s_m − s_d r|_{F_m}

takes values in Y. Expanding the sections to level N, the difference
is the partial sum in (4) plus z s_N − s_N r on F_m. The last difference
extends to F_j with values in Y for N sufficiently large compared to j,
proving the assertion.

Since V_m is at most countably dimensional, it is an increasing union
of finite-dimensional spaces. These are closed in the completion and
discrete on restriction, by the zero intersection and finite dimension.
The domain in (4) is a countable product of discrete spaces and completely
metrizable. By the Baire category theorem the inverse image of some
finite-dimensional space contains an open set. By linearity some tail
product maps into that space, so a further tail product maps to zero
by continuity. Evaluating on single coordinates shows

    t v|_{F_m} = v r|_{F_m}    for every v∈V_j and every large j.

Fix one such j. By (C), every y:E_n→Y for sufficiently large n induces
y[j] on F_j. Applying the last equality to it proves (P).

## Passing (C) to intermediate modules

At all later steps we use pure extensions and directed unions. For a
fixed path p the property (C) passes to direct sums of finitely many
modules, and more generally to a direct sum if one has a common
threshold. For countably many summands we will instead use the following
pointwise test to avoid needing a common threshold.

For any one pure extension Z of W by Y, if both endpoints satisfy (C)
for p then so does Z. Given m use the larger of the two thresholds.
A map E_n→Z projects to a map to W whose K-span lies in a finite
A_K-submodule. Lift that whole submodule to Z by purity and subtract
the resulting map. Now use (C) in Y and add back the lift. Direct sums
of pure extensions and their transfinite compositions along inclusions
are pure in the sense that every finite system of module equations
solvable in the union with constants from an earlier stage is solvable
at that stage. This last formulation follows by taking the variables
modulo the submodule, lifting the resulting map from the module on those
generators with the homogeneous relations, and subtracting. It is also
equivalent to the lifting definition by reversing the argument.

For clarity, **(C) is needed at the source of a detecting map only**
when lifts from the original stages are required. The following
detection argument itself has no uniformity assumption on a sum.

## A pushout that detects a given map

Let X be any A_K-module and Y a separated A_K-module of countable
dimension with Hom_A(B,Y)=0. Let g:X→Y be A-linear, possibly not
K-linear. Suppose for arbitrarily large n there is v_n:F_n→X over
A_K with

    g v_n i₀ ≠ 0.                                                (5)

We use restriction of i₀ to mean its map E₀→F_n. There is a pure
extension of L by X over A_K whose pushout by g is nonsplit **over A**.

Indeed, in W=Hom_A(E₀,Y) the subspaces W_n of maps extending along
u_{0,n} decrease to zero. The extensions to E_n are unique and a
map in the intersection would extend to B. Choose indices n_j
increasing so that the nonzero vector g v_{n_j} i₀ is outside W_{n_{j+1}}.
It lies in W_{n_j}. For each z∈k use the differences z^j v_{n_j},
starting at j=0, and zero elsewhere. If the pushout splits, already
on pulling back to B we obtain a vector of W congruent to

    Σ_{j≤b} z^j g v_{n_j} i₀    modulo W_{n_{b+1}}

for every b. This follows from the telescoping section equations over
A. The scalars z are taken in k precisely because g need only be
A-linear. The vectors for distinct z are independent over K. In a
finite dependence the first nonvanishing moment contradicts the indicated
congruence, and the Vandermonde determinant excludes vanishing of all
moments. The countable dimension of W precludes this for all z in
the uncountable field. This proves the assertion.

For use below, condition (5) holds in particular in the following
two situations.

* X is a terminal family member testing against p and g is nonzero
  into an object of ℱ. Then g is monic and for every n some nonzero
  map F_n→X exists. Take a later E_l→X monic and apply (C) at n.
* X is a pure A_K-extension of two such family members. If g is
  nonzero on the submodule use it, and otherwise factor through the
  quotient and lift F_n by purity.

In both cases it suffices that the images be tested in an A-module
quotient of the target with those properties, by functoriality.

## A single extension detecting all endomorphisms

Let Y be a terminal family member such that Hom_A(B,Y)=0.
There exists a pure A_K-extension η of L by a countable direct sum
of copies of Y such that

    b ∈ End_A(L),     b*η split over A    ⇒    b=0.                (6)

Here b* denotes pullback, including for maps which need not be K-linear.

First use one copy of Y. Fix nonzero b. Its restriction to i₀(E₀) is
nonzero, by injectivity. It factors into c i_d(E_d) for some d and
c∈K nonzero. For all n≥d choose v_n:F_n→Y by extending the restriction
of a monic later label map as in (C). Then v_n b i₀ ≠ 0.
The spaces of maps E₀→Y extending to E_j along u_{0,j} again decrease
to zero. For any fixed j, b i_j(E_j) is contained in some F_l, so
v_n b i₀ belongs to the j-th space for every n≥l. Choose a sparse
sequence of the n such that the successive nonzero vectors are
separated by strictly smaller filtration spaces. More explicitly,
after choosing n_j choose a filtration index m_j excluding v_{n_j} b i₀,
then choose n_{j+1} large enough that b i_{m_j}(E_{m_j})⊆F_{n_{j+1}}.
Take the m_j strictly increasing.

If b lifts through the extension given by the sequence z^j v_{n_j}
and zero elsewhere, take the difference on i₀ of s_{n_0} b
and the lift, in this order. This gives a vector in
Hom_A(E₀,Y) congruent to the partial sum of z^j v_{n_j} b i₀ through
j=a modulo the space at m_a. Indeed the remainder is the difference
between the lift and s_{n_{a+1}} b, defined on that whole stage
of the original path. The same Vandermonde argument proves existence
of a class with nonzero pullback by b.

Finally End_A(L) embeds by restriction in Hom_A(E₀,L), a countably
dimensional K-space, using K-scaling on the target. For a fixed pure
A_K-extension the endomorphisms lifting through it form a K-subspace.
We have proved the intersection of all these subspaces is zero.
On each finite-dimensional part a finite selection suffices, so
countably many extensions suffice together. Realize all their classes
in a single extension to the direct sum by setting the first j entries
of the j-th sequence to zero. Each difference then has finite support.
Projection to every component proves (6).
