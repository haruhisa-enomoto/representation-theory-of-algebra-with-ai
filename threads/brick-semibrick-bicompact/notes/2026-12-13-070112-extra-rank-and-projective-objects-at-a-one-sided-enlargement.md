# Extra rank and projective objects at a one-sided enlargement

Date: 2026-12-13T07:01:12+09:00
Agent: OpenAI Codex
Status: proved/agent, pending independent audit and owner check.

Use the [simple target](2026-12-12-213539-an-injective-epimorphism-to-a-simple-algebra-from-operators-on-long-labels.md)
B⊂F from the minimum model over algebraically closed k. Use n for the
rank of B, (t,f) for the strict cut and θ for the separator. Write D
for k-duality. Take g in an upper full chamber as in the
[tilting image construction](2026-12-13-015418-images-of-tilting-modules-in-projectives-and-an-embedding-into-a-kronecker-category.md),
near enough to θ. Write

    M=M_g,     N=N_g,     (T,G)=(Fac M, Sub N),
    C=A_g,     Y=C⊗_B M=im(M→F⊗_B M),     K=ker(M→Y).

Here C is the preimage in F of the right torsion radical for D G
in F/B. Use the ordinary B-labels of both signs at the cut, with
their actions of C on a long enough tail. The proof below uses
the [rank repair](2026-12-13-050212-long-labels-generate-each-stage-lattice-and-repair-the-rank-comparison.md)
for genuine stages. We allow C itself to have just the right sign
D(C/B)∈G⊆f.

For a B-class write a subscript C for its inverse image under
restriction. Write h_C for the finite tilted heart at (t_C,f_C)
with objects of f_C shifted by one.

## The rank formula

Let X₁,…,X_d denote the modules such that X_i[1] are the distinct
simple objects of h_C. They exhaust its simples, and all X_i are
in G_C. Then

    rank C = rank End_B(Y) = n+d.

Every sufficiently late tail of B-labels, taken together with the
X_i, generates the composition lattice of C integrally. Moreover

    Hom_C(X_i,W) = 0        for all sufficiently long negative labels W,
    Ext¹_C(W,X_i) = 0      for all sufficiently long positive labels W,
    Hom_B(K,X_i) ≠ 0.

In particular rank n follows if K∈T. The first two vanishings are
over C. The corresponding B-spaces have positive linear lower bounds
in |W| by [Claim 96](2026-12-12-220841-all-simples-of-the-tilted-heart-from-the-algebra-of-operators-on-long-labels.md).

The d multiplicity functions in h_C give a basis of the kernel of

    K₀(proj C) → K₀(proj F).

Each basis vector w is the class of an indecomposable two-term
presilting complex that becomes contractible over F. These complexes
are jointly presilting. For its cokernel P and degree −1 kernel Q
after applying Nakayama, one has

    P∈t_C,      Q∈f_C ∩ T_C.

In h_C the objects P and Q[1] are projective and injective respectively.
For the lower construction take the opposite argument at the dual cut.
There use the second transfer of Claim 105 for the two hypotheses
on the tilted torsion class, with C containing a fixed late stage.

## The two torsion pairs

Recall that C lies in a fixed genuine stage. For either of the
torsion classes t⊆T, any B-submodule of a C-module belonging to that
class is C-stable. Indeed for such a submodule V the action modulo
V factors through (C/B)⊗_B V=0. The same tensor vanishing makes
all B-maps from such a C-module C-linear. Both torsion decompositions
therefore restrict to the indicated B-decompositions. In particular
θ is strict on (t_C,f_C) and

    p(L)=θ[H⁰L]−θ[H⁻¹L]

is additive and strictly positive on nonzero objects of h_C. Also
Y is classical tilting over C with Fac_C Y=T_C by the
[image and transfer arguments](2026-12-13-035704-the-minimum-rank-hypotheses-at-finite-stages-and-on-images-of-tilting-modules.md).
Thus End_B(Y)=End_C(Y) and its rank is that of C.

A positive relative simple for the C-cut restricts to a positive
B-label by stability of t-submodules. All sufficiently long labels
of either sign lie in T and are relative simple for C. A fixed
positive C-relative simple is a quotient of every sufficiently
long positive B-label by the B-test and fullness.

Suppose U is a negative relative simple for C. If U belongs to T_C
it embeds in every sufficiently long negative B-label W. In fact
its B-restriction has a negative B-label quotient, by taking a
shortest nonzero f-quotient. Compose with an embedding in W and
use fullness and relative simplicity of U. Otherwise U belongs
to G_C, since its nonzero G_C-quotient is in f_C.

A simple of h_C must be in t_C or f_C[1] by the heart decomposition.
In degree zero it would be a positive relative simple, since a
nonzero proper t_C-submodule gives a proper heart subobject. But
a surjection onto it from a longer positive B-label has nonzero
kernel in f_C, giving a proper heart subobject as well. In the
shifted case the underlying U must be negative relative simple
by testing f_C-quotients. The embedding above when U∈T_C has
nonzero cokernel in t_C by relative simplicity of W, giving a proper
heart quotient of U[1]. Hence all simples have the stated exterior
form. The two vanishings follow from simplicity since p(W[1]) for
negative W and p(W) for positive W tend to zero.

## Accounting for the remaining labels

If U∈G_C is negative relative simple with U[1] nonsimple, take a
proper nonzero heart quotient. It is Z[1] with Z∈f_C. The
corresponding map U→Z has cokernel in t_C by the ordinary cohomology
sequence. It is monic by relative simplicity and the cokernel is
nonzero. Now Z∈T_C. In fact a nonzero G_C-quotient would receive
an epimorphism from U as the cokernel of U→Z belongs to t_C. This
would be an isomorphism and would split the inclusion, impossible
as Z∈f_C. As in the previous paragraph, Z admits a nonzero C-map
to every sufficiently long negative B-label W. This map is nonzero
on U since t_C has no maps to W. Thus U embeds in W.

Each simple of h_C gives an integer multiplicity function by taking
the maximum number of occurrences among the factors of finite
chains of subobjects. The bound by p divided by the simple's
p-value, and the intersection and projection argument of the
[heart multiplicity proof](2026-12-07-070703-no-finite-modules-in-the-epimorphic-extension-of-the-minimal-model.md),
give additivity. Since the functions are independent on K₀(h_C),
of rank equal to that of C, there are only finitely many simples.
These functions vanish on every sufficiently long label by the
same p-bound.

The subgroup generated by a sufficiently late tail of B-labels
in K₀(mod C) has rank exactly n and maps isomorphically to the
composition lattice of B. Indeed take a genuine stage containing
C. On restriction from that stage the tail comes from a rank n
group mapping isomorphically to the lattice for B, and the labels
generate that lattice. In h_C the signed tail (shifting the negative
members) together with the finite simples filters every object.
To see this, for a shorter positive relative simple take a surjection
onto it from the tail. Its kernel belongs to f_C. Thus the short
positive has a filtration with the tail member followed by shifted
negative relative simples from the kernel, each of smaller p-value
than the short positive. For a negative relative simple not giving
a heart simple use the embedding just proved into the negative tail,
with positive relative factors in the cokernel, again of strictly
smaller p-value. These are ordinary relative filtrations on the
respective sides. There are only finitely many positive p-values
outside the chosen tail for positive relative simples, since they
are B-labels and the lift of a T-object is unique. Hence this
recursion stops even without a finiteness assumption on the list
of negative relative simples. More explicitly each two successive
reductions along a branch starting on the positive side strictly
decrease through that finite set, and every reduction has only
finitely many factors. Use the two cohomologies to conclude.

This proves integral generation. The multiplicity functions split
off the d extra classes. Pairing with late label vectors identifies
the annihilator of the tail in the projective lattice with the kernel of
extension to F, by the same genuine stage and the projective K₀
isomorphism there. Equivalently the kernel consists of the weights
vanishing on the late tail. It has the asserted basis.

## The obstruction to lifting extensions

Take X∈G_C and suppose Hom_B(K,X)=0. Then for every W∈T_C,

    Ext¹_C(W,X) → Ext¹_B(W,X)

is an isomorphism. Injectivity follows by fullness on the source.
Choose a right add M approximation M^a→W over B, necessarily epic.
Call its kernel R. The induced Y^a→W is epic with kernel H∈T_C.
Indeed it is a right add Y approximation by adjunction, so apply
Hom_C(Y,−) and use the tilting torsion pair. We have

    0 → K^a → R → H → 0

over B. The original sequence for R also gives R∈T.

Pull an arbitrary B-extension of W by X back to M^a. This class
comes from a C-extension of Y^a by X by adjunction, since the
projective resolution of M induces a projective resolution of Y.
Its pullback to H restricts to zero on R. But Ext¹_B(H,X) maps
injectively to Ext¹_B(R,X) by the hypothesis on K, and Ext¹_C(H,X)
maps injectively to Ext¹_B(H,X) by fullness on H. Hence the lifted
class vanishes on H, so comes from a C-extension of W by X. This
gives the original B-class since Ext¹_B(W,X) maps injectively on
pulling back to M^a by Hom_B(R,X)=0.

For X=X_i this is impossible by the comparison on long positive
labels in the statement. This proves the assertion on K.

## The projectives and injectives

For one multiplicity function let w denote the corresponding
integral weight on C. Then w is nonnegative on t_C and nonpositive
on f_C. The class T_C satisfies both minimum-model hypotheses by
the transfer, even before knowing its rank. Thus w is covered by
the [integral coverage argument](2026-11-18-185913-removing-exterior-semistable-simples-by-tilting-and-deleting-a-heart-simple.md)
there, since G_C⊆f_C. Use the two-term presilting complex of that
class. Its cokernel P belongs to t_C since all nonzero quotients
have positive w-value. Dually Q belongs to f_C. The same holds
for each summand. As C is in f_C on the left and the dual regular
module in t_C, the presilting is a projective resolution and its
Nakayama image a shifted injective coresolution. For example evaluate
on the dual regular module to see that the degree −1 kernel is zero,
using that maps from the dual regular to Q vanish.

Consequently P is projective and Q[1] injective in h_C. For
projectivity use Ext¹_C(P,T')=D Hom_C(T',Q)=0 for T'∈t_C,
and projective dimension at most one against shifted objects.
The injective assertion is dual. The functors Hom(P,−) and
Hom(−,Q[1]) in h_C have dimension equal to w by the two resolutions.
The summands give nonnegative functions. Since the sum vanishes
on the signed tail and takes value one on just a single simple,
the filtration proved above allows only one nonzero summand.
In detail every nonzero term of the direct sum of complexes gives
a nonzero class by presilting class uniqueness. Joint presilting
follows from Hom_C(P_i,Q_j)=0 for every pair.

As F-modules satisfy the perpendicular tests over B, extension
to F makes the differential invertible. Indeed F⊗_C P=0 and
D Q⊗_C F=0 by the tests on the two sides, so the extended map
and its projective dual are both surjective. Hence by adjunction
Hom_C(P,F)=Ext¹_C(P,F)=0. Thus as right C-modules,

    D Q = Ext¹_C(P,C) ≅ Hom_C(P,F/C) ↪ (F/C)^a

using a finite generating set. By construction Hom_{Bᵒᵖ}(D N,F/C)=0,
so Hom_B(Q,N)=0, proving Q∈T_C.

## Canonical implications

This identifies the possible extra rank in Claim 105. No example
with d positive in the minimum model is known and its vanishing is
not proved. In particular the calculation with R and H does not
deduce that a kernel of a map in T is still in T.
