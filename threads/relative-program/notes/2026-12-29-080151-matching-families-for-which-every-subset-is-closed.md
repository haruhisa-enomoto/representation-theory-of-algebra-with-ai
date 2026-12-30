# Matching families for which every subset is closed

Date: 2026-12-29T08:01:51+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

Let C be an essentially small idempotent-complete extriangulated
category, additively linear and Hom-finite over a commutative
Artinian ring, with enough projectives and injectives. We do not
need AR duality here. Use Q for closure under deflation targets,
S for closure under inflation sources, H for closure both ways.
Lists stand for full replete additive subcategories closed under
summands. Write

    Z′=S(0),       Z=Q(0),       B₀=H(0)=Q(Z′)=S(Z).

Assume Z′ and Z have finite common size r. Sizes count
indecomposable types. We use the factorization and cancellation
tests.
In particular any map out of Z′ is an inflation and any map into Z
is a deflation. A map is an inflation if every map from its source
to an injective factors through it, and dually for deflations.
Also Q(U)=H(U) when U is S-closed, by the dual of
[the presentation argument](2026-12-29-025632-projectives-in-a-hull-and-unrestricted-deflation-presentations.md#presentations).

Suppose the Xᵢ are distinct indecomposable types outside Z′ and

    U_J = add(Z′, Xᵢ for i in J) is S-closed for every subset J.

Choose a minimal right Z′-approximation aᵢ and complete it to

    zᵢ′ ─aᵢ→ Xᵢ ─dᵢ→ Yᵢ.                                        (1)

Thus every map from Z′ into Xᵢ factors through aᵢ. These
approximations exist by finiteness and are unique up to isomorphism.

**Theorem.** The Yᵢ are distinct indecomposable types, and

    T_J = add(Z, Yᵢ for i in J) is Q-closed for every subset J,
    H(T_J) = H(U_J).

At most r indices satisfy Xᵢ ∈ B₀, equivalently Yᵢ ∈ Z.
After omitting them, T_J and U_J each have size r+|J| for
finite J. The hulls H(U_J) for the remaining indices form
the **whole interval** from B₀ to their joint hull, ordered
exactly by inclusion of subsets. For finite J the displayed
families are the unique smallest generators of their respective
kinds in their hull.

In an exact category (1) has first term zero, so Yᵢ=Xᵢ.
In that case each additive subfamily is itself a hull.

## 1. Removing summands from the first arrow

In an inflation into a member of U_J every Xᵢ summand of the source
splits off. Indeed the source belongs to U_J. If the restricted
column from Xᵢ has only radical entries to its own type, substitute
that inflation on the target copies of Xᵢ, leaving the other
summands alone. Iteration kills these entries by nilpotence of
rad End(Xᵢ). Cancelling the zero components gives an inflation
into U_{J∖{i}}, impossible. Thus the column has a unit entry.
Split off the identity and repeat. Splitting off an identity
preserves the remaining inflation and its cone, by cancellation
and direct sums.

Consequently every deflation from U_J, after removing zero
source summands of types Xᵢ as above, lies in a conflation

    z′ → L ─e→ N,             z′ in Z′,   L in U_J.                  (2)

Here e is itself an inflation since there are no maps from z′
to injectives. This applies to dᵢ in (1) as well. It follows
already that H(T_J)=H(U_J). Moreover dᵢ is nonzero, since a zero
inflation would put Xᵢ in Z′.

If the original deflation kills all maps from Z′ into its source,
the remaining first arrow in (2) is a right Z′-approximation by
weak exactness. A right approximation is a minimal one plus zero
components on extra source summands. Minimal ones add under direct
sums, for instance by projective covers of the restricted Hom
functors on Z′. Hence N is the sum of the Yᵢ with the multiplicities
of Xᵢ in L, plus summands in Z from zero components. The summands
of L in Z′ contribute nothing, by using identity approximations.

## 2. The opposite closed families

Apply the last observation to dᵢ followed by projection onto a
summand of Yᵢ on which the composite is nonzero. The composite
kills maps from Z′ by (1). The Xᵢ in the source could not have
been removed, so the summand contains Yᵢ. This proves
indecomposability. If Yᵢ and Yⱼ coincide for different indices,
apply the observation to the row (dᵢ,dⱼ) into their common value.
Neither source type can be removed. Indeed a unit entry in the
kernel column would make one d factor through the other. The
connecting map Xᵢ→Xⱼ or Xⱼ→Xᵢ would be an inflation by cancellation,
contrary to closure of the corresponding singleton with Z′.
Thus the target would contain both copies, a contradiction.

For a deflation from T_J precompose on each Yᵢ by dᵢ and on Z
by the deflation from zero. Again the composite kills maps from
Z′. The description of N proves Q-closure.

If Xᵢ belongs to B₀, it receives a deflation from Z′. Composing
with dᵢ gives a zero deflation, so Yᵢ belongs to Z. Conversely
if Yᵢ belongs to Z then Xᵢ inflates into Z. This proves the
equivalence and the bound by r. Omit these indices henceforth.

## 3. All subhulls

If Xᵢ belongs to H(U_J)=Q(U_J), apply (2) to a deflation onto it.
Then L inflates into Xᵢ and hence belongs to add(Z′,Xᵢ).
As Xᵢ lies outside B₀, L must contain Xᵢ. Thus i belongs to J.

For any hull B contained in the joint hull, let J be the indices
with Xᵢ in B. Each N in B admits (2) with L in the joint family.
Since e is an inflation, L belongs to B, hence to U_J.
This proves B=H(U_J), including for infinite sets.

Finally Xᵢ for i in J is projective in H(U_J). For any deflation
onto Xᵢ in this hull precompose with a deflation from U_J and
apply (2). As above L contains Xᵢ, and the restriction of e to
this summand is an inflation Xᵢ→Xᵢ. It is invertible, since a
nilpotent endomorphism cannot be an inflation outside Z′.
Thus the original deflation splits. The dual argument shows
Yᵢ is injective there, since Yᵢ lies outside B₀ by (1).
Any S-closed generator must contain the projectives, since its
Q-closure is the hull. Dually every Q-closed generator contains
the injectives. This proves the minimality assertions.
