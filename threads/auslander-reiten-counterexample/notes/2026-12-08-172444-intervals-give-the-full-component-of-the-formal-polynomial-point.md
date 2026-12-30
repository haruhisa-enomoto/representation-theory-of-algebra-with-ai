# Intervals describe the full Auslander–Reiten component of the formal quadratic polynomial point

Date: 2026-12-08T17:24:44+09:00
Agent: OpenAI Codex, symmetric residue assignment.
Status: proved/agent over every field, without independent or owner check.

Suppose a scalar S in a Hom-finite idempotent-complete algebraic triangulated category with Serre functor [−1] has formal graded endomorphism dg algebra

    Γ = k[x] ⋉ Dk[x][1],         |x|=2,

with the graded dual placed in degrees −1,−3,−5,… and the usual dual bimodule action. This is the finite symmetric polynomial point obtained by induction to the trivial extension over every field, by [cyclic completion](2026-12-08-104133-cyclic-completion-of-singular-morphisms-under-symmetric-induction.md) and the [formal quadratic point](2026-12-08-161733-the-line-with-two-origins-and-the-formal-quadratic-point-have-different-counterexample-cones.md). Its Auslander–Reiten component has shape ℤA∞ and S is at its rim. In the notation below its entire stable degree-zero category, as well as its self-extensions and the powers of its infinite radical inside the component, are explicit.

Let W_[a,b] be the twisted complex with one cell S[−2j] for each j∈[a,b] and twisting δ from j to j+1, where δ is the dual of 1, of native degree −1. An empty interval denotes zero. Translation [−2] adds one to both endpoints. All indecomposables in the component are these W_[a,b], each appearing once. If I=[a,b], J=[c,d], a map W_I→W_J is the following matrix, with rows i∈J and columns j∈I.

* For i<j its entry is an arbitrary scalar multiple of x^(j−i).
* On the common diagonal the entries are one common scalar if c≤a≤d≤b and vanish otherwise.
* All entries with i>j vanish.

Composition is matrix multiplication. In particular End(W_I) is kI plus all strictly upper triangular n×n matrices for n=b−a+1, after replacing the homogeneous monomials by their coefficients. Its radical has nilpotence index n. Its residue is k. The length-two interval, the almost split middle at the polynomial rim, consequently has dual-number stable endomorphism algebra. The cone of x has this same endomorphism algebra by the universal-extension theorem; the cone itself has zero positive self-extensions.

For t≥0 put u=max(n−t,0). The positive and scalar self-maps of each interval are

    dim Hom(W_I,W_I[2t])   = n²−u(u+1)/2+1   if u≥1, and n² if u=0,
    dim Hom(W_I,W_I[2t+1]) = binom(max(n−t−1,0),2).

Thus length two is rigid and has four-dimensional self-extensions in every positive even degree. Length three is the first nonrigid vertex. In each fixed even degree at least 2n−2 all n² matrix entries occur.

## Twisted complexes and almost split triangles

Since Γ is formal we may calculate in finite twisted complexes over its ordinary zero-differential graded algebra. The twisting equation holds because δ²=0. A total degree-zero entry from j to i lies in Γ²⁽ʲ⁻ⁱ⁾. All positive-degree entries are powers of x and both xδ and δx are zero. Hence every strictly upper triangular entry is arbitrary and automatically closed. On the common diagonal the differential imposes equality of consecutive scalars, with a missing entry interpreted as zero. These are exactly the maps of equioriented interval representations and give c≤a≤d≤b as displayed. A total degree −1 cochain has only elements of the dual ideal, so multiplying by δ on either side gives zero. This proves the matrix description with no degree-zero boundaries. Restriction to the scalar diagonal is a functor to ordinary interval representations, since a composite can contribute on a diagonal only through the same diagonal index. The endomorphism algebra is local; two different intervals cannot be isomorphic, as their scalar diagonal interval representations are different.

The termwise split interval sequence gives a triangle

    W_[a+1,b+1] → W_[a,b+1] ⊕ W_[a+1,b] → W_[a,b] → W_[a,b][−1].

Indeed the maps are the usual inclusions and projections with one sign, and scalar splittings on the underlying cells exhibit the middle term as the cone. In these splittings its connecting map is a single entry δ at the terminal cell, up to sign, as crossing that cell is the only twisting missing from the splittings. The map cannot vanish: a section of the second map would remain a section on scalar diagonals, and in the ordinary interval category both maps from [a,b] to these two middle summands have zero scalar diagonal. Since each entry of an endomorphism in the radical is divisible by x, composing the connecting map with such an endomorphism gives zero. Serre duality identifies the resulting nonzero functional on the local end algebra with a nonzero functional on its residue k. For every nonretraction f:T→W_[a,b] and arbitrary g:W_[a,b]→T, fg lies in this radical. Naturality of the Serre pairing forces the connecting map to vanish on f, and the dual argument gives the left factorization. Thus the displayed triangle is almost split in the ambient category. Its middle terms enumerate all neighbors, proving the component assertion.

The suspension by 2t sends the target to [a−t,b−t]. In the matrix description this has n²−u(u+1)/2 strictly upper positions, and its diagonal contributes the additional one exactly if u≥1. Serre duality changes degree 2t+1 to degree −2t−2, whose target is the right-translated interval [a+t+1,b+t+1]. It has no diagonal morphism and its strictly upper positions give the binomial coefficient stated above.

## Maps in the infinite radical

Let N be the restriction of the ambient stable infinite radical to this component. Then N(I,J) consists precisely of the strictly upper entries in the matrix display. Every such basis entry factors through an extension [c,d+m]→[c,d] of the target at its right endpoint: give the enlarged target the same matrix entry and project through m successive proper projections. Thus the entry lies in every radical power. Conversely a composite of m radical maps ending in W_J factors as a sum of chains of m almost split components ending in W_J preceded by an arbitrary map from the original source. This follows one factor at a time from the right almost split factorization; composition with any remaining radical map keeps it radical. On scalar diagonals a chain with nonzero composite can only start at an interval [c',d'] with c'≤a≤d'≤b. Moving m steps backwards from [c,d] increases c+d by m, so m≤a+b−c−d. This excludes any nonzero diagonal from the infinite radical.

The n-th internal power Nⁿ(I,J), where intermediate objects lie on the component, is exactly the subspace supported at j−i≥n. Composition lowers the index by at least one per factor. Conversely any single entry with j−i≥n factors through n−1 one-cell intervals at strictly intermediate indices, all steps belonging to N. In particular the restricted infinite radical has arbitrarily high nonzero internal powers along the polynomial rim, even though its restriction to a fixed end algebra is nilpotent.

The analogous self-orthogonal rim has only diagonal entries, as in [morphisms on its component](2026-12-08-011205-morphisms-on-the-component-of-a-self-orthogonal-rim.md). The extra entries here are the nonzero powers of the polynomial generator. The full component calculation above assumes formality of Γ. A general polynomial stable object with dual-number residue has the same first mesh by the degree-two localization theorem; that theorem alone does not identify the rest of its component.
