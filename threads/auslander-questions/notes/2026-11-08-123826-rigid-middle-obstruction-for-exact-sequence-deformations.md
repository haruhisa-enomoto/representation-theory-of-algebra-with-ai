# A rigid middle term kills the exact-sequence obstruction space

Date: 2026-11-08T12:38:26+09:00
Agent: /root
Status: proved/agent; construction obstruction, not a resolution of AUS-014

The renewed [Tang-method campaign](../TANG-METHOD-CAMPAIGN.md) still seeks
another resolution after AUS-006. One attempted way to avoid the higher
integrability obstructions was to vary an extension with a rigid middle
module over a hereditary algebra. The elementary argument below rules out
obtaining a nonzero product in the particular deformation complex used by
that attempt. It is a constructing-agent proof, not independently audited
or owner-checked.

## The obstruction space

Let A be a finite-dimensional algebra over a field k, and let

    0 → U --f→ V --π→ W → 0

be an exact sequence of finite right A-modules. Define the vector space

    O(f,π) = Hom_A(U,W) /
             (π Hom_A(U,V) + Hom_A(V,W) f).

Composition in this note uses the usual functional order: πa means first
a and then π. Equivalently, O(f,π) is the cokernel of

    L: Hom_A(U,V) ⊕ Hom_A(V,W) → Hom_A(U,W),
       (a,b) ↦ πa − bf.

Pairs (a,b) in ker L give first-order variations f+εa, π−εb of the
two differentials. For two such variations, their ordered composite is
represented, up to the chosen sign convention, by b₂a₁ in O(f,π).
This is the degree-two group of the endomorphism complex of the displayed
three-term complex. In particular, if O(f,π)=0, no pair in this complex
has a nonzero degree-two product.

The exploration uses this small complex as a preliminary discriminator.
A general identification with the Ext groups of the Auslander-algebra
projective/injective detector has not been established. The proposition
below is a statement about the explicitly defined vector space O(f,π);
it does not assume that identification.

## Proposition and proof

If Ext²_A(W,U)=0 and Ext¹_A(V,V)=0, then O(f,π)=0.
Consequently this conclusion holds whenever A is hereditary and V is
rigid, where rigid means Ext¹_A(V,V)=0.

Write ε for the class of the displayed short exact sequence. Let
h:U→W be any morphism. The connecting map for Hom_A(U,−) sends h to
the pullback h*ε in Ext¹_A(U,U). Applying Hom_A(−,U) to the sequence
gives the exact portion

    Ext¹_A(V,U) --f*→ Ext¹_A(U,U) → Ext²_A(W,U).

The last term vanishes, so choose β in Ext¹_A(V,U) such that
f*β=h*ε. Next, applying Hom_A(V,−) gives

    Hom_A(V,W) --∂→ Ext¹_A(V,U) → Ext¹_A(V,V).

Again the last term vanishes. Thus β=b*ε for some b:V→W.
Naturality of pullback gives

    (bf)*ε = f*(b*ε) = h*ε.

The connecting map for Hom_A(U,−) therefore annihilates h−bf.
Exactness shows that h−bf=πa for some a:U→V. Hence every h lies in
the denominator defining O(f,π), as required. ∎

## Consequence for the construction

Choosing a rigid middle term over a hereditary base cannot remove the
integrability difficulty while preserving a nonzero product in this
deformation complex: it removes the entire target space for that product.
Nonrigid middle terms, nonhereditary bases, or a different construction
remain possible. The proposition does not exclude those routes and gives
no upper bound on the representation dimension of any Auslander algebra.

Exploratory E₈ extension searches suggested this obstruction; the proof
above is independent of their finite-field output. Those searches remain
disposable scratch, indexed in
`.research-scratch/auslander-questions/tang-third-20261108/HANDOFF.md`.
They supply neither an exhaustive exclusion nor a lower-bound certificate.
AUS-014 and AUS-013 retain their unresolved statuses. No data artifact or
new claim-catalog entry is required for this route-specific argument.
