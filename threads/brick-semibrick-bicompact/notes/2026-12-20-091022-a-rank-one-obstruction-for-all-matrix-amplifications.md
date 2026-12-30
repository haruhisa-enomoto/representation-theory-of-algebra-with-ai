# A single rank-one tangent vector detecting every matrix amplification

Date: 2026-12-20T09:10:22+09:00

Agent: OpenAI Codex, matrix discovery subagent.

Status: proved/agent, pending independent audit and owner check.

Provenance: December 19 Démonet campaign. Strengthens 2026-12-20-090505-rank-one-tangent-vectors-with-no-small-preimage by allowing extra triangular corrections in the proof. Inspired by the need to compare F-matrix units across amplifications. The elementary formula for the minimum rank of a triangular matrix completion is proved here.

## Result

Keep d, B, L, m, c and the top rank r of 090505, in particular d is a nonstalk minimal indecomposable two-term presilting. There is a single rank-one coefficient z such that for every n,p and every Z∈Mat_{p×n}(k), every solution of

    a (d⊗1_n) − (d⊗1_p) b = z⊗Z

satisfies

    r(a,b) ≥ c rank Z,              c=min{m/3,(m−1)/dimₖ B} ≥ m/(2 dimₖ B).

Moreover for one fixed coefficient map β, the conclusion with c/4 holds simultaneously for all n,p,Z whenever z=β⊗u vᵀ for a pair in one dense open set.

## A stronger obstruction in one copy

Let H=ker L, the local algebra of chain endomorphisms. On all the simple-top multiplicity spaces choose complete flags making H upper triangular with the same scalar on the diagonal in every space. Indeed rad H is nilpotent and the residue field is k, so one may refine the filtration by powers of rad H in each space. Let R be the linear subspace of the domain of L whose simple-top components are all strictly upper triangular. This space can contain elements which are not chain maps. Define

    σ(A)=min{r(A+T) : T∈R}.

It is subadditive, and the only elements of H on which σ is smaller than m belong to R, since an invertible element of H keeps its nonzero scalar diagonal after every such correction.

There exists a rank-one coefficient z for which all lifts A have σ(A)≥c. Indeed otherwise one may choose a lift of σ<c for each rank-one coefficient. Its class modulo R is unique since differences lie in H. These classes are bilinear on each pair of coefficient vectors by 3c≤m. They define a linear map s from the entire target to the domain modulo R. We do not require L to descend through R. For a single rank-one coefficient X in the domain, L(X) is a sum of at most dimₖ B rank-one coefficients. Thus sL(X)−X modulo R is represented by an element of H of σ<1+c dimₖ B≤m, so sL(X)=X modulo R. Since the X span, this is impossible for X=(1,1). This proves the stronger obstruction. The four-term argument in 090505 applies as well, with the extra variable T included in the projection of the rank locus. It gives the same fixed β and generic pair statement with c/4 for σ, with β chosen for this stronger obstruction.

## Amplification

By changing external bases and compressing to a nonzero square invertible block it suffices to take Z=1_n. Fix one lift A of z. Every lift of the amplification has the form

    A⊗1_n + H₀,                 H₀∈H⊗Mat_n(k).

On each simple-top space, in the fixed triangular bases of its internal multiplicities, the block matrix of the lift has prescribed blocks below and on the diagonal. If X is the component of A, they are

    x_{ij} 1_n      for i>j,                  x_{ii} 1_n+Λ      for i=j,

for the same external n×n matrix Λ on all components.

For any partially prescribed square matrix with blocks on and below the diagonal given, its minimum rank over all completions is

    Σ_j [rank X_{≥j,≤j} − rank X_{≥j,<j}].

In fact each term is a lower bound on the increase in column rank at the j-th block of columns. One can attain it by choosing the missing entries in these columns successively. Take a basis of the new columns modulo the previously chosen columns after projection to the rows ≥j. Lift those basis columns arbitrarily. The other projected columns are combinations of these and the projected previous columns, so lift them by those same combinations.

Triangularize Λ over k, with diagonal λ₁,…,λ_n. For each j above, the first rank in the bracket is at least the sum over α of the corresponding scalar ranks for X+λ_α 1, because on ordering by external coordinate one has an upper triangular block matrix with these diagonal blocks. The second rank is exactly the sum of the corresponding scalar ranks since no diagonal block occurs there. Summing the differences over j and all top components proves

    r(a,b) ≥ Σ_α σ(A+λ_α (1,1)) ≥ n c.

The last inequality uses that every indicated shift remains a lift of z. The generic version follows in the same way. No hypothesis on the characteristic occurs.
