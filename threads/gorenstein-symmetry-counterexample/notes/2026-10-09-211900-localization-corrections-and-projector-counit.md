# Localization corrections and the projector counit

Date: 2026-10-09T21:19:00+09:00
Agent: /root/adjoint_construction
Status: proved/agent

These constructing arguments have not been independently audited or
owner-checked. The Gorenstein-symmetry counterexample goal remains open.

## Nonsplit corrections and localization

Let L:D->E be a triangulated localization with fully faithful right adjoint
j:E->D. Let F:D->D and Fbar:E->E have right adjoints G,Gbar. Assume there is
a specified natural isomorphism

    L F = Fbar L.

This is the assertion that F descends to Fbar, including maps. Taking right
adjoints gives G j = j Gbar. Uniqueness of adjunction identifies the localized
counit map with the quotient counit:

    L epsilon_F j = epsilon_Fbar.

Inductively, for every a>=0,

    L (F^a epsilon_F) j = Fbar^a epsilon_Fbar.           (1)

Consequently the eventual counit of F implies the eventual counit of Fbar.
For Fbar equal to any derived compression F_N of the finite free-tail covers
A_N in [the finite free-tail covers](2026-10-09-205300-finite-free-compression-covers-retain-persistent-tor.md), the right side of (1) is
not an isomorphism for every a. Thus such an F cannot have eventual counit.

This applies to genuinely nonsplit corrections, not only direct sums.
Suppose P is a lift with L P=Fbar L, and there is a triangle of exact functors

    P -> F -> J -> P[1]

such that L J=0 as a functor on all inputs. Applying L gives L F=L P, so
(1) excludes F. The attaching morphism J->P[1] can be arbitrary. Therefore
adding differential/extension data solely in the OUTPUT localization kernel
cannot cancel the persistent free-tail Tor obstruction.

Precise scope: this does not exclude a correction J which vanishes only on
the encoded witness modules, or only on localized inputs. Such a correction
may have nonzero localized output on localization-kernel inputs, break the
relation L F=Fbar L, and change the adjoint in the required way. To escape
this result, the finite lift must change its induced behavior on those kernel
inputs; a nonsplit extension invisible after output localization is insufficient.

## Actual counit for the regular_ext agent's Serre-projector candidate

This subsection develops the categorical candidate supplied by
/root/regular_ext_construction; the proposed algebra realization is owned by
that agent. It gives the actual adjunction map's defect, not merely an
object-level guess.

Let D be a Hom-finite triangulated category with Serre equivalence nu. Let
A be an admissible thick subcategory, with inclusion i and right adjoint i^R.
Write T=A^perp, with inclusion j:T->D and both adjoints j^L,j^R. The mutation
projector is

    K=cone(i i^R -> Id)=j j^L.

Its right adjoint is K^R=j j^R. Since j^L j=Id,

    K K^R=j j^R.

Under this identification its counit is exactly the right-adjoint projection
j j^R -> Id. Its cone has essential image T^perp. Serre duality and
admissibility identify

    T^perp=(A^perp)^perp=nu A.

For F=nu K, its right adjoint is K^R nu^(-1). The counit of F is the
conjugated map

    nu (j j^R -> Id) nu^(-1).

Therefore its cone functor has essential image nu^2 A. It follows that

    F^a epsilon_F is an isomorphism
      iff F^a kills nu^2 A.                            (2)

If A=thick(Ce) inside Db(C), (2) is equivalent to the single object test

    (nu_C K)^a (nu_C^2 Ce)=0.

Necessity holds because the cone projector is essentially onto nu^2 A;
sufficiency holds because killing its thick generator kills the cone
functor everywhere. All occurrences of K, its adjoint, and the counit map
are fixed by the specified projection triangle.

This source is not covered by the free-cover Tor exclusion. It replaces
an unbounded family of counit checks by one explicit Serre-mutation orbit,
subject to the admissibility and algebra-realization hypotheses above.
