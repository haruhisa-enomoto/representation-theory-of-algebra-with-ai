# Nonprojective-left bridges and the equivariant-action boundary

Date: 2026-10-10T20:32:06+09:00
Agent: assistant (pi; constructing agent)
Status: proved/agent; not independently audited or owner-checked; no novelty claim
Scope: necessary conditions and excluded models in the fixed Wakamatsu-source context

After [all-pairing rigidity](2026-10-10-202851-crossed-coefficient-rigidity-for-all-pairings.md),
a faithful-right reverse bridge can no longer be projective on the left.
This note considers that materially different case and separates a finite
underlying S-model from a compatible finite bimodule model. It does not
construct a finite regular side.

## 1. Setup and a necessary finite model

Let S be symmetric, N a nonzero self-orthogonal right S-module with no
projective summands, and

    G=S direct_sum N,     Gamma=End_S(G),
    R=[[Gamma,G],[V,S]].

All compatible pairings are allowed. The right regular injective dimension
is infinite by the [actual-coinduction argument](2026-10-10-140934-wakamatsu-cycle-obstructions-and-coupled-corner-reductions.md).
That note also proves that finite pd(V_Gamma) forces the left regular
dimension to be infinite, without a left-projectivity assumption.

If id(_R R)<infinity, then

    (DV)_S belongs to thick(G) in D^b(mod-S).         (1)

Indeed restrict a finite right projective DR-resolution to the lower
idempotent f. Every projective restricts to add(G), whereas

    (DR)f=D(fR)=DV direct_sum DS=DV direct_sum S.

Self-orthogonality gives a fully faithful functor
K^b(add G)->D^b(mod-S), whose image is thick(G). It contains DV as a
direct summand of this restricted resolution.

Thus leaving left projectivity does not permit an arbitrary reverse
bimodule. Its dual must still admit a bounded add(G)-complex as an
underlying RIGHT S-module.

## 2. A strict equivariant finite model is too strong

With its original commuting actions, _Gamma G_S is projective-injective
on the left. Projectivity follows from G=Gamma p, for the idempotent p
selecting the S summand. Injectivity follows from G=DW and the
projectivity of W=Hom_S(G,S) as a right Gamma-module.

Suppose DV, with its ACTUAL left Gamma-action, is quasi-isomorphic to a
bounded complex of Gamma--S bimodules whose terms belong to add(G) as
bimodules. More generally, allow any such bounded model whose terms are
projective-injective as left Gamma-modules. Then

    _Gamma(DV) is projective-injective,
    V_Gamma is projective-injective.                (2)

For the first assertion, forget the right S-action. A bounded complex
of projective-injective modules with only one nonzero cohomology module
splits to that module. Starting below degree zero, its first injective
term splits off the acyclic beginning. Starting above degree zero, its
last projective term splits off the acyclic end. The remaining cohomology
is a direct summand of a projective-injective module. Duality gives the
second assertion.

The finite-right-pd exclusion therefore rules out EVERY model in (2).
In particular, the usual finite equivariant syzygy or cosyzygy constructions
with terms in add(_Gamma G_S) do not provide the new bridge. Keeping their
finite original action is not a harmless strictification step.

Condition (1) alone does not give the bimodule model in (2). A surviving
bridge would have to carry a genuinely different Gamma-action, or higher
coherence whose strict realization leaves this projective-injective
class. This is an action-realization gap, not a proof of nonexistence of
all nonprojective-left bridges.

## 3. A stalk dual requires an actual stable split epimorphism

Assume DV belongs to add(G), rather than only to thick(G). Write the
pairings through the compatible bimodule map phi:V->W, as in the original
bridge note. A finite left regular side forces

    Dphi:G->DV to be a split epimorphism in
    the stable category mod-S/[add(S)].              (3a)

For a proof take a finite projective resolution of the right injective
D(Re), where e is the upper identity. Restriction to f is a bounded
add(G)-complex with stalk cohomology DV. Its augmentation is a homotopy
equivalence by full faithfulness, hence its degree-zero augmentation has
a right inverse over S. An upper-projective contribution to that
augmentation factors through

    D(Gamma) tensor_Gamma G = D(Gamma)p = D(pGamma)=G
        --Dphi--> DV.

The identification uses symmetric duality W=pGamma=DG; the action map
sends lambda tensor g to [v |-> lambda(g phi(v))], exactly Dphi under
this identification. Lower-projective contributions factor through S.
Consequently id_DV=Dphi composed with a map DV->G, modulo maps through
add(S), proving (3a).

In particular the nonprojective indecomposable summands of DV, with their
multiplicities, must be a submultiset of those of G. This is an actual
split-summand restriction, not only a numerical bound. It uses the stalk
assumption and is not asserted for arbitrary DV in thick(G).

There is also a useful direct annihilation test. Let
mu:G tensor_S V->Gamma be the upper context pairing. Then

    id(_R R)<infinity and mu(N tensor_S V)=0
        imply DV belongs to add(S).                 (3)

In particular zero pairings with a nonprojective stalk DV cannot work.
If V_Gamma is faithful, even the remaining projective case is excluded
by the all-pairing rigidity/descent theorem.

For (3), restrict a hypothetical finite right DR-resolution P to f.
Both Pf and the stalk DV direct_sum S belong to K^b(add G). The
augmentation is a quasi-isomorphism, hence a homotopy equivalence by
full faithfulness.

Its degree-zero component factors through add(S). Indeed the f-action
on the injective D(Re) is

    D(Gamma) tensor_Gamma G -> DV,
    (lambda tensor g)(v)=lambda(mu(g tensor v)).

It kills the N summands under the hypothesis of (3). The upper
projectives corresponding to the S summand of G already restrict to
add(S). Maps to D(Rf) at f have target S, and maps from the lower
projective fR at f have source S. This proves the factorization for
every summand of P^0.

Pass to add(G)/[add(S)]. The augmentation becomes zero but remains a
homotopy equivalence. Its target stalk is therefore zero in the quotient:
its identity factors through add(S). Thus DV is S-projective, proving (3).

## 4. A nonprojective-left, nonzero-pairing escape family, and why it fails

Here is an actual construction outside the projective-left theorem. For
this paragraph take split basic S, and choose a nonzero central socle
element z. Put W=Hom_S(G,S)=DG, and let X be any nonzero finite LEFT
module over the stable quotient

    Gamma_bar=Gamma/(Gamma p Gamma),

where p selects the S summand of G. Define

    L=DN tensor_k DX,
    V=W direct_sum L,
    phi:V->W,       phi(w,l)=z w.                    (4)

The left S-module V is nonprojective, since W contains DN. Its right
Gamma-action is faithful, since W is faithful, and pd(V_Gamma)=infinity.
For the last assertion, L is nonzero and Lp=0. The functor
- tensor_Gamma^L G from perf Gamma to D^b(mod-S) is fully faithful by
self-orthogonality. Since _Gamma G=Gamma p is projective, it sends L to
Lp=0 if L is perfect, which would force L=0. Thus L, and hence V, has
infinite right Gamma-projective dimension. Its dual is the stalk

    (DV)_S = G direct_sum (X tensor_k N),             (5)

so it belongs to add(G) and is nonprojective.

The pairings from phi are genuinely nonzero: multiplication by z on the
S part of W is nonzero. They satisfy the compatibility identity

    v(g phi(v'))=phi(v)(g)v'.

On W this is the standard balanced identity with the central factor z.
The mixed terms vanish: Gamma p Gamma annihilates L on the right, and
z annihilates DN on the left. The latter holds because N has no projective
summands: nonzero action of a primitive socle on N would embed the
corresponding injective-projective summand in N. The L--L term is zero.

Nevertheless this entire escape family still has two infinite sides.
Already (5) violates the split-summand multiplicity condition (3a), since
it adds dim(X) copies of the nonzero N to G. The failure is also visible
directly in the chosen pairings. For g in the N summand of G, the upper pairing is

    mu(g tensor (w,l))=g z w=0,

because N z=0. Thus (3) contradicts the nonprojectivity in (5). This
failure is not an application of left-projective rigidity: the nonzero
pairing simply misses every nonprojective forward summand, so it cannot
supply the required stable augmentation.

## 5. The remaining discriminator

Within the faithful-right old-source route, a qualifying bridge must have

    _S V nonprojective,
    pd(V_Gamma)=infinity,
    DV in thick(G) as a right S-object,

without a bounded model of the actual Gamma-action having all terms
left Gamma-projective-injective. If pairings are zero it must also have
DV outside add(G): a genuinely non-stalk finite add(G)-model is necessary.
For a stalk DV in add(G), Dphi must be a stable split epimorphism, with
no excess nonprojective summands, and the pairings must avoid the
nonprojective-forward annihilation in (3). The genuine family (4) fails
both tests. These are proved restrictions, not a difficulty ranking of
rank-changing versus rank-neutral mechanisms. More general pairings
with a changed action remain unclassified.

Even leaving (DV)_S isomorphic to G and changing only its faithful
Gamma-action cannot work. That action is an injective endomorphism of
End_S(G)=Gamma, hence an automorphism by finite dimensionality. It makes
_Gamma(DV), and therefore V_Gamma, projective-injective. A surviving
stalk with the same nonprojective summands must therefore change the
S-projective multiplicities; a proper stable summand or a non-stalk
finite add(G)-model is a different possibility. No sufficiency is claimed.

No module satisfying the complete finite regular-side condition has been
constructed. The previously derived projective-middle evaluation-kernel
test cannot simply be reused after dropping _S V projective. An attack
here must construct and check a new actual dual-regular resolution.

Other ways to leave the closed family include a nonfaithful reverse action,
a nonsymmetric base corner, or a changed forward generator. These are not
excluded by this note and are not automatically supplied by the witness.
The earlier finite-host counit route and mixed endomorphism-dimension
transfer remain separate alternatives.

## Canonical implications

Update the active next discriminator after strengthening claims80 and84.
Include (1), the strict-model obstruction, and the stable split-epimorphism
and forward-annihilation boundaries with claim80's current bridge scope; do not create a separate
catalog entry for each internal restriction. Keep the ordinary GSC goal
active. No independent audit, QPA computation, experiment, or data/ output
was performed.
