# Wild block families of full vertex with simultaneous constant restrictions

Date: 2027-01-01T09:40:27+09:00
Agent: Codex (/root/corners, constructing agent)
Status: proved/agent, without independent audit or owner check

Let k be algebraically closed of characteristic p>0 and G
a finite group. Let B be a wild block of kG and P a defect
group as in Part II §1. The same assertions apply to B=kG
with a wild Sylow p-subgroup P. Use right modules.

**Theorem.** All conclusions of the
[finite-control theorem](2027-01-01-093905-every-wild-algebra-over-an-algebraically-closed-field-is-finitely-controlled-wild.md)
hold with the following additional properties. Write T
for the resulting functor from pairs to mod B, and D for
its finite control module.

* For every subgroup Q≤G containing **no conjugate of P**,
  there is a fixed kQ-module N_Q with natural isomorphisms

        Res_Q T(V;X,Y) ≅ V⊗ₖN_Q.

  This includes wild subgroups. No condition on Q other
  than avoiding the stated conjugates is needed.
* All maps between T-images factoring through relatively
  Q-projective modules belong to [D], for all these Q.
  Every indecomposable image of T has vertex P. Explicitly,
  it is a summand of a module induced from P, and if it is a
  summand of a module induced from any subgroup Q then Q
  contains a conjugate of P.

In particular the families realizing ordinary syzygies via
relative syzygies in §7 of the linked proof, including the
undecidable family for a fixed generator-cogenerator, can
be taken to have all these properties simultaneously.

Here control refers to a factorization ideal for Hom
between modules in an embedding. The p-group case of
finite controlled wildness is Han's result cited in
Part I below. We first construct a family on a wild
p-group with the required restrictions and control over
normalizer twists. Part II induces to a block, keeping
track of both properties.

# Part I. Families on wild p-groups with constant restriction to every proper subgroup

Let P be a finite noncyclic p-group, excluding for p=2
the dihedral (including Klein four), semidihedral and
generalized quaternion groups. These are the wild cases
of the modular representation-type criterion, see
[Benson, Representations of Elementary Abelian p-Groups and Vector Bundles, Theorem 1.2.1](https://assets.cambridge.org/97811071/74177/excerpt/9781107174177_excerpt.pdf#page=2).
Let k be algebraically closed of characteristic p. Let
E be any p′-subgroup of Out(P), acting on the space
P/Φ(P) over the prime field, and let E₀ consist of the
elements acting by scalars there. The action is faithful.
Indeed the kernel in Aut(P) acts freely on the set of
generating tuples lifting a fixed basis, a nonempty set
of p-power size by the Frattini criterion. The kernel
is thus a p-group, and inner automorphisms act trivially
on the space. In particular E₀ is cyclic.

We construct an exact faithful k-linear functor L from
finite-dimensional matrix pairs to kP-modules and a
finite kP-module D with these properties.

1. There is a direct decomposition

       Hom_P(LX,LY) = L Hom(X,Y) ⊕ [D](LX,LY).                    (1)

   The second summand consists of radical maps. Moreover
   there is a constant a independent of X,Y such that
   the projection f to Hom(X,Y) of a map u on the left
   satisfies rank f ≤ a rank u.
2. For every lift in Aut(P) of an element of E outside
   E₀, all maps from LX to the corresponding twist of LY
   factor through add D. For a chosen lift of a generator
   of E₀ of the same order, L extends naturally to the
   semidirect product with that cyclic group.
3. On each proper subgroup Q<P the restriction of LX
   for X=(V;R,S) is naturally V⊗D_Q for one fixed Q-module
   D_Q. Here V denotes just the vector space.

Finite control for wild p-groups over algebraically closed
fields is due to Yang Han. The additional normalizer and
simultaneous proper subgroup requirements are important
when inducing the family. Our small mixed-exponent
construction below uses Han's exact grid and covering
idea from [Controlled wild algebras](https://www.cambridge.org/core/journals/proceedings-of-the-london-mathematical-society/article/abs/controlled-wild-algebras/5A7453CFC9E3F80269D5C81B0DD403D1),
Proc. London Math. Soc. 83 (2001), Theorem 3.3, §4.4
Case 4, Figures 3 and 4 on p. 292, and §4.5 Lemma 1.
We give the grid embedding explicitly to control fields
of definition and ranks.

## 1. Choosing the quotient

Write r=dim P/Φ(P). If r≥3 use the elementary abelian
quotient of rank r. For r=2 and p odd use the elementary
abelian quotient of rank two. When r=2 and p=2 use the
abelianization modulo fourth powers. This gives either
C₄×C₄ or C₂×C₄ in the stated cases. Every proper subgroup
of P has proper image in each indicated quotient, by
containment in a maximal subgroup and preservation of
the Frattini quotient.

For the two-generator assertion, a noncyclic 2-group with
abelianization C₂×C₂ must be among the excluded groups.
Here is an elementary verification. The abelian case and
the nonabelian groups of order eight are immediate. Divide
by a central involution z in the nontrivial commutator
subgroup. By induction the quotient has a cyclic subgroup
of index two. Its preimage C=⟨x,z⟩ is abelian. With y
outside C, the commutator subgroup is generated by [x,y],
since y² lies in C, so conjugation by y inverts [x,y].
Its order is |C|/2. If C is not cyclic, x can be chosen
of order |C|/2, and y sends x to an odd power of x times
a power of z. Then [x,y] has order at most |C|/4 for
|C|≥8, impossible. Thus C is cyclic, say of order 2ᵐ.
The automorphism induced by y is a power s with s²≡1
modulo 2ᵐ and gcd(s−1,2ᵐ)=2. Hence s=−1 or −1+2ᵐ⁻¹
modulo 2ᵐ. The square of y is fixed in C, hence is 1
or the involution, and in the latter power-action case
multiplying y by a generator of C exchanges these two
possibilities. This gives precisely the claimed list.

## 2. Two elementary functors

We first construct a family F on quiver diagrams and later
supply the diagrams by self-extensions. For r≥3 use diagrams
with r arrows V→W. Write the group algebra of the elementary
quotient modulo radical square using r radical generators.
Give V⊕W their actions from V to W by these arrows and
zero on W. Use diagrams whose arrows jointly span W and
have common kernel zero. Hom then consists of the diagonal
diagram maps and arbitrary terms from V to the target W,
the latter exactly the maps through the simple. They
multiply to zero. The rank of the projected diagram map
on either vertex is at most the original rank.

For r=2 except the C₂×C₄ quotient use instead the
abelian group algebra modulo radical cube. It is

    k[x,y]/(x,y)³,

since both cyclic orders are at least three. Use a lift
of the degree-one space stable under E by averaging a
section, since E acts on the abelian quotient. Choose
x,y in that lift. Their quadratic products remain a
basis of radical square. For a three-arrow diagram
(V,W;f,g,h) the actions on

    V,      V⊕V,       W

are given from the first layer to the second by the two
standard inclusions, then by (f,g) for x and (g,h) for y,
and zero on W. These commute, and x²,xy,y² from first to
third are the prescribed arrows. Again suppose the three
arrows jointly span W and have common kernel zero. This
is the radical filtration. The diagonal maps are exactly
diagram maps with the forced action on the middle layer,
and projection to the diagonal is a split algebra map.
Maps in its kernel strictly lower the filtration and
factor through sums of the regular module modulo radical
square by killing the third layer. Conversely such
factorizations have zero diagonal since the elements
of the target killed by radical square are in its radical.
The same rank bound holds for either vertex.

The action of E on the diagrams in these two cases is
through change of arrow basis. It is the natural action
in the first case and the symmetric square in the second,
up to the choice of inverse convention for twisting.
A twist in the second case just requires the corresponding
change of middle-layer basis given by the two degree-one
generators. In both cases the elements acting by scalars
on arrows are exactly E₀. For the symmetric square this
follows already by considering the lines of squares of
vectors. When an automorphism sends every degree-one
generator to its scalar multiple, the action on modules
extends naturally by the corresponding successive scalar
powers on the layers (or their inverses for the opposite
conjugation convention). The resulting operator has
order dividing the order of the automorphism.

## 3. The mixed quotient

For C₂×C₄ the automorphism group is a 2-group. Indeed
it preserves the distinguished line of classes with
lifts of order two in the Frattini quotient, and the
kernel on that quotient is a 2-group as above. Thus E
acts trivially on the quotient, and by faithfulness E=1.
Use its further quotient algebra

    k[x,y]/(x²,y³,xy²).

We construct a functor F on all three-arrow Kronecker
modules, over the prime field and compatible with scalar
extension. Its Hom spaces have the same direct decomposition
into diagram maps and maps through a fixed finite module,
with the latter radical. The projected diagram map has
rank bounded by a fixed multiple of the original rank.
The construction works also with arbitrary nonzero
commutation scalar between x and y instead of commutation,
by scaling one edge of the central square.

Use the grid of Han's Figure 3 with x to the right and
y downwards, at points

    a=(0,4), b=(1,4), c=(1,3), d=(1,2), e=(2,3),
    f=(2,2), g=(2,1), h=(3,1), i=(3,0).

Use all adjacent arrows and the one commutative square
from d through c,f to e. The zero extensions of these
diagrams to the grid satisfy the relations, since the
only two-step mixed paths are in the square and there
are no forbidden straight paths.

Replace e by a vertex z and replace the square by

    d → z → c,        z → f.

Keep the other arrows. This hereditary quiver is the
three-armed tree with parameters (2,4,5), hence wild.
Take a fully faithful exact functor from the three-arrow
quiver to it with all its nonzero indecomposable images
of negative Euler value, using
[§4 of the acyclic dichotomy](../../representation-at-infinity/notes/2027-01-01-090908-a-decision-dichotomy-for-endomorphism-algebras-over-acyclic-quivers.md)
with B the three-arrow algebra itself. That construction
works over the prime field. Every negative-value
indecomposable has full support, since all proper
subgraphs are finite or Euclidean. Moreover z→c⊕f is
injective. Indeed any kernel gives a summand supported
on d,z by splitting the space at z simultaneously with
the kernel and the image from d, and splitting at d
accordingly.

Now form e as the cokernel of z→c⊕f, with a sign on
the f-to-e arrow so that the composites from d agree.
Use the induced maps from d to c,f. This functor on the
selected objects is exact by the kernel-cokernel lemma
and fully faithful by reconstructing z as kernel. The
space e is nonzero on each indecomposable. If z had
dimension dim c+dim f then its contribution to q, including
the three incident edges, would be −dim d (dim c+dim f).
That would give q of the line on the remaining eight
vertices with edges d to c,f, impossible. Thus every
nonzero image in this exact embedding has the entire
nine-point support Σ.

Sum the vertex spaces to make a module over the indicated
local algebra. Hom splits into homogeneous pieces by the
two integer degrees, since the commutation equations
respect the degrees. Degree zero gives the original
diagram maps. Every other degree factors through its
image, supported up to translation on Σ∩(Σ+v), v≠0.
Only finitely many intersections are nonempty. Their
underlying quivers are of finite type. The square cannot
occur in an intersection since it occurs only once in Σ.
Removing d or e leaves a line, and removing c or f
leaves Dynkin components of types A and D. Use as control
all sums of the pushdowns of these finitely many
indecomposable diagrams on all the overlaps.

Conversely a map factoring through this control has zero
degree-zero component. Such a component is a sum of
composites through translates of proper-support diagrams.
Each composite is zero since every nonzero map in the
fully faithful exact image has full-support image. This
gives the direct sum, and the nonzero-degree terms form a
nilpotent ideal on any finite sum. Indeed in a long
product of homogeneous nonzero-degree maps with nonzero
product all partial sums of degrees would belong to the
finite difference set Σ−Σ. A repetition, including the
initial zero, gives a subproduct in the control ideal
of degree zero, impossible.

Finally projection to degree zero increases rank by a
factor at most nine by summing the diagonal blocks. The
fully faithful exact part preserves images and has
nonzero value on either simple of the three-arrow
algebra. Thus the rank on the original diagram, measured
by total image dimension, is bounded by this same
multiple of the original rank.

## 4. Choosing a large self-extension space

Use m=r arrows in the first case and m=3 otherwise. For
the r-arrow case r≥3 take U generic of dimensions
(n,(m−1)n), with the first m−1 arrows the standard
inclusions and the last arrow a column of m−1 matrices
of size n. The matrices may be taken to generate the
full matrix algebra. This is a nonempty open condition,
by a diagonal matrix with distinct entries and an
all-ones matrix. Also require that for every hyperplane
of the arrow space defined over the prime field,
the evaluation from that hyperplane tensored with the
source to the target is bijective. Each such condition
is nonempty and open, as is seen by choosing the kernel
of the full evaluation to be the tensor of the source
with a line complementary to both the given hyperplane
and the first coordinate hyperplane used as the frame.

For the other two cases take U=(kⁿ,kⁿ;1,X,Y) with X,Y
generating the full matrix algebra. In the symmetric
square case also require that the first arrow in every
E-twist is invertible, a finite list of nonempty open
conditions. In the mixed case no twists occur.

In all cases End U=k. Distinct twists by E modulo E₀
can be required to be pairwise Hom-orthogonal. Here are
details. In the first case a diagram in the chosen frame
amounts to the kernel of the arrow evaluation, the graph
of a column of m−1 matrices over its last coordinate.
In the second case the frame gives the two matrices
after first-arrow normalization. Diagram maps in either
case are exactly simultaneous intertwiners. Upon changing
arrows and restoring the frame, the new matrices still
generate the full matrix algebra. Indeed the inverse
change writes the old matrices as rational expressions
in the new ones using inverses of invertible matrices
in the generated algebra, which belong to it by
Cayley–Hamilton. Thus nonzero intertwiners would give
isomorphisms. For every nonscalar arrow change the
isomorphism condition fails generically. On scalar
matrix tuples the induced projective change moves a
generic line (kernel line in the first case, arrow
coordinate line in the second). One of the normalized
matrix traces distinguishes these points for generic
scalars, since the corresponding coordinates are
different rational functions and we take n arbitrarily
large prime to p.

The self-Ext dimension of U is 1+(m−2)n² in the first
case and 1+n² in the other two. Tangent directions in
the chosen frames represent all these extensions, since
the first m−1 arrows, respectively the first arrow,
can be held fixed by changing splittings. We want three
independent first-Ext classes whose images after applying
F and restricting to **each** proper subgroup are split.

In the first case every such restriction is a fixed sum
of projectives and simples on the corresponding
radical-square-zero elementary quotient. This follows
from injectivity of the evaluation on any proper
prime-field subspace. It holds along first-order
deformations too. One can use bases containing the
independent arrow images, so the deformation is trivial.

For abelian quotient Cₚ² with p odd or C₂×C₄, the
proper subgroups have cyclic or Klein four images.
The case C₄² is treated separately below.

For a cyclic or Klein four image we use that its group
algebra has finite or tame type, by the theorem cited
above. For an algebraic family of t-dimensional modules
of a tame or finite-type algebra on an irreducible
smooth parameter space, the generic derivative into
first self-Ext has rank at most t. Indeed let s be the
generic orbit dimension and take the closure of the
union of the orbits. It has dimension at most s+t by
decomposing into indecomposables. There are finitely
many patterns of at most t summands in finitely many
one-parameter families and finitely many exceptions.
On the stratum of orbit dimension s each pattern
therefore gives a set of dimension ≤s+t. This stratum
is dense in the orbit closure of the family. At a
generic parameter the module is a smooth point of this
irreducible closure, by taking the dense smooth open
and using invariance under change of basis. Derivatives
modulo orbit tangents have the stated rank since the
orbit tangent dimension is s (the stabilizer is open
in the endomorphism vector space). The usual description
of first extensions by upper triangular matrices identifies
this quotient calculation with the extension classes.
No generic separability hypothesis on the family is needed.

For C₄² the image in degree one of any proper subgroup
is at most a line. Its maximal subgroups have generators
a of order four and b of order two, with b a square.
In k[C₄²] modulo radical cube, a−1 has a fixed nonzero
linear part u and a quadratic correction, and b−1=v²
for a second independent linear form v. Require u² to
act invertibly from top to bottom in F U. This holds on
a nonempty open for each of the finitely many u. Then
the module under a−1 is a sum of strings of length three
from the top and a complementary n-dimensional space
killed by a−1. Indeed choose a basis of the top, its
first and second images, and complement the first images
in the middle layer by the kernel there of a−1. On
these strings b−1 maps the top straight to the bottom
and kills all the other entries. Its matrix on the
multiplicity space is the ratio of the v² and u²
matrices. This description works over dual numbers.
Require each such ratio to have distinct eigenvalues.
This too is nonempty open, since the independent
quadratic coordinates u²,v² can be prescribed as
invertible and diagonal with distinct ratios, and the
first-arrow normalization is on a dense open. Thus the
derivative has rank at most n modulo isomorphism on
each maximal subgroup. Indeed for a matrix with distinct
eigenvalues all off-diagonal perturbations are
commutators in its eigenbasis. Smaller subgroups inherit
splitting on restriction.

In all cases we therefore lose codimension at most O(n)
in the self-extension space, since P is fixed and the
functors in §§2–3 multiply dimensions by fixed constants.
Choose n so large that three independent classes remain.
For any such three classes use the extension functor J
of [§5 of the finite-control theorem](2027-01-01-093905-every-wild-algebra-over-an-algebraically-closed-field-is-finitely-controlled-wild.md)
and put L=FJ. Splitting on each proper subgroup is
natural in the pairs. Choose a change of splitting for
each of the three scalar directions, then tensor those
changes with the identity and the two matrices in (8)
there. This gives property 3.

## 5. Checking the Hom statements

In the diagram category Hom between J-images is a
pair map and an extra map through U, radical by the
square-zero calculation in the linked proof. In §§2–3
we have finite control for F, so adding FU to it gives
(1). Projection first to diagrams and then to pair
maps respects composition. In particular factorizations
through FU have zero projection and the ideal is radical
by the two successive radical conditions. The bound on
ranks follows from the projection bounds there and the
fact that a pair map is read on a subquotient of one
diagram vertex, tensored with a fixed nonzero space.
The variables in the diagrams supply an exact faithful
functor.

For elements outside E₀ the diagram Hom vanishes by
orthogonality on U and the two-step filtrations.
Therefore all twisted maps factor through the indicated
fixed control. The extension to the cyclic group in
property 2 was given by the layer action in §2.
This proves the assertions.

# Part II. From constant restrictions to control in a block

## 1. Finding the local group

Write B=kG b with b a primitive central idempotent.
For a p-subgroup P, Br_P is the projection from the
elements of kG fixed under P-conjugation to kC_G(P),
discarding coefficients outside the centralizer. It
respects multiplication by summing the product formula
in P-orbits at each fixed group element.

Let K_c denote a conjugacy class sum with representative c.
For some c appearing in b with nonzero coefficient, b K_c
is a unit in the local algebra b Z(kG). Indeed b²=b and
b is primitive central. Choose P a Sylow p-subgroup of
C_G(c). We have Br_P(b)≠0 by the coefficient of c. Conversely
if Br_Q(b)≠0 for a p-subgroup Q then Br_Q(b K_c)≠0 by
invertibility. Hence Br_Q(K_c)≠0, so Q centralizes some
conjugate of c, and lies in a conjugate of P. Thus all
maximal such subgroups, the defect groups, are conjugate.

Every B-module X is a summand of Ind_P^G Res_P X. Indeed
K_c is a nonzero scalar multiple of the conjugation trace
of c from P to G, as |C_G(c):P| is prime to p. On X the
trace of a P-linear operator factors through that induction
by the sum over cosets followed by evaluation, and K_c is
invertible on X. By Krull–Schmidt, if X is indecomposable
then it splits off the induction of one indecomposable
P-module of dimension at most dim X.

If kP has finite or tame type this excludes wildness of B.
To see this take the two-parameter family of pairwise
nonisomorphic indecomposables of one fixed size given by
applying a wildness functor on three-arrow Kronecker
modules to diagrams (k,k;1,x,y). These images form an
algebraic family by §1 of the linked theorem. In the
bounded dimensions involved, kP supplies only finitely
many one-parameter families and exceptions. The locus
in the product of one such parameter space with the
parameter plane on which the given indecomposable splits
off the induction is constructible, by matrices for a
section and retraction. Its fibers over the first parameter
are finite by Krull–Schmidt. Its projection to the plane
therefore has dimension at most one, impossible for a
finite cover.

Consequently P is one of the groups of Part I. For
the whole group algebra with a given wild Sylow subgroup
take b=1. Only Br_P(b)≠0 and vanishing for larger
subgroups are needed below.

## 2. The centralizer block and the scalar automorphisms

Put C=C_G(P), Z=Z(P) and choose a primitive central
idempotent e of kC with e Br_P(b)=e. Write

    N=N_G(P,e),          E=N/(PC) ⊆ Out(P).

We recall the two local facts we need, with elementary
proofs to make the role of the block idempotents precise.

First, kC e is a matrix algebra over kZ, and E has order
prime to p. Indeed, reduce e modulo Z to an idempotent
ē in k[C/Z] ⊆ k[N/P]. It is nonzero by nilpotence of the
augmentation ideal of kZ. Every element of N/P with
nonzero coefficient in ē has centralizer of order prime
to p in N/P. Otherwise a p-subgroup Q strictly containing
P would fix the corresponding coset cZ. Conjugation by Q
permutes cZ preserving the coefficients of e. Their
nonzero sum in characteristic p implies a fixed element
with nonzero coefficient. Hence Br_Q(e)≠0. But applying
Br_Q to e Br_P(b)=e gives zero by maximality of P,
a contradiction.

Thus for every subgroup of N/P containing C/Z, the
algebra cut out by ē is semisimple. Each class sum in
ē is a scalar multiple of a conjugation trace from the
trivial subgroup by the prime-to-p centralizer assertion.
As in §1 the identity on each module in that algebra
then factors through a free module. In particular
k[C/Z]ē is semisimple and in fact a single matrix algebra.
For the latter assertion, any nontrivial central idempotent
decomposition would lift to a corresponding decomposition
of e. First lift an idempotent f through the nilpotent
ideal. Then f(kC e)(e−f) equals its product with the
augmentation ideal of kZ, since it vanishes in the
quotient and that ideal is centrally generated. Thus
it is zero by nilpotence, and likewise for the reverse
space. This contradicts primitivity of e.

If E contained a subgroup of order p, take its preimage
in N/P. The resulting algebra cut out by ē is graded by
the cyclic group of order p with matrix algebra in degree
zero and a unit in each degree. Multiply the generator
unit by a degree-zero unit to make it centralize the
matrix algebra, since every automorphism of a matrix
algebra over k is inner. Its pth power is scalar and
can be rescaled to one. This gives a matrix algebra over
the cyclic p-group algebra, contradicting semisimplicity.

Finally kC e is free over the local ring kZ as a summand
of the free module kC. Lifting a primitive matrix
idempotent j modulo the augmentation ideal of kZ gives
the matrix description over kZ directly. Indeed the
action of kC e on (kC e)j is an isomorphism to its kZ-linear
endomorphism ring by reduction to the residue field,
since both are finite free. Choose matrix units with
j the first diagonal unit.

Let H be the preimage in N of the scalar subgroup E₀
in Part I. We have

    S = j kH j ≅ k[P ⋊ E₀].                                       (1)

To prove this, first k[PC]e ≅ kP⊗_{kZ} kC e by cosets
since P and C commute, so j k[PC] j is kP via x↦xj.
Let d=|E₀|. When d>1 choose a p′-element t lifting a
generator, by taking a power of any lift. Its dth power
belongs to PC and centralizes P, since its conjugation
action is both inner on P and of order prime to p.
Thus tᵈ belongs to C. Conjugation by t on kC e carries
its system of matrix units to another. There is a unit
a in kC e with v=at centralizing the matrix units.
Indeed two such systems in a matrix algebra over a local
ring are conjugate, by choosing a basis of the first
rank-one summand and transporting it with the matrix
units. Now vᵈ is a unit of kZ e since it belongs to
kC e and centralizes all matrix units. It is invariant
under t. It has a t-invariant dth root in kZ e, by
taking a root of the residue scalar and using that the
dth power map on principal units is bijective by their
bounded p-power exponent. Dividing v by that root makes
vᵈ=e. Then jv acts on the copy of kP by conjugation by
t, and the powers through d−1 give the distinct cosets
over j k[PC] j. This proves (1), including the prescribed
choice of a lift of the same order as the generator in
the automorphism group. For d=1 just use kP.

## 3. A split bimodule component

Use the (S,B)-bimodule jB. It is projective on the left,
since it is projective over kP as a summand of kG and
the index d in (1) is prime to p. The inclusion

    S → j B j,               s ↦ s b

is split as an S-bimodule map. Indeed project onto the
terms supported on H. The composite is multiplication
by j b_H j, where b_H is the projection of b onto kH.
This is a central unit of S. Modulo the augmentation
ideal of kP times kH, the projection b_H agrees with
Br_P(b), since P is normal in H and the nonfixed
P-orbits have size divisible by p and collapse to a
single element of H/P. Thus j b_H j is congruent to j,
since e Br_P(b)=e. The ideal in question is nilpotent
by normality. Multiplying by the inverse gives the splitting.

Consequently we may write

    jBj ≅ S ⊕ W

with the indicated S term and W an S-bimodule summand
of j k[G∖H] j, where brackets here denote the span of
group elements outside H. To see this, jBj is a summand
of j kG j by multiplication by b, and its S-summand maps
isomorphically onto the H part by projection. Cancel S
in the finite bimodule category. In the complement no
terms supported on N_G(P)∖N survive, since e g e=0
for those group elements. In particular W is a kP-bimodule
summand of the sum of the following double cosets as
kP-bimodules.

* Those in N∖H, giving twists outside E₀.
* Those outside N_G(P), involving proper intersections
  P∩gPg⁻¹.

Indeed the omitted subsets are unions of H-double cosets,
and multiplication by j on both sides commutes with
the P-actions.

## 4. Passing the control to the block

Extend the p-group functor L to S by (1) and its natural
layer action, and use

    R(X)=LX⊗_S jB.

This is exact, and faithful since restriction to j
contains the copy LX from §3. By adjunction

    Hom_B(RX,RY) ≅ Hom_S(LX,LY) ⊕ Hom_S(LX,LY⊗_S W).              (2)

Pair maps go to the first summand by the specified
inclusion S→jBj. Project that first summand further
to the pair Hom of Part I. Call the resulting linear
map π. It takes R(f) to f. Moreover

    rank π(u) ≤ a rank u                                          (3)

for the constant in Part I, since adjunction merely
evaluates u on x⊗jb, and projecting back to LY cannot
increase rank.

Every element of ker π factors through add D′ for one
fixed finite B-module D′, independent of both pairs X,Y.
For the first term of (2), this follows from property 1
in Part I. An S-map factoring over kP through D factors
over S through the induction of D by averaging.
Concretely the natural evaluation from induction of
restriction onto an S-module has a natural section given
by the average over the d cosets. Apply this to the
source and induce the factorization.

For the second term, LY⊗_S W on restriction to P is
a summand of LY⊗_{kP} W by the same section, and hence
of the sum over the indicated double cosets. In a
normalizing coset outside H use property 2 of Part I.
In a nonnormalizing coset LY⊗_{kP} k[PgP] is induced
from a conjugate of a restriction of LY to a proper
subgroup. This follows by tensoring the coset decomposition,
or by the Mackey formula. By property 3 it is in the
additive closure of a fixed module. Thus every map from
LX into the second target factors over kP through a
fixed finite list, and averaging gives the same over
S. Finally maps factoring through fixed S-modules
in (2) factor through their tensors with jB on the
block side by adjunction. This gives D′.

## 5. The restriction and vertex statements

Before the final encoding, consider the restriction
of RX to each Q≤G containing no conjugate of P. As a
kG-module functor R is a natural summand of

    Ind_P^G LX = LX⊗_{kP} kG.

Indeed jB is a (kP,kG)-summand of kG by multiplication
by j on the left and b on the right. The left P-action
there is the one in (1). Tensor over S is a further natural
summand of tensor over kP by the averaging section above.
Now restrict that induction to Q. On each double coset
the term is the induction to Q of a conjugate of a
restriction of LX to a proper subgroup of P. By Part I
property 3 the resulting functor is naturally the underlying
space tensored with one fixed kQ-module K_Q. Thus

* Res_Q R takes values in add K_Q.
* Res_Q R takes any short exact sequence of pairs to a
  **split** exact sequence of kQ-modules, since it is a
  natural summand of a functor factoring through vector
  spaces.

Enlarge D′ by all the block projections of Ind_Q^G K_Q,
by B and its regular dual, and by any prescribed finite
list of B-modules. To ensure that *all* maps through add D′
have zero projection, use the fully faithful exact encoder
W₀ from the three-arrow Kronecker algebra to pairs in
[§1 of the finite-control theorem](2027-01-01-093905-every-wild-algebra-over-an-algebraically-closed-field-is-finitely-controlled-wild.md)
with nonzero intertwiners of rank > a dim D′. For objects
in this full image a map through one copy of D′ has zero
projection by (3). This extends to finite sums by linearity.
Hence RW₀ satisfies (7) of that theorem with D′ as D₀.

Apply §§5–6 there, including any prescribed exact functors
into tame targets. The three extensions in that proof
become split upon restriction to **each** of our Q by
the split-exactness just proved. As for the tame targets
there, choosing splittings on the remaining summand of
each of the three extensions gives the claimed natural
isomorphism for the final functor T. The final control
module D still contains D′ in add D. All T-images are
summands of R-images by construction. In particular their
restrictions to Q are in add K_Q and they are relatively
P-projective.

Finally every map from T(X) into a module induced from Q
factors through Ind_Q^G Res_Q T(X). This follows from
the unit for restriction left adjoint to induction,
using induction equal to coinduction for finite groups.
On mapping to another B-module only the B-component of
this intermediate module matters, and it lies in add D′.
Thus all such factorizations lie in [D]. No nonzero
summand of a T-image can be relatively Q-projective,
because the corresponding idempotent would be radical.
This proves the theorem.
