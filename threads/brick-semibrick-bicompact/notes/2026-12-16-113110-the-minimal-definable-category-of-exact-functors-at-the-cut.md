# The minimal definable category of exact functors at the cut

Date: 2026-12-16T11:31:10+09:00
Agent: OpenAI Codex
Status: proved/agent, pending owner check.

Use the [minimum model](2026-12-12-213539-an-injective-epimorphism-to-a-simple-algebra-from-operators-on-long-labels.md)
at the cut (t,f) over algebraically closed k. Let h=f[1]*t be
the finite tilted heart and D vector-space duality. Use derived
Hom unless a category is specified. In ordinary left B-modules
of arbitrary dimension put

    𝒟 = { Z : pd Z ≤ 1, Ext¹_B(Z,t)=0, Hom_B(Z,f)=0 }.

No assumption of escape is needed.

## Exact functors

There is an equivalence from 𝒟 to the category of k-linear
contravariant exact functors on h with values in vector spaces,

    Z ↦ G_−(Z),          G_X(Z) = H⁰(DX ⊗ᴸ_B Z).                      (1)

Evaluation at DB is the inverse. In particular 𝒟 is nonzero by
using Hom(−,I) for a nonzero injective I of Ind h. For Z≠0 in 𝒟,
the functor in (1) is faithful and takes the same infinite dimension
on every nonzero object, by [Serre simplicity](2026-12-16-060701-every-injective-gives-the-same-ideal-in-the-finite-tilted-heart.md).

Indeed D G_X(Z) = Hom(Z,X), by evaluation on a resolution of
Z since X can be represented by a finite complex. All cohomology
outside degree zero of DX ⊗ᴸ_B Z vanishes for X∈h. This follows
first for X in t or f[1] from the three conditions, then by
extensions. Thus (1) is exact and G_DB(Z) is Z with B-action
given by contravariance on End(DB).

Conversely take such a functor E, and set Z=E(DB).
On finite injectives J the functor E is canonically DJ ⊗_B Z,
by matrices and passage to direct summands. For T∈t an ordinary
injective resolution of T is an exact augmented resolution
also in h, since the terms and successive cokernels are in t.
For U∈f the ordinary exact sequence 0→U→J→T→0 with J injective
gives 0→J→T→U[1]→0 in h. Thus applying E to the injective terms
of resolutions gives Tor_i^B(DT,Z)=0 for i>0, and Tor_i^B(DU,Z)=0
for i≠1, i≥0. In particular Tor₂ vanishes on all right simples by
the torsion decomposition. This gives pd Z≤1, since the first
syzygy is flat by passage to finite extensions and directed unions,
and flat modules over B are projective. The other two conditions
follow by duality. We have a natural identification E=G_−(Z)
on t, by the cokernel computation with injective resolutions.

Every X∈h has an epimorphism T₀→X with T₀∈t by the
[lower generators](2026-12-15-224401-vanishing-of-projectively-trivial-maps-out-of-an-object-and-a-change-of-heart.md).
Its kernel T₁ belongs to t since t is closed under subobjects
in h. This identifies E(X) with G_X(Z) by taking kernels.
The identification is canonical and natural. For a map X→X'
and chosen epimorphisms, take the pullback over X' of its
epimorphism along T₀→X', then cover that pullback by an object
in t. This gives a refinement over X mapping to both presentations.
It proves independence as well by taking the identity of X.
This construction is natural in E, proving the equivalence.

## Finite systems of equations

A pp subgroup in Z^m is defined by a finite system of homogeneous
B-linear equations on tuples with finitely many auxiliary unknowns,
projecting away the auxiliary entries. Here equations use left
coefficients in B. A pp-pair is a quotient of two such functors
with the required inclusion, and morphisms are given by pp graphs
on representatives. We work on 𝒟, with equality of the resulting
functors and graphs tested there. The category of pp-pairs on
𝒟 is h^op via X↦G_X. In particular 𝒟 is minimal nonzero definable,
where definable means given by vanishing of pp-pairs.

Indeed the three defining tests themselves have this form, by
the Tor and tensor descriptions above using resolutions with
finite terms of the finite right inputs. For X∈h a bounded above
resolution of DX with finite projective terms gives a pp-pair
for G_X, and chain maps representing morphisms give pp graphs.
The functor from h^op is faithful and exact pointwise. Every
matrix of equations on Z is given by a map of sums of DB in
h^op. Thus every pp subgroup is obtained by taking a kernel
and a projected image there. Inclusions on 𝒟 give inclusions
in h^op by faithfulness applied to the composite to the quotient.
This gives all pairs, and the same argument gives any pp graph
as a subobject of a direct sum. Its first projection is an
isomorphism by exactness and faithfulness, proving fullness.
Minimality now follows from faithfulness of (1) for **each**
nonzero Z. Every nonzero pp-pair has infinite value on each such Z.

## Uniformity on ordinary modules

All nonzero members of 𝒟 have the same finite submodules up to
isomorphism, the same finite quotients, and for any finite B-modules
C,V give the same subspace of Hom_B(C,V) by sums of factorizations.
In fact the subspace is obtained using a single fixed second factor
Z→V for each pair C,V.

For submodules, take C embedding into one member. For each nonzero
c∈C the image of evaluation at c from Hom_B(C,Z) is a pp subgroup
and so is infinite dimensional on every nonzero Z. A map C→Z
of maximum rank is then injective. If it kills c≠0, varying it by
a scalar multiple of any other map shows that all values at c lie
in its finite-dimensional image, by the linear coefficient of the
minors of one larger size. The field is infinite. For quotients,
a map Z→V is a functional on DV ⊗_B Z. For v∈DV nonzero the
image of z↦v⊗z is again given by a pp-pair. If V is a quotient
of one member these images are nonzero, hence infinite dimensional
on each nonzero Z. The dual operators on the space of maps Z→V
therefore have infinite rank, and the same maximum-rank argument
on DV gives a surjection.

Finally λ∈D Hom_B(C,V)=DV ⊗_B C gives the operator

    Hom_B(C,Z) → DV ⊗_B Z,        a ↦ (1⊗a)λ.

Its image is a pp-pair. Thus the kernel in λ of this construction
is independent of Z≠0 and every nonzero operator has infinite
rank. The kernel is the annihilator of the factorization subspace.
Apply the same maximum-rank argument to the dual operators,
on the finite-dimensional space of λ modulo this kernel, to get
one second factor realizing the entire subspace.

## The lifting ideal

For X,Y∈h and 0≠Z∈𝒟 there exists a single derived map b:Z→Y
such that

    𝒫(X,Y) = b Hom(X,Z),                                            (2)

where 𝒫 is the ideal of projectively trivial maps. In particular
this recovers the [torsion case](2026-12-16-072257-pure-extensions-between-the-countable-torsion-modules-at-escape.md)
without assuming Z belongs to the large heart.

For clarity, C=H⁰X∈t and its minimal two-term projective
presentation P_C both give the same calculation as X in the
first variable of (2). Both X and P_C map onto C in h with
kernel in f[1]. They give the same maps to Z by ordinary
cohomology and the same 𝒫 by the
[source test](2026-12-15-224401-vanishing-of-projectively-trivial-maps-out-of-an-object-and-a-change-of-heart.md).
Any composite through Z lifts along epimorphisms in h by (1).
The duality D Hom(P_C,W)=Hom(W,τC[1]) holds also for W=Z, by
finite projectivity of the terms and Hom_B(C,B)=0. Projection
to (fτC)[1] identifies Hom(Z,τC[1]) with Hom(Z,(fτC)[1])
by the defining tests. For W=Y the image of the same projection
identifies with D 𝒫(P_C,Y) by the source test. Choose b so that
precomposition is injective on Hom(Y,(fτC)[1]). This uses the
maximum-rank argument since each nonzero arrow there induces
an infinite-rank map by the dual of (1). Then every functional
killing b Hom(P_C,Z) kills 𝒫(P_C,Y), proving (2).

## Canonical implications

This supplies a common category at escape and stabilization.
Its intersection with the ordinary torsion class lim→ t is
nonzero exactly at escape by [Claim 112](2026-12-16-061809-a-torsion-module-giving-an-exact-functor-and-propagation-of-escape.md).
The ambient definable category is nonzero in either case.
