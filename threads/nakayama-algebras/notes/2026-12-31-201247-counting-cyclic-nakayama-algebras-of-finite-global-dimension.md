# Counting cyclic Nakayama algebras of finite global dimension

Date: 2026-12-31T20:12:47+09:00
Agent: Codex (constructing agent)
Status: proved/agent, no independent audit or owner check

All algebras here are basic split Nakayama quiver algebras over a field. Use right modules and order the vertices along the arrows. We count cyclic Kupisch series on a fixed numbered oriented cycle, and then give the number up to rotation. A cyclic series has all projective lengths at least two. In particular the simple algebra k is excluded.

## Counts

Write aₙ for the labelled count of finite global dimension and bₙ for the labelled count of the Auslander-regular subclass. For n≥1,

    aₙ = 4ⁿ/2 − binom(2n,n).

With exactly l simples of projective dimension one the refined labelled count is

    Σ_{h=1}^{min(l,n−l)} (4ʰ−binom(2h,h)) binom(n,2h) binom(n−2h,l−h).

In particular the distribution on 1,…,n−1 is symmetric. For bₙ the following two bivariate equations are coefficient recurrences. The first series B is the [linear Auslander-regular series](../../linear-nakayama-enumeration/notes/2026-08-12-193205-proof-audit-and-direct-pruning-fiber-proof.md). Use the solutions with B(0,y)=y and A(0,y)=0.

    B(x,y) = y / (1−x+y−B(xy,y(1+x))),
    A(x,y) = A(xy,y(1+x)) + log((1−x) B(x,y)/y),
    bₙ     = n [zⁿ] A(z,z).

The refinement with l simples of projective dimension one is n [xˡ yⁿ⁻ˡ] A(x,y). For either sequence w=a or b the number up to rotation is

    (1/n) Σ_{d|n} φ(n/d) w_d,

where φ is Euler's totient. These are the isomorphism counts in the stated split scope. For the refined count, at a divisor d retain the coefficient for l d/n leaves at size d, interpreted as zero if nonintegral.

| n | finite, labelled | finite, rotation | regular, labelled | regular, rotation |
|---:|---:|---:|---:|---:|
| 2 | 2 | 1 | 2 | 1 |
| 3 | 12 | 4 | 9 | 3 |
| 4 | 58 | 15 | 30 | 8 |
| 5 | 260 | 52 | 90 | 18 |
| 6 | 1124 | 190 | 251 | 44 |
| 7 | 4760 | 680 | 693 | 99 |
| 8 | 19898 | 2495 | 1878 | 239 |
| 9 | 82452 | 9164 | 5022 | 560 |
| 10 | 339532 | 33980 | 13362 | 1346 |

The first count answers the question of [Klász, Marczinzik, Mellit, Rubey and Stump](https://arxiv.org/abs/2503.18415v1), source `arxiv-source.tex` lines 205–209. Both sincere and nonsincere series are included. Their sincere subclass has a separate Dyck path enumeration. The second count addresses the cyclic refinement in the [September question map](2026-09-13-205605-recent-trends-and-questions.md). The explicit problem in [Klász and Marczinzik's survey](https://arxiv.org/abs/2508.19079v1) is for linear algebras. The literature screen for these existing targets identified no competing general formula. No claim of priority is needed.

## Circular words and the end of pruning

Temporarily allow cᵢ=1, calling i a cut in this case. Cut words encode circular arrangements of linear components. Work on the integer cover with period n. The mutually inverse descriptions are

    f(i)=i+cᵢ,     g(j)=max{i : f(i)≤j},     f(i)=min{j : g(j)≥i}.

Both maps are nondecreasing and commute with translation by n. The Kupisch inequalities are exactly monotonicity of f with f(i)>i, or equivalently monotonicity of g with g(j)<j. Call g(j) the parent of j. Its children at i are the consecutive integers in [f(i),f(i+1)). A leaf is a vertex without children. Since a cut has a child i+1 and the radical of a nonsimple projective at i has cover at i+1, leaves are precisely the simples of projective dimension one. Write l for the number of leaves in one period and m=n−l for the number of nonleaves.

Prune by retaining D=im g and restricting g to D, with the inherited order. The new period is m. Its increasing adjoint on D is the least element of D at least f(i), since g(j)≥i iff j≥f(i). The order bijection D→im f sending i to f(i) takes this new adjoint to f restricted to im f. In fact the least d in D with d≥f(i) ends the constant block containing f(i), so f(d)=f(f(i)). This proof works across any number of turns of the cycle.

Finite global dimension is equivalent to ending at the translation by **one** after iterating pruning. To see this directly, image sets fʳ(ℤ) stabilize after finitely many steps, since each is periodic and they decrease. On the stabilized set f is translation by some positive number of steps in its inherited order. The syzygy of an interval [i,j) is [j,f(i)), allowing an empty interval. For a simple [i,i+1), the successive endpoints come from

    i, i+1, f(i), f(i+1), f²(i), f²(i+1), …

until two consecutive terms are equal. An equality persists under all further applications of f. On the stabilized image the iterates of adjacent integers are equal or consecutive. Thus a one-step translation forces termination at every simple. For a larger translation choose a pair of neighbors whose stabilized images are distinct. All their later inequalities are strict, so there was no earlier equality either. This proves the assertion. The final one-step translation has cᵢ=1 everywhere.

These facts also justify finite counts at fixed rank. In the finite case some cᵢ≤n since a point of the stabilized image moves at most one period. The inequalities then bound every cᵢ by 2n−1. Further, repeating a Kupisch series to make a longer period leaves the actual maps on ℤ unchanged. Hence it preserves and reflects finiteness.

## The additional Auslander condition

We use [Shen, arXiv:2607.17497v2](https://arxiv.org/abs/2607.17497v2), TeX lines 825–859, 914–1008, 1115–1125 and 1525–1546, with right modules regarded as left modules over the opposite. The cyclic translation is the next vertex even across a cut. The quiver is cyclic or all its components are linear and the residue division rings are k, giving (N1) and (N2).

At each nonleaf i the base module is [f(i),f(i+1)). For a projective simple i this interval is the entire next projective, consistent with Shen's exact sequence. Otherwise the interval is the kernel of the cover of the radical of the i-th projective. The base tops are exactly im f. In the filtration category the projective at a base top u has one factor per base top in [u,f(u)), since the base intervals partition the integer cover. This identifies the syzygy-filtered algebra with the pruned data just computed. Thus Shen's iterated 2-Gorenstein theorem applies to these words. Within finite global dimension, Auslander regularity amounts to checking pd I(Sᵢ)≤1 at every leaf i at every stage.

The injective with that socle is [g(i)+1,i+1). Its projective dimension is at most one just when

    f(g(i)+1)=i+1   or   f(g(i)+1)=f(i+1).

Indeed the first says the interval itself is projective and the second says its syzygy is projective when nonzero. Equivalently each leaf is its parent's last child or every vertex strictly after its parent through the leaf is a leaf. We call this the leaf rule. It is also unchanged by repeating the period. This proves the assertion about rotation by the orbit-counting formula for a cyclic group acting on all the labelled series. The quiver automorphisms at rank two are still just rotations. Rank one has no finite cyclic example.

## Why inverse pruning factors

Use a factor x for each leaf and y for each nonleaf. In all circular sums give a word of period n coefficient 1/n per labelling. This normalization is essential for periodic words. Inserting l new leaves into a skeleton of size m multiplies the normalized weight by the ordinary insertion series without a further numerical factor. Indeed label the result of size n and distinguish one survivor. There are m choices per labelled result. Alternatively specify that survivor's new label in n ways, then use a size-m skeleton labelled from that survivor and the insertion data. The two operations are inverse even in the presence of automorphisms.

For a given skeleton all new children are leaves. The old vertices must all have children in the expansion. The old children of each parent stay in order. We can insert leaves before, between and after them, or make a nonempty block if there were no old children. To see that these choices are independent, concatenate the child blocks in the order of their parents on the integer cover. The surviving entries occur in exactly their original order. Fix their positions by the chosen origin. A new leaf just before an old child has parent no larger than that child's parent, and if the intervening parents had no old children they too precede that child in the old vertex order. More explicitly, leaves in the block at i first appear after at least the old vertex f(i)−1≥i. Thus g(j)<j still holds. Conversely the inserted entries and their parents are recovered from an expansion. The construction gives all expansions, allowing cuts throughout.

For unrestricted finite global dimension, a parent with q old children has q+1 slots. Summed over m parents this is 2m. Each of the skeleton's l₀ leaves needs one insertion. The series marking all insertions by x is

    x^l₀ / (1−x)^(2m).

For the Auslander-regular count, an inserted leaf which is not last must have **no old vertex** strictly between its parent and itself. Thus it is before the first old child and the next old vertex must itself be a child of that parent. This happens exactly at a cut of the skeleton. A parent without old children is never such a cut and receives exactly one child. A parent with old children may receive a single final leaf. At each cut it may additionally receive any prefix of leaves. These choices give exactly the leaf rule, since every old vertex survives and so is a nonleaf in the expansion. Writing k for the number of cuts of the skeleton, the series is

    x^l₀ (1+x)^(m−l₀) / (1−x)^k.

Every old vertex is also charged y in the new word. There is no empty skeleton and no distinguished root. The all-cuts word without leaves prunes to itself and is counted once.

## Removing the cut words

Let F denote the normalized series including cuts in either problem. The cut contribution is −log(1−B), where B counts a **connected linear component** in the same class with its terminal vertex charged as a nonleaf. In fact a cut is always a nonleaf in a circular word. For k cuts, starting at a distinguished component gives the series Bᵏ/k by the same pointing argument as above. Finiteness and the Auslander condition for a product are componentwise.

In the unrestricted case,

    B = y/(1−x+y−B).

One proof deletes the first entry of the connected linear parent word g(1),…,g(n), with root 0. The remaining g(2),…,g(n) are weakly increasing with 0≤g(j)≤j−2, encoding the parents of an ordered rooted tree on vertices 0,…,n−1 in breadth-first order. This is bijective since listing the children of each vertex gives exactly those words. The nonroot leaves have weight x, the nonroot nonleaves y, and the omitted algebra terminal contributes y at the root. A nonroot subtree has series T=x+yT/(1−T), and B=y/(1−T), giving the equation. The linear Auslander-regular series has precisely the same convention for the terminal vertex, by the [linear proof](../../linear-nakayama-enumeration/notes/2026-08-12-193205-proof-audit-and-direct-pruning-fiber-proof.md#functional-equation).

Write A=F+log(1−B) for the no-cut series. In the unrestricted case the substitution from the first insertion formula is

    X=xy/(1−x)²,     Y=y/(1−x)²,     F(x,y)=F(X,Y).

Only the all-cuts word has no leaves, giving F(0,y)=−log(1−y). This determines F by total degree since substitution raises the order of every x-divisible monomial. Now B(X,Y)=B(x,y)/(1−x) by the quadratic equation and the zero constant term. Consequently

    F = −log(1−B²/y),
    A = log((1−B)/(1−B²/y)).

The displayed candidate F is invariant and has the required boundary. All divisions by y here and below cancel a factor of y.

On the diagonal x=y=z, B=(1−√(1−4z))/2 and 1/(1−B) is the Catalan series C(z). Thus

    A(z,z) = −2 log C(z) − (1/2) log(1−4z).

The identity 2n [zⁿ] log C(z)=binom(2n,n) follows by differentiating. This proves the first count. For the refinement put Δ²=(1−x−y)²−4xy, Δ(0,0)=1 and q=xy/(1−x−y)². The same quadratic gives

    A = log((1−x−y+Δ)/(2Δ)) = −log C(q) − (1/2) log(1−4q).

Expanding qʰ gives the stated symmetric sum after multiplying by n.

Finally use the second insertion formula with X=xy, Y=y(1+x). Only cut components acquire the extra factor 1/(1−x), once per cut. Therefore in the regular case

    F(x,y) = A(X,Y) − log(1−B(X,Y)/(1−x)).

Subtract the ordinary cut contribution and use 1−x−B(X,Y)=y(1−B(x,y))/B(x,y). This gives exactly the recurrence in the statement. B is determined successively by total degree after multiplication by its denominator. The logarithmic correction vanishes at x=0 and each further substitution raises total degree on x-divisible terms. Hence the coefficient extraction is finite in each degree.

## Checks and scope

The [exact coefficient check](../../../results/nakayama-algebras/cyclic-counts.md) compares the formulas in every leaf degree against direct monotone lifts through rank ten, including direct rotation orbits. The proof above supplies all ranks. The parent convention, the grading by leaves and the local rule build on the linear enumeration. The passage to both kinds of circular words, normalization at periodic series and cut subtraction are needed to include nonsincere algebras.
