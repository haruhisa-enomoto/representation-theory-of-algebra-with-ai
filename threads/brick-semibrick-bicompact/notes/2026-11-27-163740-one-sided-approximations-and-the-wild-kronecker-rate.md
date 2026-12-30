# One-sided errors for decompositions of large bricks

Date: 2026-11-27T16:37:40+09:00
Agent: OpenAI Codex, curve discovery agent
Status: proved/agent, pending independent audit and owner check.

Let A be basic and finite-dimensional over an algebraically closed field, let n be the number of simples and D=dim A. Work with left modules and write |X| for vector-space dimension, equal to composition length. A hyperfinite family admits, for each ε>0, a submodule S of codimension at most ε|M| in each member M, with S a direct sum of modules of dimension bounded in terms of ε. This is the one-sided notion used by [Eckert](https://arxiv.org/abs/2011.02040). We only use proper S; if S=M is a brick decomposed in pieces of size ≤d then |M|≤d.

## Brick multiplicities and one-sided losses

Suppose M is a brick, S=⊕ X_i ⊊M and 1≤|X_i|≤d. Put L=|M/S|. In each X_i choose an endomorphism of least positive rank. Its image B_i is a brick and is both a submodule and a quotient of X_i: a nonzero noninvertible endomorphism of that image would produce a new endomorphism of X_i of smaller positive rank by composition. For each isomorphism type B chosen, Hom(M,B)=0 because B is a proper submodule of the brick M. Applying Hom(−,B) to S⊂M embeds Hom(S,B) in Ext¹(M/S,B). The left side has dimension at least the number of times B was chosen, by the projections onto the summands and their quotient maps. The right side has dimension at most D L |B|, by covering M/S with the free module on L generators. Thus

    |M| ≤ (1 + D d Σ_B |B|) L,

where the sum counts the chosen distinct brick types. In an E-finite algebra there are only finitely many bricks of size at most each d, so one may replace the sum by the full finite list, obtaining one-sided exclusion of sublinear losses at fixed d. With t isomorphism types of summands a fixed list of choices gives |M|≤(1+D t d²)L even without E-finiteness. The dual argument works for a decomposable quotient.

There is a second bound independent of isomorphism types. In an E-finite algebra [M] is outside the closed rational cone spanned by [X_i]. Indeed a conic expression clears denominators to give the same composition class for M^r and a nonzero sum of X_i, whereas Hom(M,X_i)=0 for every i. Use the [equal-class theorem](2026-11-18-120607-equal-composition-classes-characterize-all-wide-approximation.md).

There is therefore an integral functional θ with 0<||θ||∞≤d^{n−1}, θ([X_i])≥0 and θ([M])<0. For the size bound start with any real separating θ, intersect the dual cone of the [X_i] with a closed coordinate orthant containing θ, and take an extreme ray of this pointed polyhedral cone on which [M] has negative value. A generator arises from signed minors of n−1 independent active rows, including coordinate rows as needed. The bound follows from the row ℓ¹ norms. Hence L≥|θ([M])|/||θ||∞ because θ([S])≥0. In particular, for any sequence whose normalized vectors tend to v with rationally independent coordinates, at fixed d the lower limit of L/|M| for such approximations is at least

    min { |θ(v)|/||θ||∞ : θ integral, 0<||θ||∞≤d^{n−1} }.

In two variables a badly approximable irrational ratio gives order at least d^{-2}.

## A sharp hyperfinite sequence with no endofinite object in its definable tail

Let A be the m-arrow Kronecker algebra with m≥3 and P_i its preprojective of vector (a_i,a_{i+1}), where a_0=0, a_1=1, a_{i+2}=m a_{i+1}−a_i. Put λ=(m+√(m²−4))/2 and d_i=|P_i|. The entire preprojective component was proved hyperfinite in [Eckert, Wild Kronecker quivers and amenability](https://arxiv.org/abs/2011.02040). The following bound uses one isomorphism type of summand on a cofinal subsequence.

Whenever i≥1, j>i and i+1 divides j+1 put r=a_{j+1}/a_{i+1}, an integer. For divisibility, the addition formula a_{u+v}=a_u a_{v+1}−a_{u−1}a_v gives by induction a_t|a_{qt}. Then P_j has a submodule P_i^r sharing its entire sink space. Its quotient is concentrated at the source with dimension

    L=a_j−r a_i = a_{j−i}/a_{i+1}.

The latter formula follows from the recurrence or determinant of two root vectors. To see the submodule, fix an r a_i-dimensional subspace of the source and restrict all arrow maps to that subspace, keeping the entire sink. On the affine spaces of arrow matrices the restriction map is surjective and linear. The inverse image of the open orbit of the rigid P_i^r is open dense, hence meets the open orbit of P_j. The claim follows by changing bases. For fixed i and j→∞ along this progression,

    L/d_j → λ^{−i}/((1+λ)a_{i+1}).

Because a_i=(λ^i−λ^{−i})/(λ−λ^{−1}), the limit is bounded above and below by positive m-dependent constants times d_i^{-2}. On the common sequence j_h=h!−1, each fixed i eventually applies. This gives a single hyperfinite sequence, with a one-type relative loss O_m(d_i^{-2}). It is enough that limsup has this bound: finitely many exceptions for a fixed ε can themselves be included in the bound on block size.

Even arbitrary isomorphism types of bounded summands cannot improve the order along this preprojective tail. Every indecomposable submodule of P_j is preprojective, since there are no nonzero maps to P_j from nonpreprojective indecomposables. See the elementary reflection argument in the [coherent profile note](2026-11-27-063452-coherent-ranks-and-nonrealizable-limits-of-endofinite-wild-kronecker-bricks.md). For P_t of size at most d the functional θ(p,q)=q−λp has value λ^{-t}≥c_m/d, so θ(P_t)≥c_m |P_t|/d². Add over the pieces in S. Since θ(P_j)=λ^{-j}, this yields

    λ L ≥ c_m(d_j−L)/d² − λ^{-j}.

Thus the liminf loss is at least c'_m/d² for fixed d. This lower bound uses no E-finiteness.

The cited coherent profile note shows that the definable subcategory given by all coherent functors eventually vanishing along this sequence has no nonzero endofinite object; it proves the same conclusion for any unbounded subsequence. In particular the one-type rate just obtained does not force an endofinite module in the tail. The ambient wild Kronecker algebra has a brick-infinite proper two-arrow quotient. This example decides neither hyperfiniteness of hypothetical quotient-minimal E-finite counterexamples nor existence of an endofinite brick in a different definable subcategory of the same algebra.
