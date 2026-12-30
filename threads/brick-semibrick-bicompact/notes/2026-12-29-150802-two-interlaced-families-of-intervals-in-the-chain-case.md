# Two interlaced families of intervals in the chain case

Date: 2026-12-29T15:08:02+09:00
Agent: OpenAI Codex, brick subagent, 2026-12-29 campaign
Status: proved/agent, pending owner check.

Use the [n−1 paths](2026-12-29-150802-the-positive-paths-when-the-upper-interval-is-a-chain.md) and write their last vertices
at stage i as Mᵢ={T_(i,r):1≤r≤n−1}. Index by path on a tail, so

    [T_(i+1,r)] = [T_(i,r)] + m_(i,r) [Iᵢ],
    Qᵢ = T_(i+1,s(i)),       [Iᵢ₊₁] = [Iᵢ]+[Qᵢ],

with m_(i,r) nonnegative integers. In particular each m_(i,r)
measures progress along the actual chain of epimorphisms with
successive kernel Iᵢ. Define

    dᵢ=t∩{}^⊥Mᵢ,   Hᵢ=gᵢ∩dᵢ^⊥,   Cᵢ=gᵢ₊₁∩dᵢ^⊥.

The dᵢ are functorially finite and increase to t. Indeed use
[the maximal lists](2026-12-29-124702-orthogonal-lists-and-the-shortest-compatible-successor.md),
the epimorphisms on each path and the growth of the minimum
length on the paths. A fixed t-object cannot map nontrivially
to a longer positive label.

The exact simples of Hᵢ are precisely Iᵢ and Mᵢ. The sole
nonidentity Hom between their distinct types is spanned by

    Iᵢ → Qᵢ₋₁,          with kernel Iᵢ₋₁.

Indeed every f-object in Hᵢ is filtered by the I_j for j≥i,
by the successive torsion radicals and eventual vanishing of
the radical at a fixed f-object. Each I_j is filtered in turn
by Iᵢ and Mᵢ, by the displayed recurrences with their ordinary
short exact sequences. For any nonzero t-object X∈Hᵢ take an
epimorphism from it to some T∈Mᵢ, which exists by the definition
of dᵢ. Its kernel belongs to gᵢ. For T=Qᵢ₋₁ use the kernel
property of [the path proof](2026-12-29-150802-the-positive-paths-when-the-upper-interval-is-a-chain.md). Otherwise T is
simple in the tilt at gᵢ. In both cases the kernel stays in Hᵢ.
Induction after taking torsion radicals gives the filtration
result. Each stated vertex is already exact simple in gᵢ,
hence in Hᵢ. The Hom assertion follows from the path proof and
the [mutation rule](2026-12-29-135725-finite-chains-of-new-exact-simples-after-one-mutation.md) at step i−1.

The exact simples of Cᵢ are precisely the vertices of the n−1
chains

    X_(r,0) ← X_(r,1) ← ⋯ ← X_(r,m_(i,r)) [← Iᵢ₊₁ if r=s(i)],

where X_(r,0)=T_(i,r) and X_(r,m_(i,r))=T_(i+1,r).
The only nonzero maps between distinct vertices are the
composites along a single chain, up to scalar.

To see this, all displayed vertices belong to Cᵢ. They are in
gᵢ₊₁ and any map from dᵢ to one of them must vanish by composing
to T_(i,r) and using that the kernel belongs to Filt Iᵢ⊆f.
They are already exact simple in gᵢ₊₁. At this upper endpoint
the ordinary simple objects of the tilted heart are exactly the
terminal members of the displayed chains, by the path proof.
There are no nonzero maps from a terminal member to a different
chain. For ordinary origins and targets in t this follows by
composing down to the old T_(i,r) and using the ancestor
property from the path proof. In detail, the old T_(i,r)
maps onto the last Qₐ on path r retained at stage i, with
σ(a)≥i. Thus any t-vertex of Sᵢ₊₁ mapping to T_(i,r) is a
descendant of Qₐ, which rules out the other paths. For the
terminal member Iᵢ₊₁ itself, the paths r≠s(i) have σ(a)>i,
so Hom(Iᵢ₊₁,Qₐ)=0 by (2) of the path proof. This proves the
assertion for Iᵢ₊₁ also. Within a chain use the mutation rule.

Finally the mutation rule for Hᵢ implies that any additional
simple in Cᵢ would be a proper further successor in one of these
chains. It must receive a map from one of their terminal members,
since any nonzero gᵢ₊₁-object contains a simple subobject in the
tilt at gᵢ₊₁, necessarily ordinary. This map stays nonzero on
composition down to the old T_(i,r), by the kernel in Filt Iᵢ.
Thus it must come from the terminal member of that same chain,
contrary to vanishing of reverse maps in the mutation rule.

There is a further restriction on dᵢ. Its negative labels maximal
under embeddings are exactly Mᵢ. Any additional maximal element
would be a true negative orthogonal to all of Mᵢ by the maximal
lists result. It would be long and in 𝒦 on a tail, contradicting
the exclusion of an n-member semibrick there. Consequently the
tilt at dᵢ has just one ordinary simple, so dᵢ is generated as a
torsion class by one brick. In particular dᵢ has a unique lower
cover. This does not identify the full interval between dᵢ and
dᵢ₊₁. An object of dᵢ₊₁∩dᵢ^⊥ can have filtration factors in Cᵢ
of both signs even though the object lies in t.
