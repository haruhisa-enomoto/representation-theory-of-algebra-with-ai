# Fixed-part terminality and the missing lifting theorem

Status: bounded constructing obstruction, proved/agent at the stated scope.
Author: `/root/fresh_candidates`. No independent audit or owner check.
This does not prove or refute GNP Conjecture 5.41, and does not show that the
desired promotion fails for the particular GNP category of delta-functors.

## The desired promotion

Let D be the category of full bivariant delta-functors on an extriangulated
category, with literal commuting mixed connectors. Let U be restriction to
nonnegative degrees, and write P for the prescribed canonical positive
extensions, including Hom in degree zero. The intended assumption is that
the framed fibre of U over P has a genuinely terminal object E:

    every K with an identification UK=P has a unique map K→E
    inducing the identity on P.

The suggested stronger conclusion would say that every morphism

    α: UG → P

from the nonnegative part of any full delta-functor G extends to a map
G→E, possibly uniquely. This is a terminal-object assertion in a comma
category, rather than just in one fibre.

## A finite-dimensional module obstruction to formal promotion

Take any field k and the semisimple finite-dimensional algebra

    R = k × M₂(k).

Let D=mod-R and let U:D→fd k be the underlying vector-space functor,
that is, restriction along the scalar embedding k→R. This functor is
exact, faithful, additive, and preserves finite limits and finite colimits.
Let E be the one-dimensional simple module belonging to the k-factor.

The framed fibre over the vector space k has E as a terminal object. Indeed,
the other simple R-module S has underlying dimension two. A module of
underlying dimension one must therefore be E. On this module the R-action
factors through k, so the unique linear isomorphism compatible with two
given identifications of the underlying space with k is R-linear.

But a nonzero linear map

    α: U(S)=k² → k=U(E)

cannot be lifted to an R-linear map S→E, since Hom_R(S,E)=0. Thus fixed-fibre
terminality does not entail the desired existence statement, even with all
the exactness and finiteness properties just listed.

This example is not an extriangulated counterexample. It isolates a formal
inference that cannot be justified by terminality, additivity and exactness
of restriction alone. A proof in the GNP setting must use an additional
property of its actual delta-functors.

## The direct positive-part pushout is not delta-exact

There is also a concrete failure of the most immediate base-change
construction inside the actual delta-functor setting. Work over k=F₂ and
take

    C=add(U₀⊕V₀) ⊂ Dᵇ(fd k),       U₀=k, V₀=k[1],

with its basic conflation U₀→0→V₀. Let Eⁱ(X,Y)=Hom(X,Y[i]); in particular

    E⁻¹(U₀,V₀)=k,       E⁰(U₀,U₀)=k,

and its covariant connecting map between these entries is the identity.
The full E with fixed canonical nonnegative part is genuinely terminal,
as proved in `../gnp-convolution-obstruction.md`.

Take G=E and the zero morphism α:UG→UE. In the algebraic category of
graded connected sequences, the direct pushout replacing the nonnegative
part of G by UE has

    Pⁱ=Gⁱ for i<0,       Pⁱ=Eⁱ for i≥0.

Its connecting maps crossing from degree −1 to degree zero are those of G
followed by α, hence are zero. Applying P to the basic conflation in the
second variable, at first argument U₀, would require exactness of

    0 → P⁻¹(U₀,V₀)=k --0--> P⁰(U₀,U₀)=k → 0.

This is impossible. Hence this pushout is not a delta-functor.

Here α itself does extend to the zero morphism E→E. The example therefore
does not disprove the desired lifting property; it proves that the direct
pushout is not the missing lifting construction. Repair would have to
change the negative terms, with a proof that the prescribed nonnegative
part remains unchanged and both long exact sequences remain exact.

## What an exact replacement would have to supply

For a particular G and α, an adequate existence mechanism would construct
a full bivariant delta-functor K, an identification UK=P, and a morphism
G→K inducing α. Terminality would then give K→E and hence the required
lift G→E. This is a concrete sufficient condition; terminality by itself
does not construct K.

Uniqueness of such a lift is another issue. The difference of two lifts
has zero nonnegative part, but its degreewise image need not be a
delta-functor. Thus fibre terminality cannot be applied to that image
without a separate image-exactness argument. Equally, a degreewise
coequalizer of two lifts cannot simply be assumed delta-exact.

The naive pushout obstruction above identifies the first boundary to an
exact-replacement theorem: exactness at degrees −1 and zero. Repeatedly
adjoining preimages and taking quotients could propagate further down the
negative degrees and interact with the other variable. No construction
controlling that process has been established in this strand.

## Direction of the one-variable Yoneda map

There is a further scope distinction in the suggested Yoneda route. A class
x∈E⁻ᵐ(X,Y) gives, by ordinary Yoneda, a natural map

    Hom_C(−,X) → E⁻ᵐ(−,Y).

It starts at a representable functor. A stronger terminal extension property
for E, however, would extend maps *into* its prescribed nonnegative part.
These directions do not agree. To use the displayed Yoneda map to produce
negative composition, one needs a comparison for extensions of the target
functor E⁻ᵐ(−,Y), or another realization supplying composition. Neither
comparison follows from the terminal extension property for Hom alone.

Consequently this pass yields no negative composition, no extension of
arbitrary positive transformations in the GNP setting, and no vanishing
bound. The existing convolution obstruction is not retried. The explicit
restriction-functor example and the actual delta-pushout example above are
the new bounded results, and mark the precise additional lifting theorem
still required.

Only this scratch note was created for the continuation. No numerical
experiment, data output, canonical edit, commit, or manuscript edit was
made.
