# Asai's conjecture for all tame algebras

Date: 2026-09-09T03:24:55+09:00
Agent: codex
Status: proved/agent

## Theorems and scope

Let k be algebraically closed, of arbitrary characteristic. All ordinary
modules over finite-dimensional algebras are finite-dimensional unless
specified otherwise. Tame includes finite representation type here.

**Theorem A.** If A is a tame finite-dimensional k-algebra, every
bicompact torsion class in mod A is functorially finite.

The proof uses the ordinary wide category attached to the finite-length
part of the HRS heart, rather than assuming that the complete algebra
model of the heart itself is tame. The latter assumption is not made.
This proves Asai's assertion throughout tame representation type; it
does not resolve any of the four conjectures over all finite-dimensional
algebras. A counterexample to Asai must consequently be wild.

The algebraic input is useful independently.

**Theorem B.** Let Gamma be a complete basic k-algebra with finitely
many simple modules and finite-dimensional radical quotients. Suppose
every Gamma/J(Gamma)^n is tame. If Gamma is infinite-dimensional, it
has an infinite continuous prime quotient that satisfies a polynomial
identity. It therefore has an infinite continuous quotient finite free
over a central copy of k[[t]].

No Noetherian hypothesis, bound on the dimensions of the radical
quotients, or finite presentation of the relations is assumed. The
proof reduces to Ringel's classification of complete local algebras.

## Tameness under the finite functors used below

Two elementary transfer facts will be used.

First, if E:mod B -> mod A is k-linear, exact and fully faithful,
where A and B are finite-dimensional, then tameness of A implies
tameness of B. Write P=E(B). The finite tensor-functor argument gives
E=P tensor_B -, and its right adjoint Hom_A(P,-) recovers every
B-module on the image of E. Indecomposability and isomorphism classes
are preserved, and dim E(V) is bounded by dim P times dim V.
For each fixed dim V, apply Hom_A(P,-) to the finitely many tame
one-parameter families and exceptions of A in this bounded dimension
range. The Hom functor is a kernel of a finite matrix of polynomial
maps. Its rank is constant away from finitely many parameter values,
and on this open set it supplies a one-parameter family of B-modules.
The exceptional parameters supply finitely many further modules.
Thus all indecomposable B-modules of the chosen dimension are covered.

Second, tameness passes from a finite-dimensional algebra B to eBe for
an idempotent e. Induction Be tensor_(eBe) - is fully faithful, since
applying e recovers the original module. In particular

    End_B(Be tensor_(eBe) V)=End_(eBe)(V).

It preserves indecomposability and has dimension at most dim Be times
dim V. Restrict the bounded-dimensional tame B-families by e to recover
all V. The idempotent acts on a finite free parameter module; its image
is a finite projective module over the polynomial parameter ring, hence
free. This again gives tame families. Exactness of induction is neither
asserted nor needed.

These arguments may first give families over k[t]_f. They give the
usual polynomial-ring formulation of tameness as well: inside the
generic fiber, take the algebra-span of a polynomial lattice. For a
finite-dimensional coefficient algebra this is a finite, stable,
torsion-free k[t]-module, hence free. It agrees with the original family
after localization; the finitely many excluded fibers are handled as
exceptions. Tameness also passes to finite-dimensional quotients, either
by the first argument or by inflation.

## A local consequence of Ringel's classification

We need the following consequence at its exact scope.

**Local lemma.** Let C be an infinite-dimensional prime complete local
k-algebra with finite-dimensional radical quotients. If every continuous
finite-dimensional quotient of C is tame, then

    Z(C) intersect J(C) != 0.                            (1)

Ringel's Theorem (1.4), printed page 285, says that a complete local
algebra either has a quotient among his finite wild algebras
(a), (b), (b^op), (c), (d),
is a quotient of the completion of one of the nine algebras on printed
page 284, or is one of two finite Frobenius exceptions in characteristic
two. The wild quotients are excluded here. Their kernels are continuous:
in a finite-dimensional quotient the image of the Jacobson radical is
nilpotent, so the kernel contains a radical power. The characteristic-two
exceptions are finite-dimensional, as stated in the paragraph following
the theorem. They cannot give the present C.

Here are the nine presentations, with products in ordinary algebra order.
The parameters and signs were checked against the source image:

| Type | Relations | Parameters |
|---|---|---|
| 1 | yx=xy=0 | |
| 2 | yx=x^n, xy=0 | n>=2 |
| 3 | yx=x^n, xy=y^m | n>=2, m>=3 |
| 4 | yx=x^2, xy=a y^2 | a!=0,1 |
| 5 | x^2=(yx)^n y, y^2=(xy)^n x | n>=1 |
| 6 | x^2=(yx)^n y, y^2=0 | n>=1 |
| 7 | x^2=(yx)^n, y^2=(xy)^n | n>=2 |
| 8 | x^2=(yx)^n, y^2=0 | n>=2 |
| 9 | x^2=y^2=0 | |

All statements below are in the complete local quotient C. Put p=xy
and q=yx where convenient.

Type 1 is commutative, so any nonzero radical element proves (1).
In type 2, x^(n+1)=x(yx)=(xy)x=0. The ideal generated by x is
spanned by x,...,x^n and is nilpotent, so primeness kills it. The
remaining algebra is a quotient of k[[y]] and (1) follows.

Types 3 and 4 have only finite-dimensional complete local quotients.
For type 3, associativity gives

    x^(n+1)=x^(m(n-1)+1),
    y^(m+1)=y^(n(m-1)+1).

The exponents on the right are strictly larger. Completeness and
invertibility of 1 minus a radical element give x^(n+1)=y^(m+1)=0.
The two mixed products reduce to pure powers, so the algebra is finite.
For type 4 the two associative calculations give
(1-a)x^3=0 and a(1-a)y^3=0. All words of length three then vanish.

For types 5 and 6 one has

    x^3=p^(n+1)=q^(n+1).                                (2)

In type 5 this is also y^3, so z=x^3=y^3 is central. In type 6,
y x^2=0, and (2) gives y x^3=x^3 y=0; thus z=x^3 is again central.
If z were zero, the alternating words of length 2n+2 would vanish.
The defining square relations replace a square either by zero or by
words of strictly larger length. Modulo any radical power, repeated
replacement therefore expresses a sufficiently long word as zero or
as alternating words of at least its original length. They vanish by
(2). Separation then makes a radical power zero. Consequently the
quotient is finite-dimensional when z=0. Infinitude forces the required
nonzero central radical element.

In type 7, associativity gives x^3=y^2 x and y^3=x^2 y. Hence
c=x^2-y^2 satisfies c x=c y=0, so it annihilates the radical on the
right. Primeness and the nonzero radical force c=0. The common value
z=x^2=y^2 is central; moreover

    pq=qp=z^2,       p^n=q^n=z,
    z^2=z^(2n).

Thus z^2=0, by invertibility of 1-z^(2n-2), and primeness forces z=0.
The remaining relations x^2=y^2=p^n=q^n=0 make this quotient finite.
In type 8, y x^2=0 gives x^3=q^n x=0, and then
p^(n+1)=q^(n+1)=0. The same increasing-length square reduction used
above makes the complete quotient finite-dimensional.

Finally, in type 9 the element z=xy+yx is central. If z=0, the
relations also give yx=-xy and all words of length three vanish. An
infinite quotient therefore has z!=0. This argument works in
characteristic two too. These cases prove the local lemma.

## Prime quotients and their corners

By the closed-ideal construction in
[the PI reduction](2026-09-09-004110-polynomial-identities-force-finite-canonical-models.md),
every infinite Gamma as in Theorem B has an infinite continuous prime
quotient Lambda such that every nonzero closed two-sided ideal has
finite codimension. Write J=J(Lambda). Its finite radical quotients
are tame, by quotient transfer. Choose a nonzero primitive idempotent
e, and set

    C=e Lambda e,       r=e J e,       M=Lambda e.

Initially C carries the topology induced from Lambda. It is a
linearly compact local algebra, complete for this topology; its radical
is r and r^n tends to zero. We must justify using the radical-adic local
classification, rather than assume that an arbitrary corner is finitely
generated.

If r/closure(r^2) had dimension at least three, three independent
continuous linear functionals would give a continuous quotient

    C -> k<x,y,z>/(x,y,z)^2.

This is Ringel's four-dimensional wild algebra (a). The quotient would
factor through e(Lambda/J^h)e for some h, a corner of a tame algebra,
which is impossible. Hence dim r/closure(r^2)<=2.

Lift a basis of this space. The resulting map from the complete free
algebra on at most two generators to C is continuous, with closed image.
Successive substitution modulo closure(r^n) shows the image is dense,
since r^n tends to zero. It is therefore surjective. Images of the
finitely generated arrow-ideal powers are closed and have finite
codimension. They are precisely r^n. These powers are open for the
induced topology and form the same topology, because r^n subset eJ^n e.
Thus C is complete radical-adically with finite radical quotients.

Every finite-dimensional continuous quotient of C factors through a
corner e(Lambda/J^h)e and is tame. The ring C is prime. Also every
nonzero closed ideal K of C has finite codimension: the nonzero closed
ideal I=closure(Lambda K Lambda) is cofinite in Lambda, and

    e I e=K.

The equality follows from e(Lambda K Lambda)e=CKC=K and continuity
of the projection a -> eae.

We next show that M is finitely generated over C. The ideal
I_e=closure(Lambda e Lambda) is nonzero and cofinite, so J^h subset I_e
for some h. Multiplying by Je gives

    J^(h+1)e subset closure(M r).                        (3)

Indeed (Lambda e Lambda)(Je) is contained in M(eJe)=Mr, and
multiplication is continuous. Choose a finite-dimensional subspace V
of M spanning M/closure(Mr), which is finite-dimensional by (3).
Iteration of M=V+closure(Mr) gives

    M subset VC+closure(M r^n)       for every n.

The submodule VC is closed, being a continuous linear image of a finite
sum of copies of C. Also Mr^n subset J^n e. Separation proves M=VC.

The left action gives an injection

    Lambda -> End_C(M):                                  (4)

if a Lambda e=0, primeness and e!=0 imply a=0. If C were finite-
dimensional, (4) and finite generation of M would make Lambda finite-
dimensional. Thus C is infinite, and the local lemma gives a nonzero
central element z in r. Its principal ideal zC is closed and cofinite.
The central-parameter argument of the PI reduction makes C finite free
over k[[z]]: primeness makes z regular, and successive expansion modulo
z supplies finite generation and completeness.

Consequently M is finite over k[[z]], and (4) embeds Lambda into
End_(k[[z]])(M), a PI algebra. For completeness, if a module over a
commutative ring has t generators, its endomorphism ring is a quotient
of the subring of M_t(R) preserving the kernel of R^t -> M; it therefore
satisfies the standard matrix identity of degree 2t. This proves that
Lambda is PI. Applying the PI reduction once more supplies an infinite
continuous quotient finite free over a central k[[t]]. Theorem B follows.

## Finite canonical generators also control the ordinary wide model

Let (T,F) be bicompact, with finite canonical label semibricks D,U,
so T=T(D) and F=F(U). Let W be a wide subcategory containing D and U,
and suppose W has a complete basic algebra model Gamma with finitely
many simples and finite radical quotients.

**Controller lemma.** Every continuous PI quotient of this Gamma is
finite-dimensional.

If an infinite PI quotient existed, the PI reduction would give a
further continuous quotient Lambda finite free of positive rank over
a central R=k[[t]], with t in J(Lambda). Choose a lift zeta in J(Gamma)
of t. The Gamma-modules corresponding to the finitely many objects of
D and U are killed by zeta^a for some common a.

Put V_n=Lambda/t^n Lambda and apply the exact equivalence E:fl Gamma -> W
after inflation. All V_n are finite-dimensional radical-nilpotent
Gamma-modules. As in
[the central lattice proof](2026-09-08-234848-central-finiteness-forces-finite-canonical-wide-categories.md),
their t-endomorphisms turn E(V_n) into free R/(t^n)-modules of a fixed
positive rank. Compatible bases give a nonzero finite free R-module
P_R carrying an A-action, with P_R/t^n P_R=E(V_n).

Fix B in D or U. Full faithfulness at each finite level forces every
A-map from B to E(V_n), and every A-map from E(V_n) to a finite direct
sum of B, to intertwine the Gamma-action. The element zeta^a kills
the finite Gamma-module corresponding to B but acts as t^a on V_n.
Thus the maps are killed by t^a in the appropriate direction.
Reducing an R-linear map involving B tensor R and P_R modulo every
t^n shows its image lies in every power of t. It is zero. Clearing
denominators in the finite module-map equations, with K=k((t)), gives

    Hom_(A tensor K)(B tensor K,P_K)=0,
    Hom_(A tensor K)(P_K,B tensor K)=0.                   (5)

This uses only the finite-level exact equivalence. It does not define
E on arbitrary infinite modules. The lift zeta need not be central in
Gamma: it acts centrally on the quotient modules V_n, and ordinary
Gamma-module maps intertwine its action in either direction.

The finitely many matrix coefficients of P_K and the nonzero maximal
minors certifying (5) lie in a finitely generated commutative k-subalgebra
of K. Invert the required minors and take a maximal ideal. Algebraic
closure supplies a nonzero finite-dimensional A-module X of the same
dimension vector with

    Hom_A(D,X)=0=Hom_A(X,U).

It belongs to F and T, a contradiction. This proves the controller
lemma. No openness assumption on the simple objects of W was needed.

The monomial criterion of Claim 119 also extends to this W. An infinite
finite-quiver model with finitely many forbidden paths has an infinite PI
quotient, by the periodic-path argument in that claim's evidence. The
actual model of W has finitely many minimal relations by Claim 120.
Thus a monomial actual model is finite-dimensional as well.

## Applying the two reductions to a tame algebra

Let H=F*T[-1] and let L be its finite-length Serre subcategory.
By [Claim 96](2026-09-08-094239-finite-length-heart-core-is-wide.md),

    W_L=thick(L) intersect mod A

is wide, standard cohomology preserves thick(L), and
thick(L)=thick(D union U). In fact W_L is the smallest ordinary wide
subcategory containing D and U. To verify this last assertion, if V
is any such wide subcategory, the full subcategory of complexes whose
standard cohomology lies in V is thick: the long exact cohomology
sequence uses only kernels, cokernels and extensions in V. It contains
D and U, hence thick(L), and consequently contains W_L in degree zero.

The category W_L has only finitely many simple objects. Each module
in D union U has finite length in W_L, because every strict chain is
a strict chain of ordinary submodules. Let S be the finite union of
their W_L-composition factors. The ordinary category Filt_A(S) is wide,
lies in W_L, and contains D and U. Minimality therefore gives

    W_L=Filt_A(S),       S finite.                       (6)

The exact complete basic model Gamma of (6) exists by
[the realization theorem](2026-09-09-005250-canonical-length-parts-have-complete-algebra-models.md).
Every mod(Gamma/J^n) embeds exactly and fully faithfully into mod A.
If A is tame, all these finite-dimensional algebras are tame, by the
finite transfer argument above. If Gamma were infinite, Theorem B
would supply an infinite continuous PI quotient, whereas the controller
lemma forbids one. Hence Gamma is finite-dimensional and W_L is
functorially finite.

The [reflection lemma](2026-09-08-095704-reflection-cone-and-left-finite-semibricks.md)
now gives W_L=mod A. Its hypotheses hold: bicompactness makes every
nonzero H-object have a simple quotient, and W_L contains the underlying
modules of all H-simples. Claim 96 then gives L=H. Thus H is a length
heart, equivalently T is functorially finite. This proves Theorem A.

## Source audit and canonical implications

The new classification input is Claus Michael Ringel, *The representation
type of local algebras*, in Dlab--Gabriel (eds.), *Representations of
Algebras*, Lecture Notes in Mathematics **488** (1975), 282--305,
[DOI 10.1007/BFb0081230](https://doi.org/10.1007/BFb0081230).
The local classification is Theorem (1.4), printed page 285; the nine
presentations and the wildness statement (1.2) are on page 284. The
characteristic-two Frobenius exceptions are stated on pages 285--286.
The source concerns complete local algebras, not just finite algebras.
Its two generator forms and characteristic exceptions were checked
against the page images.

The unchanged Benson original is
`[local literature archive: r/ringel_cm/the-representation-type-of-local-algebras.pdf]`.
The reusable derivative is
`references/derived/text/ringel-representation-type-local-1975.txt`,
and the checked images are
`references/derived/pages/the-representation-type-of-local-algebras_p3.png`
and `references/derived/pages/the-representation-type-of-local-algebras_p4.png`.
The publisher and Bielefeld repository identify the chapter as 1975;
the later online publication date is not used as its year.

Rowen's central-intersection theorem and the complete model realization
have the exact source audits in the linked earlier notes. The transfer
arguments, local central-element calculation, corner argument, controller
lemma and application to all tame A are agent proofs. No computational
algebra experiment or data output was used.

Theorem A extends Claim 72 from defined Krull--Gabriel dimension to all
tame algebras, including the previously unresolved tame cases with
undefined Krull--Gabriel dimension. Theorem B is an independent constraint
on complete algebra models. The controller lemma extends Claim 119's
PI-quotient exclusion to the ordinary wide category containing both
canonical boundaries. The four conjectures at full scope remain open.
