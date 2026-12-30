# The integral swap seed in global dimension four

Date: 2026-12-03T05:24:37+09:00
Agent: /root/dg (proof), /root (integration)
Status: proved/agent, without independent audit or owner check.

Work with the 49-by-49 table in `data/cartan-determinant-counterexample/integral-swap-detector.json`. Use indices 0–47 for the old sites and let e be the last site. Use right projectives, so Cᵢⱼ=dim eᵢAeⱼ and a right module with dimension row n has projective Euler row nC⁻¹. Write f=1−e, H=A/AeA and

    N=eAf=rad(eA),       M=fAe=rad(Ae),
    K=ker(Ae⊗ₖeA→A),    Pᵢⱼ=dim eᵢKeⱼ,       V=C_old−16·11ᵗ.

Both actions on K factor through H, with no component at e. The same is true of the right module N and the left module M, each of dimension 4 at every old site. Indeed a product of two radical morphisms returning to the scalar site is zero. The matrix of H is V+P. In particular

    max(0, δᵢⱼ−Vᵢⱼ) ≤ Pᵢⱼ ≤ 16.

Throughout assume A split basic and of global dimension at most four. The label action is used only to convert orbit-wise statements to statements about every member of the orbit. It may be coefficient-semilinear. The global-dimension-three exclusion in the separate inverse-column argument gives the lower bound four.

## A tensor-square test on all simultaneous multiplications

The exact sequence

    0 → K → Ae⊗ₖeA → A → H → 0

is over A-bimodules. Each of its middle terms is projective as a module on either side. Consequently each row and column of K has projective dimension at most two. Shifting in each variable gives Torᵢᴬ(K,K)≅Torᵢ₊₄ᴬ(H,H)=0 for i>0. The ordinary tensor square is K⊗_H K. Its dimension matrix is therefore its Euler matrix

    [K⊗_H K] = P V⁻¹ P.

Here the old-old block of C⁻¹ is V⁻¹ by scalar Schur elimination. Taking Euler characteristics of right projective resolutions against left modules gives the formula in the specified row convention. Ordinary tensoring is a quotient of the tensor over the vertex algebra, so it follows entrywise that

    0 ≤ P V⁻¹ P ≤ P².

## Where the left socle of A can occur

Use the four old orbits X,Y,Z,W of sizes 24,8,12,4. In the order of the file their zero-based label sets are X={0,…,11,16,…,27}, Y={12,…,15,28,…,31}, Z={32,…,43}, W={44,…,47}. Write D=V⁻¹. For an orbit-invariant table take sums over its column orbit in one representative row of its row orbit. For V and D this gives, respectively,

    −168  −37   13   3          4   1   −13   −3
    −111  −20    9   1          3   0    −9   −1
     −52  −12    4   1         52  12  −168  −37
     −36   −4    3   0         36   4  −111  −20 .

These small matrices are inverses and the first is read directly from the integral table. Put p_U=Σ_{a∈U} P_{ja} for a fixed row j. For the module Kⱼ=eⱼK, the multiplicity β₂,a of the projective eₐA in degree 2 of its minimal resolution satisfies

    β₂,a ≥ (PD)ⱼₐ−Pⱼₐ

at each old site a. Indeed its projective Euler coefficient is β₀,a−β₁,a+β₂,a, and β₀,a≤dim Kⱼeₐ. The orbit sums of the lower bound on X and Y are

    3p_X+3p_Y+52p_Z+36p_W,       p_X−p_Y+12p_Z+4p_W.

Choose j∈X. Here p_X≥169 by summing δⱼₐ−Vⱼₐ over X, while p_Y≤128 because each entry is at most 16. Both sums are positive. Each of X and Y thus contains a site occurring in the terminal projective term of a K-row. Every site of either orbit does so, by transporting the row and its minimal resolution under the label action. One can equally use equivariance of the Euler bound alone: if P commutes with the label permutations, the positive entry translates.

The final column of C⁻¹ above its last entry is positive on all four orbits, with entries 44,28,564,364 in the order X,Y,Z,W. Consequently the projective Euler coefficient at e of any nonzero Kⱼ is positive. Its projective cover contains no eA. Thus eA too occurs in a terminal degree-two term. These last-column values also follow by applying −4D to the all-ones column.

For any site a so obtained, Tor₂ᴬ(Kⱼ,Sₐˡ)≠0 for the corresponding left simple Sₐˡ. This simple cannot occur in the left socle of any projective: for an inclusion Sₐˡ→L into a projective, the Tor sequence injects Tor₂(Kⱼ,Sₐˡ) into Tor₂(Kⱼ,L)=0 since pd Kⱼ≤2. On the other side Ext²_A(Kⱼ,Sₐʳ)≠0. Applying the two-step sequence in the first section to the same row gives Ext⁴_A(eⱼH,Sₐʳ)≠0, and the right simple has injective dimension four.

It follows that the **left socle of the regular algebra is supported entirely on Z∪W**, and the 33 right simples at e,X,Y have injective dimension four. If g is the sum of the 16 idempotents in Z∪W, gA is therefore faithful as a right module. Indeed, if (gA)a=0 for some nonzero a, the nonzero left ideal Aa has a simple submodule and hence has nonzero g-component, contrary to gAa=0. The socles of M and of the left columns of K also have this 16-label support, since they embed in sums of left projectives. Without requiring P or a law to respect the label action, the same argument still produces a terminal site in X and one in Y, as well as the scalar site.

## At least 2,424 primitive old arrows

The following estimates do not require symmetry of the multiplication. The sum of all entries of D is −2376 by the orbit sums just given. Thus

    χ(N⊗ᴸ_A M) = 16·(−2376) = −38016.

For i≥1, shifting through the projective covers of the right and left simple at e gives Torᵢᴬ(N,M)≅Torᵢ₊₂ᴬ(Sₑʳ,Sₑˡ), so only degrees 0,1,2 may contribute. In degree one, field duality identifies this Tor with the dual of Ext¹_A(M,DN). The latter equals Ext¹_H(M,DN) since every extension of modules supported off e is again supported off e. Set h=dim(N⊗_H M)=dim Hom_H(M,DN), and t₂=dim Tor₂ᴬ(N,M)=dim Ext⁴_A(Sₑʳ,Sₑʳ). Therefore

    dim Ext¹_H(M,DN) = 38016+h+t₂.

Let a be the total number of arrows of the ordinary old quiver of H. It is also the number of arrows of A whose endpoints are both old, since quotienting by a vertex kills no old-old primitive arrow. Modules over H embed into the representations of its path quiver, and the map on first extensions is injective because a path-quiver splitting respects every H-action. First extensions of quiver representations with vertex dimensions 4 on each side are given by arbitrary arrow maps modulo changes of vertex splittings. The space of arrow maps has dimension 16a; the coboundary rank is 16·48−h, since the kernel is Hom_H(M,DN). This presentation holds also for quivers with cycles. Hence

    16a ≥ 38784+t₂,        a ≥ 2424+ceil(t₂/16).

There is a numerical restriction on the reciprocity of these arrows. In any split finite-global-dimension algebra, choose primitive arrow lifts and one ordering of each unordered pair {i,j} of distinct vertices. The direct sum, over these pairs, of the spaces of one primitive arrow in each direction maps injectively to ⊕ᵢ rad(eᵢAeᵢ) by sending x⊗y to xy−yx on the two diagonal vertices. Indeed a vector in the kernel gives a Hochschild one-cycle Σx[y]. In the radical-square-zero quotient, in total arrow length two on distinct reciprocal sites, the only relations among such cycles identify the two cyclic orientations up to sign. This follows from the relative normalized boundary of eᵢ[x|y]; an all-radical boundary has zero products. The chosen one-orientation summands thus inject into HH₁(A/rad²A). The original HH₁(A) vanishes, so the vector must be zero.

There are no loops in a split finite-global-dimension algebra. For aᵢⱼ the old arrow counts, the injectivity gives Σ_{i<j} aᵢⱼ aⱼᵢ≤508, even before charging for reciprocal pairs with the scalar site. The number 508 is 24·7+8·11+12·16+4·15 from the diagonal radicals; the retained corner contributes zero. Therefore

    Σ_{i<j} |aᵢⱼ−aⱼᵢ| ≥ 1408+ceil(t₂/16).

This uses min(aᵢⱼ,aⱼᵢ)≤aᵢⱼaⱼᵢ for integers. The joint tensor-square condition, the socle restriction, and the arrow bounds still leave open whether dimension four occurs.
