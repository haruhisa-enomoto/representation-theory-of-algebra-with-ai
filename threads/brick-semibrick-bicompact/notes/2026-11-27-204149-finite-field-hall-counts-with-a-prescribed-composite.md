# Finite-field Hall counts with a prescribed composite

Date: 2026-11-27T20:41:49+09:00
Agent: OpenAI Codex, curve discovery agent
Status: proved/agent, pending independent audit and owner check.

Let A be a finite-dimensional unital algebra of dimension D over k=F_q. All modules are finite left modules. Write h(U,V)=dimₖ Hom_A(U,V). Given α:U→V and a module X, count pairs s:U→X, t:X→V such that ts=α. Either or both of the conditions that s be injective and t be surjective may be imposed. Call these the pointed counts. For injective s and surjective t the corresponding unpointed count identifies isomorphic endpoint parametrizations of the same diagram.

For fixed endpoints, all these counts are determined exactly by h(W,X) on sources W of dimension at most dim U + D² dim V. An algebra has a uniform bound on the sizes of endpoint diagrams determining *all* such counts on arbitrary faithful modules if and only if it has finite representation type over k. For nonempty pointed incidences with both rank conditions there is also a uniform estimate for their logarithmic growth, independent of the size of A. These results complement the [finite-field covering of bounded matrix formats](2026-11-27-201049-uniform-rank-tests-after-common-finite-field-descent.md) and [finite-field brick counts at a missing weight](2026-11-27-114157-finite-field-brick-counts-at-a-missing-weight.md).

## Exact reduction to one-sided Hom dimensions

Put u=dim U and v=dim V. The one-sided Hom dimensions of a finite list of sources of dimension at most u+D²v determine the pointed counts for α. The list depends on A,U,V and the rank conditions. The same dimension bound holds over every finite extension, with sources and Fourier parameters taken over that extension.

First impose no rank conditions. Fix a nontrivial additive character ψ of k. Write H=Hom(U,V) and H*=Homₖ(H,k). For ℓ∈H* let r_ℓ(X) be the rank of the linear map from Hom(U,X) to Homₖ(Hom(X,V),k) sending s to the functional t↦ℓ(ts). Character orthogonality gives the count

    N_α(X) = q^{h(U,X)+h(X,V)−h(U,V)} · Σ_{ℓ∈H*} ψ(−ℓ(α)) q^{−r_ℓ(X)}.

Indeed for fixed s and ℓ, summing ψ(ℓ(ts)) over t gives zero unless the functional is zero, and gives q^{h(X,V)} when it is zero. The characters ψ∘ℓ exhaust the additive characters on H.

To compute these ranks from bounded sources, take an injective copresentation 0→V→I₀→I₁. Here I₀=Homₖ(A,V) with v↦(a↦av), and I₁ is the coinduced injective on the vector space I₀/V; the map I₀→I₁ is the quotient followed by the coinduction embedding. Under the inverse Nakayama equivalence on injectives, write g:P₀→P₁ for the resulting map of projectives. Since I₀≅(DₖA)^v, its projective correspondent is A^v. Similarly dim P₁=D(D−1)v. Nakayama duality and the sequence just given yield a natural presentation

    Hom(P₁,Z) → Hom(P₀,Z) → Dₖ Hom(Z,V) → 0.

Put W₀=coker g. The dimension formula is h(X,V)=h(P₀,X)−h(P₁,X)+h(W₀,X). Choose f_ℓ:P₀→U representing ℓ at Z=U, and set W_ℓ=coker[(f_ℓ,g):P₀→U⊕P₁]. By naturality, the class of sf_ℓ represents the functional t↦ℓ(ts). Its rank as s varies is the dimension of the sum of the images of precomposition with f_ℓ and g, minus that of precomposition with g. Taking kernels of the two precomposition maps gives

    r_ℓ(X) = h(U,X)+h(W₀,X)−h(W_ℓ,X).

The modules P₀,P₁,W₀,W_ℓ and U all satisfy the claimed size bound.

Now enforce injectivity by Möbius inversion on the lattice of submodules K of U, and surjectivity by the dual inversion on the submodules L of V. The term corresponding to K⊆ker s and im t⊆L is zero unless K⊆ker α and im α⊆L. Otherwise it equals the unrestricted count with source U/K, target L and the induced composite. Each term satisfies the same size bound. The endpoint stabilizer of α in Aut(U)×Aut(V) acts freely on the pairs with s monic and t epic. Dividing by its order therefore recovers their unpointed count. More generally finitely many s_i:U_i→X and t_j:X→V_j with prescribed composites are collected as maps from ⊕U_i and to ⊕V_j. Individual rank conditions are imposed by inversion separately on each endpoint, if desired.

Conversely h(U,X) follows from the unrestricted count with V=0. It can also be obtained from counts of copies of one-sided submodules. Indeed every morphism U→X has image isomorphic to a unique W and

    q^{h(U,X)} = Σ_{[W]} |Epi(U,W)| · #{submodules of X isomorphic to W}.

Only quotients of U occur, and the term W=U has diagonal coefficient |Aut U|. Thus equality of all one-sided submodule counts through dimension u is equivalent to equality of all the one-sided Hom counts through that dimension.

## Quantitative growth of nonempty incidences

Let N be the pointed count with both s injective and t surjective. Whenever N>0,

    h(U,X)+h(X,V)−2h(U,V)−(u+v)log_q 2 ≤ log_q N ≤ h(U,X)+h(X,V).

Choose a solution (s₀,t₀). The affine subspace t₀s=α of Hom(U,X) has codimension at most h(U,V). Some u-square ordinary minor of s is nonzero at s₀. In affine coordinates on this subspace its determinant has total degree at most u. A polynomial on an F_q-affine space of total degree at most d which takes a nonzero value has nonzero values on a fraction at least 2^(−d). To see this, reduce each variable using x^q=x, preserving the function and weakly lowering total degree. Expand in the last variable and let i be the greatest exponent with nonzero coefficient. That coefficient is a polynomial in the other variables of degree ≤d−i. The leading coefficient is nonzero on a fraction ≥2^(−(d−i)) by induction. Each such fiber has a fraction ≥(q−i)/q≥2^(−i) of nonzero values, since 0≤i≤q−1. The case of no variables starts the induction. Thus at least 2^(−u)q^{h(U,X)−h(U,V)} of these s are injective.

For each such s the affine space ts=α in Hom(X,V) contains t₀ and has codimension at most h(U,V). A v-square minor nonzero at t₀ supplies at least 2^(−v)q^{h(X,V)−h(U,V)} surjections. Multiplication gives the lower bound. The upper bound counts all pairs without tests. For unpointed counts subtract the logarithm of the endpoint stabilizer on both sides. The same estimate for pointed counts also holds if just one rank condition is imposed, using a chosen solution meeting the imposed conditions and dropping the corresponding unnecessary minor in the proof.

In particular along any family of positive pointed counts with h(U,V)+u+v=o(dim X), their base-q logarithms divided by dim X are the sum of the two normalized Hom dimensions up to o(1). This permits changing fields and growing endpoints. In particular u+v=o(√dim X) suffices. Zero counts are decided by solvability, which this estimate does not determine from the two Hom dimensions. The exact Fourier formula uses unnormalized integer ranks, so passing directly to the limiting normalized ranks need not recover the exact finite counts.

## An all-rank criterion on arbitrary faithful targets

The following two conditions are equivalent for a fixed A over a fixed finite field.

1. There is b such that agreement on all pointed counts above for u+v≤b, including the unrestricted counts, forces agreement on all of them for any two faithful finite targets X,Y.
2. A has finite representation type over k.

For finite type take the maximum dimension of an indecomposable. The tests with V=0 give all h(W,X) on indecomposables and hence on all W by addition. The exact reduction gives every count. For infinite type there are arbitrarily large indecomposables because a finite field admits only finitely many modules in each fixed dimension. Choose a nonprojective indecomposable B of dimension >D²b and its almost-split sequence 0→τB→E→B→0. Compare X=A⊕τB⊕B and Y=A⊕E. Both are faithful and have equal ordinary dimension. For any source W of dimension <dim B, every W→B is a non-retraction and so factors through E. Applying Hom(W,−) shows h(W,X)=h(W,Y). The rank reduction gives agreement on all required diagrams. At W=B, the image of Hom(B,E) in End(B) is its radical, so the two Hom dimensions differ by the positive dimension of the residue division algebra. This single unrestricted count separates the targets. The argument works equally with unpointed counts of submodules and quotients, including one-ended submodule counts, using the triangular identity above. Some targets in this argument may have nonbrick summands.

## Countermodels over every finite extension

Two different quantifiers occur in these examples. In the fixed-algebra example the targets are faithful modules which are not sums of bricks. In the second example they are faithful direct sums of two bricks, and the rank of the algebra varies. Both constructions use representations over the prime field, and the conclusions compare exact cardinalities after every common finite extension.

For the fixed algebra take A=k[x,y]/(x,y)². It is brick-finite over every extension, with only the simple brick. Let R_s have top and socle both k^s with x=I_s and y=J_s from top to socle, where J_s is a nilpotent Jordan block. Compare X=R_m² and Y=R_{m−1}⊕R_{m+1} for m≥3. They are faithful of dimension 4m. Their matrix ranks coincide whenever either matrix size is less than m, by the [Smith-factor computation](2026-11-27-202550-loewy-length-and-the-first-distinguishing-matrix.md). A source W of dimension less than m has a free presentation with fewer than m generators. Thus h(W,X)=h(W,Y) for all such W. The exact reduction gives equality of all pointed and unpointed mixed counts with u+9v<m. The m-square matrix yI_m+xJ_m distinguishes their ranks, so its corresponding presented source distinguishes their Hom counts. That source has dimension 2m since the m relations in the radical of A^m are linearly independent, with independent y-coordinates, and are annihilated by the radical. The triangular identity also gives some submodule count of size ≤2m distinguishing the targets.

For faithful sums of bricks take odd n≥5 and the path quiver 1→2←3→4←⋯←n, so both endpoints are sources. Write [i,j] for an interval with identity arrows on its support. Put

    X=[1,n]⊕[2,n−1],        Y=[1,n−1]⊕[2,n].

Every interval is a brick. Both modules are faithful, since every arrow acts nontrivially, there are no composite paths of positive length two, and each arrow has its own ordered endpoints. They give equal exact joint counts for all finitely many probes into and out of the middle module whenever the sum of the ordinary dimensions of their endpoints is <n−2. The counts include prescribed composites, arbitrary specified equations on them, and either or both rank conditions, individually on each probe.

Indeed some interior vertex z is missing from the support of every probe. Cut an edge e between z and an adjacent interior vertex. On the component containing 1, identify the first and second summands of X with those of Y in the written order at each vertex. On the component containing n, reverse the order. These vertexwise isomorphisms intertwine every arrow except possibly e. On e both middle-module maps are isomorphisms. For any probe zero at z, the naturality equation on e for a map into or out of the middle module is either automatic or forces the component at the other vertex to vanish. The vertexwise isomorphisms preserve both of these conditions. Composition or precomposition with them therefore gives bijections on all probe maps, preserving all composites jointly and preserving ordinary vertexwise rank. Consequently all the indicated cardinalities agree.

This threshold is attained. The target V=[2,n−1] has dimension n−2. The projection X→V is epic, whereas Hom(Y,V)=0. Indeed a map from the first summand [1,n−1] must vanish at 2 by the arrow from 1, and hence everywhere on the overlap. For the other summand the arrow from n gives the same conclusion. Thus a single pointed quotient count distinguishes the modules at n−2. In this example the Loewy length stays two as n grows. Its growing threshold measures the total ordinary dimension of the probes, compatible with the [six-free-row determination theorem for Dynkin type](2026-11-27-202550-loewy-length-and-the-first-distinguishing-matrix.md).

These examples and the criterion leave open the restriction to a sequence of individual large bricks inside one fixed E-finite algebra. Such a sequence would itself contradict Démonet. The counts considered here prescribe finite endpoint data and composites through a middle term. Counting all macroscopic submodules by an extremal slope or prescribing the isomorphism class of a large quotient constitutes a different test.
