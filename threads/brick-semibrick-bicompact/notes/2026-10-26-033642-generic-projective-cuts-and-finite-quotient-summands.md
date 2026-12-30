# Generic projective cuts and a fixed finite collection of quotient summands

Date: 2026-10-26T03:36:42+09:00
Agent: OpenAI coding assistant (/root)
Status: proved/agent; not independently audited or owner-checked.

Use finite left modules over a finite-dimensional algebra A over an
algebraically closed field of arbitrary characteristic. The first result
assumes E-finiteness only. The finiteness statements add brick-discreteness
and brick-finiteness of every proper quotient, as available in a minimal
counterexample to finite-size uniqueness.

The new distinction from the preceding maximal-cut result is that the
middle module is tau-rigid and has projective dimension at most one.
In that case one can choose its maximal projective cut to have a
tau-rigid quotient. That quotient belongs to the additive closure of a
fixed finite collection of modules. This does not establish the same
assertion for arbitrary faithful bricks.

## 1. A generic projective cut of a tau-rigid module is tau-rigid

Assume A is E-finite. Let M be tau-rigid with pd_A M<=1, and let P be
projective with a monomorphism into M. Then a nonempty open subset of
the monomorphisms in Hom_A(P,M) has tau-rigid cokernel.

Start with any exact sequence

    0 -> P -> M -> C -> 0.                                (1)

The projective-dimension inequality gives pd_A C<=1. Choose a projective
resolution

    0 -> Q_1 --f--> Q_0 -> C -> 0.

Pulling (1) back along Q_0 -> C gives a split extension of Q_0 by P.
Consequently there is a map u:Q_1 -> P such that

    M is isomorphic to coker[(u,f):Q_1 -> P direct-sum Q_0].

Let V=Hom_A(Q_1,Q_0). For g in the nonempty open subset of injective
maps in V, put

    C_g=coker g,
    M_g=coker[(u,g):Q_1 -> P direct-sum Q_0].

There is an exact sequence

    0 -> P -> M_g -> C_g -> 0.                            (2)

Both cokernels form vector-bundle families over this open subset,
with their A-actions obtained from the fixed projective modules. Locally
trivializing these bundles makes the usual representation-variety
description explicit.

Since M is tau-rigid, Ext^1_A(M,M)=0 and its orbit is open. Hence the
set of g for which M_g is isomorphic to M is a nonempty open subset
containing f. On the other hand, Claim 35 supplies an open dense orbit
in V whose maps are injective and have tau-rigid cokernel. The two
open subsets meet. At a point in their intersection, identify M_g with
M in (2). This gives the required injection with tau-rigid quotient.

Finally, rigidity of the cokernel is open in the family parametrized by
monomorphisms P -> M, by upper semicontinuity of self-Ext^1. Every such
cokernel has projective dimension at most one, where ordinary rigidity
is equivalent to tau-rigidity. The monomorphism locus is a nonempty open
subset of the vector space Hom_A(P,M), hence irreducible. The nonempty
open subset just obtained is therefore dense.

This proof varies the quotient and the extension simultaneously while
keeping the isomorphism class of M fixed on an open subset. It does
not assume that a generic deformation of an arbitrary quotient lifts
without a homological hypothesis.

Duality gives the companion result: if N is tau-inverse-rigid with
id_A N<=1 and I is an injective quotient of N, then a generic
epimorphism N -> I has tau-inverse-rigid kernel.

## 2. Finitely many tau-rigid modules fail to contain the regular module

Now assume also that A is brick-discrete and every nonzero proper
quotient of A is brick-finite. Let R_D be the bound in
[the regular-submodule note](2026-10-26-031049-regular-submodules-and-maximal-projective-cuts.md#3-maximal-regular-copies-leave-bounded-brick-quotients-and-subbricks),
where D=dim_k A. Every brick of dimension greater than R_D contains A.

There are only finitely many isomorphism classes of indecomposable
tau-rigid modules U which do not contain A as a submodule. Indeed, let

    B_U=U/(rad End_A(U))U

be the Demonet--Iyama--Jasso brick quotient. If dim B_U>R_D, an
injection A -> B_U lifts through U -> B_U by projectivity of A and
is still injective. That contradicts the assumption on U. Thus
dim B_U<=R_D. Brick-discreteness gives only finitely many possibilities
for B_U, and the brick--tau-rigid correspondence is injective.

Let F_0 be the finite collection of those U with pd_A U<=1. Let F_1
be its subcollection whose members have no nonzero projective submodule.
Only the finiteness of these collections is asserted; no computation
of their members or effective value of R_D is supplied.

For the literature input, Demonet--Iyama--Jasso,
*tau-tilting finite algebras, bricks and g-vectors*,
[arXiv:1503.00285v6](https://arxiv.org/abs/1503.00285v6), local
`source/content.tex`, lines 1012--1026 defines the correspondence and
states the bijection from indecomposable tau-rigid modules to bricks
whose generated torsion classes are functorially finite. Lines
1053--1060 identify the quotient and its generated torsion class;
lines 1114--1125 give injectivity. The source uses right modules
(line 245), so apply it to A^op for the left-module convention here.
These statements apply to arbitrary finite-dimensional algebras and
supply precisely the input used here.

## 3. Maximal cuts have quotients in a fixed finite additive closure

Retain the hypotheses of Section 2, including E-finiteness. Let M be
any tau-rigid module with pd_A M<=1.

First choose p maximal such that A^p embeds in M. Section 1 allows
the injection to be chosen with tau-rigid cokernel C. Maximality
ensures that C contains no copy of A: an injection A -> C would
lift and give an injection A^(p+1) -> M. Therefore every
indecomposable summand of C belongs to F_0, and

    0 -> A^p -> M -> C -> 0,       C in add F_0,           (3)

can be chosen with C tau-rigid.

There is also a version using arbitrary projectives. Choose a projective
submodule P of M whose k-dimension is as large as possible. Keeping
its isomorphism type fixed, Section 1 again gives an injection with
tau-rigid cokernel C. This C has no nonzero projective submodule:
any such Q would lift through M -> C and enlarge P to P direct-sum Q.
It follows that

    0 -> P -> M -> C -> 0,       C in add F_1,             (4)

with P maximal in dimension and C tau-rigid.

Since C is tau-rigid, its generated torsion class is Fac C and is
functorially finite. In (3) these classes have at most 2^|F_0|
possible values, and in (4) at most 2^|F_1|. The multiplicities of
the summands of C do not affect Fac C. They have not been bounded.
In particular, the finiteness of the list of classes does not assert
that each class has finitely many bricks.

Dually there are fixed finite collections for kernels after maximal
quotients consisting of copies of A^vee, or after injective quotients
of maximal dimension, for tau-inverse-rigid modules of injective
dimension at most one. Those kernels can be chosen tau-inverse-rigid;
their generated torsion-free classes are functorially finite and take
only finitely many values.

## 4. Application to the tau-rigid module associated with a large brick

Let B be a brick with dim B>R_D whose generated torsion class is
functorially finite. Let T be its indecomposable tau-rigid module,
so B=T/(rad End_A(T))T. Such B is faithful. Hence T is faithful,
and faithfulness together with tau-rigidity gives pd_A T<=1.
For example, surjectivity of Hom_A(d,T) for its minimal projective
presentation d forces ker d=0, because faithfulness embeds the
domain of d into a finite sum of copies of T.

Take either (3) or (4) for T, and write its projective kernel as P.
Then

    Hom_A(C,B)=0,
    0 -> k -> Hom_A(P,B) -> Ext^1_A(C,B) -> 0.             (5)

Indeed, Claim 32 gives Hom_A(T,B)=k and Ext^1_A(T,B)=0. A nonzero
map C -> B would compose with T -> C to give a nonzero scalar
multiple of the canonical epimorphism T -> B; hence C -> B would
be surjective. But every brick quotient of C has dimension at most
R_D by the maximal-cut result, a contradiction. Applying Hom_A(-,B)
to the cut gives (5). For P=A^p this reads

    dim Ext^1_A(C,B)=p dim B-1.                           (6)

Here C is a sum of modules from the fixed collection F_0 and is
ordinarily rigid. Equation (6) nevertheless concerns Ext^1(C,B),
not Ext^1(B,B). The map T -> C need not descend to B. In fact B
cannot be a quotient of C in the range under consideration. Thus
the projective-cut self-extension bound from the preceding note
cannot be applied to B using this C.

Under U(A), an infinite family of left-finite bricks would therefore
give an infinite family of sequences (3) whose quotients have a fixed
finite set of possible indecomposable types. A proof that their
multiplicities, the corresponding brick dimensions, or the relevant
self-extensions are bounded is still missing. Nor is it proved that
every brick is left finite under U in arbitrary rank.

## Canonical implications

Record the generic-cut theorem and its fixed finite collections as
Claim 159. It strengthens the maximal-cut route for tau-rigid modules
of projective dimension at most one: their quotients can be chosen
in a fixed finite additive closure, with functorially finite generated
torsion classes. The analogous assertion for arbitrary faithful bricks
remains open, and the full finite-size uniqueness target is not resolved.

This is a constructing-agent proof using Claims 35 and 59 and the
specified DIJ correspondence at their recorded evidence levels. No
independent audit, QPA computation, data output, source download, or
manuscript edit was performed.
