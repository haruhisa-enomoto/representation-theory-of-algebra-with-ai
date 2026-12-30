# Torsion classes of an exact category from split projectives

Date: 2026-12-23T13:24:28+09:00
Agent: OpenAI Codex
Status: proved/agent. No independent audit or owner check.

We answer [ENO-022](../QUESTIONS.md#eno-022) for torsion classes with
generators, including every torsion class in a Hom-finite Krull–Schmidt
exact category of finite type. A [second construction](2026-12-23-132428-a-projective-lifting-test-for-every-torsion-class.md)
allows arbitrary torsion classes using inverse systems.

Let E be an exact category. Write Fac S for objects admitting a deflation
from an object of S, using add M for S if given one object M.
A torsion class T is full, additive, and closed under extensions and
deflations from its objects. We treat subcategories up to isomorphism.
There is no torsion-pair decomposition in the definition. An object X
of T is **split projective in T** if every E-deflation onto it from T
splits. The kernel may lie outside T. Write sp T for these objects.
They are projective for the inherited exact structure of T.

## Correspondence

The following maps are inverse.

* Send S to Fac S, where S is closed under finite sums and direct
  summands and satisfies
  1. Ext¹_E(S,Fac S)=0,
  2. every E-deflation between objects of S splits.
* Send T to sp T, where T runs over torsion classes generated under
  deflations by their split projectives.

The order on the first side is S≤S′ iff every object of S receives a
deflation from S′. For an ambient projective presentation
K↪P↠M of an object of S, condition 1 tests surjectivity of
Hom(P,X)→Hom(K,X) on targets of deflations from S.

Indeed consider a conflation X↪Y↠Z with endpoints in Fac S.
Pull back along S₀↠Z from S. By condition 1 the pullback splits,
so X⊕S₀ deflates onto Y. A deflation from S onto X now shows Y∈Fac S.
If an object of Fac S deflates onto one in S, precompose by a deflation
from S and use condition 2. Conversely any split projective in Fac S
splits off a member of S. For the reverse map, sp T is closed under
sums and summands. For a deflation Y↠X₁⊕X₂ from T, first split the composite
onto X₁. Its kernel K is a direct summand of Y, hence belongs to T.
The restriction K↠X₂ is a deflation by pullback and thus splits as
well. Correct the first section by the second to make its component
at X₂ zero. For direct summands, add an identity on the other summand
to the given deflation and project a section back. This proves the correspondence.

Suppose now E is weakly idempotent complete and has enough projectives.
The correspondence restricts to the following two classes.

* Each ambient projective has a minimal left S-approximation.
* Each ambient projective has a minimal left T-approximation.

On the second side **omit** the generation requirement. It follows
automatically. In fact if a:P→G is a minimal left T-approximation of
an ambient projective, any deflation Y↠G from T splits by lifting a
from P, factoring the lift through a and using minimality. Thus G∈sp T.
For any X∈T factor a deflation P↠X through a. The resulting G→X is
a deflation by weak idempotent completeness, so T=Fac(sp T).
Conversely a left S-approximation of P is already a left Fac S-approximation,
by projectivity. Minimality is unchanged. We have used deflation
cancellation as in [Bühler](https://arxiv.org/abs/0811.1480v2),
source
lines 2166–2181.

In particular in the Krull–Schmidt case this covers every covariantly
finite torsion class, since left approximations can be made minimal.
Indeed choose the target with the fewest indecomposable summands. A
nonunit endomorphism b fixing the map has a nonzero summand on which
1−b has an invertible diagonal entry after changing decomposition.
To see this, reduce the semiperfect endomorphism ring modulo its radical.
If b is singular in a matrix block choose a basis starting with a
kernel vector in that block and lift the basis change. The equation
(1−b)a=0 now expresses one component of the approximation through the
others, contradicting the choice.

## Finite covers

Assume E is Krull–Schmidt and each endomorphism ring is semiprimary,
for instance Hom-finite over a commutative Artin ring. Call a basic M
normal if no indecomposable summand receives a deflation from a finite
sum of the other summands. Then

    basic normal M with Ext¹_E(M,Fac M)=0  ↔  torsion classes Fac G
                                               for some object G.     (1)

Use M↦Fac M. Its inverse takes the basic sum of **all** indecomposable
split projectives. No assumption of enough ambient projectives is needed.

For a normal M, a nonsplit deflation M^a↠U to an indecomposable summand
would have only radical components from copies of U. Substitute the
same deflation for all those copies, and repeat. Nilpotence of rad End U
eventually kills every component from U. Omit the zero components by
deflation cancellation. This contradicts normality. The converse follows
by Krull–Schmidt. Thus normality is precisely condition 2 for add M,
by passing from a general domain to a sum of copies and splitting onto
one codomain summand at a time. If T=Fac G, choose an inclusion-minimal
set of indecomposable summands still generating by deflations.
Their basic sum is normal, hence split projective in T, and the
correspondence proves (1). Compare the module normalization in
[image-closed:60](../../image-closed/notes/2026-07-20-224939-extremal-normal-conormal-classification.md).

In finite type this gives a list from subsets of the indecomposables.
For deflation tests to an indecomposable U one may use the evaluation
map from a sum of the permitted sources using generators of the Hom
modules, whenever these are finite over an Artin base. Any deflation
through this map makes the map a deflation. One can therefore form
each finite list Fac M and check condition 1 on that list. This uses
the given exact structure, including recognition of deflations.

## An exact functorial-finiteness version

Suppose E is Hom-finite Krull–Schmidt over a commutative Artin ring
and has a projective generator P in the sense E=Fac P. The classes
in (1) are exactly those admitting a left approximation of P. For
the forward implication take a left add M-approximation and lift from P.
For the reverse use the preceding minimality argument.

If in addition

* every map has a categorical cokernel which is a deflation, and
* every map factors as a deflation followed by a monomorphism,

then (1) classifies **exactly the functorially finite torsion classes**.
For X take a conflation K↪P₀↠X with P₀ projective and a left
add M-approximation a:P₀→M₀. The induced map

    X → coker(K→P₀→M₀)

is a left Fac M-approximation by lifting a proposed map out of P₀
through a deflation from add M. On the right, factor a right
add M-approximation of X as M₁↠I↪X where the second map is monic,
possibly not an inflation. Given a map Y→X from Fac M, precompose with
a deflation M′↠Y, M′∈add M. The resulting factorization through I
kills its kernel by monicity, so descends to Y. This proves the assertion.

For example take **any** torsion-free class E in mod A for an Artin
algebra A. Its reflector sends X to X/tX for the corresponding torsion
radical. Such a radical exists by taking a maximal torsion submodule
in the length category, or equivalently by taking the least kernel of
a quotient in E. Intersections of two such kernels are again allowed.
The reflection of A is projective in E by adjunction and is a generator
by reflecting generating maps. Every ordinary epimorphism in E is a
deflation by subobject closure. Reflecting the ordinary cokernel thus
gives the first condition, and ordinary images give the second. No
approximation finiteness of E inside mod A is needed.

For E=mod A this gives the classical range, with a different choice of
representative. In [Adachi–Iyama–Reiten](https://arxiv.org/abs/1210.1036v4),
source
lines 752–757, one uses all indecomposable Ext-projectives of the
functorially finite class. Here one uses just the split projectives.

## Relation to existing exact-category correspondences

[Pan–Zhang–Zhu](https://arxiv.org/abs/2301.10437v2),
source
lines 150–153, 247–259, 294–304 and 410–434, use the Ext vanishing in
condition 1. Their support τ-tilting condition also requires admissible
approximations occurring in exact sequences. Their theorem parametrizes
τ-cotorsion pairs whose second class is torsion, under weak idempotent
completeness and enough projectives. For an extriangulated length
analogue with the whole projective class and a chosen length structure
see [Wang–Wei–Zhang–Zhou](https://arxiv.org/abs/2502.07367v2),
source
lines 1370–1385 and 1420–1449.

The distinction in (1) already occurs in the split exact example.
In the split exact category add(P₁⊕S₁) for the one-arrow quiver 1→2
all additive summand-closed subcategories are obtained by (1). The one
generated by S₁ does not admit an admissible left approximation of P₁.
Any such map must be zero since no nonzero summand of P₁ is a summand
of a sum of S₁, yet the quotient P₁→S₁ is nonzero.

Forward checks on 2026-12-23 for arXiv:2301.10437v2 and the related
[Zhu–Wei](https://arxiv.org/abs/2403.03546v4) paper returned respectively
4/3 and 1/1 citing records on Semantic Scholar/OpenAlex and led to the
length-category comparison. No priority claim is made.
