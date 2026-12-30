# A finite algebra realizes the gluing space even when it cannot realize its paths

Date: 2026-12-16T15:07:41+09:00
Agent: OpenAI Codex
Status: proved/agent. No independent audit or owner check.

Let q be an integer. Write B=BS¹ and use the [gluing model](2026-12-16-145600-the-same-three-sphere-at-the-two-ends-of-the-integral-arc-construction.md) P_q=B∪ʰ_Z B for the endomorphisms of the ARC extension. Write

    E_q=B×ʰ_{P_q}B,              F_q=∗×ʰ_{P_q}B

as in the [calculation of the paths](2026-12-16-150151-twisted-divided-powers-are-the-cohomology-of-paths-in-the-arc-gluing-space.md). Let k be a field. By finite realization here we mean a quasi-isomorphism of associative dg algebras, allowing zigzags, to the derived endomorphisms of a bounded complex of finite modules over a finite-dimensional ordinary k-algebra.

The following are equivalent.

1. C*(F_q;k) has a finite realization.
2. C*(E_q;k) has a finite realization.
3. Either char k=0, or char k=p>0 and p divides q.

For F_q even replacing the cochains by **any enhancement** of their graded cohomology cannot change a negative answer. For E_q we prove the negative answer for the actual cochains. All positive answers can be realized with a single module, even with vanishing derived maps to the regular module. In contrast **P_q itself has a finite realization for every q over every field** by the marked extension, with the same regular vanishing. In particular the result gives a sharp distinction in positive characteristic between the classical path fibre ΩS³ and the polynomial fibre ℂP^∞ of the integral construction.

## 1. The first digit may have a different size

Suppose char k=p>0 and q is nonzero in k. Let h be its order, so 1≤h≤p−1. The [path computation](2026-12-16-150151-twisted-divided-powers-are-the-cohomology-of-paths-in-the-arc-gluing-space.md#3-product-and-operators) gives H*(F_q)=Γ_q, with basis e_n of degree 2n and Gaussian product. As a graded algebra this is

    k[w]/w^h ⊗ ⨂_{j≥0} k[z_j]/z_j^p,                |w|=2, |z_j|=2hp^j.     (1)

For h=1 omit the first factor. Indeed when h>1, expand (X+Y)^n with YX=qXY. At n=h the intermediate Gaussian coefficients are zero by the factorial formula since the denominators are units. Now X^h,Y^h commute with both letters. Writing n=ha+b, 0≤b<h, we obtain the ordinary binomial expansion in a and the Gaussian one in b. Dualizing gives (1), using the same argument with p-th powers for the ordinary coefficients. The named letters can be taken to be e₁ when h>1 and e_{hp^j}. There is a single basis vector in each weight n, given by writing n in these digits.

No enhancement of (1) has a finite bound on the layers of the diagonal by arbitrary exterior products. Here are the changes to the [proof for ordinary divided powers](2026-12-16-133815-the-graded-divided-powers-alone-exclude-ordinary-realization-in-positive-characteristic.md), with its notation for the twisted complexes. They give the assertion already for agreement in degrees <2hp^n, where b=16m+4 and n=2mb+1, for excluding m layers.

* The quotient in that range is the tensor of the displayed factors through j=n−1. Its auxiliary grading on weight ha+c for 0≤c<h is the base-p digit sum of a plus c. The Hochschild estimate in §2 of that proof is unchanged. For w use the two-periodic bimodule resolution with maps w⊗1−1⊗w and Σ_{j<h}w^j⊗w^{h−1−j}. The second is killed by the difference, generates a space of dimension h by multiplying by w on one side, and the cokernel of the difference has dimension h. This proves exactness by ranks. The auxiliary degrees of generators in step r are ≤pr since h≤p. Thus the loss bound 2p(r−2) and the strict A∞ truncation still hold.
* In §§3–4 use weight one for degree two, and X_i=hp^{(2i−1)b}, Y_i=hp^{2ib}. Adding the next letter to a smaller weight remains carry-free, so multiplication by that letter is injective and accounts for the whole component. The triangular transformations of the twisted differentials, their periods and the top derivative product use exactly those facts. The shifts of weights in that proof use 2 as the degree of one weight, independently of q here.
* In §5 a putative incoming weight is s+h Σ c_j(p^b)^j, with 0≤s≤2m and −2≤c_j≤1. Its ordinary base-p part after division by h and rounding down is ⌊s/h⌋+Σ c_j(p^b)^j. A negative c_j forces the same long borrow with digit sum ≥(b−2)(p−1). The residual digit sum of an output of weight s′ is ≤s′. Thus the same inequality excludes all negative coefficients. Use the residual basis monomial in (1) times the selected letters for the projected coordinates. Multiplication by each new selected letter is then literally the coefficient one in those coordinates.

This leaves the cubical complex, periodicity and finite-cover proof of §6 unchanged, including the nonvanishing of the product of m parameter variations. Since m is arbitrary this proves the assertion. The [diagonal bound by geometric Loewy length](2026-12-16-132851-a-bound-on-simultaneous-infinitesimal-variations-excludes-divided-power-cochains.md) now rules out every ordinary realization in this case.

The proof of the digit assertion also works with a parameter in any field of characteristic p of finite multiplicative order h prime to p. For h>p one may replace p by max(p,h) in the loss bound and take b sufficiently large in the borrowing inequality. Only the prime-field version is needed for integer weights.

## 2. Letting the first endpoint move

We give a reason the obstruction persists on E_q. This uses the cochains and the maps, even in cases where the graded ring of E_q is reduced.

Suppose E→B=BS¹ is a map with fibre F, and the action

    F × ΩB → F

is homotopic to projection. Model F→E by the pulled-back principal circle bundle, so the same condition concerns its circle action. Put K=C*(E;k), L=C*(F;k). Then the L-bimodule L is a summand in the derived category of

    L ⊗ᴸ_K L.                                                             (2)

Here is a direct argument. The natural map from (2) to C*(F×_E F;k) is induced by the ordered product of the pullbacks. It is a map of L-bimodules with the actions from the two projections. To check it is a quasi-isomorphism in the case at hand, take the normalized cocycle x for the universal Chern class and pull back to E. On F take a cochain θ with dθ the pullback of x, obtained from the universal contractible bundle. It restricts to a generator on the circle, by transgression for the universal bundle. The two-cell right K-module K⊕uK, |u|=1, du=x, maps to L by 1,θ on generators. It is a quasi-isomorphism because H*(E_q) is free over k[x] and H*(F_q)=H*(E_q)/(x) by the [word basis](2026-12-16-150151-twisted-divided-powers-are-the-cohomology-of-paths-in-the-arc-gluing-space.md#2-a-basis-made-of-changes-in-chern-class). More generally this two-cell comparison follows by the circle Gysin sequence, with integration of θ times a pulled-back cocycle giving the edge class of the cocycle when the product by x is exact. After tensoring with L the second generator can be made closed by subtracting 1⊗θ. It maps to the difference of the two θ's, which restricts to a generator on the first fibre over the second factor. This proves the comparison by the product description F×_E F≅F×S¹. The cochain map on the derived tensor is obtained before this test by passing from the bar to the ordinary balanced tensor and then taking the ordered product.

Under this description the two actions are by projection and by the circle action. The assumed homotopy identifies this bimodule with the one using projection on both sides. Explicitly take cochains on the product with an interval, fixing the first projection and using the homotopy for the second map. Both endpoint evaluations are bimodule quasi-isomorphisms. With two identical projections the diagonal L is a retract by projection and the unit section. This proves the summand assertion. It suffices here to impose the free cohomology and reduction hypotheses used in the direct test.

For E_q the fibration to B is pulled back from B→P_q, with its homotopy fibre F_q. The action of ΩB on F_q is therefore obtained by first mapping to ΩP_q, as is also immediate by concatenating a based loop onto a path. The map ΩB→ΩP_q is null. Indeed ΩB≃S¹ and π₂(P_q)=0. For the latter, P_q is simply connected and H₂(P_q;ℤ)=0 by Mayer–Vietoris, since x and y give an integral basis of H²(Z) and Z has free second homology. Thus (2) splits in the required way.

If the diagonal of K has a finite bound, extension on both sides to L gives the same bound on (2), hence on the diagonal of L, exactly as in the [parameter argument](2026-12-16-132851-a-bound-on-simultaneous-infinitesimal-variations-excludes-divided-power-cochains.md). This contradicts §1 whenever p does not divide q. In particular no smooth dg category with a finite construction of its diagonal by exterior products can have these cochains as a full corner either.

## 3. Realizations on the other side

Suppose first that every [i]_q is invertible for i>0. This includes p dividing q and characteristic zero with q≠−1. The two endpoint classes give an equivalence on cochains from B×B to E_q in the contravariant direction, since (5) of the [product computation](2026-12-16-150151-twisted-divided-powers-are-the-cohomology-of-paths-in-the-arc-gluing-space.md#3-product-and-operators) is an invertible triangular transformation. Likewise the terminal class gives a cochain equivalence from B to F_q. A polynomial generator of degree two maps to any cocycle representing the generator of H²(B), giving associative formality. Products give tensor products up to quasi-isomorphism. For instance the shuffle on normalized chains respects the Alexander–Whitney diagonals, by splitting a shuffle at its cut into its two shuffles with the tensor permutation sign. Dualize, using the natural inclusion of the tensor of cochains into the dual of the tensor of chains, a quasi-isomorphism by degreewise finite-dimensional cohomology. Thus one needs only polynomial rings in one and two variables. A simple of the radical-square-zero oriented two-cycle has polynomial self-Ext on one generator of degree two by its periodic resolution, hence the same formal enhanced algebra. Tensor products of these simples and algebras give the two-variable answer by tensoring resolutions.

It remains to consider q=−1 over characteristic zero. Then

    H*(F_{−1})= k[y,z]/(y²),           H*(E_{−1})= k[x,y,z]/(y²−x²),
    |x|=|y|=2,     |z|=4.

Indeed y²=x² by (5) in the path calculation. Take z=e₂ and filter by its word index as in that calculation. The Gaussian coefficient multiplying e_{2a+2} in e₂ e_{2a} is a+1, and the one multiplying e_{2a+1} in e₁ e_{2a} is 1, by the binomial expansion with anticommuting letters. The displayed monomials with y exponent ≤1 thus give triangular bases. The same description follows for F by setting x=0. In fact F_{−1}≃S²×ΩS⁵. In the [fibrewise join over BSU(2)](2026-12-16-145600-the-same-three-sphere-at-the-two-ends-of-the-integral-arc-construction.md#3-one-parameter-suffices-even-up-to-homotopy), taking homotopy fibres of B→P_{−1} reduces to taking the homotopy fibre of S²→S⁵ between fibres over the same base, and this map is null.

Both cochain algebras are formal over ℚ. Take commutative rational cochains as in [Félix and Halperin](https://arxiv.org/abs/1708.05245v1), local `references/items/arxiv/1708.05245v1/source/arxiv-source.tex` lines 220–223. Adjoin an odd generator of degree three to the polynomial generators, with differential the displayed quadratic relation. This maps to the cochains by representatives and a primitive and maps onto the cohomology ring by zero on the odd generator. Both maps are quasi-isomorphisms since the relation is regular. Extending coefficients to k gives the same assertion by finite type.

To realize the common polynomial factor k[z], use the simple of a radical-square-zero oriented four-cycle. The other factor for F is realized by the constant module on a finite face poset of S². Indeed its simplicial diagram resolution gives ordinary cochains of the barycentric subdivision with cut product, or use the incidence algebra of the boundary of a tetrahedron. Its self-algebra is formal also by degrees on a strictly unital minimal model.

For the remaining factor of E change coordinates to a=y−x,b=y+x. We need k[a,b]/(ab). Here is a small direct realization. Take two copies A,D of the radical-square-zero two-cycle with vertex simples U,V, and the triangular algebra with upper-right bimodule A⊗ₖD. Use inflated U at the first vertex and V at the second. The derived maps are polynomial k[a],k[b] at the two endpoints, zero in reverse, and a single k in degree one forward. In fact induction of U from A is (U,U⊗ₖD) with kernel (0,U⊗ₖD) of its projection to (U,0). Induction is exact and preserves projectives, and this kernel is a copy of the regular D-module on the second vertex. This proves the assertions by adjunction. After choosing polynomial cocycles the mixed bimodule compares to k shifted by one via the free Koszul resolution on a,b. Send its first generator to the chosen class and lift successively, possible since all higher cohomology there is zero. The endomorphisms of the nonsplit extension therefore have diagonal k[a]⊕k[b], with differential the difference of augmentations into the sole off-diagonal k in degree one, as in the [general extension calculation](2026-12-16-131903-the-integral-axes-and-the-cubic-path-fibration-have-a-common-q-de-rham-model.md). The kernel on the diagonal is a quasi-isomorphic algebra and equals k[a,b]/(ab). Tensor with the four-cycle realization to finish.

Finally any such ordinary module can be tensored with the [integral scalar witness](2026-12-12-101932-two-polynomial-extension-rings-give-a-type-ii-witness-over-every-field.md) over k. This keeps its enhanced endomorphisms and makes all derived maps to the regular module vanish by Künneth. This optional step uses the already constructed ARC example. It plays no role in either the obstruction or the positive finite realizations themselves.
