# A forbidden configuration for every higher shod pair

Date: 2026-12-31T20:23:56+09:00
Agent: Codex (constructing agent)
Status: proved/agent, no independent audit or owner check

This answers the classification problem in Klász–Marczinzik–Marquardt, [arXiv:2403.11359v1](https://arxiv.org/abs/2403.11359v1), `source/main.tex` lines 648–661. The same criterion works for every split linear Nakayama algebra over any field. At the end we show that the particular Krattenthaler bijection of that paper cannot give an ordinary permutation-pattern avoidance classification for **any** positive pair beyond (1,1).

Let n,m≥0. An algebra is (n,m)-shod when every indecomposable finite right module has projective dimension ≤n or injective dimension ≤m. Strong means in addition global dimension ≤n+m. We give a criterion on the vertices of the line alone, with two integer decorations independent of n,m. The source uses the area sequence of the Dyck path as the projective lengths (lines 326–342).

## Two rooted trees

Number the vertices 1,…,N in arrow order and let cᵢ be their projective lengths. Define

    F(i)=i+cᵢ,        F(N+1)=N+1,
    G(j)=max({0} ∪ {i≤N : F(i)≤j})         (1≤j≤N).

These are weakly increasing. The edges i→F(i) go to the root N+1, the edges j→G(j) to the root 0. Define Lₐ as the vertices 1,…,N having a descendant at distance a in the first tree, and Rₐ in the second tree. Thus L₀=R₀ is the entire line. Equivalently mark a vertex if its height above its deepest descendant is at least a. These heights use only the Kupisch series and ordinary tree pruning.

Put r=⌈n/2⌉, s=⌊n/2⌋, u=⌈m/2⌉, v=⌊m/2⌋.

**Classification.** The algebra is (n,m)-shod exactly when the following configuration is absent. Select vertices l,p,q,w with

    l ∈ Lᵥ,     p ∈ Rᵣ,     q ∈ Lᵤ,     w ∈ Rₛ,
    l < a=min(p,q) ≤ b=max(p,q) < w,
    b < F(l),       w < F(a).                                  (1)

The two inside marks may be on the same vertex. Geometrically the intervals from l through b and from a through w must both be nonzero paths. For the **strong** class also forbid

    i ∈ R_{⌈(n+m)/2⌉},       j ∈ R_{⌊(n+m)/2⌋},        i<j<F(i).   (2)

Any occurrence of (1) exhibits a violating module with top a and socle b. Any occurrence of (2) exhibits a simple at i with projective dimension greater than n+m.

For any pair, recognition takes linear time and linear space in N using integer comparisons and additions. Compute both trees by monotone scanning and the heights by decreasing or increasing vertex order. Store nearest previous and next marked positions in each of the four sets. For each candidate a and each assignment of its mark, take the last available l<a, the first opposite inside mark b≥a and then the first w>b. If any choice works these choices do, since F is nondecreasing. Test (2) by another next-position scan. This avoids enumerating the quadratically many indecomposable intervals.

## Proof

Write H(j)=min{i:F(i)≥j} for 1≤j≤N+1. In particular H(1)=1. Adjunction gives

    Hʰ(j)≤i   iff   j≤Fʰ(i).

Consequently Hʰ(i)<Hʰ(i+1) exactly for i in Lₕ. Indeed this inequality means some value of Fʰ is exactly i. Likewise Fʰ(i)<Fʰ(i+1) exactly for i in Rₕ. For the latter use F(a)≤b iff a≤G(b) for b≤N, with G(0)=0 to allow iteration.

Use half-open intervals [i,j) with i<j≤F(i). The projective cover starts at i and ends just before F(i), while the injective envelope starts at H(j) and ends just before j. The syzygy and cosyzygy are respectively [j,F(i)) and [H(j),i), with an empty interval denoting zero. The endpoint lists are therefore

    i, j, F(i), F(j), F²(i), F²(j), …
    j, i, H(j), H(i), H²(j), H²(i), …

until the first equality. Every equality persists on applying the same function again. Thus pd>n and id>m together mean precisely

    Fʳ(i)<Fʳ(j),     Fˢ(j)<Fˢ(F(i)),
    Hᵘ(i)<Hᵘ(j),     Hᵛ(H(j))<Hᵛ(i).

In each pair the displayed inequalities are the last required adjacent comparison of each parity. Reading the strict jumps, they ask for p in Rᵣ and q in Lᵤ in [i,j), w in Rₛ in [j,F(i)), and l in Lᵥ in [H(j),i). Then l<i≤a≤b<j≤w, F(l)≥j and F(a)≥F(i)>w. This proves necessity of (1) for failure. Conversely if (1) occurs put i=a and j=b+1. All four jumps are present, giving the claimed module. Projective dimensions of simples determine global dimension, by the composition series argument. Applying the projective pair to [i,i+1) gives exactly (2).

## Why ordinary permutation patterns cannot do the same job

Use the source's bijection (lines 435–458), where a permutation avoiding 132 on N−1 letters gives the length series of a connected algebra with N simples. If p(h) is the first position whose value is at most h, then

    F(h)=N+2−p(h)       for 1≤h≤N−1,       F(N)=N+1.

In fact when the current left-to-right minimum is mᵢ in position pᵢ, the successive down steps take columns h=mᵢ,…,mᵢ₋₁−1, with m₀=N. The cumulative up count then equals N−pᵢ. The height before the h-th down step is 1+(N−pᵢ)−(h−1), which gives the formula. Thus (1) and (2) can also be read from the successive minimum positions of a permutation.

Take n,m≥1 with max(n,m)≥2. Use length D=n+m+3 for the ordinary class, D=n+m+2 for the strong class. In the decreasing permutation of length D interchange the adjacent values k+1,k into the order k,k+1. Set k=2 if m≥2, and k=D−2 otherwise. This permutation avoids 132, since its only increasing pair is consecutive and has no earlier smaller element. The formula gives N=D+1 and lengths

    cᵢ=2 for i<N except cₖ=3,     c_N=1.

Indeed only p(k) moves earlier, by one place. Among nonsimple indecomposables only the length-two quotient of the k-th projective can be nonprojective, and this quotient is injective. The simple dimensions are

    pd Sᵢ = k−i+1   (i≤k),       N−i    (i≥k+1),
    id Sᵢ = i−1     (i≤k+1),     i−k−1  (i≥k+2).

For pd the radical is the next simple except at k where it is projective, and the last simple is projective. Dually at k+2 the first cosyzygy is the indicated injective quotient. In particular global dimension is max(k,D−k)=D−2.

If k=2 the first k+1 simples have id≤m. For all others pd+id=D−k≤n+m+1. If k=D−2 the simples starting at k+1 have pd≤n and for all earlier ones pd+id=k≤n+m+1. Thus the permutation qualifies in the relevant class, including the strong global bound when required.

Deleting either member of the increasing pair and standardizing gives a decreasing permutation of length D−1. Its algebra has D simples with projective lengths 2 except at the terminal vertex. The dimensions are pd Sᵢ=D−i and id Sᵢ=i−1. For the ordinary test i=m+2 violates both inequalities, and for the strong test global dimension D−1 exceeds n+m. Neither class is therefore closed under classical patterns, even inside the 132-avoiders. This excludes every ordinary forbidden-pattern list, finite or infinite, under this particular bijection. The positive exceptional pair (1,1) is the one covered by the authors' classical avoidance theorems.

## Canonical consequence

Both higher shod classifications hold for all pairs. The marked-vertex test gives a uniform Dyck-path rule and a linear-time decision. The negative statement concerns only classical permutation containment under the specified bijection.
