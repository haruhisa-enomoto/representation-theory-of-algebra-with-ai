# Seven singular generators and an infinite family of bricks in the 630-dimensional exterior corner

Date: 2026-12-02T08:19:32+09:00
Agent: finite_side
Status: proved/agent for the structural reductions, the pencil and its all-multiplicity consequence, using exact rational QPA calculations for the stated finite Hom dimensions, resolutions and Cartan blocks. This gives no asymmetric algebra. All endomorphism algebras use ordinary composition.

Write R for the Z/6-graded cover of the rational exterior algebra on x,y,z, of degrees 4,1,1. In a coordinate module M_F(g), the top is at g, the letters in F act freely and the rest act by zero. Write S_g for the simple and X_g for the quotient free only on x. Let H=End_R(G), with G the sum of all 48 coordinate modules. Delete the summands

    S₀, S₁, S₃, S₅, X₁, X₃, X₅

to get G₀. Set C=End_R(G₀) and h=Hom_R(G₀,−). The finite-global-dimension algebra H has dimension 750. Its corner C has dimension 630, both regular dimensions six and 41 primitive labels. Both ambient resolutions of every retained regular primitive use only retained labels, by the three-factor coordinate resolutions.

## Singular generators and the seven singleton tests

All seven omitted modules W_Y=h(Y) are Gorenstein-projective over C. Indeed write C=eHe. Each retained projective e_iH has an ambient injective coresolution consisting entirely of retained injectives I_k=D(He_k). It restricts to an ordinary injective coresolution over C. For an arbitrary ambient projective P, restriction identifies

    Hom_C(Pe,I_k e)=D(Pe_k)=Hom_H(P,I_k).

Hence Ext_C^{>0}(Pe,C)=0, proving the assertion since C is Iwanaga–Gorenstein. These seven objects generate T=D_sg(C), because any C-module lifts to an ordinary H-module by tensoring with eH and a bounded H-projective resolution restricts to sums of C-projectives and the seven W_Y. Grading here means the actual six vertex labels, with no infinite-dimensional modules involved.

As G₀ contains R, h is fully faithful on ordinary R-modules. Its values on coordinate modules therefore have stable Hom given by ordinary maps modulo factorizations through add(G₀). For maps between missing generators any intermediate coordinate free on y or z contributes zero: the image of the incoming map is divisible by that letter and the outgoing map kills it. Remaining retained coordinates have even top and are supported in the even x-orbit. Among the omitted objects they can only have maps to or from S₀, and no factorization of its identity is possible. Consequently the degree-zero stable endomorphism ring of the seven generators is Q times the Auslander algebra of the radical-square-zero three-cycle on odd grades. Its dimension is 1+3·5=16.

Restoring a single Y gives End_C(C⊕W_Y)=End_R(G₀⊕Y). All old regular primitives have finite projective dimension on both sides, by the general Gorenstein-projective marking result. In fact their original cubical resolutions remain minimal: they already avoid every omitted label that these enlargements could restore, when obtained by restriction of the full H-resolutions.

| Added mark | Algebra dimension | Left regular dimension | Right regular dimension |
| --- | ---: | ---: | ---: |
| W_(S₀) | 645 | 6 | 6 |
| W_(S₁), W_(S₃), or W_(S₅), one at a time | 643 | infinite | infinite |
| W_(X₁), W_(X₃), or W_(X₅), one at a time | 649 | 7 | 7 |

The full cubical resolution of the injective at S₀ avoids every still-missing coordinate, on both sides. For each odd S_g the new column of each reciprocal rational graded Cartan transition has a denominator with an odd factor at grading parameter 2. The JSON records individual finite witnesses. For X_g every term of its four-step full resolution is retained except the last, X_(g+4), respectively X_(g−4) in the opposite calculation. QPA minimal approximations resolve this term in exactly three further steps in all six cases. The splice is minimal, since the map out of the unresolved indecomposable is a monomorphism into a projective, and a split component of its composite with a projective cover would give a projective direct summand of that indecomposable. The old maximum is six. These arguments certify the actual values in the table. The finite/infinite singleton conclusions (irrespective of equality of precise degrees) also hold for every suspension of the corresponding mark, by the stable-category approximation test. For the three lines, the relative third syzygy of W_(X_g) is W_(X_(g+2)); all intermediate syzygies have dimension distinct from the original lines after lifting to R. They lie on a single orbit of exact length nine.

## A pencil of pairwise orthogonal bricks in the singular category

Put A=W_(S₁) and B=Ω_C W_(S₀). Exact ordinary right approximations in the 630 generator and their duals give

    End_T(A)=End_T(B)=Q,    dim Hom_T(A,B)=2,
    Hom_T(B,A)=Hom_T(B,ΣA)=Hom_T(ΣA,B)=0.

They also give dim Hom_T(W_(S₁),Ω²W_(S₅))=3. For the finite calculation of stable Hom, an ordinary left approximation i:X→P provides the formula

    dim stable-Hom(hX,hY)
       = dim Hom_R(X,Y) − dim Hom_R(P,Y) + dim Hom_R(coker i,Y).

Here i is injective because the generator contains the injectives of R, and every factorization through a retained summand factors through i. A right approximation p:P→X gives the ordinary Ext¹ formula with the terms Ker(p), P and X as sources of Hom into Y. Iterate to get the indicated shifts. The script gives every seven-by-seven stable Hom table in degrees −3 through 3.

For each line Qf in Hom_T(A,B) take the cone L_f of f. Any map L_f→L_g induces a commuting pair of endomorphisms of A,B. To see this, first lift its restriction on B to an endomorphism of B, which is possible since Hom(B,ΣA)=0, and unique since Hom(B,A)=0. Exactness of the target triangle then supplies the scalar on A. Completing the square to a triangle gives the original map: the difference factors through ΣA, and Hom(ΣA,L_g)=0 by Hom(ΣA,B)=0 and injectivity of composition of a scalar with g. Conversely a commuting scalar pair gives a morphism of cones. This proves End_T(L_f)=Q and Hom_T(L_f,L_g)=0 for distinct lines. Thus the singular category of C has infinitely many indecomposable objects over Q.

To obtain ordinary representatives, take the relative kernel B' of the cover of S₀ with respect to G₀. It has two top vectors at grade 0 and two socle vectors at grade 1 plus one at grade 4. In suitable bases x sends both top vectors to minus the grade-4 generator, y sends the first to one grade-1 generator and z sends the second to the other. A map S₁→B' is an arbitrary vector in the grade-1 socle. Push it out along a left minimal G₀-approximation of S₁, then discard retained direct summands. This computes the cone in T: the stable Gorenstein-projective category uses the same pushout along an embedding in a C-projective. To spell out the comparison, a Gorenstein-projective over C is represented as a kernel of a map between projectives, so it is h of its restriction back to R by left exactness of Hom_R(G₀,−). In particular a left minimal C-projective approximation of h(S₁) is an inflation with Gorenstein-projective cokernel, and under restriction its cokernel and pushout are precisely the displayed ordinary ones. Applying h recovers the exact pushout extension.

The two coordinate-axis points have dimension vector (3,2,0,0,1,0) after stripping. A nonaxis point has dimension vector (2,1,0,0,1,0) and an ordinary representative with matrices at source 0

    x=(1,1)ᵀ,   y=(1,0)ᵀ,   z=(0,λ)ᵀ,   λ∈Q*.

All other arrows vanish. Scaling y and z independently fixes G₀ (each coordinate summand is isomorphic to its rescaling) and acts on the two socle lines of B' with independent weights. It is therefore transitive on nonaxis points; exchanging y and z swaps the two axes. Distinct λ give zero ordinary Hom: commutation with y,z forces a diagonal map on the top, while x equates its diagonal scalars, and the remaining equation forces them both to vanish for unequal ratios.

## Every finite nonempty pencil marking has two infinite sides

Let r distinct points of this fixed rational pencil be marked simultaneously, keeping the old regular generator. Every old primitive injective has finite projective dimension on each side, and every new primitive injective has infinite projective dimension on each side. A single nonaxis mark gives dimension 670; a single axis gives 692. More generally the dimension is 630+40n+62a, if n nonaxis and a axis points are chosen. Cross Hom between distinct marks is zero, by the preceding equations for two nonaxis marks and the three representative calculations otherwise.

Here is a uniform certificate, including selections of arbitrary cardinality. Let C(t) now denote the graded Hom Cartan matrix of the enlarged generator, with rows as sources. Give maps their usual exterior-length degree. The new ordinary modules have top in degree zero, socle in degree one. At t=2 the old 41-by-41 block is invertible. In computing C(2)⁻¹C(1/2)ᵀ, or C(2)⁻ᵀC(1/2), eliminate the old block in the linear system on the new columns. The resulting denominator and numerator are respectively

    I_r−(136/715)J_r,      I_r−(472/715)J_r,

where J_r is the matrix of ones. The verifier computes both matrices for three simultaneous types (a nonaxis and both axes), including every ordinary Hom and every graded component involving the new marks. Old profiles are constant within a type because the torus preserves the grading. For two distinct nonaxis marks the raw off-diagonal is zero, whereas the raw diagonal of a nonaxis mark is one. This subtracts one on passing from its diagonal to any distinct nonaxis cross term in each matrix, yielding exactly the displayed formulas for arbitrary r. The new block of both solved systems is

    I_r+[336/(136r−715)] J_r.

The denominator is odd. It cannot divide 336, since its absolute value is at least 35 and the odd part of 336 is 21. Thus every diagonal has a reduced denominator with an odd divisor. A finite graded projective resolution would give coefficients in Z[t,t⁻¹] and hence dyadic transition entries at 2. For an ordinary finite resolution, the minimal projectives have graded lifts, giving the same condition. This proves both infinite assertions for every added label in every finite nonempty selection. Other mixed singular modules in this category remain possible.

## A seven-vertex dg model of the whole singular category

The algebra in degree zero, of dimension 16, does not determine the singular category. An exact presentation of T is per(B)/D_fd(B), where B is the following seven-vertex dg tensor algebra. In the ordinary length grading of the full Auslander cube H, give an exterior-degree m map from (F,g) to (K,h) the length 2m+|F|−|K|. Each one-coordinate irreducible then has degree one. The factor algebras of dual numbers' Auslander generators are quadratic Koszul, as their explicit simple resolutions are linear. Tensoring, fine bicharacter twisting and finite-degree pushdown preserve those linear resolutions, so H is Koszul.

Let E be the block on the seven omitted simples of the ordinary graded Yoneda algebra of H, with ordinary Yoneda product. Take one free B-generator in degree 1−n for each basis element dual to Eⁿ, n≥1, respecting source and target in the customary dual quiver convention. Its differential is the cobar differential dual to products of two positive-degree elements in E. Equivalently start from the cobar algebra on the Koszul dual coalgebra of the FULL cube and delete all retained vertices, so path terms of a differential are kept precisely when the intermediate vertex is omitted. The ordinary Koszul resolution shows that the full cobar map is a quasi-isomorphism to H. Kalck–Yang's dg-quiver deletion theorem and their singularity-category comparison give the asserted equivalence. The finite-dimensional Iwanaga–Gorenstein corner has idempotent-complete singular category, so there is no qualification up to direct summands here. Source: Martin Kalck and Dong Yang, “Relative singularity categories II: DG models,” arXiv:1803.08192v1, source lines 929–942 and 1073–1076.

The degree dimensions of E in degrees 0,…,6 are (7,6,7,4,10,6,4), obtained directly from the tensor resolutions. For source (f,g) with f=0 for a simple and f=1 for an x-line, choose x-step i=0,1,2 for f=0 or i=0,1 for f=1. Its resulting x-coordinate is free exactly when i=1 for f=0 or i=0 for f=1. A zero-to-two simple x-step, or a one-step from a free x-coordinate, adds 4 to the grade. For each of y,z keep degree choices 0,2, since the target must have these coordinates killed, and add 1 to the grade for each 2. Count terms by total resolution degree retaining only targets among the seven. This gives 37 positive Ext basis vectors, hence 37 dg arrows. This describes the whole singular category by a small model; the singleton and pencil results classify the given markings, not all objects of this category.

## Reproduction

 [Reproduction command and certificate](../../../results/gorenstein-symmetry-counterexample/singular-pencil.md). The reference execution used qpa-rust 0.2.1 and SymPy 1.14.0 over Q, with ordinary right modules, row-source Hom matrices, and zero-based grade and bitmask labels. The JSON includes the exact six line-resolution traces, singleton pole entries, seven stable Hom tables and the polarized Schur coefficients. The arbitrary-r conclusion is the algebraic argument above.
