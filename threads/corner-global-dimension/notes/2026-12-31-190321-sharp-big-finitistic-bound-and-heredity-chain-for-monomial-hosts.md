# Ambient simple count, splitting and quasi-hereditary monomial hosts

Date: 2026-12-31T19:03:21+09:00
Agent: Codex (constructing agent)
Status: proved/agent, no independent audit or owner check

## A sharp bound even for arbitrary modules (CGD-025)

For R=eBe with gl.dim B≤2, put t=n(B)−n(R). Then

    findim R ≤ Findim R ≤ t+2.

This holds on both sides over any field. For a module M of finite projective dimension d≥3, its syzygies supply modules of each projective dimension j+2 for 1≤j≤d−2. Take an arbitrary projective presentation of such a module and lift the map through Add(eB)≃Proj R. The lifted kernel is B-projective and restricts to the kernel over R, which has projective dimension exactly j. Every B-projective is a direct sum of finite indecomposable projectives, even for an infinite presentation, since B is Artinian. The dimension of a direct sum is the supremum of the projective dimensions of its summands, so some indecomposable B-projective U has pd_R Ue=j. Thus d−2 distinct types outside add(eB) are necessary. This argument counts the projective types before restriction.

For each t≥0 take the linearly oriented path with t+2 arrows modulo all paths of length two. The simple at the source has projective dimension t+2 by successive shifts along the path, and this is the global dimension. There are t internal arrows with pairwise different initial and terminal vertices. [The radical-square-zero construction](2026-12-05-005133-minimum-hosts-for-radical-square-zero-algebras.md) gives precisely t extra simples. Hence all the inequalities can be equalities, including for t=0.

In contrast the number of indecomposable types in add(Be) is unbounded already at n(B)=3 and n(R)=2. Take R the two-arrow Kronecker path algebra. For every positive r let M be the sum of modules of dimensions (i,i+1) for 1≤i≤r with arrows the inclusions in the first and last i coordinates. They are indecomposable over every field. In an endomorphism the two formulas for the middle i−1 columns at the sink force the top matrix to be constant on diagonals, with vanishing off-diagonals from the first and last rows. The sink matrix is then the same scalar. Take the one-point source extension B with new projective radical M. Old simples retain their projective resolutions, and the new simple has projective dimension at most two since R is hereditary. Its indecomposable projective restricts to M. Even the number of nonprojective types is unbounded after discarding the possible old projectives.

## The monomial host has a heredity chain (CGD-005)

Use the [append and delete construction](../../self-orthogonal-pathologies/notes/2026-12-04-162956-all-monomial-algebras-are-corners-in-global-dimension-two.md) for a finite-dimensional split monomial algebra R. Its host B is quasi-hereditary, and is acyclic if R is acyclic. In particular both restricted minima agree with the ordinary minimum for these monomial algebras whenever defined. At levels zero and one one can use R itself, since hereditary split monomial algebras are acyclic path algebras.

Indeed the normal basis consists of appends followed by deletes. The path visits a unique longest word, called its peak. Remove words in decreasing length, in any order among ties. The ideal of the already removed idempotents is spanned exactly by the normal paths with removed peaks. To see this, any product passing through a removed vertex has, after a nonzero reduction, a peak containing that word as a contiguous subword. At a delete-append interchange the intermediate shorter word is replaced by a longer one containing it, with both endpoints unchanged. Thus either the old removed word remains, or a strictly longer one occurs. Conversely a normal path with removed peak factors there.

In the current quotient take a next vertex p with idempotent f. Every surviving path ending at p consists of pure appends, and every surviving one starting there consists of pure deletes. In particular fBf=kf in the quotient, and multiplication Bf⊗ₖfB→BfB gives precisely the normal basis with peak p, bijectively. Here B denotes the current quotient. This ideal is idempotent and projective on both sides and f annihilates the radical between two copies of itself. These are the heredity conditions at each step.

Finally, on an acyclic quiver choose a strictly increasing numbering along arrows. The sum of the numbers at the initial and terminal vertices of a word strictly increases along each append and each delete. The host quiver is then acyclic.
