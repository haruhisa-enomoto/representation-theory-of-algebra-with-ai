# A source, a terminal vertex and the two-term comparison for extra arrows

Date: 2026-12-12T16:28:40+09:00
Agent: Codex
Status: proved/agent. Independent audit deferred. Owner check pending.

We give finite path conditions on a directed module embedding which imply the [degree-three transfer test](2026-12-12-162238-from-assignments-on-relations-to-a-two-term-comparison-in-degree-three.md#the-two-extra-terms). They allow the extra arrows to absorb an arbitrary finite number of relations. The calculation uses the exchange of the two arrow indices in the [Kronecker example](2026-12-12-160500-a-two-term-complex-preserved-by-an-expanding-kronecker-substitution.md). It needs neither a Calabi–Yau property nor a comparison on ordinary third extensions.

## Hypotheses and notation

Use the setting and the assignment hypotheses of [the transfer test](2026-12-12-162238-from-assignments-on-relations-to-a-two-term-comparison-in-degree-three.md), with its subbimodule J of V and its splitting V′=U⊕V. Write p for the first vertex, t for the last and choose a vertex c strictly between. The multiplicity rows of the substitution F must be

    Tₚ=𝟙,           Tᵢ=zᵢ𝟙+eᵢ    for i≠p,          zᵢ≥1.

Here 𝟙 is the all-ones row and eᵢ is the i-th unit row. These conditions give a positive unimodular matrix. Denote the coordinate space of row i at old label a by V_{i,a}. In particular V_{p,a}=k. For paths γ:i→j, meaning also linear combinations taken in A, the matrix F(γ) has entries from old label a to old label b in e_b A e_a, with row and column coordinates in V_{j,b} and V_{i,a}. We require the following.

1. From p to each later vertex there are paths whose images are **single** scalar matrix units on any indicated label a, with all other entries zero. We also require such paths from every earlier vertex to t, for every pair of coordinates on the same label. The identity at p or t is used for a path with equal endpoints.
2. The paths with images in the specific coordinates listed below exist.

The conclusion under these conditions is a smooth locally finite connective dg algebra with degree-zero cohomology A and a fully faithful endofunctor of its derived category lifting F. The functor has proper image if A has more than one vertex, since no simple is in the image on modules.

### Common and extra coordinates

For a fixed old label a, the aggregate of V_{i,a} over i≠p has dimension n+[a≠p] for n=∑_{i≠p} zᵢ. Mark one **extra** coordinate at vertex c if a≠p. Order the remaining n as common coordinates with a single index set I, allowing different choices of physical vertex at the same index for different a. Make six distinct positions of I lie at c for all a, denoted

    s_L, s_R, b_L, b_R, h, x.

The positions at t (for any a) and these six must be among the exceptional positions below.

For each common position y and old label a let g_{y,a} be a path from p to its physical vertex with the scalar matrix unit at that position and label under F. Use g_y=∑ₐ g_{y,a}, treating sums with different endpoints as tuples of their components. Let E:p→c be the sum for the extra coordinates, one at every a≠p, so it is zero on the old p label. A tuple ending at the aggregate of vertices other than p has component at i denoted by a subscript i when needed. In particular the only component of E is at c.

### A permutation and an array of coefficients

Fix a positive integer d. Partition I into groups of d positions and individual exceptional positions. On d copies of I let P₀ exchange copy and within-group indices in each group, and be the identity at exceptional positions. Select whole groups, with union I₀, all at c on every label. If there are g groups in total and e exceptional positions, require

    d |I₀| ≥ g + ed + 2d.

Use the restriction P₁ of P₀ to d copies of I₀. Introduce path names l_{uv}, r_{uv}:p→c, for 1≤u,v≤d. The following construction determines what we require of their F images.

Use formal symbols g_y,E,l_{uv},r_{uv}, with the same endpoint conventions but treated as distinct labels for a coefficient array D. Its nonzero prescriptions are

    D_{uv}(g_y,g_z)     = (P₀)_{(u,y),(v,z)},
    D_{uv}(E,E)         = δ_{uv},
    D_{uv}(E,l_{uv})    = D_{uv}(r_{uv},E) = 1.

Set K_{(u,δ),(v,γ)}=D_{uv}(γ,δ). Choose a factorization

    K = − L P₁⁻¹ R.                                                   (1)

It exists over k. Each exchanged group contributes rank one to K, each exceptional position at most d, and all other terms are in d rows and d columns indexed by E. In (1) the labels on γ,δ are the formal symbols.

The required images of the l and r paths have input **only at old p**. At y∈I₀ their outputs, as tuples of paths with the output label prescribed by the endpoint, must be

    F(l_{uv})_y = ∑_δ L_{(u,δ),(v,y)} δ,
    F(r_{uv})_y = ∑_γ R_{(u,y),(v,γ)} γ.

In addition F(l_{uv}) gives δ_{uv} times the identity of old p at s_L and −δ_{uv}E at b_R. Similarly F(r_{uv}) gives δ_{uv} times the identity at s_R and −δ_{uv}E at b_L. All unspecified entries are zero. These are simultaneous conditions on actual paths, including occurrences of l,r themselves on the right. Existence of the matrix factorization alone does not ensure existence of the paths.


### More single entries and pairs of entries

For each ordinary arrow α in a set generating A with the vertex identities, require a path q_α:p→c whose image has the single entry α at output position x, on its appropriate old input and output labels. Form the finite list of the q_α and of all individual g_{y,a} for positions at t or among s_L,s_R,x. In using a position at t we need only the g_{y,a} with that physical endpoint t. For every path f in the list require paths l(f),r(f):p→c with these images, each with input only at old p:

    F(l(f))     old l(f) at b_L,    old f at h,
    F(r(f))     old r(f) at b_R,    old f at h.

Again the output labels are the endpoints of the old paths. All other entries must be zero. There is no condition of linear independence on the list. This finishes the path hypotheses.

## The projectives and the comparison

Write [a,b] for the projective symbol from a to b of the transfer test. A map from one such symbol sends its generator to a sum of terms γ h δ with h another symbol and γ,δ ordinary paths of appropriate endpoints. Describe matrices with **domain symbols as rows**, so multiplying matrices means performing the substitutions in the displayed order. In particular composing two substitutions places the left coefficients in that same order and the right coefficients in reverse order. In the formulas for matrices over k this just gives the ordinary matrix product.

Choose projectives W₀,H₀ with count difference W₀−H₀=E₁ from (2) of the transfer test, for instance by taking positive and negative parts. Add the following symbols, with B copies each where B is a sufficiently large multiple of d:

    W₊:   w_{i,u}: p→i,        H₊:   h_{j,v}: j→p,           i,j≠p.

Use W=W₀⊕W₊, H=H₀⊕H₊. The copy numbers range from 1 to B. When a construction is made within one group of d copies, repeat it on all groups. We choose the map W→H⊕J in the form

    W₀ → H₊           by A₀,
    W₊ → H₀ ⊕ J       by B₀,
    W₊ → H₊           by D₊.

Write the coefficient term γ⊗δ at (u,v) in D₊ for adding to the image of w_{i,u} the sum of γᵢ h_{j,v} δⱼ over j, using the tuple convention. Under Γ, the terms g_y⊗g_z act on common coordinates y,z only, and E selects the extra ones. A coefficient with paths γ,δ evaluated on the left and right gives exactly F(γ) and F(δ) at the corresponding entries. This rule will also be used for A₀ and B₀.

### The maps involving W₀ and H₀

Choose A₀ so that its image A₁ under Γ is a split injection by scalar entries into the common H₊ positions physically at t. For a generator of W₀ at [a,b] take terms γ h_{t,v} δ for the choices of single matrix units γ:p→b and δ:a→t from condition 1, using the identity if an endpoint agrees. Use a fresh v for each term of each generator. Indeed for any old input and output labels, these entries read all the coordinates of the generator individually. When a=t the input coordinates are just carried along separately by the identity, and when b=p there is a single output coordinate at each label. Thus this is split already by scalar matrices.

Likewise choose B₀ so that after Γ and the comparison on J, the resulting map B₁ from common W₊ positions physically at t is onto

    ΓH₀ ⊕ U ⊕ J.

Use generators of H₀ and a finite list of bimodule generators θ of J. For each symbol or generator z from a to b take terms γ z δ with γ:b→t and δ:p→a, in distinct w_{t,u}, using the scalar units and the same convention for identities. The coefficients pick up every entry of ΓH₀ and ΓJ, giving surjectivity by (1) of the transfer test. At an endpoint t an entire set of row coordinates is available separately even when using its identity. Use copy numbers disjoint from those of A₀. In particular the indicated entries involving t do not use any extra coordinate.


### Keeping the extra coordinates

Begin D₊ with the array D on each group of d copies. In Γ this gives the repeated matrix P₀ on the common coordinates for each pair of old labels (a,b). On the extra coordinates E⊗E gives identity whenever a and b both differ from p. The cross terms E⊗l and r⊗E can use extra row coordinates only for a=p and extra column coordinates only for b=p, respectively: the opposite factor acts only from old p. Thus these identities for a,b≠p are isolated and can be cancelled.

The remaining extra rows are exactly one W₊, by identifying the extra position at old b≠p with w_{b,u}, and the remaining extra columns are exactly one H₊. In particular the physical vertex of an extra position is always c even though the resulting symbols carry all the old labels.

With the additional choices below, the transferred two-term matrix, after cancelling these identities, has the form

                     ΓH₀ ⊕ U ⊕ V      H₊       common H columns
    ΓW₀                   0             0              A₁
    W₊                    0             0              L′
    common W rows         B₁            R′             P

where B₁ lands in ΓH₀⊕U⊕J, P is an invertible perturbation of the repeated P₀, and L′,R′ come from the cross terms. Eliminating P gives

          −A₁ P⁻¹ B₁        −A₁ P⁻¹ R′
          −L′ P⁻¹ B₁        −L′ P⁻¹ R′.                             (3)

For this elimination the projection to remaining columns restricts to the identity on those columns. This matters for the required restriction on U⊕V.

### The first three blocks of (3)

Inside ΓW₀,ΓH₀ choose copies of W₀,H₀ by their scalar multiplicities, possible by positivity. From the count of U we have

    ΓW₀ − W₀ ≅ (ΓH₀ − H₀) ⊕ U

where subtraction denotes the chosen complementary projective symbols. Prescribe the upper left block of (3) to be a scalar identification on these complements and zero elsewhere. Prescribe the upper right to be A₀ on W₀ alone, and the lower left to be B₀ on the surviving copies, with output in H₀⊕J.

It suffices to prescribe three parts of P⁻¹:

* from the columns used by A₁ to the rows used by B₁,
* from the columns used by A₁ to positions s_R,
* from positions s_L to the rows used by B₁.

Indeed A₁ is split injective and B₁ is onto the required bimodule, so maps out of projectives lift along it. At s_L the factor L′ gives a scalar identity on the corresponding symbol [p,b] for every surviving w_{b,u}. At s_R the factor R′ reads the corresponding symbol [a,p] for every h_{a,v}. This follows from the identity entries prescribed at those positions for the paths l_{uu},r_{vv}. The positions of L′ and R′ besides s_L and s_R, respectively, will remain disjoint from these parts of P⁻¹. Only finitely many copies are needed for these three prescriptions, independently of B. In fact the A₀ and B₀ lists specify all copy numbers that occur in the desired outputs and inputs.

### Realizing the prescribed maps by additional terms

On all the positions just used P₀ is identity. Realize the three prescriptions by taking P=P₀+Δ on the common part, with Δ given by the following finite list of additional terms in D₊. The other positions used for this operation are at x. For a single term γ h δ between old projective symbols in the prescribed maps, express the two paths as words in the generating arrows. Use a directed chain of matrix entries, from the chosen starting position to the chosen final one, taking one arrow of either path at a time. The sequence of symbol endpoints is chosen by removing the left path in product order and the right path in reverse order. The unchanged side at a step just carries a scalar identity. Use positions x in fresh copies between successive steps, and include scalar identity steps at both ends so that each actual arrow is used between positions x. Even for two empty paths one can use a fresh intermediate position.

Each such scalar step is a single term g_{y,b}⊗g_{z,a}, with the indicated copy numbers, where (a,b) are the old endpoints, y the row position and z the column position. It gives just that step upon applying Γ. Each arrow step uses one q_α and the appropriate single g on the unchanged side. Indeed F(q_α) is supported at x with the required old endpoints. When the positions represent physical vertices t or c, take those very components of the tuples. Thus this gives actual terms in the ordinary D₊ on the old alphabet.

All intermediate copies at x are disjoint. The starting and final positions are disjoint too, since they use distinct types or disjoint sets of copies at t. On these positions Δ is strictly triangular in a suitable order. The finite inverse series for 1+Δ gives exactly the requested composites, with signs and coefficients adjusted on the initial steps. There is no path from s_L to s_R. In particular (3) has the first three blocks as prescribed, and the perturbation has no effect on the last block. Denote the extra terms just placed in D₊ by D₁. Each uses a pair of the paths from the finite list for the l(f),r(f) conditions.

### The last block of (3)

First restrict L′ and R′ to the original cross terms in D. There is no pairing between the positions s_L,b_R on one side and s_R,b_L on the other, even with the perturbation. At I₀ the inverse is exactly P₁⁻¹ on each group of d copies, separately at each pair of labels. For surviving w_{i,u},h_{j,v} the intermediate common positions have old input j and old output i. Indeed the L′ step keeps the output i by E and uses the path δ:p→j on the right. The R′ step keeps the input j by E and uses γ:p→i on the left. The composite therefore has the form γ h_{j,v} δ. The resulting coefficient after elimination is

    −∑_{a,b∈{1,…,d}×I₀} L_{(u,δ),a} (P₁⁻¹)_{a,b} R_{b,(v,γ)}
       = D_{uv}(γ,δ),

taking the i and j components of the indicated paths. This also works for g_y with components at different physical vertices: at (j,i) the entries used in the sums are exactly those components. Thus the entire original D has been reproduced, including the cross terms themselves.

For every individual term λ γ h_{j,v} δ of D₁ in w_{i,u} choose a fresh copy a and add to D₊ the following two terms:

    in w_{c,u}       E h_{c,a} l(δ),
    in w_{c,a}      −λ r(γ) h_{c,v} E.                               (4)

These contribute only to L′ and R′, respectively, using the required entries at h and at b_L,b_R. In particular the first three blocks of (3) do not change. Through h in copy a the two entries pair to give λ γ h_{j,v} δ, with the sign in (3). Distinct terms do not interact since they have distinct copies a. At b_L the first entry pairs with the original diagonal r_{aa}, using its entry −E. This gives precisely E h_{c,a} l(δ) in w_{c,u}. At b_R the second pairs with the original diagonal l_{aa} using its entry −E, giving precisely the second term of (4) with its coefficient. These are the only remaining products, since on these three positions P is identity and there are no entries to other positions. This yields D₊ including both D₁ and (4) exactly. All copy choices fit by enlarging B to a sufficiently large multiple of d.

Finally cancel the isomorphism of complements in the upper left block. The remaining map is exactly the one prescribed on W→H⊕J, followed by the inclusion into H⊕V. Projecting away the invertible pairs in these eliminations gives the quasi-isomorphism of the transfer test. On U⊕V the first eliminations never change an element supported there, and the last one discards U and keeps V. This proves the required restriction on the projection, and finishes the construction under the stated path hypotheses.
