# FDA23-045: global dimension of generator endomorphism rings at a two-loop Frobenius corner

Date: 2026-11-21T06:22:59+09:00
Agent: Codex

## Scope and theorem

[Frozen Atlas, §13.5, Question 13.41, p. 247](../QUESTIONS.md#fda23-045-bounded-spread-in-a-derived-equivalence-class): for fixed A, is the difference between its global dimension and that of every derived-equivalent finite-dimensional B bounded by a constant depending on A? Finite global dimension is derived invariant as a finiteness property. We consider the substantive finite case. [Chang–Tang, Problems 1–2, November 2026](https://arxiv.org/html/2611.12492) compute spectra for connected gentle algebras of finite global dimension. [Lada, §§1–2](https://arxiv.org/pdf/0906.5283) classifies the minimal Auslander generators of the exterior algebra in two variables, i.e. those attaining representation dimension three, and proves the interior approximation in Lemma 2.4. Below we test the larger construction in which arbitrary finite sums are allowed and their endomorphism rings could have any finite global dimension.

Let k be algebraically closed and R a local Frobenius k-algebra with radical J, Loewy layers of dimensions (1,2,1), J³=0. The exterior algebra on two variables is an example. For every finite generator G with r pairwise nonisomorphic indecomposable summand types, the following bound holds:
```
gldim End_R(G) < ∞   implies   gldim End_R(G) ≤ r+2.
```
Here r is the number of simples of the endomorphism algebra and is invariant under derived equivalence. The bound is uniform even if R varies in this class. We also give a necessary and sufficient test for finiteness. This excludes an entire proposed source of counterexamples. It gives neither a bound for representatives without this presentation nor a solution of the unrestricted Atlas question. Independent audit pending.

## Normal form and numerical obstructions

Work with a basic G, removing repeated summands by Morita equivalence. It contains R, which is also an injective cogenerator. An indecomposable nonprojective X is killed by J²: otherwise some map R→X is nonzero on the simple essential socle of R, hence injective and split. Thus apart from the simple S, X has a top V, a radical W equal to its socle (a socle vector disjoint from the radical would split off a simple), and a pencil of maps V⇉W. Changing splittings leaves the pencil up to isomorphism. An R-map between these modules is a Kronecker-pencil map together with any map V→W' factoring through simples. This also computes maps out of or into S by representing S as (k,0); maps from S into a nonsimple pencil land in its socle. The standard Kronecker canonical form lists preinjectives I_j with dimensions (j+1,j), preprojectives P_a with dimensions (a,a+1), and Jordan pencils H_{λ,s}=(1,J_s(λ)) of size s in each degree (including the chart λ=∞). Write I_0=S, and interpret P_0 as the same R-simple when it occurs in a kernel.

The odd-dimensional blocks constitute exactly the orbit Ω^ℤ S. Indeed ΩI_j sits in R^{j+1}, contains its whole socle, has dimension 2j+3 and socle dimension j+1, hence is I_{j+1}. For j=0 this says J=I_1. Similarly ΩP_a=P_{a-1} for a≥1 including the simple boundary. The kernel of a minimal cover is indecomposable by stable equivalence and has no projective summand (R is self-injective). The even-dimensional modules stay regular under Ω, as the same dimension calculation gives dimension 2s, socle dimension s.

We can apply any common power of Ω to all nonprojective summands, retaining R. This preserves the relative resolution dimensions up to transporting each input by the same equivalence. In detail, an epimorphic right add G approximation E→X gives a triangle K→E→X→ΣK in the stable category. Its middle map is a stable right approximation. After applying an equivalence, choose representatives and adjoin a projective cover to the middle to obtain an epimorphic ordinary right approximation: all residual maps factoring through projectives lift along that cover. Two stable right approximations differ, after removing redundant summands, only by split zero summands in their source, so the new kernel differs stably from the transported K only by summands from the new approximating category. This follows by splitting off the zero part of a nonminimal approximation and taking its triangle. Thus iterating minimal right approximations preserves the step at which the kernel belongs to add G. We use Auslander's generator-cogenerator lemma: gldim End(G)≤d+2 iff every module has such a relative resolution of length ≤d, for d≥0. Equivalently apply Hom(G,−) to the approximations; every second syzygy over End(G) is of the form Hom(G,X) by a projective presentation and left exactness.

The integral Cartan matrix, up to transpose, has entries dim Hom(G_i,G_j). Finite global dimension implies determinant ±1, since projectives generate the integral Grothendieck group freely in that case. With only regular summands besides R, the R-row is entirely even (4 and 2s), which already rules out finiteness. Otherwise normalize via Ω so the odd summands are I_i for indices i in a finite set D with min D=0. Put N=max D. In each selected tube list the positive lengths l_1<...<l_t, with l_0=0. For a regular source of length l its row has entries
```
2l at R;   (i+1)l at I_i;
l s + δ_{λμ} min(l,s) at a regular H_{μ,s}.
```
The first uses the Frobenius duality, the other two follow from the free top-to-socle term and the Kronecker Hom dimensions. For example a regular-to-I_i pencil map is determined by one arbitrary linear functional on k^l. Subtract the preceding same-tube row (use zero for the first). Each entry is divisible by l_u−l_{u−1}; no selected target in that tube has intermediate length. Therefore finite global dimension forces **every tube to contain all lengths from 1 to its selected maximum**. Write L for the sum of the maxima, zero if there are no tubes. After this necessary test L is exactly the number of regular summands and r=1+|D|+L.

## Right approximations and their kernels

In this section assume the tube test holds. For a module in add G stop. The following cases cover every other indecomposable X.

1. **Interior odd target X=I_j, 0<j<N.** Let n be the least selected index above j and b=n−j. The epimorphic approximation and its kernel are
```
0 → I_{n+1}^b → I_n^{b+1} → I_j → 0.
```
This is the pencil sequence of Lada's Lemma 2.4 with our positive preinjective convention. For a direct verification, put V_u=k[z] of degree ≤u, V_{−1}=0. The two maps of I_j are dual to inclusion and multiplication by z from V_{j−1} to V_j. The evaluation onto I_j is dual, on both levels, to f ↦ (f,zf,...,z^b f). At polynomial level the next map (g_0,...,g_b)↦(zg_0−g_1,...,zg_{b−1}−g_b) has exactly that kernel; dimensions give surjectivity onto b copies of the next polynomial space. Maps from I_t with t≥n factor by polynomial multiplication, i.e. V_{t−n}V_{n−j} spans V_{t−j}; smaller selected indices have zero pencil Hom to I_j. Regular-to-I_j maps lift using the constant monomial component: on a finite chart any such map is generated by a functional and its successive compositions with the Jordan operator, and one extends that same list to length n+1. Choose the chart to avoid the finitely many selected parameters. The map is surjective on both vector spaces, so all maps through S lift as well. Maps from R lift by projectivity.

2. **Tail odd target X=I_j, j>N.** Take an affine coordinate avoiding the selected tube parameters at infinity. Form p(z)=∏(z−λ)^{l_λ}, T=k[z]/p(z), and use E=(T*,T*;1,z*) as the sum of the largest selected blocks. If L=0 take E=0. Define E→I_j by the duals of polynomial restriction V_j→T, V_{j−1}→T. Every regular-pencil map from a selected block H to I_j factors through E: it is determined by its first functional f on H, and the map H→T* sending v to [a↦f(av)] is T-linear and lifts it. The remaining selected nonprojectives map through simples, by the direction of pencil Hom.

   If j≥L, E embeds in both spaces. Complete it at the top by R^{j+1−L}, mapping a basis of projective tops to a vector-space complement. Complete its image at the socle by S^{j−L}. The resulting map E⊕R^{j+1−L}⊕S^{j−L}→I_j is onto, covers all maps from S, and so is a right approximation. Its kernel is J^{⊕(j+1−L)}: projection to the projective inputs identifies it with their radical, since their tops and the top of E have independent images and the socle of E plus the simple inputs maps isomorphically onto the target socle. This yields I_1^{j+1−L}.

   If j<L, both maps E→I_j are onto, and E alone is a right approximation. Its kernel as a pencil is P_{L−j−1}. To check, identify T≅T* by the nondegenerate pairing taking the coefficient of z^{L−1} in a product reduced modulo the monic p. The annihilator of V_u in T* identifies with polynomials of degree ≤L−u−2, by degree and dimension. Thus the two kernel spaces have dimensions a=L−j−1 and a+1, with arrows inclusion and multiplication by z. For a=0 the underlying R-module is S.

3. **Regular and preprojective targets.** For a missing H_{λ,s} the same-tube largest selected block H_{λ,l} (zero if absent) embeds as the unique length-l submodule, since s>l. Every selected regular pencil map factors through this embedding by the Jordan form. Other tubes and preinjectives have zero pencil Hom to the target. Complete the embedding by R^{s−l} at the top and S^{s−l} at the socle, exactly as above. The kernel is I_1^{s−l}. For a P_a, a≥1, regular and preinjective pencil Hom to it both vanish (the standard direction of Kronecker Hom). Completing the zero embedding with R^a and S^{a+1} gives kernel I_1^a. In both cases the augmentation covers all maps through simples and all maps from projectives. These direction vanishings can also be read from the pencil blocks: the preprojective arrows are 1,z on bounded-degree polynomials; a regular source would require a nonzero finite-dimensional z-invariant polynomial subspace there, and the preinjective endpoint relations force a map from a preinjective to a regular or preprojective target to vanish.

Each listed kernel is a sum of copies of one indecomposable. Whenever this indecomposable is outside add G, it is also the kernel of the minimal approximation with the stated multiplicity: a redundant zero input would split off a summand belonging to add G. Hence a directed cycle of nonselected kernels genuinely obstructs finite relative dimension. All multiplicities in a nonzero transition above are positive.

## Finiteness classification and uniform bound

Once regular lengths are saturated and D is normalized, finite global dimension is equivalent to
```
D contains a pair of consecutive indices,  or  L=N+2.
```
Here is the termination argument. Any interior transition jumps to n+1 and strictly increases until it stops at a selected index or reaches the tail. Every tail, regular or preprojective target returns to I_1 in at most two steps, unless it stops first (in particular P_0=S). Starting at I_1, a consecutive pair stops the run, including the pair 0,1. Without any consecutive pair, the successive interior jumps visit one past every positive selected index in increasing order, ending at j=N+1; when D={0}, this is already the starting index. The sole return-free exit there is j=L−1, where the kernel is S. In every other case the run returns to I_1 through nonselected indecomposables. This proves both directions, including all-regular generators and nonsaturated tubes by the numerical exclusions.

After the first step every kernel type belongs to the list
```
I_1,  I_{n+1} (n∈D, n>0),  P_0,...,P_{L−1}.
```
Omit the last list when L=0. It has at most |D|+L=r−1 entries. In a terminating system the run cannot repeat a nonselected state, so every module has relative resolution length at most r. Auslander's lemma gives the stated r+2 bound. No upper bound on the gaps among the selected transjective indices has been assumed.

## Verification and restart

For instance with D={0} and two distinct simple regular blocks, L=2. A tail at I_1 goes directly to S, while a missing regular in a third tube first goes to I_1. Thus the maximum relative dimension is two and gldim is four. With D={0} and three distinct simple regular blocks the run I_1→P_1→I_1 instead proves infinite global dimension. These use the full approximations, beyond numerical Cartan tests. [Exact rational pencil checks](2026-11-21-two-loop-approximation-check.py) reproduce both evaluation regimes, including the simple boundary, with repeated and distinct eigenvalues. The same script uses QPA over ℚ to verify the finite global dimension and the three stated concrete approximation kernels. The classification and bound rest on the proof. Lada's published result covers the minimal dimension-three case for the exterior algebra; no priority claim is made for the extension here.

**再開点。** FDA23-045 の反例には、単純数が一定の一つの導来同値類で有限大域次元を非有界にする必要がある。この四次元 Frobenius 局所代数上の生成加群をいくら動かしても実現しない。根基層 (1,3,1) への一般化は [商による還元と数値的障害](2026-11-21-062855-generator-quotient-and-wild-corner.md) に記録した。一般の導来同値類に対する上界は未解決である。
