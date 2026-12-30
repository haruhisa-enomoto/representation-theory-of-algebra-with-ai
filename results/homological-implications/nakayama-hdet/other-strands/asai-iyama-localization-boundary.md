# A Weyl-localization chart does not identify the King category

Constructing author `/root/paper_candidates`,2026-09-28. This is a bounded
unsuccessful construction toward an existing target, not a conjecture
resolution. No computation or independent proof audit was performed.

## Existing target and prior boundary

Asai–Iyama, arXiv:2112.14908v3, formal Conjecture1.2 (`canonical and TF`,
source317–322) asks whether

    [θ]_TF=cone°(ind Nθ).

Its stronger Conjecture5.5 (`span TF and W_theta`,2019–2024) asks whether

    dim_R W_θ=|A|−dim cone(ind Nθ).

Here A is finite-dimensional over an algebraically closed field; W_θ is
the span of dimension classes of θ-semistable modules. Both targets are
recorded in the seventeenth inventory
`fresh/catalog-conjectures.txt:163–167`. The earlier source/status and
ownership boundary is
`.research-scratch/homological-implications/2026-09-27-fifteenth-campaign/fresh/handoff.md`.
No exact internal closure or separate allocation was located. That dossier
already records the gap between a universal-localization subcategory and
the **entire** King-semistable category. No new provider or source fetch
was started in this pass. The previous current-source screen remains a
reused status screen, not a new closure or priority certification.

The local follow-up2501.15822v3, introduction203–267, retains the original
conjecture and proves the tame-weight case, stabilization/simpliciality of
the generic-summand cone, and the modified relative-interior equality when
the cone has codimension one. Its hypotheses remain algebraically closed.
These are source-reported restrictions, not independently checked proofs.

## Concrete test over C

Consider the acyclic quiver with vertices0,1,2 and three arrows
x_i,y_i,z_i:i→i+1 for i=0,1. Impose the three relations

    x_0 z_1=z_0 x_1,
    y_0 z_1=z_0 y_1,
    x_0 y_1−y_0 x_1=z_0 z_1.

Paths are concatenated left-to-right, and modules are right modules. The
algebra has dimension15: three trivial paths, six arrows, and six
independent length-two paths. The three relations are linearly independent
among the nine length-two paths, and no paths have length three.

On the chart where both z_0,z_1 are invertible, identify the three vertex
spaces by these arrows. The first two relations identify the two x maps
and the two y maps, and the third becomes

    XY−YX=I.

Thus this chart is the representation category of the first Weyl algebra.
It has no nonzero finite-dimensional objects over C, because taking traces
would give0=dim(V). This is the tempting mechanism for a rational weight
whose full semistable category might be too small.

It does **not** work for θ=(1,0,−1). Use the convention that semistability
requires θ(M)=0 and θ(N)≤0 for every submodule N. The module S_1 is
θ-stable. So is the thin module V with

    dim V=(1,1,1),   x_0=x_1=1,   y_0=y_1=z_0=z_1=0.

The relations hold. The only proper nonzero submodule supports of V are
{2} and{1,2}, and each has θ-value−1. Its class(1,1,1) is independent of
[S_1]=(0,1,0). Hence W_θ contains two independent vectors and therefore
equals θ-perp in R^3. Both objects lie outside the empty Weyl chart.

No assertion about the generic decomposition of this θ is needed or made.
The calculation disproves the proposed identification of this chart with
the full King category. A different construction would have to exclude
the boundary modules by an actual semistability argument; merely choosing
a localization with no finite-dimensional representations is insufficient.

## Current disposition

No new AI counterexample or proof was obtained. No enlarged finite search
was run. The FKR interval-maxima lemma and its separate simplicial-deletion
obstruction are preserved in `fkr-structural-pass.md`. All files in this
pass are scratch; there are no new data/ outputs or canonical edits.
