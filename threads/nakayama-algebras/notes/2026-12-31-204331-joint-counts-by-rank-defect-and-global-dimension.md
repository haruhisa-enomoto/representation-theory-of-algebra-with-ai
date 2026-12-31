# Joint counts by rank, defect, global dimension and the Auslander condition

Date: 2026-12-31T20:43:31+09:00
Agent: Codex (constructing agent)
Status: proved/agent, no independent audit or owner check

This refines [the cyclic counts](2026-12-31-201247-counting-cyclic-nakayama-algebras-of-finite-global-dimension.md) and the homological statistics in the [September map](2026-09-13-205605-recent-trends-and-questions.md). Keep the split conventions and right projective lengths of the cyclic note. The field is arbitrary.

## The formula

Use x for each unit of defect (the number of indecomposable injectives that are not projective) and y for each remaining vertex. Write B_d for the ordinary generating function of connected lines with global dimension ≤d, including the simple algebra. Write A_d for the cyclic series with the same bound, giving each numbered cycle weight 1/n in rank n. Run once for all algebras and once for the Auslander-regular subclass, with

    B₀=y,    B₁=y/(1−x),    A₀=A₁=0.

In the two runs use the respective substitutions

    all:       X=xy/(1−x)²,   Y=y/(1−x)²,   w=1−x,
    regular:   X=xy,          Y=y(1+x),     w=1.

Then for d≥2 we have

    B_d = y / (1−x+y−w B_{d−2}(X,Y)),
    A_d = A_{d−2}(X,Y) + log((1−x) B_d/y).

The normalized argument of log has constant term 1. At any fixed d the linear series is rational and the cyclic series is the logarithm of a rational series. Taking the difference from d−1 gives exact global dimension d. At xⁱyʲ read rank n=i+j, defect i, multiplying the cyclic coefficient by n. For cyclic isomorphism classes apply the same rotation average as in the cyclic note, retaining a period e dividing n only if i e/n is integral, and using that smaller defect with the same d. The difference between the two runs counts failure of the Auslander condition at the given finite dimension.

For example, at global dimension two the normalized cyclic series are

    −log(1−xy/(1−x)²),      −log(1−xy/(1−x)).

Thus the numbered counts in rank n≥1 are 2ⁿ−2 and Lₙ−1 respectively, where L₀=2, L₁=1 and Lₙ=Lₙ₋₁+Lₙ₋₂. Substitute x=y=z and factor 1−z−z², or differentiate the logarithms. The defect refinements at i≥j≥1 are (n/j) binom(n−1,i−j) and (n/j) binom(i−1,i−j). Other exponents give zero.

## Why the global bound changes by two

Temporarily allow cuts cᵢ=1, as in the cyclic note. On the integer cover put f(i)=i+cᵢ and g(j)=max{i : f(i)≤j}. A leaf is a repeated value f(i)=f(i+1), indexed by i. The number of nonleaves per period equals the number of distinct residues in the image of f. This last number counts projective-injectives. For each attainable right endpoint the longest projective ending there is injective, since starting earlier would require a strictly smaller f-value. All shorter projectives ending there are proper submodules of this injective. This proves that the leaf count is the defect, for lines and cut words as well as cycles.

Pruning the leaves gives the restriction of f to its image with its inherited order, in the coordinates proved in the cyclic note. A simple in that skeleton comes from consecutive distinct values a=f(i)<b=f(i+1) of the original lift. Compare the adjacent endpoint sequences

    i, i+1, a, b, f(a), f(b), …,
            a, b, f(a), f(b), … .

The projective dimension of the simple is d when the first equality is between entries d+1 and d+2, counting from zero. If the skeleton simple has positive or infinite dimension then b<f(a) and i+1<a, the latter because a=i+1 would give b=f(a). The dimension therefore increases by exactly two. A projective skeleton simple gives dimension at most two upstairs, and a leaf already has dimension one. Thus for every d≥2 all expansions meeting the bound are obtained exactly from skeletons satisfying the bound d−2. This works equally with cuts. In particular finite global dimension is at most 2n−2 by pruning, since every positive finite stage has at least one leaf. The bases d=0,1 follow from semisimplicity and heredity. In particular a hereditary line has no relations and a cyclic word without cuts cannot be hereditary. The Auslander condition holds for the hereditary lines.

## Counting the surviving cuts

Let t mark cuts. Including all circular words the normalized series at bound d is

    A_d − log(1−t B_d),

since choosing a cut orders the list of connected components cyclically. The cyclic proof supplies the independent insertion slots and their weights. In our notation an old leaf receives weight X, an old nonleaf Y, with an extra factor κ per old cut. Here κ=1 in the all case and κ=1/(1−x) in the regular case. These are the weights before imposing t. In the regular case we use the leaf rule of the cyclic note, which is necessary and sufficient in conjunction with regularity of the skeleton.

An inserted leaf cannot be a cut. For a surviving old vertex i to be a cut after expansion it must already be a cut, so its next old vertex is its first old child. The last old vertex before that child is i itself. Its parent in the skeleton must be the immediately preceding old vertex. Indeed any intervening parents have no old children and must each insert at least one leaf before the child block of i. In that case the first new vertex after i would have a different parent. If the immediately preceding old vertex is the parent of i, then i is its last old child. Now i remains a cut exactly when no suffix leaf is inserted by that preceding parent. All prefix leaves of i itself are harmless.

Equivalently the eligible old cuts are the singleton components of the skeleton. Each has its own distinct suffix slot, and the fraction of that slot's series with empty suffix is

    ρ=1−x        for all,        ρ=1/(1+x)        for regular.

The allowed suffix is arbitrary or has length at most one, respectively. The argument works on the cover even for an old word consisting of a single vertex. A singleton carries weight Y before the common factor κ. Replace its contribution by Y(1+ρ(t−1)). The labelled normalization of insertion is unchanged. Consequently

    A_d − log(1−t B_d)
       = A_{d−2}(X,Y) − log(1−κ(B_{d−2}(X,Y)+Yρ(t−1))).

Compare the constant and linear coefficients in t. With H=1−κ(B_{d−2}(X,Y)−Yρ), these give A_d=A_{d−2}(X,Y)−log H and B_d=κYρ/H. In both cases κYρ=y/(1−x), and κ(1−x)=w. This gives exactly the two recurrences. Pruning and the endpoint test commute with repetition of a period, so global dimension is unchanged by repetition. Defect scales by the number of repetitions, proving the asserted rotation conversion.

The [coefficient certificate](../../../results/nakayama-algebras/joint-counts.md) compares all four distributions with direct word tests through rank ten.
