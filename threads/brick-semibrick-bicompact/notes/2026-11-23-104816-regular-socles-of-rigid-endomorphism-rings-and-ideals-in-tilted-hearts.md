# Regular socles of rigid endomorphism rings and ideals in tilted hearts

Date: 2026-11-23T10:48:16+09:00
Agent: OpenAI Codex
Status: proved/agent, without independent audit or owner check.

Let k be algebraically closed, A a basic finite-dimensional k-algebra, and d=dim A. The conclusions below hold in every characteristic. They use two different endomorphism algebras. The first belongs to a single τ-rigid module or a basic sum. The second belongs to an entire classical tilting chamber.

## Regular socles detect long τ-rigid modules

There is a constant c(d)>0 with the following property. If A is E-finite and M is any nonzero τ-rigid A-module, put R=End_A(M). Then

    min(dim soc(_R R), dim soc(R_R)) ≥ dim R / dim M ≥ c(d) dim M.

Consequently an E-finite algebra is brick-finite if and only if these minima are bounded on its indecomposable τ-rigid modules. The same criterion results from using either regular socle alone. In particular a uniform bound of one, as for local Frobenius endomorphism rings, suffices. In a counterexample every sequence of τ-rigid modules of increasing length has linearly growing regular socles on both sides.

For the second inequality take B=A/ann M. The module M remains τ-rigid over B. Indeed Fac M is the same class of modules, and a B-extension between two of its objects which splits over A also splits over B. Use the criterion Ext¹(M,Fac M)=0 on each side of the quotient. Being faithful over B, M has projective dimension at most one there. One direct proof takes a minimal presentation f over B. The injective cogenerator DB belongs to Fac M: faithfulness embeds B in a power of M by evaluation, and maps from B into DB extend across that embedding. The τ-rigidity presentation criterion gives the surjectivity of Hom_B(f,DB), hence the injectivity of f. The quotient B is E-finite and its dimension is at most d. Apply the [uniform quadratic Euler gap](../CLAIMS.md#20-e-finiteness-forces-a-uniform-quadratic-euler-gap) over B and use Ext¹_B(M,M)=0. Endomorphisms over A and B agree.

For the first inequality regard M as a faithful left R-module. Choose vectors of M one at a time. The simultaneous kernel of the evaluations r↦rv is a left ideal. If it is nonzero it meets the left regular socle. Choose one element of that intersection and a vector it acts on nontrivially. This reduces the dimension of the intersection by at least one. At most dim soc(_R R) vectors therefore give an injective evaluation R→Mᵗ. Apply the same argument to the faithful right module DM for the other bound. Bounded length of the indecomposable τ-rigids gives only finitely many of them: their minimal projective terms have bounded multiplicities, and each set of terms has at most one open presentation orbit. The usual τ-tilting criterion now proves the equivalence.

In the local case put B_M=M/(rad R)M. The right socle of R is precisely Hom_A(B_M,M) under precomposition with the projection. In particular this Hom space grows at least linearly in dim M. For a basic τ-rigid sum the same identification uses the direct sum of Asai's semibrick. This uses the actual vector-space quotient with multiplicity one at each nonzero label. [S. Asai, *Semibricks*, arXiv:1610.05860v5](https://arxiv.org/abs/1610.05860v5), source lines 800–823 and 847–874.

## Every ideal of the endomorphism algebra of a tilting module

Use ordinary right A-modules. Suppose T=⊕ T_i is a basic classical tilting A-module of projective dimension at most one and Hom_A(T,A)=0. Write G for the unimodular matrix whose columns are the g-vectors of its summands, in the basis of indecomposable right projectives. Write R=End_A(T) and e_i for its summand idempotents. For every two-sided ideal I of R put C(I)_{ji}=dim e_j I e_i. Then there are entrywise inequalities

    C(I) G⁻¹ ≥ 0,                   C(I)ᵗ G⁻¹ ≤ 0.

A nonzero row of C(I) gives a nonzero row of the first product. A nonzero column of C(I) gives a nonzero row of the second product. More generally the dimension row of every right ideal of R times G⁻¹ is nonnegative and nonzero for a nonzero ideal. The dimension row of every nonzero left ideal times G⁻¹ is nonpositive and nonzero.

Here are the resolutions giving the signs. For each ordinary indecomposable projective P_h choose a tilting coresolution 0→P_h→T⁰→T¹→0 with T⁰,T¹ in add T. These are the usual tilting coresolutions of projectives: the class admitting such a sequence is closed under summands, also seen by using minimal left add T approximations on the summands of A. Applying Hom_A(−,T) gives a projective resolution over R of the left module X_h=Hom_A(P_h,T). Its signed projective column is G⁻¹e_h, by the original coresolution in the projective class group. The R-dual complex has zero initial kernel. Indeed on add T the double Hom recovers the original term and the kernel identifies with Hom_A(T,P_h)=0. Thus the transpose of the projective map is a projective resolution on the right of a module Y_h of signed class −G⁻¹e_h.

The sum X of the X_h is the classical left R-tilting module T from the tilting equivalence. The dual of its projective resolution is itself a tilting complex on the right up to shift. Its injective differential exhibits its sole cohomology Y=⊕Y_h as a classical tilting module there. Both X and Y are faithful. For a right ideal J⊆R its dual DJ is a quotient of the left injective cogenerator. Hence Ext¹_R(X_h,DJ)=0, by the projective dimension bound and the long exact sequence. Evaluation gives

    dim Hom_R(X_h,DJ) = (dimvec J)ᵗ G⁻¹ e_h.

For J≠0 the sum over h is strictly positive since every injective, and therefore DJ, belongs to Fac X. The dual argument with Y on the right gives the opposite sign for left ideals. Take J=e_jI or J=Ie_i to obtain the matrix assertions.

In particular every simple right ideal of R has a label with positive row of G⁻¹, and every simple left ideal a label with negative row. All two-sided socle lines occur in blocks e_i R e_j from a positive j to a negative i. If there is just one negative label u, the right projective e_uR is faithful: a nonzero two-sided annihilator contains a socle line, whose left label would have to be u. With just one positive label p the left projective Re_p is faithful. These conclusions apply inside each such chamber, whether or not R is itself minimal brick-infinite.

For an E-finite quotient-minimal brick-infinite A of rank three these tests hold in every chamber sufficiently close to any missing unit direction. Indeed all but finitely many indecomposable τ-rigid A-modules and Aᵒᵖ-modules are faithful partial tilting. Each fixed ray has finite star by rank-two reduction and E-finiteness, so the closed stars of the finitely many exceptions and projective stalks can be avoided. Each remaining two-term silting complex and its shifted termwise dual is represented by an injective differential. They give T and Hom_A(T,A)=0 as required. The chamber labels in the inequalities are the ordinary signed c-vectors. [K. Mousavand and C. Paquette, *Minimal (τ-)tilting infinite algebras*, arXiv:2103.12700v2](https://arxiv.org/abs/2103.12700v2), source lines 575–585, and [rank-two reductions and finite stars](../CLAIMS.md#175-arbitrary-field-rank-two-demonet-theorem-planar-slice-completeness-and-purely-transcendental-rigidity).

## The obstruction to a bound from the two positive bricks

Let S be a maximal two-member semibrick at one of the opposite relative-simple pairs at a rank-three nonfinite torsion cut. Its common stability ray has primitive normal g=±([B]×[D]). Its upper Bongartz completion has torsion class generated by S, so the nonzero positive Asai labels are B,D. Write T for its module, R=End_A(T), m=dim T and s=dim B+dim D. If the two limiting endpoints of the cut differ, the [limiting-segment theorem](2026-11-18-184731-limiting-composition-vectors-at-a-three-simple-torsion-pair.md) and the [primitive cross product](2026-11-23-092418-primitive-cross-products-linear-jasso-bounds-and-local-cohomological-linearity-in-rank-three.md) give ‖g‖ comparable to (dim B)(dim D) along the alternating chain. The ray summand belongs to T for all sufficiently late pairs. Its minimal projective presentation has size at most (1+d) times its length, by bounding the top and the first syzygy. Hence s=o(m).

The lifts of a k-basis of T/(rad R)T generate T as a left R-module. The left ideal L of maps in R that kill these lifts has codimension at most ms, but contains no nonzero two-sided ideal. Indeed a two-sided ideal killing the lifts kills their entire R-span. The Euler bound gives dim R≥c(d)m². Thus in the distinct-endpoint case dim L/dim R tends to one. This has a stronger consequence than noncommutativity of R. For any linear subspace V⊆R which generates R as a left module over its center, write v=dim V. Centrality shows that the v s vectors obtained by applying a basis of V to the chosen lifts generate T over the center. Since every element of R commutes with this center, evaluation on those vectors is injective. Consequently

    v ≥ dim R/(ms) ≥ c(d) m/s.

In particular these numbers of central module generators grow without bound. The large left ideals and the regular socle estimates hold simultaneously. A bound dim R≤ms using only the original lifts would require additional information: killing generators over a noncommutative ring need not kill their translates. Thus the arguments here still allow a cut with distinct endpoints as well as a cut whose normalized dimensions have a single limit.
