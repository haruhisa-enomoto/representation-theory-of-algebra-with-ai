# AR conflations at the mutation union

Date: 2026-10-21T01:25:35+09:00
Agent: /root/ar_boundary; integrated by /root

Status: `proved/agent`; not independently audited or owner-checked.
No general existence or nonexistence theorem for all AR
conflations of the mutation union is obtained.

Inputs, without independent audit:

* The mutation and union theorem of `/root/nakayama_extension`, in
  [Good mutation and the deletion limit](2026-10-21-012105-good-mutation-and-deletion-limit.md).
* The AR-at-syzygies argument and the projective/injective boundary
  characterization, in the canonical note
  [AR boundaries and symmetric counting](2026-10-20-230055-ar-boundaries-and-symmetric-counting.md).
* The [finite-stage heart description](2026-10-21-012105-mutation-hearts-and-grothendieck-lattices.md).

## Setup

Let A be a finite-dimensional self-injective algebra over a field.
Consider the increasing mutation chain

    C_0 properly contained in C_1 properly contained in ...,
    Inj(C_n)=add(U' direct-sum W_n),
    C_infinity=union_n C_n,

where U' contains all ambient indecomposable projectives.
Every finite stage is contravariantly finite resolving and has AR
conflations in both directions. The union is resolving, has exact
projective generator A and injective cogenerator U', and is not
contravariantly finite or dualizing.

Throughout, an AR conflation means an almost-split short exact sequence
for the inherited exact structure. Maps and splitness are unchanged
when passing between these full subcategories.

## An exact stabilization criterion

Fix an indecomposable nonprojective X in C_N. For n>=N let

    xi_n: 0 -> T_n -> E_n -> X -> 0

be its AR conflation in C_n.

**Proposition.** The following are equivalent.

1. There is an AR conflation ending at X in C_infinity.
2. For some M>=N, all xi_n with n>=M are isomorphic as short exact
   sequences, with the identity on X allowed after the usual adjustment.
3. For some M>=N, all T_n with n>=M belong to C_M.

There is an identical dual statement for a fixed indecomposable Y
that is noninjective in C_N: use the AR conflations starting at Y
and their last terms.

**Proof.** If an AR conflation exists in the union, all its terms
belong to one finite stage C_M. Its left and right almost-split
properties restrict to every C_n with n>=M. Uniqueness of AR
conflations at a fixed end identifies it with xi_n for every such n.
This proves 1=>2.

If 2 holds, choose a representative short exact sequence at stage M.
Any map into X, or out of its first term, with domain or codomain
in the union occurs at one later finite stage. Its required
factorization follows from the AR property there and the sequence
isomorphism. The common sequence is therefore AR in the union,
proving 2=>1.

Condition 2 immediately gives 3, after enlarging M if needed.
Conversely, under 3, extension closure puts E_n in C_M. Thus xi_n
is a short exact sequence in C_M, and its AR properties restrict
to C_M. It must be the AR conflation there. This proves 3=>2.
The same argument with the two ends reversed proves the dual
statement. QED.

Consequently, failure at a fixed object means that its finite-stage
AR translates escape every fixed finite stage. A temporary equality
at two consecutive stages is insufficient; eventual stabilization
is the exact requirement.

This criterion applies to a general increasing union of the indicated
full exact subcategories. It uses no assertion that AR theory
automatically passes to an increasing union.

## A specific syzygy and the necessary Nakayama escape

Choose an indecomposable nonprojective summand J of U', if one
exists, and put Y=Omega J, using minimal ambient syzygy. It is
indecomposable and belongs to C_0. At every finite stage, and in
the union, the nonsplit projective-cover sequence

    0 -> Y -> P_J -> J -> 0

shows that Y is not relatively injective. Thus the requested
left-hand AR condition applies at this specific object.

In the intended hypothetical self-injective PIC counterexample,
the initial defect is positive and even by the established rank
theorem, hence at least two. Removing one nonprojective summand
leaves at least one nonprojective summand in U', so this choice
of J is available in that application.

Write the finite-stage AR conflations starting at Y as

    eta_n: 0 -> Y -> F_n -> Z_n -> 0.

Let nu be the ambient Nakayama equivalence.

**Proposition.** If there is an AR conflation

    0 -> Y -> F -> Z -> 0

in C_infinity, then

    nu Z does not belong to C_infinity.                        (1)

More generally, the same conclusion holds in any resolving
subcategory D of mod A in which J is a nonprojective relative
injective and the displayed conflation starting at Omega J exists:
its final term Z satisfies nu Z not in D.

**Proof.** Suppose nu Z belongs to D. Since D is resolving,

    tau_A Z = Omega^2 nu Z

belongs to D. Its ambient AR sequence has all its terms in D,
by extension closure. It remains an AR sequence on restriction.
Uniqueness at the final term Z therefore identifies its first term
with Y. In the stable category,

    Omega J = Y = Omega^2 nu Z,
    nu Z = Omega^{-1}J.

Because D contains the projectives and is summand closed, the
minimal ambient cosyzygy of J then belongs to D. The injective
envelope sequence

    0 -> J -> I_J -> Omega^{-1}J -> 0

is a D-conflation, and it splits by relative injectivity of J.
Thus J is an ambient injective, hence projective, contrary to its
choice. This proves (1). QED.

In particular each finite-stage endpoint satisfies

    nu Z_n not in C_n.                                        (2)

This gives the following sufficient criterion for a genuine missing
AR conflation at the union.

**Corollary.** If

    for every n, there exists m>=n with nu Z_n in C_m,          (3)

then C_infinity has no AR conflation starting at Omega J.

**Proof.** If such a union conflation existed, the stabilization
criterion would identify its endpoint with Z_n for every sufficiently
large n. Condition (3) would put its Nakayama image in the union,
contradicting (1). QED.

Equivalently, a surviving AR conflation at Omega J needs a final
term Z that stabilizes inside the chain while its Nakayama image
stays outside the entire chain. Condition (3) is only an objectwise
requirement on these particular endpoints; it is weaker than
requiring nu(C_infinity) subset C_infinity.

As an immediate special case, if nu(C_infinity) subset C_infinity
and U' has a nonprojective summand J, then Omega J is an explicit
object at which a starting AR conflation fails. No Nakayama
stability of the actual mutation union has been proved.

## What is known to fail at the boundary

The union theorem and the established boundary characterization do
give definite nonstabilization somewhere: at least one
indecomposable ambient projective P has no right almost-split
morphism in C_infinity. Dually at least one indecomposable summand
of U' has no left almost-split morphism there.

The analogous stabilization criterion holds for these minimal
boundary almost-split maps. A putative union map has a finite
domain or codomain and hence lies in one stage; restriction and
uniqueness identify all sufficiently late finite-stage maps with
it. Conversely a stabilized map factors all relevant union maps,
because each such map occurs at a finite stage. Therefore at least
one projective-boundary family, and at least one
injective-boundary family, definitely fail eventual stabilization.

These are boundary morphisms, not the AR conflations required at
nonprojective or noninjective objects. The preceding syzygy
criterion is the additional concrete link to an interior object.

## Precise remaining obstruction

There is presently no proof that condition (3) holds, or that its
opposite stabilization scenario is impossible. The finite-heart
description shifts one marked simple and leaves the retained
injective representatives fixed, but it does not imply that the
Nakayama images of these AR endpoints eventually enter the chain.
Finite order of nu alone does not supply such containment.

Thus the missing step is now localized at the candidate source
Omega J. Eventual entry of all the objects nu Z_n would give a
specific missing AR conflation; eventual stabilization of eta_n
would give an AR conflation there, necessarily with permanent
exclusion of its endpoint's Nakayama image. These are useful
sufficient outcomes, not an exhaustive dichotomy: nonstabilization
could also occur without the entry condition. No general
Nakayama-entry or stabilization theorem has been proved. In
particular, the union has not been established to have full AR
conflations.

If U' has no nonprojective summand, the union is Frobenius and this
particular syzygy test has no J to use. The stabilization criterion
still applies, but no unconditional interior AR failure is claimed.

## Canonical implications

The mutation union supplies no established AR-only counterexample.
Its definite failures of almost-split morphisms occur at the projective
and injective boundaries. At interior objects, eventual stabilization
is necessary and sufficient; at the specified source Omega J, a
surviving endpoint must remain outside the union after applying nu.
The objectwise Nakayama-entry condition would give a concrete missing
AR conflation, but it has not been proved for the constructed chain.
Resolving PIC and the original counting question under AR conflations
both remain open.
