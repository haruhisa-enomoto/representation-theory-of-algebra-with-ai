# Central finiteness controls the whole bicompact heart

Date: 2026-09-09T00:07:18+09:00
Agent: codex
Status: proved/agent

## Theorem

Let A be finite-dimensional over an algebraically closed field k,
(T,F) a bicompact torsion pair, and H=F*T[-1] its HRS heart.
Its finite set of simple objects is

    S=D(T)[-1] disjoint-union U(T).

Let Lambda be a nonzero algebra finite as a module over a central
commutative complete Noetherian local k-algebra C with residue k.
Suppose a k-linear fully faithful exact functor

    E: mod_fl(Lambda) -> H

sends every simple Lambda-module to a simple object of H. Then Lambda
is finite-dimensional over k.

Consequently, if the finite-length part L=Filt_H(S) is exactly
equivalent to mod_fl(Lambda) for such a Lambda, then H is a length
heart and T is functorially finite. This conclusion includes mixed
extensions between D(T)[-1] and U(T).

More generally, suppose L has an exact model by finite-dimensional
radical-nilpotent modules over a complete basic algebra Gamma with
finite-dimensional radical quotients. Every continuous quotient of
Gamma finite over a central complete Noetherian local k-algebra with
residue k is finite-dimensional. The model itself is not asserted to
satisfy this additional finiteness condition.

An additional corollary covers complete models with finitely many
monomial path relations. Every such model of L is finite-dimensional,
so T is functorially finite. The proof constructs an infinite quotient
finite over k[[t]] from a periodic admissible path if the monomial model
were infinite. This hypothesis concerns the model of L, not the ambient A.

This extends the canonical consequence of
[the ordinary-module theorem](2026-09-08-234848-central-finiteness-forces-finite-canonical-wide-categories.md).
It does not replace its separate assertion for arbitrary open wide
categories. All four full campaign conjectures remain open.

## The central lattice and the heart tower

Assume Lambda is infinite-dimensional. The central-lattice construction
in the preceding note supplies R=k[[t]], a nonzero finite free R-module
V with commuting Lambda-action, and a central c in J(Lambda), such that

    J(Lambda)V subset tV,     c acts as t^h    (h>=1).

In particular V_n=V/t^nV has finite length, V_1 is semisimple, and
every simple Lambda-module is killed by c. Put

    X_n=E(V_n).

These form a tower of epimorphisms in H, equipped with commuting
endomorphisms t. Exactness of E preserves their kernels, cokernels,
and images. For m>=n, multiplication by t^(m-n) identifies

    ker_H(t^n:X_m -> X_m) = X_n,
    coker_H(t^n:X_m -> X_m) = X_n.                     (1)

Under the kernel identification, the transition from m+1 to m is
multiplication by t on X_n. Under the cokernel identification it is
the identity. The endomorphism t^n of X_n is zero.

We next realize this tower over R without assuming that E extends
to infinite Lambda-modules, or that the inclusion of H induces an
equivalence of bounded derived categories.

## Coherent endomorphisms and the derived limit

Use the usual enhanced derived category of all A-modules. For objects
Y,Z in H, all negative derived Hom groups vanish. Its full enhanced
subcategory on H therefore has discrete mapping spaces and is the
nerve of the ordinary category H. Thus a diagram already specified
in H has its coherent diagram in the enhancement; choosing arbitrary
commutative squares only in a general triangulated category would not
justify this step.

Here the extra endomorphism t can also be handled explicitly. Put
B=A tensor_k k[t]. The full subcategory of D(B) whose underlying
A-objects lie in H is the ordinary category of pairs (Y,f), with
Y in H and f an endomorphism of Y. To check this, choose a
K-projective A-complex P representing Y and a chain map representing
f. Let t act by that map. The relative free resolution

    0 -> B tensor_A P --(t tensor 1 - 1 tensor f)-->
         B tensor_A P -> P_f -> 0

is degreewise exact. It computes the derived mapping complex between
endomorphism objects as the homotopy fiber of

    RHom_A(Y,Z) --(g composition - composition f)--> RHom_A(Y,Z).

Since negative Hom between heart objects vanishes, its degree-zero
Hom is precisely the space of commuting heart morphisms, and its
negative Hom groups vanish as well. This proves both the asserted
full subcategory description and the coherence of the tower in D(B).
In particular t^n=0 on X_n is also zero as a morphism in D(B).

This is the one-endomorphism instance of strictifying coherent
diagrams. For general background, Jacob Lurie, *Higher Topos Theory*,
[arXiv:math/0608040v4](https://arxiv.org/abs/math/0608040v4),
`source/chap4sec2-decomposition.tex`, lines 753--793, compares the
enhanced and model-category diagram constructions. The relative
resolution above supplies the particular algebra calculation used here.

Flat base change from k[t] to R gives objects X_n^R in D(A tensor R).
Their underlying A-objects are X_n: their cohomology is killed by t^n,
and k[t]/(t^n)=R/(t^n). Set

    X_R=Rlim_n X_n^R.

Every X_n has standard cohomology only in degrees zero and one.
Write F_n=H_A^0(X_n) in F and T_n=H_A^1(X_n) in T. These are
finite-dimensional k-spaces, so both inverse systems are Mittag-Leffler.
The usual derived-limit exact sequence gives

    H^0(X_R)=lim F_n=:P,      H^1(X_R)=lim T_n=:Q,
    H^j(X_R)=0 for j outside {0,1}.                   (2)

The next step establishes that P and Q are finite R-modules.

## The derived quotients recover the original tower

For fixed n and m>=n, the cone of t^n on X_m has H-cohomology
X_n in degrees -1 and zero. The canonical map from this cone to
the cokernel in (1) has fiber the kernel in (1), shifted by one.
These maps lift to the endomorphism category just described, since
the relevant negative Hom groups vanish. Thus they give a triangle
of towers with kernel tower (X_n[1],t) and constant cokernel X_n.

The kernel tower is pro-zero: every composite of n transitions is
zero. Base change each triangle to R first; the kernel tower remains
pro-zero and the cokernel tower remains constant. Taking derived
limits there, which commute with finite cones, yields

    cone(t^n:X_R -> X_R) = X_n^R.                    (3)

These identifications are compatible with the quotient transition
maps. They justify using X_R as a formal family, despite the fact
that X_n was initially flat only with respect to exact sequences
in H, rather than an ordinary A-module family.

The standard cohomology sequence of (3) gives

    P[t^n]=0,
    0 -> P/t^nP -> F_n -> Q[t^n] -> 0,
    Q/t^nQ=T_n.                                     (4)

By (2) and (4), Q=lim Q/t^nQ, while Q/tQ is finite-dimensional.
Lifting a basis modulo t and summing successive t-adic coefficients
proves that Q is a finite R-module. Its t-torsion is consequently
killed by a fixed power of t.

The transition Q[t^(n+1)] -> Q[t^n] in (4) is multiplication by t,
as follows from the standard two-term resolutions of R/(t^n).
This is a pro-zero system. Taking inverse limits in the middle
sequence of (4) therefore gives

    P=lim F_n=lim P/t^nP.

Also P/tP embeds in the finite-dimensional space F_1. The same
complete-module argument makes P finite over R. In fact P is free,
because P[t]=0. We have proved that X_R has bounded cohomology
finite over A tensor R, using only two standard cohomology degrees.

## The generic object is nonzero

Let K=k((t)), and put X_K=K tensor_R X_R. Suppose X_K=0. Both
P and Q would be R-torsion. Since P[t]=0, we would have P=0,
so X_R=Q[-1]. Choose n large enough that t^nQ=0. Equation (3)
then gives, after forgetting R,

    X_n=Q direct-sum Q[-1].

Here Q is finite-dimensional over k. Since X_n belongs to H,
its degree-zero cohomology Q lies in F and its degree-one cohomology
Q lies in T. Hence Q=0, contradicting X_n!=0. Thus X_K!=0.

## The generic cohomology satisfies the torsion-pair conditions

Choose finite modules M,N defining the bicompact pair by

    F=M^perp,       T=^perp N.

The middle sequence of (4) embeds P/t^nP into F_n. Since F is
submodule-closed, Hom_A(M,P/t^nP)=0. Reducing an R-linear map
M tensor R -> P modulo every t^n proves that it is zero. Clearing
denominators gives

    Hom_(A tensor K)(M tensor K, P tensor_R K)=0.     (5)

Similarly Q/t^nQ=T_n and Hom_A(T_n,N)=0. The reduction of an
R-linear map Q -> N tensor R has target N tensor R/(t^n), a
finite direct sum of copies of N, and is therefore zero. Thus

    Hom_(A tensor K)(Q tensor_R K, N tensor K)=0.     (6)

These are the defining conditions for the generic cohomology to
belong to the two prescribed halves. The final contradiction below
can be descended directly to k, so no separate claim about scalar
extension of the entire heart is required.

## No heart simple maps to the generic object

Let S_i be one of the simple objects of H. If it is not the image
of a simple Lambda-module, then Hom_H(S_i,X_n)=0 for every n,
since X_n is filtered by the other simples. Otherwise full
faithfulness and the central action show that every map S_i -> X_m
is killed by t^h on its image. It factors through the heart kernel
of t^h. For m>=n+h, that kernel maps to zero under X_m -> X_n,
by (1). Hence the tower Hom_H(S_i,X_n) is pro-zero in this case
as well.

The derived-limit Hom sequence has no preceding lim^1 contribution,
because Hom_D(S_i,X_n[-1])=0 for heart objects. It follows that

    Hom_D(A)(S_i, X_R)=0.

Adjunction identifies this with
Hom_D(A tensor R)(S_i tensor R,X_R). Localization in R commutes
with this degree-zero Hom: S_i is an ordinary finite module or
such a module shifted by -1, and X_R has cohomology finite over R
in only two degrees. Finite initial segments of projective
resolutions compute all the required Hom and Ext groups. Therefore

    Hom_D(A tensor K)(S_i tensor K,X_K)=0
    for every S_i in S.                              (7)

This passage does not use an equivalence D^b(L) -> D^b(mod A).
Possible additional ambient Ext^2 groups do not affect the
finite-level full faithfulness or the inverse-limit Hom argument.

## Descending the contradiction

Equations (5)--(7), together with X_K!=0 and standard amplitude
{0,1}, contradict finite canonical simple detection after descent
to the algebraically closed field k. Here are the finite-data details.

Represent X_K by a two-term complex of finite A tensor K-modules;
a Yoneda two-extension between its cohomology modules gives such
a representative. Fix the dimensions of its terms and the vertex
ranks of its differential. Two-term complexes of these dimensions
are specified by finitely many polynomial module and differential
equations. On the fixed-rank locus, the two cohomology objects are
vector bundles with A-actions, locally represented by matrices.

The nonzero cohomology condition and (5)--(6) are constructible
conditions there. Condition (7) is constructible as well: use finite
initial segments of projective resolutions of the fixed objects
S_i and compute the degree-zero cohomology of their Hom complexes.
Its vanishing is a finite matrix-rank condition. Thus the complex
X_K gives a point over K in a nonempty constructible set defined
over k. Such a set has a k-point.

That k-point represents a nonzero object X of the original H,
by its cohomology conditions, with Hom_H(S_i,X)=0 for every simple
S_i. Every nonzero object of a bicompact HRS heart has a simple
subobject, by the canonical-generation facts of Claim 4. This is
the required contradiction. Hence Lambda is finite-dimensional.

The simple-occurrence input was rechecked in Parth Shimpi, *Torsion
pairs and 3-fold flops*, arXiv:2502.05146v2, `source/mainv2.tex`,
lines 3684--3735: a semibrick-generated torsion class has precisely
this property in its HRS tilt. The original heart there is required
to be Artinian, as mod A is here. The degree-zero simple description
on the other side is at lines 3756--3761.

## The complete-model consequences

For a continuous quotient Gamma -> Lambda of a model of L,
inflation of finite-length modules is exact and fully faithful,
and its simples are a subset of those of L. The Jacobson-radical
argument in the preceding note verifies this also when some
idempotents disappear in the quotient. The theorem therefore
gives the claimed quotient obstruction for the entire heart.

If the model Lambda of L itself is finite over C, it is now
finite-dimensional. Hence L has a finite projective generator G.
For completeness, the heart argument in
[the finite-block note](2026-09-08-090516-finite-serre-block-gluing.md)
then proves H=L. For X in H, evaluate a basis of Hom_H(G,X).
Its image rX has finite length and contains every finite-length
subobject of X. If X/rX were nonzero, a simple subobject of this
quotient would lift to a larger finite-length subobject of X,
contradicting the definition of rX. Thus X=rX. By the HRS criterion
in Claim 2, T is functorially finite.

## A consequence for finite monomial presentations

Suppose Gamma is the completion of the path algebra of a finite quiver
modulo finitely many monomial path relations. If Gamma is infinite,
there are admissible paths of arbitrarily large length. The finite
automaton which remembers the last b-1 arrows, where b>=1 bounds the
relation lengths, therefore has a cycle. It supplies a nonempty
closed word w such that the infinite periodic path w^infinity contains
no forbidden relation. Replace w by its primitive period and let
l be its length. This reduction preserves composability and avoidance
of all the relations.

On V=R^l put one basis vector at each position of w, assigned to its
vertex of the original quiver. Each arrow acts as the sum of the
corresponding next-position maps; give the closing map coefficient t
and all the other maps coefficient one. Every defining monomial
relation acts by zero, and every path of length l moves once around
the cycle. Thus this gives a continuous representation

    phi: Gamma -> Mat_l(R).

For each position j let w_j be the cyclic rotation of w starting
there. Since w is primitive, these l arrow words are distinct, and

    phi(w_j)=t E_jj,       phi(sum_j w_j)=t I_l.       (8)

Here paths act in their order along the cyclic representation; the
same assertion with opposite multiplication applies if right-module
path conventions are chosen. In particular R times I_l is in the
image: substitute sum_j w_j into an arbitrary formal power series.

The image Lambda is finite over this central copy of R. Indeed a
word of length at least l acts at at most one starting position,
since its first l letters distinguish that position. For a word
of length at least 2l whose image is nonzero, removing its first
l letters reduces its matrix by a scalar factor t. Consequently images of the finitely
many paths of lengths below 2l span Lambda over R. This argument
also applies to formal series: the finite R-span is complete and
closed in Mat_l(R), and (8) shows its R-coefficients already come
from Gamma. Thus phi is onto an infinite-dimensional algebra Lambda
finite over the complete Noetherian central ring R.

The heart theorem excludes this quotient. Therefore any such complete
monomial model of L is finite-dimensional, and its bicompact torsion
class is functorially finite. More generally, an arbitrary complete
model of L has no infinite continuous quotient with a finite monomial
presentation. The same conclusion for models of canonical wide
categories follows from the ordinary-module theorem.

Finiteness of the forbidden list is essential to this argument; an
infinite list can define an aperiodic path language. No assertion is
made that a monomial presentation of the ambient algebra A supplies
a monomial presentation of the complete heart model.

## Canonical implications

Central finiteness of an actual complete model of the finite-length
part of the HRS heart is sufficient for Asai's assertion at that
bicompact pair. This controls its mixed extension cycles under
that additional hypothesis. It is stronger than applying the
ordinary-module obstruction independently to the two boundaries.
The periodic-path quotient extends the conclusion to complete heart
models with finite monomial presentations, without assuming those
models themselves finite over their centers.

The general case remains open: no argument here makes every
complete heart model finite over a commutative Noetherian central
ring, or supplies an infinite quotient of that kind whenever the
model is infinite. A polynomial identity is not substituted for
this hypothesis. The two finite canonical wide categories alone
still leave Claim 94's mixed-cycle issue.

No computation or data artifact was produced.
