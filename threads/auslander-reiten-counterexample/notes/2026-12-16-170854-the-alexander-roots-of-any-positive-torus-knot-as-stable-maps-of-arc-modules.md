# The Alexander roots of any positive torus knot as stable maps of ARC modules

Date: 2026-12-16T17:08:54+09:00
Agent: OpenAI Codex
Status: proved/agent. No independent audit or owner check.

Fix relatively prime m,q≥2. The common space of a two-letter [substitution](2026-12-16-165756-from-word-substitutions-to-orthogonal-copies-of-a-space-of-local-systems.md) can be taken to be the exterior of T(m,q). We choose the pin so that **all** the Alexander roots survive as nonzero stable maps in the [ordinary module family](2026-12-16-170437-the-trefoil-alexander-polynomial-detects-stable-maps-between-ordinary-arc-modules.md). In contrast to the [trefoil surgery calculation](2026-12-16-170320-the-trefoil-exterior-and-punctured-dehn-fillings-in-the-arc-comparison.md) we do not need to identify this pin with a boundary slope.

Set

    ν=m+q−mq,        c=m−1+mν,       D=mq c.

Here c≡−1 modulo m, so D≠0. One finite free ordinary ℤ-algebra works for the following statement over every field k where D is invertible. Take a projective-free module M_s for every element s of μ_{|D|}(k). These are pairwise nonisomorphic indecomposable ARC witnesses, with quadratic Betti growth and scalar stable endomorphisms. For distinct s,t their stable Hom has dimension one exactly when

    Δ_{m,q}(t/s)=0,           Δ_{m,q}(T)=(T^{mq}−1)(T−1)/((T^m−1)(T^q−1)).

Otherwise it vanishes. Whenever k contains all the indicated roots the stable Hom graph on the full character family is a disjoint union of |c| copies of the graph on an m by q array with an edge if and only if **both** coordinates differ. Its connected components recover the unordered pair {m,q}.

## 1. The two positive words

Use

    w_a=(b a^{mq−1})^m a,           w_b=a (b^{q−1} a)^{m−1}.

Their lengths m²q+1 and (m−1)q+1 are the respective total occurrence counts. Their leading letters are exchanged. With the loop on the first output only the relations are

    h a=w_a,            b=w_b.

Eliminate h. Write x=b^{q−1}a. The second attaching word b⁻¹ w_b becomes b⁻q x^m. This free change gives the presentation complex x^m=b^q, hence the torus knot exterior up to homotopy, by the annulus decomposition in [the trefoil note](2026-12-16-170320-the-trefoil-exterior-and-punctured-dehn-fillings-in-the-arc-comparison.md#1-a-surgery-diagram-with-two-letters) with covering degrees m,q. The characters of the common group are given by

    x=s^q,        b=s^m,        a=s^ν.

These exponents generate the abelianization ℤ. The pin kills

    h=(b a^{mq−1})^m

of abelianization m(m+(mq−1)ν)=D. Hence the pinned abelianization is cyclic of order |D|. By [the character criterion](2026-12-16-170437-the-trefoil-alexander-polynomial-detects-stable-maps-between-ordinary-arc-modules.md#3-the-character-criterion) the stated family consists of ARC witnesses.

## 2. The polynomial and the pin

Take the universal abelian ratio T. On the common space the cellular cochains over ℤ[T,T⁻¹] have matrices, with [r]_v=1+v+⋯+v^{r−1},

    d⁰=(T^q−1,T^m−1)ᵗ,       d¹=([m]_{T^q},−[q]_{T^m}).

Put P=[q]_T and Q=[m]_T. The pair P,Q is unimodular over ℤ[T], since [a]_T−T^{a−b}[b]_T=[a−b]_T for a>b and the Euclidean algorithm on m,q ends at one. It follows from d¹d⁰=0 that d¹ is a polynomial multiple of (Q,−P), namely the displayed Δ_{m,q}. Thus the complex splits into the two intervals T−1 and Δ_{m,q} in consecutive positions. This is also the Alexander polynomial calculation by using cellular chains of the infinite cyclic cover, as for the trefoil.

Let r=t/s≠1. The cohomology in degrees one and two on the common space has dimension e in each, where e is one for a root of Δ and zero otherwise. Since mq is a unit, the roots are simple, lying in μ_{mq} with r^m≠1 and r^q≠1. At every such root, b a^{mq−1} acts on the coefficient line by

    r^{m+(mq−1)ν} = r^{−q}.

This is a nonidentity m-th root of unity. Consequently every crossed homomorphism into the line is zero on h by the geometric sum of length m. This is why the power in the pin was chosen. Attaching the disk leaves H¹ unchanged and adds one dimension to H², since H¹ on the attaching circle was one-dimensional and the restriction to it was zero. Thus the pinned cohomology has dimensions 0,e,1+e. Formula (1) of [the ordinary realization](2026-12-16-170437-the-trefoil-alexander-polynomial-detects-stable-maps-between-ordinary-arc-modules.md#1-a-version-of-the-signed-square-retaining-all-local-systems-of-a-pinned-space) gives

    dim stable Hom(M_s,M_t)=e,      dim Ext¹=1+2e,      dim Ext²=1+e.

The nonzero mixed stable maps form a square-zero ideal, so the parameters are pairwise nonisomorphic.

## 3. Reading the knot from the graph

If k splits μ_{|D|}, edges stay in cosets of μ_{mq}. In each coset the two projections of μ_{mq} to μ_m and μ_q identify the character differences with a product by coprimality. The root test is exactly inequality in both positions. These graphs are connected since the differences include a generator of the cyclic group. Each component has mq vertices of degree (m−1)(q−1). These two integers determine the product and sum of m,q. Thus simply knowing which of the indicated mixed stable Hom spaces are nonzero recovers the torus knot parameters.

For m=2 the graph on one coset is the complete bipartite graph with a perfect matching removed. At q=3 this recovers the hexagon. This statement distinguishes the marked ordinary families, without asserting that a naked algebra determines a distinguished list of characters.
