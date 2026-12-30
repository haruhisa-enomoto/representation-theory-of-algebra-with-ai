# Semilocal cosilting covers and critical multiplicities

Date: 2026-09-24T00:41:29+09:00
Agent: /root
Status: proved/agent

## Statement

Let A be a finite-dimensional algebra over a field k, use left modules,
and write D=Hom_k(-,k). Let F be a nonzero definable torsionfree class
in Mod A, with minimal approximation

    0 -> C_1 -> C_0 --p--> DA.

Set E=End_A(C_0), J=rad E, and

    B = {x in C_0 : Jx=0}.

The map p is an F-cover and need not be surjective. The large wide
category associated to F is beta(F)=F intersect {}^perp_0 C_1.
Its simple objects are precisely the torsionfree, almost torsion
modules. These may be infinite-dimensional. Write f=F intersect mod A.

**Theorem.** The following assertions hold.

1. Without an assumption on E, the module B is nonzero, belongs to
   beta(F), and contains a copy of every simple object of beta(F).
2. For a simple object S of beta(F), put Delta=End_A(S) and let N_S
   be its critical injective envelope in the cotilting heart over
   A/ann F. Then

       Hom_A(S,C_0) = D(S)

   as right Delta-modules. For each positive integer m, N_S^m is a
   direct summand of C_0 if and only if m<=dim_Delta D(S). In
   particular, an infinite-dimensional S forces such a summand for
   every m. If S is finite-dimensional, the bound is
   dim_k(S)/dim_k(Delta).
3. If E is semilocal, then B is finite-dimensional and beta(F) has
   finitely many simple isomorphism classes, all finite-dimensional.
   If S_0 is their semibrick, then f=F(S_0), where the latter denotes
   the smallest torsionfree subcategory of mod A containing S_0.
   Thus the corresponding small torsion class is cocompact.
4. Assume in addition that k is algebraically closed and every wide
   subcategory of mod A is functorially finite. Then the following
   are equivalent: f is functorially finite; C_0 is finite-dimensional;
   E is semilocal; C_0 is a finite direct sum of indecomposable modules.

Here semilocal means that E/rad E is semisimple artinian. A finite
direct sum in part 4 includes its multiplicities. Finitely many
isomorphism types in a product class is a different condition.

Consequently, at a proper locally maximal torsion class in mod A,
E is not semilocal and C_0 is not a finite direct sum of indecomposables.
More precisely, every associated large simple S is infinite-dimensional,
and its N_S occurs with arbitrarily large finite multiplicity in C_0.
This consequence does not require the all-wide hypothesis.

This strengthens the finite-detection part of Claim 142 from right
noetherian to semilocal endomorphism rings. It does not prove that
the all-wide hypothesis makes the approximation ring semilocal.

## The cotilting heart over the annihilator quotient

Put A'=A/ann F. The image of p is D(A'), regarded as a submodule of
DA, and

    0 -> C_1 -> C_0 -> D(A') -> 0

is the same approximation over A'. The module C_0 direct-sum C_1
is cotilting over A'. Its Grothendieck heart H has Prod(C_0 direct-sum
C_1) as its injective objects. In particular C_0 is injective in H.

The simple objects of beta(F) are the simple objects of H that lie
in F. Passing to A' does not change this set: the formula
beta(F)=F intersect {}^perp_0 C_1 uses the same modules and morphisms
over both algebras. The full inclusion of these module objects into
H preserves their Hom groups. We may therefore identify

    End_H(C_0)=E,       End_H(S)=Delta.

The injective envelope N_S of S in H is an indecomposable module in
Prod(C_0 direct-sum C_1), called the corresponding critical module.
This use of A' is necessary: an arbitrary cosilting module over A
has not been asserted to be an injective module object in A's HRS
heart.

There is at least one such S whenever F is nonzero, by Sentieri's
existence theorem. The source checks below include this statement
and the injective-envelope correspondence.

## The dual identity and multiplicity formula

Composition with p gives

    Hom_A(S,C_0) -> Hom_A(S,DA).

It is surjective because p is an F-precover and S belongs to F.
Its kernel is Hom_A(S,C_1), which vanishes since S belongs to
beta(F). The ordinary adjunction identifies the target with D(S).
These identifications respect the right Delta-action by
precomposition. This proves the identity in part 2.

Since S is simple in H, its copies in the socle of C_0 are measured
by the right Delta-dimension of Hom_H(S,C_0). Explicitly, m linearly
independent maps S->C_0 give a monomorphism S^m->C_0 in H. Indeed,
a nonzero kernel in the semisimple object S^m would contain a copy
of S and supply a nontrivial linear relation between these maps.

Extend this monomorphism along the essential inclusion
S^m->N_S^m, using injectivity of C_0 in H. The extension is monic
because S^m is essential in N_S^m. It splits because N_S^m is
injective. All maps between N_S^m and C_0 are module maps, so this
is also a direct-summand decomposition in Mod A.

Conversely, a summand N_S^m supplies m linearly independent maps
S->C_0. Here Hom_H(S,N_S) is one-dimensional over Delta, because
the socle of the injective envelope N_S is S. This proves the
asserted equivalence for every finite m.

We use the elementary dual-dimension fact

    dim_k D(V) > dim_k V

for every infinite-dimensional k-vector space V. It holds over
arbitrary fields; a cardinality and Vandermonde proof is given in
the preceding noetherian-cover note. Since a nonzero S contains a
copy of Delta as a k-vector space, finite right Delta-dimension of
D(S) would contradict this inequality if S were infinite-dimensional.
If Delta is finite-dimensional over k, the contradiction is immediate;
if its k-dimension is infinite, finite Delta-dimension would make
dim_k D(S)=dim_k Delta<=dim_k S. Thus infinite-dimensional S gives
infinite Delta-dimension of D(S).

For finite-dimensional S, comparison of k-dimensions gives the
stated value dim_k(S)/dim_k(Delta).

## The endomorphism radical annihilates every simple subobject

We first work in any abelian category with an injective object I.
Let a:S->I be a simple subobject, and extend it to a split
monomorphism u:N->I from the injective envelope N of S. If
j belongs to rad End(I), then j a=0.

Suppose instead that j a is nonzero. It is monic, so essentiality
of S in N implies that j u:N->I is monic. It splits, giving
q:I->N with q j u=1_N. But 1_I-u q j is invertible by the
Jacobson-radical criterion, whereas

    (1_I-u q j)u=0.

This is a contradiction.

Apply this to I=C_0 in H. For each simple S of beta(F), the dual
identity supplies a nonzero map S->C_0, hence a monomorphism in H.
The preceding argument shows that its module image is annihilated
by J. Thus every S embeds in B, and B is nonzero. No chain condition
on E was used here.

To show B belongs to beta(F), the radical evaluation map

    C_0 -> product_(j in J) C_0,       x |-> (j x)_j

has kernel B. Hence C_0/B belongs to F. Also B belongs to F, since
F is closed under submodules.

Given h:B->C_1, Ext-injectivity of C_1 in F extends it to
h':C_0->C_1. Compose h' with the kernel inclusion to obtain e in E
with p e=0. For every r in E,

    p(1-e r)=p.

Right minimality of p makes 1-e r invertible, so e belongs to J.
It therefore kills B and h=0. We have Hom_A(B,C_1)=0, proving
B belongs to beta(F).

## Semilocality gives finite detection

The precover property also makes D(C_0) a cyclic right E-module:

    E -> Hom_A(C_0,DA)=D(C_0),       e |-> p e

is surjective. Restriction makes D(B) a cyclic right E-module, and
J acts trivially on it. If E is semilocal, D(B) is consequently a
finitely generated module over the semisimple artinian k-algebra
R=E/J.

The dual-finiteness lemma proved in the preceding note now applies:
if R is semisimple artinian, V is a left R-module, and D(V) is
finitely generated on the right, then V is finite-dimensional over
k. To recall its two steps, V cannot have infinitely many simple
summands because D(V) has finite R-length; and no division block
acting on V can be infinite-dimensional over k, by the dual-dimension
inequality. Thus B is finite-dimensional.

Every simple object of beta(F) embeds in B. This finite-dimensional
object has finite length in the wide category beta(F), since a
strict chain of its subobjects is a strict chain of A-submodules.
There are therefore only finitely many simple isomorphism classes,
and all are finite-dimensional.

Let S_0 be this finite semibrick. Every simple object of the exact
category f embeds in some large torsionfree, almost torsion module,
by Sentieri's theorem. Such a module now belongs to S_0. Every
finite-dimensional object of f has a finite filtration by these
exact-category simple objects: if an object is not simple, split
off a proper admissible subobject and induct on its A-length.
All the filtration factors belong to F(S_0), because they embed in
members of S_0. Therefore

    f=F(S_0).

This proves finite cogeneration in the torsionfree lattice, or
cocompactness of the corresponding torsion class.

## The all-wide consequence

Under the all-wide hypothesis over an algebraically closed field,
Claim 96 makes every semibrick right finite. The equality
f=F(S_0) therefore makes f functorially finite whenever E is
semilocal.

If f is functorially finite, its large extension F has a finite-
dimensional cosilting representative M. In particular the minimal
F-cover of DA is finite-dimensional. One can see the latter directly:
Prod M=Add M, a finite add M-precover of DA factors every map from
Add M, and every map from F to DA first factors through its minimal
cover, whose domain is in Prod M. Thus that finite precover is an
F-precover and the minimal cover is its direct summand.

Finite-dimensionality of C_0 implies both semilocality of E and a
finite indecomposable decomposition. Conversely, if C_0 is a finite
direct sum of indecomposables, each summand is pure-injective and
has a local endomorphism ring. The endomorphism ring of their finite
direct sum is semiperfect, hence semilocal. This proves all four
equivalences.

The earlier right-noetherian theorem remains applicable: its proof
shows that right noetherianity of E makes C_0 endoartinian,
Sigma-pure-injective, and a finite direct sum of indecomposables.
It therefore implies the semilocal hypothesis used here. Its separate
generic-grain consequence under E-finiteness is retained without
strengthening it to arbitrary semilocal E.

## What the topology bound does not control

At a proper locally maximal small torsion class, beta(F) has no
nonzero finite-dimensional object. Thus each of its simple objects
is infinite-dimensional. Part 2 forces arbitrarily many copies of
each N_S in C_0. Their projections supply arbitrarily large finite
families of orthogonal nonzero idempotents in E. A semilocal ring
cannot have this property: their images remain nonzero and orthogonal
in its semisimple artinian quotient.

This also separates support from multiplicity in the attempted use
of Claim 143. The Ziegler topology records isomorphism types and
does not record how many copies of a module an approximation needs.
Even one critical type can have infinite required multiplicity.
For example, for the Kronecker torsion pair cogenerated by its
generic module G, the only torsionfree, almost torsion module is G,
and G is its own injective envelope in the cotilting heart. Part 2
therefore gives G^m as a summand of C_0 for every m. This uses the
ordinary algebraic k-dual, and does not identify the minimal cover
with a basic cotilting representative.

The Kronecker algebra does not satisfy the all-wide hypothesis.
This example checks the proposed inference about summand types; it
does not refute that hypothesis or a target conjecture.

## Source checks

- Angeleri Hugel--Sentieri, *Wide coreflective subcategories and
  torsion pairs*, [arXiv:2304.00845v1](https://arxiv.org/abs/2304.00845v1),
  `source/arxiv-source.tex`, lines 650--690: the minimal approximation,
  the annihilator quotient, and the cotilting sequence over that
  quotient. Lines 864--896 identify beta(F) using C_1. Lines
  618--622 identify its simple objects. The locally maximal criterion
  is at lines 1035--1048.
- Angeleri Hugel--Herzog--Laking, *Simples in a cotilting heart*,
  [arXiv:2205.11883v2](https://arxiv.org/abs/2205.11883v2),
  `source/Simples_in_a_cotilting_heart_final.tex`, lines 581--619:
  injective envelopes in the cotilting heart. Lines 678--694 identify
  critical modules with injective envelopes of torsionfree, almost
  torsion modules. Lines 1049--1060 place them in C_0. Lines
  1100--1119 establish the stated Kronecker example. The source uses
  right modules; apply it to (A')^op. The official history checked on
  September 24 JST lists v2 as current. The later minimal-representative
  corollary at lines 1189--1193 assumes a hereditary torsion pair and
  is not used for general F.
- Sentieri, *A brick version of a theorem of Auslander*,
  [arXiv:2011.09253v1](https://arxiv.org/abs/2011.09253v1),
  `source/arxiv-source.tex`, lines 570--582: existence of a large
  torsionfree, almost torsion module for nonzero F. Lines 589--617:
  every finite exact-category simple of f embeds in one. The official
  history checked on September 24 JST lists v1 only; that versioned
  source was fetched and catalogued. This is not the withdrawn
  join-irreducibility preprint.
- The dual-finiteness lemma and the right-noetherian decomposition
  argument are proved in the
  [preceding approximation note](2026-09-23-234457-noetherian-cosilting-covers-detect-finite-wide-objects.md).
  The all-wide implication uses
  [Claim 96's semibrick theorem](2026-09-08-095704-reflection-cone-and-left-finite-semibricks.md).

## Canonical implications

The approximation test is now exact under P(A): a finite actual
indecomposable decomposition, or a semilocal endomorphism ring, forces
the approximation to be finite-dimensional. Its radical annihilator
always supplies a nonzero large wide object; semilocality makes it
finite. At the locally maximal boundary, the failure is already visible
as unbounded multiplicity of a single critical type.

Claim 143's bound on distinguishable point classes has not controlled
these multiplicities. The full positive proof still requires an argument
using P(A) that excludes this case, or a different global mechanism.
No full campaign target is resolved. No computation or data files were
produced.
