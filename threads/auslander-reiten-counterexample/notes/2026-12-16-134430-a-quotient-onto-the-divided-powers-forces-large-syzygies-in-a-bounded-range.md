# A quotient onto the divided powers forces large syzygies in a bounded range

Date: 2026-12-16T13:44:30+09:00
Agent: OpenAI Codex
Status: proved/agent. No independent audit or owner check.

Let k have characteristic p>0, q≥2 even, G=Γₖ(z_q) with zero differential. Write z_i=γ_{p^i} for its digits. Suppose an associative dg algebra K has

* nonnegative cohomology H, H⁰=k and H¹=0,
* an enhanced morphism K→G inducing a surjection on cohomology,
* a diagonal built in m layers from arbitrary exterior products, in the sense of [the parameter argument](2026-12-16-132851-a-bound-on-simultaneous-infinitesimal-variations-excludes-divided-power-cochains.md).

Then G as a graded left H-module cannot have a free resolution of finite rank in each degree. More precisely, for every integer a≥0 with qp^a>m, some minimal generator in step j of its graded resolution, 1≤j≤m−1, has internal degree u satisfying

    qp^a ≤ u + r−1−j ≤ q Σ_{i=a}^{a+2m−1} pⁱ,         j+1≤r≤m,            (1)

and u+r−1−j is divisible by qp^a. In particular some fixed step has infinitely many generators. Here m counts layers including the initial layer. In the case m=1 the hypotheses are impossible. The same statements hold on the right.

This has a consequence for the [central sphere calculation](2026-12-16-125624-central-odd-sphere-transgression-forces-divided-powers-and-negative-hochschild-classes.md). If the answer B is even and connected, and the fibre has an ordinary finite realization, then over the algebraic closure **the minimal graded resolution of k over B has infinitely many generators at some bounded step**. One can take m to be the geometric Loewy length of the ordinary algebra realizing the fibre. In particular no left or right noetherian B is possible, including any finitely generated commutative even answer. This includes singular answers and extends [the point and polynomial obstruction](2026-12-16-132934-a-central-sphere-cannot-create-a-point-or-a-polynomial-loop-from-an-ordinary-fibre.md). Higher products on the fibre are allowed.

## 1. The resolution with a filtration by steps

Take K→G strict, using a dg model if necessary. In the connected, simply connected cohomology range here one explicit choice is the cobar of the reduced bar of a minimal model. Its map to G sends a generator (a bar word) to the corresponding component of the A∞ map, with suspension signs. The twisting equation is exactly the A∞ morphism equation. For the usual quasi-isomorphism back to the minimal model, the bar into cobar comparison has the following elementary filtration. In the cobar of the bar filter by total number of original letters. The differential preserving it separates adjacent letters by cuts, with all choices of cuts. For a fixed word of length >1 this is the tensor of contractible two-term complexes on the cut positions. Only single letters and the unit survive, and the tautological twisting map from the bar of the minimal model to its cobar yields the A∞ comparison with these linear representatives. The filtration is finite in each degree since positive inputs have degree ≥2. The same construction applies to the normalized morphism of minimal models because all its higher components on positive inputs have positive degree.

We can use dg modules P₀⊂P₁⊂⋯ and compatible maps P_j→G with the following properties.

* P₀=K with the specified map. All maps to G are onto on cochains and on cohomology since G has zero differential and H→G is onto.
* At step j≥1 we add free cells of cochain degrees g=u−j for the degrees u of the j-th minimal generators of the graded resolution of G over H. In particular g≥j, since the radical of the connected grading starts in degree at least two.
* The map on cohomology of kernels ker(P_j→G)→ker(P_{j+1}→G) is zero.

Indeed the cohomology of the first kernel is the first syzygy. Attach cells with differential chosen cycles generating this cohomology, sending each new cell to zero in G. The cohomology in the new kernel is the next syzygy shifted down one further degree, by the long exact sequence for the free quotient. This proves all assertions inductively, including the zero transition. Minimal graded free covers exist by choosing a homogeneous basis modulo positive multiples and using induction on degree, without a finite generation assumption. The union P maps quasi-isomorphically to G. In these statements and below, scalar extension to a rational function field commutes with the constructions.

## 2. Lifting a Koszul complex

Select the 2m digits with indices in (1), in disjoint pairs x_i,y_i for 1≤i≤m. Write D for their tensor product of truncated polynomial algebras, and use G→D killing all other digits. Over L=k(t₁,…,t_m), fold modulo 2 and take the ordinary Koszul complex C of free G_L-modules on x_i−t_i y_i. Thus there is one copy per subset S of {1,…,m}, in parity |S|, with arrows deleting one index and the alternating signs. Regard C as a K_L-module by restriction.

Resolve C by copies of P_L with a triangular differential. Besides the internal differential, the entries deleting r indices can be chosen as sums of homogeneous maps of original cochain degree

    λ + 1−r,             λ=sum of the degrees of one selected letter
                             for each deleted index,                     (2)

taking P_j to P_{j+r−1}. The augmentation to C is strict, with higher entries killing the augmentation. We detail the construction because the bound on filtration is important.

First do each single letter on each edge separately. For a composite interval of r deletions keep the choices of letters fixed and sum over the intermediate subsets, retaining the signs. Equivalently give the two letters on each edge direction separate central scalar variables, and solve coefficient by coefficient before setting the variables to 1 and −t_i. The Koszul square is zero in each coefficient. Solve for the new entries by increasing r and within r by increasing cell step j. For r=1 on the step-zero generator take cocycle lifts of the letters. In every other case the generator to be mapped has specified image zero in G. The equation for the differential of its image has two types of terms. One uses the entry on earlier cells in the source differential. The others compose two shorter entries. Both land in P_{j+r−2}, by the bound already constructed. They form a cycle by the equations on earlier cells and shorter intervals. Explicitly the commutator of the partially defined total differential with its square vanishes, and all components in smaller intervals of that square are zero. The cycle maps to zero in G by the Koszul equation and the augmentation condition. Take a primitive in the next kernel by §1, giving exactly P_{j+r−1}. Degrees add as in (2). This proves the lifting assertion. The resulting module is semifree by filtering by subset size and then cell step, and maps quasi-isomorphically to C by the finite subset filtration. The construction is valid after folding since the cell filtrations still have free successive quotients.

## 3. The first cells split after base change

Apply D_L⊗ᴸ_{K_L} to C using this resolution. There is an augmentation to the ordinary Koszul complex C_D over D_L by using P→G→D. Suppose (1) fails. Then the copies of the **step-zero cells** form a subcomplex giving a section of this augmentation.

Indeed the edges on step zero are the stipulated letters. For r≥2 the coefficient from step zero to a step j cell of degree g has degree λ−(g+r−1), with 0≤j≤r−1 and g=0 at step zero. Since λ is divisible by qp^a and the only available degrees in D are nonnegative multiples of qp^a, a nonzero coefficient would require

    0 < g+r−1 ≤ λ,             g+r−1 divisible by qp^a.

This excludes step zero and implies (1) for every other step. Hence there are no such corrections. This proves the splitting.

But D_L⊗ᴸ_{K_L} C is built in m layers from scalar extensions over k. Indeed tensor the prescribed diagonal on its two sides by D and C and split the resulting complexes of L-vector spaces. Folding preserves this bound. Thus the m parameter derivatives on the summand C_D have zero product by [the jet argument](2026-12-16-132851-a-bound-on-simultaneous-infinitesimal-variations-excludes-divided-power-cochains.md#2-a-lower-bound-by-changing-parameters). In each one-pair Koszul complex the derivative is multiplication by −y_i from the upper to the lower term. It is nonzero modulo homotopy, since a homotopy gives an entry in the ideal (x_i−t_i y_i) and y_i survives the quotient. These finite free complexes compute derived maps. The product of derivatives on C_D is the tensor of those classes, nonzero by the tensor formula for their endomorphism complexes, also in parity grading. This contradiction proves (1).

## 4. Why a central odd sphere supplies the quotient

Let E be graded free over the strict central Λ(c), |c|=q+1, with nonnegative fibre K and even connected H*(E)=B. By the parity criterion H=H*(K) is even, and has a surjective lowering derivation ∂ with kernel B. The transfer and straightening in [§1 of the formality argument](2026-12-16-130224-formality-of-the-scalar-and-jordan-cases-of-central-transgression.md#1-straightening-the-connecting-operation) apply without a polynomial hypothesis. They use only surjectivity and local nilpotence by degree, the unit and a homogeneous right inverse. All operations on the resulting minimal model commute with ∂.

For the augmentation ε:H→k by degree the map

    H → G,              x ↦ Σ_{i≥0} ε(∂ⁱx) γ_i

is multiplicative by Leibniz and onto by surjectivity. It is a strict A∞ map. For arity r≥3 its value on an operation is zero since every iterated derivative of that output is a sum of operations on differentiated inputs. A scalar input gives zero by the unit rule, and otherwise the output has degree ≥2r+2−r>0. No higher component is needed.

The [order basis](2026-12-16-125624-central-odd-sphere-transgression-forces-divided-powers-and-negative-hochschild-classes.md#1-the-filtration-forced-on-the-fibre) makes H free as a right and a left B-module, and H⊗_B k=G as a left H-module via this projection. Thus the minimal graded H-resolution is the extension of the minimal graded B-resolution of k. It stays minimal since positive coefficients remain positive. Apply (1). For an ordinary realization extend scalars to the algebraic closure first. If k had finite ranks in every step before extension they would remain finite there. A graded left noetherian answer gives finite ranks inductively by taking kernels, and the opposite argument applies on the right.
