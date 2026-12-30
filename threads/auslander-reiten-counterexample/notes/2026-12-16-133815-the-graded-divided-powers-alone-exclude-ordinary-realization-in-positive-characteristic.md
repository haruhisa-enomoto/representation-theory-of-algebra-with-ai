# The graded divided powers alone exclude ordinary realization in positive characteristic

Date: 2026-12-16T13:38:15+09:00
Agent: OpenAI Codex
Status: proved/agent. No independent audit or owner check.

## 1. Statement and idea

Let k have characteristic p>0 and let q≥2 be even. There is no bounded complex of finite modules over a finite-dimensional ordinary algebra with graded derived endomorphism ring

    Γₖ(z_q) = ⊕_{a≥0} k γ_a,      |γ_a|=qa,      γ_a γ_b=binom(a+b,a) γ_{a+b}.

This includes every finite module and requires **no formality assumption**. There is even a uniform bound for initial segments. Write

    b=16m+4,                n=2mb+1                         (m≥1).

Suppose K is any associative dg k-algebra with no negative cohomology, and H*(K) agrees with Γ in degrees <q pⁿ, with all products in that range. Then its diagonal requires more than m layers of arbitrary exterior products in the sense of [the parameter bound](2026-12-16-132851-a-bound-on-simultaneous-infinitesimal-variations-excludes-divided-power-cochains.md). The same holds after field extension. Thus an ordinary realization requires geometric Loewy length >m even for this initial segment. One can equally apply the obstruction to a full dg subcategory of a smooth category. The constants below are chosen for ease of verification.

For the formal ring there is a short proof using pairs of digits. In each pair impose x=t y. The first variation is a nonzero extension and the tensor product of the variations is nonzero. Here higher multiplications need not respect the subalgebra of the chosen digits. We replace this construction by a family of twisted complexes. There are three ingredients.

1. Multiplication by a new high digit maps a smaller complex to a twisted copy of itself. The twists are triangular. A finite cyclic string of copies in characteristic p lets us use both x and y and insert the parameter on the last edge.
2. A higher operation can be made to lose only a bounded number of digits. A long borrowing chain would require it to erase too many. This gives a projection of the morphism equations to a complex built from a cubical torus.
3. On the universal cover the ordinary differential on this complex is exact below the top. This prevents the higher terms from killing the top class after a sufficiently large finite covering in each direction. That class is the product of the parameter variations.

We give details, in particular for nonconstant higher multiplications, arbitrary fields, and the finite-cover step.

## 2. Models and the number of digits

Choose a strictly unital minimal A∞ model on H=H*(K) over k, using a splitting of the cochain complex with the unit among the representatives. Write μ_r for products of degree 2−r. Use the quotient in degrees <q pⁿ. This is a strict A∞ quotient. An operation of arity ≥3 vanishes with a unit input and on positive inputs has degree strictly larger than each input. The quotient as a graded algebra is

    G = ⊗_{0≤j<n} k[z_j]/z_j^p,              z_j=γ_{p^j}.

Write w(a) for the digit sum of a in base p. Give z_j auxiliary degree one, so γ_a has auxiliary degree w(a). This grading is additive wherever multiplication is nonzero. By an A∞ change of coordinates with identity linear term we can arrange

    w(output) ≥ Σ w(inputs) − 2p(r−2)                       (1)

for every nonzero μ_r on basis inputs, r≥2, within the quotient. It will suffice to do this through arity 2m+1.

Here is the proof. In Hochschild arity r, cohomology in auxiliary degree below −pr vanishes. For one factor use the bimodule resolution with maps alternating

    z⊗1−1⊗z,              Σ_{j=0}^{p−1} z^j⊗z^{p−1−j}.

It is exact since in characteristic p these maps are multiplication by the difference and by its (p−1)-st power in the truncated polynomial algebra on the difference and one variable. The tensor product resolution has generators of auxiliary degree ≤pr in homological degree r. It computes the same bigraded groups as normalized cochains, since both are free graded resolutions and graded comparison maps and homotopies lift inductively. In the Stasheff equation expressing the Hochschild differential of μ_r, the smaller arities i,j have i+j=r+2. Their losses in (1) add to at most 2p(r−2). Thus components violating (1) are normalized Hochschild cocycles. On G all odd arities vanish by degree, and 2p(r−2)≥pr for r≥4. Remove the offending components by a normalized change in arity r−1 using the vanishing just proved. This does not affect smaller arities. Such a coordinate change lifts to H by extending the higher component by zero on out-of-range inputs. This proves (1).

We will work modulo 2 in the cohomological grading. Keep the original weight a of each γ_a as an additional way to follow entries. In an operation μ_r with output in G, the output weight is

    Σ a_inputs − (r−2)/q,                                   (2)

so a nonzero output requires q to divide r−2. The auxiliary digit grading is used only for (1).

## 3. Twisted complexes and variations

We spell out the formalism used below. Direct-sum folding of K modulo 2 preserves any diagonal bound, as in [the earlier argument](2026-12-16-132851-a-bound-on-simultaneous-infinitesimal-variations-excludes-divided-power-cochains.md#2-a-lower-bound-by-changing-parameters), now with the dg differential and parity signs. The folded minimal model maps by an A∞ quasi-isomorphism to the folded dg algebra. A finite twisted complex on the free generator is a finite sum of parity shifts with a strictly triangular odd matrix D satisfying

    Σ_{r≥1} μ_r(D,…,D) = 0.

The operations use matrix paths and the usual suspension signs. Morphism matrices have differential given by inserting one morphism between strings of target and source matrices. Its binary part is D_target h − (−1)^|h| h D_source. Products insert the indicated morphisms in order with any intervening strings of matrices. The sums are finite by triangularity. The A∞ identities with strings of D inserted give the differential, composition on cohomology, and the identity for the square of the morphism differential in the presence of curvature. In the latter identity the terms are insertions of the source or target curvature in addition to the morphism, with binary terms ± curvature times the morphism and ± the morphism times curvature. We use only their vanishing or the leading term.

For background see [Keller, §7, Twisted objects](https://arxiv.org/abs/math/9910179v2), local `references/items/arxiv/math-9910179v2/source/ainf.tex` lines 1804–2094. Here the following direct checks suffice also for the periodic convention. A quasi-isomorphism of A∞ algebras sends D to the sum of its components on strings of D. On morphisms insert one entry into such strings. This gives a quasi-isomorphism on the morphism complexes by the finite triangular filtration, since on successive quotients it is the linear component on each entry. Over the dg algebra the resulting objects compute their derived maps by these matrices, being built by a finite filtration by shifts of free modules.

Over L=k(t₁,…,t_m), differentiation of D in t_i represents the degree-one variation in the parameter argument. Indeed substituting t_i+ε in the entries gives a block triangular matrix with this off-diagonal block. Under the transfer to the dg algebra this goes to the derivative of the transferred differential by the product rule. The extension in the dg category is exactly the jet extension there, using the two constant copies on underlying free modules. Thus a nonzero product of m derivatives of D, computed with twisted products, excludes a bound of m on the diagonal. We use right modules here, which just exchanges the exterior factors in that argument.

## 4. Making a circle with two new digits

Choose weights and letters

    X_i=p^{(2i−1)b},         Y_i=p^{2ib},        x_i=γ_{X_i},    y_i=γ_{Y_i}
    (1≤i≤m).

Their successive ratios are p^b. The sum of all the weights is <pⁿ. We construct a twisted complex C indexed by subsets S of {1,…,m} and positions j=(j_i) in a product of finite cycles of lengths M_i. The parity of a summand is |S| modulo 2. An entry of its differential always deletes a nonempty subset I⊂S and has length r=|I|. Each term chooses one letter for every i∈I. Write e_i=0 for x_i and 1 for y_i. The term goes from j to j+e (zero outside I), and has weight

    Σ_{i∈I} ((1−e_i)X_i+e_iY_i) − (r−1)/q.                  (3)

Nonintegral weights give zero. Use the shift T_i sending position j_i to j_i+1, with scalar t_i on crossing from M_i−1 to 0. The scalar of each term apart from the crossing factors belongs to k, is periodic in each j_i with fixed period P_i a power of p, and is independent of the multiples M_i of P_i that we choose. The length-one part is the ordinary Koszul differential with entries

    x_i − y_i T_i,                                          (4)

using signs (−1) to the number of preceding elements of S. All these claims will hold simultaneously for all positive multiples M_i of P_i.

Start with the single free object. Suppose the complex up to i−1 has matrix D. For either z=x_i or y_i there is a unique triangular transformation D↦F_z(D) of the following kind. Require the even diagonal matrix z·1 to be closed from D to F_z(D). The binary term of the equation, in each entry deleting r old indices, is

    z (F_z(D)_r − D_r).

All other terms use only shorter entries and have z as an ordinary factor. Indeed the weight besides the weight of z is of the form (3) for the r old indices. This follows by adding (3) for the shorter entries and (2) for the operation containing z. It is positive and below X_i. Multiplication by z is injective there, and every basis element obtained after adding the weight of z is the product with z. This uses the absence of a base-p carry between the old weights and the new digit. Thus solve uniquely by increasing length, with F_z(D)_r equal to D_r plus a polynomial in shorter entries. The construction works as a triangular transformation on all matrices of the indicated shape. Its inverse is triangular too. Equivalently solve the closedness equation in the other direction.

If D satisfies the twisted equation so does F_z(D). Otherwise in the first nonzero length of its curvature apply the identity for the square of the differential to the closed z·1. Only multiplication of that curvature by z survives. The curvature in length r has old weight given by (3) with r−1 replaced by r−2, again below X_i, giving a contradiction. The inverse preserves solutions by the same argument with the two sides exchanged. All computations have indices below pⁿ and hence hold in the original minimal model. The polynomial formulas preserve the periodic shapes because in any decreasing path each old coordinate is used at most once, so all crossings give exactly the prescribed factors.

Set F=F_{x_i}^{−1} F_{y_i}. A triangular transformation acting by identity plus a function of shorter entries in each length has order dividing a power of p here. Indeed after an iterate fixes all shorter lengths its action on the next length is by translation, killed by a further p-th iterate. There are at most i−1 lengths, so one can use P_i=p^{i−1}, uniformly in all previous cycle sizes. For j modulo M_i, a multiple of P_i, put

    U_j=F^j(D),                     W_j=F_{x_i}(U_j).

Take the cone of the map from the sum of the U_j to the sum of the W_j with arrows x_i·1 to W_j and −y_i·1 to W_{j+1}, multiplying the last forward arrow by t_i. This is closed since W_{j+1}=F_{y_i}(U_j). The cone is twisted since no path can use two of these new arrows. Give the shifted source the new subset bit. The usual reordering of the cone signs gives (4), equivalently put the new index first in the Koszul order and permute later. This proves the assertions by induction, including the independence of the sizes. The sign changes used here depend only on subsets.

The derivatives of D have length at least one. Their product has just the length m term

    Z = ± y₁⋯y_m · (∂T₁/∂t₁) ⋯ (∂T_m/∂t_m)                 (5)

from the full subset to the empty one. Indeed a path of length >m is impossible and all m length-one derivatives must be used. This calculation uses the twisted binary product m−1 times. Each extra insertion would increase length. The coefficient is nonzero since the digits are distinct. In the next two sections we show that this cycle is not a boundary for large M_i.

## 5. The projection to a cubical complex

Use the strict projection to G for testing a putative boundary. Let δ be the twisted endomorphism differential. An arbitrary matrix entry from S to T has length l=|S|−|T|, possibly negative. For a basis coefficient γ_w, each term of δ inserting differential entries of combined length R≥1 raises l by R and changes w to

    w + (sum of the selected letter weights) − (R−1)/q.      (6)

Here the letters are those deleted on the two sides of the given matrix entry. Any index can occur at most twice. This is (2) applied to the entry and the differential terms (3). In particular R≤2m and the arity is ≤2m+1.

For d=m−2,m−1,m keep exactly the following coordinates of the endomorphism matrices, with projection denoted π_d.

* Require T⊂S, allowing equality. For each i∈S minus T choose one of x_i,y_i. Positions must go from j to j+e as in §4. Normalize the coordinate by the crossing scalars of these shifts, dividing out those factors.
* The basis element is γ_s times the product of the chosen letters, where s≥0 is an integer and qs+l=d. In particular s≤m. There are no carries, and the choices and s are determined by the weight.

Write C^d for these coordinate spaces. Then there are maps Δ:C^d→C^{d+1} for d=m−2,m−1 with

    π_{d+1} δ h = Δ π_d h                                   (7)

for h of parity d, and Δ²=0 on C^{m−2}. Here is the key check excluding contributions from all the other entries, including ones of negative length.

Suppose a term lands in the indicated target coordinates with residual weight s′. By (6) the input weight is

    w = s + Σ_{j=1}^{2m} c_j B^j,         B=p^b,    s=s′+(R−1)/q,

where c_j is the output multiplicity of the corresponding letter minus the inserted multiplicity. Thus −2≤c_j≤1 and 0≤s≤2m. If any c_j is negative, the block in base B at that position after borrowing is B−1, B−2 or B−3, since the incoming borrow is at most one. A negative leading block is excluded by w≥0. The digit sum of w in base p is therefore at least (b−2)(p−1). By (1) even the outer operation alone would give output digit sum at least

    (b−2)(p−1) − 2p(2m−1) > 2m.

The other inputs have nonnegative digit sum. But the target has digit sum ≤m+s′≤2m. Hence every c_j is nonnegative.

It follows that the inserted letters use a subset of the output letters, each once, and the remaining letters are exactly those of h. In particular the output path deletes each involved bit once between its endpoints. Any bit deleted to the right or left of h accounts for that deletion completely. On the other bits h must make exactly the remaining deletions. The position changes likewise subtract, so h has precisely the required indices. Finally qs+l=d. This proves (7). Surjectivity of the projections and δ²=0 give the asserted complex. The calculation explains why we needed control on **loss** of digits. Degree alone would have allowed borrow chains through all the gaps.

Write Δ=Δ₁+Δ₂+⋯ according to the increase R of l. The maps with R>1 use periodic coefficients and translations of positions by bounded distances, with no dependence on M_i except reduction modulo those sizes. Indeed the actual crossings, including those on the right of h, multiply to exactly the crossing factors for the output once the coordinates are normalized. There is no scalar left from t_i. Periodicity follows from §4.

For R=1, s is unchanged. At fixed s the length differential Δ₁ is part of the cellular cochain complex of a cubical product of m circles. To see this take one index. The two vertex functions u_j,v_j describe diagonal entries at the absent and present bit. The two edge functions describe entries going from present to absent with letter x_i or y_i. Formula (4) gives the coboundary

    (u,v) ↦ (v_j−u_j, u_{j+1}−v_j)_j.

With m indices this is the tensor product differential after the usual tensor sign on matrix units, since (4) is the Koszul differential, the letters are even, and distinct selected letters multiply without carries. We may use the full cellular complex in lengths 0 through m whenever we compute with this leading differential. In the three displayed degrees only the lengths with qs+l equal to the indicated degree are taken.

The vector π_m Z in (5) is a single top cell with nonzero coefficient ±1/(t₁⋯t_m) after normalization. In each direction it is on the second edge at j_i=M_i−1.

## 6. Exactness on a cover and survival at finite size

We prove directly that the cell above cannot lie in Δ C^{m−1} if M_i=P_i N with N a power of p larger than m+1. Replace the cycles by their integer covers, using finitely supported arrays. Write

    R₀=L[τ₁^{±1},…,τ_m^{±1}],                I=(τ₁−1,…,τ_m−1),

where τ_i translates by P_i positions. Every coordinate space on the cover is finite free over R₀. The maps Δ are R₀-linear by the periodicity just proved. Passing back to size P_i N is reduction modulo ((τ_i−1)^N)_i since τ_i^N−1=(τ_i−1)^N. The lifted Δ satisfies Δ²=0 in the three degrees under consideration, since this holds on all finite cycles and a nonzero Laurent polynomial has nonzero reduction for sufficiently large N. The top cell in (5) can be lifted at positions −1 in all directions, independently of N. Denote this lift by z.

On the cover, in each direction the leading cellular cochain complex splits into contractible pairs and the two-term complex with differential τ_i−1 up to a unit. This follows by successively eliminating internal vertices of the interval of 2P_i edges, leaving its two endpoint values identified by translation. Hence the leading complex for m directions splits into a contractible complex and the cochain Koszul complex on τ_i−1. Evaluation at τ_i=1 followed by summing oriented top cells kills both leading boundaries and I times top cochains and takes z to a nonzero scalar.

We use the following elementary precision estimate. In length l<m, if Δ₁ h∈I^a with a≥1, one can write

    h = Δ₁ g + h′,                         h′∈I^{a−1}.

It holds immediately on the contractible summands by the contracting homotopy. On the Koszul complex consider successive degrees 0 through a−2 in the variables τ_i−1. The associated polynomial Koszul complex is exact in cochain lengths <m, as follows by tensoring the one-variable complexes over L. At each degree the leading term of h is closed there and can be subtracted by a boundary from one lower polynomial degree, with a zero closed term required at polynomial degree zero. Lift these finitely many subtractions over R₀. This proves the estimate, with g=0 if l=0.

Suppose Δ h=z modulo the finite-cycle relations. Lift h to the cover. Then Δ h=z modulo I^N. Work from the lowest length l up to m−2 in h. If the congruence holds modulo I^a after the lower lengths have been removed, then Δ₁ h_l belongs to I^a by looking at output length l+1. Apply the estimate. The g used there is in degree m−2 since it has the same s and length l−1. Subtracting Δ g from h changes no image because Δ²=0. Drop the remaining error of order a−1 in that length, at the cost of one unit of precision. Lengths absent by the congruence qs+l=m−1 require no step. After at most m such steps there remains

    Δ₁ h_{m−1} = z  modulo I.

The sum of oriented cells gives a contradiction. Thus π_m Z is not a boundary and by (7) neither is Z.

This proves the m-fold nonvanishing. Section 3 and the diagonal upper bound prove the theorem. The argument uses no bound on the dimension or amplitude of the complex realizing the prescribed products.

## 7. Scope

The earlier [graded restrictions from stabilization and the all-ranks functor example](2026-12-06-115528-ordinary-obstructions-for-the-divided-power-cochains-of-a-loop-space.md) concern this same ring. The theorem here rules out all finite ordinary realizations of that graded ring. It is consistent both with the finite Schur algebra stages there and with finite approximations of a loop space. As the agreement range increases their geometric Loewy lengths have to grow. This also explains a distinction for the ARC mechanism. In characteristic zero the divided powers on one even generator are polynomial. In characteristic p the obstruction already holds for the graded multiplication before imposing a sphere action, an infinite-grade condition or any regular dual comparison.
