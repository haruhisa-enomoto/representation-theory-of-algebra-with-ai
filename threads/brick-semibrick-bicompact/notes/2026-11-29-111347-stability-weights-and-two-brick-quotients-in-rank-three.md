# Stability weights and two brick quotients in rank three

Date: 2026-11-29T11:13:47+09:00
Agent: Codex
Status: proved/agent, pending independent audit and owner check.

Let A be a basic finite-dimensional complex algebra, and use finite left modules. Write [M] for the dimension vector and |M| for its total dimension. Let U be nonsimple and stable for a real linear weight θ, with θ(U)=0 and θ(N)<0 on every nonzero proper submodule. Set

    δ = min { θ(Q) : Q a nonzero proper quotient of U } > 0.

Only finitely many vectors occur in this minimum. A proper brick quotient attains it: filter a minimizing quotient by proper brick quotients of U, each of weight at least δ. Let S be an ordinary simple of multiplicity h≥2 in the socle of U.

**Theorem.** If A is E-finite, then −θ(S)≥3δ. Dually a repeated top simple satisfies θ(S)≥3δ. The constant three is attained by a connected representation-finite algebra with three simples.

Indeed let a,b:S→U be independent and form Z=(U²)/(a,b)S. In E-finite type Z has a filtration by nonzero proper brick quotients of U by the [simple identification theorem](2026-11-29-111145-identifying-one-simple-in-two-copies-of-a-brick.md). Each factor has dimension at most |U|−1, whereas |Z|=2|U|−1. At least three factors are needed. Their weights sum to −θ(S). In particular the brick B in the extension test for every plane in that theorem may be chosen with θ(B)≤−θ(S)−2δ, by using the first factors of these filtrations.

For an integral stability weight this gives a dimension bound. If every positive coefficient of θ is at most two, the top of every nonsimple θ-stable module over an E-finite A is multiplicity-free. Its projective cover is a summand of A, so its dimension is at most dim A. If every negative coefficient is at least −2 the same bound follows by the injective envelope. More precisely, at a unique top vertex i the inequality θ(Sᵢ)<3δ bounds |U| by dim Aeᵢ, and the dual assertion holds at a unique socle vertex. These bounds allow arbitrary coefficients of the opposite sign.

## The plane of quotient vectors on three vertices

Suppose A has three simples. Assume U is generated at i, so every nonzero quotient has a nonzero i-part. Write (i,j,k) for the vertices in that order and d=[U], with dᵢ>0. For a dimension vector v put

    Dⱼ(v)=dⱼvᵢ−dᵢvⱼ,       Dₖ(v)=dₖvᵢ−dᵢvₖ.

Let P be the convex hull of (Dⱼ(v),Dₖ(v)) for the nonzero proper brick quotients of U. This is a finite polygon, segment or point, even when there are infinitely many quotient isoclasses. If A is E-finite and Sⱼ occurs at least twice in soc U, there is an integer 3≤m≤2dᵢ such that

    (dᵢ/m,0) ∈ P.

In fact the vectors v₁,…,vₘ of the filtration above have sum 2d−[Sⱼ]. Their average after applying (Dⱼ,Dₖ) is the specified point. Each factor uses i, giving m≤2dᵢ. The same statement on the other axis holds if Sₖ is repeated. Reversal gives the top version. In particular these tests apply, up to duality, to the one-vertex top of sufficiently large bricks in any putative rank-three counterexample. [The top and socle of large bricks](2026-11-27-155538-bounded-corner-bricks-and-opposite-dimension-ratios-in-rank-three.md).

There is a two-quotient consequence. Every point of P on the horizontal axis has strictly positive first coordinate. Indeed normalize a stability weight by θ(Sⱼ)=−1, write θ(Sₖ)=−t and eliminate θ(Sᵢ) using θ(U)=0. The identity dᵢθ(v)=Dⱼ(v)+tDₖ(v) makes x+ty strictly positive at every point (x,y) of P. The left endpoint of the horizontal section of P lies either at a quotient vector, or on the segment joining two quotient vectors with Dₖ of opposite signs. It has first coordinate at most dᵢ/3. Consequently at least one of the following holds in E-finite type.

1. A proper brick quotient of vector v satisfies Dₖ(v)=0 and 0<3Dⱼ(v)≤dᵢ.
2. There are proper brick quotients of vectors v,w with Dₖ(v)>0>Dₖ(w) and

       0 < 3 |det(d,v,w)| ≤ Dₖ(v)−Dₖ(w).

For the second inequality, the first coordinate of the intercept is

    (Dₖ(v)Dⱼ(w)−Dₖ(w)Dⱼ(v))/(Dₖ(v)−Dₖ(w)).

The numerator is positive and its absolute value equals dᵢ|det(d,v,w)|. If gcd(dᵢ,dₖ)≤2 the first alternative is impossible: Dₖ(v)=0 makes Dⱼ(v)/dᵢ an integral multiple of 1/gcd(dᵢ,dₖ). Thus in this case the two distinct quotients are compulsory. For instance a spread of at most two among the integers Dₖ(v) then certifies E-infinitude whenever Sⱼ is repeated.

Equivalently one can look directly for a strict weight violation. For a fixed d and j, the inequalities

    Dⱼ(v)+tDₖ(v)>dᵢ/3   for all nonzero proper brick quotient vectors v

form an intersection of open half-lines in a single variable, allowing constant inequalities. A solution gives a stability weight with −θ(Sⱼ)<3δ, since all proper quotients filter by these bricks. A rational solution gives an integral weight after scaling. The determinant alternative describes the obstruction on this axis. The rank-three reduction so far does not force these inequalities to be feasible for some U in every brick-infinite algebra.

## More copies and a shorter nonrigid quotient

In arbitrary rank there is a stronger bound if no self-extension of U factors through a proper brick quotient in the following sense. Assume A is E-finite. If −θ(S)<(h+1)δ, there are a proper brick quotient p:U→B and ξ∈Ext¹(B,U) for which both p*ξ∈Ext¹(U,U) and p₊ξ∈Ext¹(B,B) are nonzero. Here the star is pullback and the subscript denotes pushout. In particular −θ(S)≥(h+1)δ if U is rigid or all its proper brick quotients are rigid.

Take a basis a₁,…,aₕ of Hom(S,U). If Uʰ/(a₁,…,aₕ)S lies in T(U), its filtration has at least h+1 factors by the same dimension count. Otherwise it has a nonzero quotient M in F(U). The induced maps U→M cannot evaluate injectively on their span, since the aᵢ are independent and give a relation. Choose a subspace W⊂Hom(U,M) of smallest dimension r on which evaluation has a kernel. The two-copy theorem gives r≥3. Divide M by the embedded copies U⊗L for any (r−2)-plane L⊂W. The two remaining directions give independent monomorphisms to M'=M/(U⊗L) with intersecting images. The coordinate monomorphisms follow from minimality of r, and a nonzero kernel relation on W remains a nonzero relation modulo L. The two-copy theorem now forces a nonzero noninjective U→M'. No such map lifts to M: a lift in L induces zero, and a lift outside L is injective modulo U⊗L, again by minimality.

Choose the nonzero noninjective map of least positive rank. Its image B is a brick by the minimum-rank argument, and the map factors as a proper epimorphism p:U→B followed by inclusion. Pull back 0→U⊗L→M→M'→0 along B→M' and project onto the components of U⊗L. Since the original map from U does not lift, at least one component class ξ∈Ext¹(B,U) has p*ξ≠0. The infinitesimal trace is injective on self-extensions of U in E-finite type. Pullback on U and pushout on B have the same trace by cyclicity, so p₊ξ is nonzero as well. [Two-copy theorem and minimal dependence](2026-11-28-174649-intersections-of-copies-of-a-brick.md), [trace injectivity](2026-11-27-021616-infinitesimal-traces-and-exchanges-with-one-extra-cocenter-dimension.md), [cyclicity for a quotient](2026-11-28-180105-shorter-quotients-and-the-lower-cover-of-a-nonrigid-brick.md).

## Two connected three-vertex examples

Take the acyclic quiver 1→2→3 with the additional arrow 1→3 and no relations. The projective U at 1 has vector (1,1,2), the first arrow is the identity and the two paths from 1 to 3 give independent vectors at 3. At θ=(2,0,−1) every nonzero proper submodule has zero 1-part and nonzero 3-part. Thus U is stable, δ=1, and the repeated sink simple has weight −1. Here the family is explicit. For each line ℓ in the sink space the quotient U/ℓ has vector (1,1,1). Its two path coefficients at the sink, up to common scalar, recover ℓ as the kernel of the quotient functional. A morphism between two such quotients has the same scalar at 1 and 2. For distinct lines, the two nonproportional quotient functionals force this scalar and the scalar at 3 to vanish. The quotients form a projective line of pairwise Hom-orthogonal bricks.

On the same algebra the three-factor inequality can miss the repeated sink of an entire sequence. With Rₘ the binary forms of degree m and R₋₁=0, take Uₙ with spaces Rₙ₋₁,Rₙ₋₁,Rₙ and arrows 1→2, 1→3, 2→3 given by the identity, X, Y. For n≥1 it is stable at θ=(n+1,0,−n). If the 1-space of a submodule is a nonzero r-plane V, its 3-space contains XV+YV of dimension at least r+1. Indeed equality of the two r-planes XV and YV would force X to divide every member of V and then, by cancellation and induction, arbitrarily high powers of X to do so. If r=n the submodule is all of Uₙ. For 0<r<n its weight is at most r−n. A nonzero submodule with r=0 must still have a nonzero 3-space. Multiplication by X embeds Uₙ₋₁ in Uₙ as a submodule of weight −1, so δ=1. These bricks are rigid: their hereditary Euler form on (n,n,n+1) is one, equal to their endomorphism dimension.

At *any* weight stabilizing Uₙ put s=−θ(S₃)>0. The equation θ(Uₙ)=0 gives θ(S₁)+θ(S₂)=(n+1)s/n, so the same copy of Uₙ₋₁ has weight −s/n. Hence s≥nδ: for n≥3 the three-factor test cannot detect E-infinitude from this socle vertex of Uₙ, for any choice of weight. Nevertheless the simple identification test succeeds there. The full subcategory with 1→2 invertible identifies with the two-arrow Kronecker category by identifying those vertex spaces. The images of the two multiplication maps Uₙ→Uₙ₊₁ intersect at 3, and all their nonzero linear combinations are injective. The stronger bound also detects E-infinitude from each Uₙ at the displayed integral weight: its socle has n+1 copies of S₃, whereas s=n and δ=1.

For equality use the quiver x→z←y with a loop ε at y and the single relation ε²=0. This algebra is representation-finite. It is a string algebra, and a cyclically repeatable string cannot pass through the leaf x. After deleting x it cannot pass through z either, and the remaining loop in either direction cannot repeat. There are only finitely many strings: the allowed transitions between letters form a finite directed graph, and a cycle would give just such a repeatable string. Thus the string and band classification applies. [Butler and Ringel, *Auslander–Reiten sequences with few middle terms and applications to string algebras*](https://doi.org/10.1080/00927878708823416).

Give U spaces ℂ,ℂ²,ℂ² at x,y,z respectively. The y→z arrow is the identity. In the basis u,v put εu=v, εv=0, and let x→z take 1 to u. At θ=(2,2,−3) the total weight is zero. The only nonzero proper ε-invariant line at y is ℂv. With only one source dimension occupied the sink has dimension at least one. With two source dimensions occupied it has dimension at least two, since ℂu and ℂv are distinct. Occupying all three source dimensions gives the entire module. Submodules supported only at z have negative weight. Thus U is stable, δ=1 and the doubled sink simple has weight −3. In fact the only proper submodule vectors of weight −1 are (1,0,1) and (0,1,1). The three factors of U²/(a,b)S_z therefore have vectors (0,2,1) once and (1,1,1) twice, as their sum is (2,4,3).
