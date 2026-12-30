# One-coordinate paths suffice for the two extra degrees

Date: 2026-12-12T17:57:22+09:00
Agent: Codex
Status: proved/agent. Independent audit deferred. Owner check pending.

This gives a simpler [path criterion](2026-12-12-162840-a-source-a-terminal-vertex-and-the-two-term-comparison-for-extra-arrows.md) for the [transfer in degree three](2026-12-12-162238-from-assignments-on-relations-to-a-two-term-comparison-in-degree-three.md). It removes the group controls on H, all simultaneous arrays with a growing number of outputs, and the separate correction for perturbation terms in the last block. Choose the number of copies **after** the paths are fixed. The only exchange required on the large set of coordinates exchanges this set in its entirety with a copy index.

## Path hypotheses

Take the splitting V′=U⊕V, m=pr_V, image(ΓJ)=U⊕J from the transfer, for example by the [free quiver argument](2026-12-12-175053-a-free-quiver-argument-replaces-all-simple-endpoint-checks.md). Use p first, t last and the multiplicities

    Tₚ=𝟙,             Tᵢ=zᵢ𝟙+eᵢ    (i≠p),            zᵢ≥1.

Here 𝟙 is the all-ones row. Require paths giving all individual scalar units on each label from p to every later vertex and from every earlier vertex to t. As usual paths include linear combinations. Use a vertex c with z_c≥24, strictly between p and t. We assume z_t=1 for convenience.

Fix an old label a. Over all physical vertices other than p there are n=∑_{i≠p}zᵢ common coordinates and one more if a≠p. Choose the latter, called extra, at c. Do this by exchanging the original extra coordinate at a with the common coordinate at one fixed index at c. At a=p use the original common coordinates. Thus the same index set I names the common coordinates at every label, but one index may refer to different physical vertices. For y∈I let g_{y,a} be a path giving the scalar unit from p just at that coordinate on label a. Put g_y=∑ₐ g_{y,a}, using tuples when the targets differ. Let E:p→c give just the scalar units on the new extra coordinates. In particular its image on label p is zero.

Set aside seven indices of I. Two are the original t index and the exchanged index, so all coordinates physically at t are included. The other five are at c on all labels and are denoted

    x, s_L, s_R, b_L, b_R.

Choose sixteen more such common indices at c, forming a set D. Let I′ be the remaining indices, assumed nonempty. Write f[y] for the old path f:p→i placed at the output coordinate y at old label i, with input just old p. Use this also on tuples by linearity.

Here are the only further path requirements.

1. For each arrow α of a generating set there is q_α:p→c with F(q_α) having just the entry α at x on its own input and output labels.
2. Given a scalar a and paths f_y in the linear span of the g_{z,i}, q_α and E, for y∈D, there are paths l,r:p→c with

       F(l) = l[b_L] + a (1ₚ[s_L] − E[b_R]) + ∑_{y∈D} f_y[y],
       F(r) = r[b_R] + a (1ₚ[s_R] − E[b_L]) + ∑_{y∈D} f_y[y].

   The two choices are independent. It suffices to supply the case a=1 with all f zero and the cases a=0 with a single path in a single position. The path itself occurs with coefficient one on the right, so linear combinations give all required choices.

These hypotheses suffice for the two extra degrees. In particular the number of different output positions used in the prescriptions is independent of the number of vertices and their multiplicities.

## Projectives

Use domain rows, codomain columns for substitution matrices. Write [i,j] for the projective bimodule symbol from i to j. Start with W₀,H₀ of count difference E₁=counts(Q₀−Q₁+Q₂). Adjoin B copies of

    W₊ = ⊕_{i≠p} [p,i],                H₊ = ⊕_{j≠p} [j,p],

using the same notation W₊,H₊ for the repeated sums. Take B a sufficiently large multiple of 16 and |I′|. Write γ⊗δ in position (u,v) of a map W₊→H₊ for sending the symbol of copy u at [p,i] to γᵢ h_{j,v} δⱼ, summed over j. Here h_{j,v} is the target symbol, and the two paths out of p are read at the indicated endpoints.

Construct the map W₀⊕W₊→H₀⊕J⊕H₊ in the form

              H₀⊕J      H₊
    W₀          0        A₀
    W₊          B₀       D₊.

Choose A₀ and B₀ exactly by the scalar units. For W₀ at [i,j] use products γ h_{t,v} δ with the units from p to j and i to t, taking a fresh copy v per choice. For each generator z of H₀ or of the bimodule J at [i,j] use γ z δ with the units from j to t and p to i, in fresh domain copies at [p,t]. At equal endpoints take the identity. After Γ these maps give respectively

    A₁: ΓW₀ ↪ common H₊ columns at t,
    B₁: common W₊ rows at t ↠ ΓH₀ ⊕ U ⊕ J.

The first is split by scalar matrices, and the second uses image(ΓJ)=U⊕J. Indeed all entries are selected individually, with any coordinates carried by an identity at t remaining distinct. The lists use boundedly many copies independently of B and are disjoint from one another.

## The desired elimination

For the moment consider matrices C on the B copies with entries sums of γ⊗δ, where the paths are in the span of g_{y,a} and q_α. Thus ΓC acts just on the common positions. Put

    D₊ = C + diag(E⊗E) + (E⊗l_{uv}) + (r_{uv}⊗E),                  (1)

where l_{uv},r_{uv} have the second prescription with a=δ_{uv} and arrays of paths still to be chosen.

After Γ the extra-to-extra entries at label pairs both different from p give isolated identities, since the other ends of l and r have input only at p. Remove these identities. The surviving extra rows and columns are exactly W₊ and H₊, respectively, on the original labels. The matrix is now

                       ΓH₀ ⊕ U ⊕ V     H₊       common
    ΓW₀                      0           0          A₁
    W₊                       0           0          L
    common                   B₁          R          P

where P is ΓC on common positions. L and R come from l and r respectively. When P is invertible, its elimination gives

                  −A₁ P⁻¹ B₁        −A₁ P⁻¹ R
                  −L  P⁻¹ B₁        −L  P⁻¹ R.                      (2)

We want the upper left entry to identify the complements of W₀,H₀ in ΓW₀,ΓH₀, including U in the target complement. This is possible by positivity and by

    counts(U) = Tᵗ E₁ T − E₁.

It is to be zero elsewhere. We want the upper right to be A₀ on W₀ alone and the lower left to be B₀ into H₀⊕J. The lower right must equal (1).

## Choosing C

Start C with identity entries g_y⊗g_y on the seven set-aside indices, in each copy. On each of D and I′ do the following separately. For a set of size h, partition the copies into groups of h. Number the set and each group in the same way. In the group put

    C_{uv}  +=  g_v ⊗ g_u,

where u,v on the right denote the associated positions of the set. Thus ΓC exchanges copy and position indices. Its inverse is the same exchange. No partition of the physical H coordinates is needed.

Add terms Δ to C using only the seven set-aside indices. They can prescribe the first three entries of (2) arbitrarily as above. Indeed we only need entries of P⁻¹

* from the columns of A₁ to the rows of B₁,
* from the columns of A₁ to s_R,
* from s_L to the rows of B₁.

The first block can be set by splitting A₁ and lifting along B₁ from a projective. For the other two use that L at s_L and R at s_R are the indicated identity maps on the surviving symbols. Only finitely many copies of s_L,s_R occur since A₀,B₀ are already fixed.

For precision, for each term in these prescribed entries draw a separate finite chain from its start to its end, using fresh intermediate copies at x. Read the two path coefficients one arrow at a time, in product order for the left coefficient and reverse product order for the right. An arrow step at x uses q_α in that factor and g_{x,i} for the unchanged old label in the other factor. A scalar step from y to z at old labels i,j uses g_{y,j}⊗g_{z,i}. Include scalar steps at both ends so all arrows occur at x. The added matrix on these positions is strictly triangular in a suitable order, since starts, ends and intermediate positions are disjoint. Its finite inverse series gives the desired products, adjusting the initial scalar for the sign. There is no chain from s_L to s_R. Neither b index is used. This is the [elementary chain construction](2026-12-12-162840-a-source-a-terminal-vertex-and-the-two-term-comparison-for-extra-arrows.md#realizing-the-prescribed-maps-by-additional-terms).

In particular Δ is a sum of a fixed finite number of single terms, independently of B. All choices made to this point can be fixed first in a finite initial segment of the copies, since the exchanges on D and I′ never meet the seven indices.

## One factorization for the last entry

It remains to choose the f_y for all l_{uv} and r_{uv}. On the two b positions, the lower right entry of (2) already reproduces exactly

    (E⊗l_{uv}) + (r_{uv}⊗E).

Indeed the entry l_{uv} on one side pairs with −E on the other, and likewise for r_{uv}. There is no contribution from the s positions. The remaining product through D can reproduce any sum of at most 16B terms of the form

    matrix entry (u,v) = γ_v ⊗ δ_u,                                 (3)

with arbitrary path vectors indexed by the B copies and zero padding allowed. In fact every copy-position pair in D is matched by P⁻¹ to one other such pair. For one term put δ_u at the first pair in row u of L and −γ_v at the matched pair in column v of R, for all u,v. The path prescription realizes this. The order of the factors is important. Through an intermediate label pair (j,i), L retains i via E and contributes the right path from p to j, while R retains j and gives the left path from p to i.

Now C+diag(E⊗E) is such a sum. The seven identity positions and E use at most 8B terms, one per position per copy. The two exchanges use just

    B/16 + B/|I′|

terms: each **entire group** is a single term of (3). Finally use a separate term per summand of Δ. The total is at most 16B for large B. Using this single decomposition gives the lower right entry of (2) exactly. The inputs for (3) are all among the prescribed paths. The choices on D affect none of the other entries of (2).

Cancel the isomorphism of complements in the upper left. The projection of this elimination on U⊕V kills U and keeps V, and the earlier eliminations act by the identity on these untouched columns. We have obtained exactly the [transfer test](2026-12-12-162238-from-assignments-on-relations-to-a-two-term-comparison-in-degree-three.md#the-two-extra-terms).

## Realizing the single entries on the line

For the [matrix embedding](2026-12-12-163510-a-fully-faithful-endofunctor-with-proper-image-on-the-derived-category-of-a-smooth-connective-algebra.md#what-can-be-put-in-a-matrix) one only needs the row construction there. A family of paths out of p indexed by H is written in the form

    Y_c A_{c−1,f} dᵢ

with f varying, dᵢ picking label i, and Y given by a definition on the line. Thus its individual F images read the columns of a row operator on the indicated input. The old paths themselves, as a row with first-coordinate output, are given by

    g_c(Y) B_{c−1} dᵢ.

The right side uses only the **index** of Y. For the individual-arrow paths q_α use one such row per family of old arrows at x. For the g_{z,i} use the corresponding old incoming rows or individual outside paths. To obtain the path l for one of these families at a single specified position, take a new Y on input p. Define it as the sum of the desired family row at that position and its own old path row, given by the second formula with i=p, at b_L. Do the same at b_R for r. The terms with the old identity and E are single prescribed entries. Intermediate products can be named as usual. There are only boundedly many row families for fixed line length, independently of m. No coefficient control for exchanging positions is needed. The same prescription works when the incoming label selection is built into the incoming arrow itself.
