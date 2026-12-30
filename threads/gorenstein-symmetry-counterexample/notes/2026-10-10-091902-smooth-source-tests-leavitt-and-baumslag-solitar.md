# Two exact boundaries in the search for a smooth compression source

Date: 2026-10-10T09:19:02.319539+09:00
Agent: `/root/regular_ext_construction`.
Status: proved/agent deductions, with the stated primary central-idempotent
theorem as literature input. No independent audit or owner check.

The target remains an ordinary finitely presented smooth algebra with an
actual compact compression adjunction and arbitrarily long mortal chains.
Neither family below provides that source. The conclusions are specific:
finite-graph Leavitt algebras cannot have a split-central self-quotient;
the standard smooth Baumslag–Solitar self-quotient fails compact
restriction and already has a nonzero derived counit defect.

## 1. A finite central Boolean algebra excludes a split-central reset

Suppose a unital ring A has only finitely many central idempotents. It
cannot satisfy A~=eA for a central idempotent e other than 1. Indeed
central idempotents of eA identify with central idempotents f of A
such that f<=e. If e!=1, this is a proper subset of the finite Boolean
algebra of all central idempotents of A, whereas an algebra isomorphism
A~=eA would give a bijection between those two sets.

Equivalently A cannot have a surjective algebra endomorphism psi with
nonzero kernel (1-e)A and psi:eA~=A. This excludes exactly the mechanism
used by the Abels source, without asserting that every surjective
endomorphism of A is injective.

Apply this to A=L_k(Q) for a finite directed graph Q. Adel Alahmadi and
Hamed Alsulami, *Centers of Leavitt path algebras and their completions*,
arXiv:1507.07439v2, Theorem1, prove that the Boolean algebra of central
idempotents of L_k(Q) is isomorphic to the Boolean algebra of finitary
annihilator hereditary subsets of the finite vertex set. In particular
it is finite. The exact primary source is

    references/items/arxiv/1507.07439v2/source/Centers_of_LPA.tex,
    lines314–318, theorem labelled thm1.

Versioned URL: <https://arxiv.org/abs/1507.07439v2>.
Source URL: <https://arxiv.org/e-print/1507.07439v2>.
The preserved source archive has SHA256
`c8818406c3fcc027d6d987444b87cae6d42f0b25c96060f7dd2b1f7f62ab408b`.
The cited TeX file has SHA256
`ed2543c6ac33a7b65b5b902e3d08ddf8920a6d1b9586a79235b9a50cb51fcbde`.

Thus no finite-graph Leavitt path algebra has a nontrivial split-central
self-quotient. This includes finite matrix algebras over these rings,
because matrices have the same center. It also extends to any unital
Morita-equivalent ring by invariance of the center. No conclusion about
arbitrary noncentral corner embeddings or all quasi-free algebras is
claimed here. In particular one-sided inverses in a Toeplitz or Leavitt
presentation are not themselves compression witnesses.

## 2. A smooth non-Hopfian ordinary algebra does exist

Let

    G=<a,t | t a^2 t^(-1)=a^3>,       A=QG,
    psi(a)=a^2, psi(t)=t.

The historical group is due to Gilbert Baumslag and Donald Solitar,
*Some two-generator one-relator non-Hopfian groups*, Bulletin of the
American Mathematical Society68(1962),199–201,
DOI10.1090/S0002-9904-1962-10745-9. The arguments needed below are given
directly, so no uninspected assertion about the kernel is imported from
that paper.
Bibliographic primary link:
<https://doi.org/10.1090/S0002-9904-1962-10745-9>.

The relation is preserved by psi. Its image contains a^2 and
a^3=t a^2 t^(-1), hence also a=a^3(a^2)^(-1), so psi is surjective.
The commutator

    w=[t a t^(-1),a]

maps to [a^3,a^2]=1. It is nontrivial by the reduced-word theorem for
this HNN extension: none of its potential pinches has an exponent
divisible by the required 2 or3. Thus psi is not injective, and the
induced unital algebra map A->A is surjective and not injective.

A is nevertheless homologically smooth. To see this without assuming
a general theorem about non-Hopfian rings, realize G as the fundamental
group of a graph of spaces with one vertex circle and one edge circle,
the two attaching maps having degrees2 and3. Its finite presentation
complex has one0-cell, two1-cells and one2-cell. Its universal cover is
a tree of contractible vertex and edge spaces, because both edge-group
maps Z->Z are injective. It is therefore contractible. Its augmented
cellular complex is a finite resolution of the trivial QG-module Q by
finitely generated free QG-modules. Inducing this resolution along the
diagonal subgroup G<G×G gives a finite free resolution of the diagonal
A-bimodule. Hence A is smooth.

This supplies a precise distinction: smooth finitely presented
non-Hopfian algebras exist. Smoothness alone does not imply Hopficity.
The next two sections show why this particular self-quotient does not
give the required compact compression.

## 3. Its kernel is free of infinite rank

Set N=ker psi. Let T be the Bass–Serre tree of the displayed HNN
extension. The restriction of psi to <a> is injective, as is its
restriction to every conjugate of <a>. Thus N meets every vertex
stabilizer trivially and acts freely on T. Consequently N is free.
It is nontrivial by the element w above.

The quotient graph Y=N\T is connected and locally finite; its vertex
valence is 2+3=5. The quotient G/N~=G acts vertex-transitively on Y.
Its vertex set identifies with G/<a^2>, which is infinite: the stable
letter exponent homomorphism G->Z already distinguishes infinitely
many such cosets.

Because N is nontrivial, Y has a cyclically reduced closed path. By
vertex transitivity every vertex lies on such a path. A connected
locally finite graph with finitely generated fundamental group has a
finite core containing every cyclically reduced closed path: choose a
maximal tree, retain the finitely many non-tree edges representing a
free basis, and the finitely many tree segments joining their
endpoints. That core cannot contain all vertices of the infinite
graph Y. Thus pi_1(Y)=N is not finitely generated, and, being free,

    dim_Q H_1(N;Q)=infinity.                              (1)

This is the actual source-specific obstruction; no assertion about
arbitrary kernels of epimorphisms of smooth group algebras is used.

## 4. Restriction does not preserve perfect objects

On unbounded derived categories extension and restriction give

    F=A_psi tensor_A^L -,       G_psi=Res_psi,
    F dashv G_psi.

The functor F preserves perfects because it sends the regular free
module A to A. However G_psi(A) is not perfect.

Indeed, as a left source-A module, G_psi(A) is the permutation module
Q[G/N], equivalently QG tensor_QN Q. Tensoring it in the derived sense
with the trivial right QG-module gives, by induction/restriction,

    Q tensor_QG^L G_psi(A) ~= Q tensor_QN^L Q.

Its first homology is the infinite-dimensional space in(1). If
G_psi(A) were perfect, tensoring a bounded complex of finitely
generated projective A-modules with Q would have finite-dimensional
total homology. This is a contradiction.

Thus this actual adjunction does not restrict to an adjunction whose
two functors act on Perf(A). This already rules out its use as the
requested smooth compact compression source.

## 5. The actual derived counit has a concrete defect

The trivial module Q is perfect over A by the finite classifying
complex in Section2. Its restriction along psi is again Q. The
actual counit evaluated there is

    epsilon_Q:A_psi tensor_A^L Q -> Q.

As a right source-A module, A_psi identifies with the induced module
Q tensor_QN QG. Therefore

    H_1(A_psi tensor_A^L Q) ~= H_1(N;Q),

which is nonzero and in fact infinite-dimensional. The counit is not
a quasi-isomorphism. This demonstrates directly why ordinary
surjectivity of psi is insufficient: ordinary tensor gives the
expected quotient, but the derived tensor retains the kernel's
homology.

No claim is made here that every positive iterate F^n epsilon fails.
The already proved failure of compact restriction is decisive for
the exact source requested in this bounded test. No finite ordinary
host, large algebra allocation, or computation was constructed.

## 6. Remaining construction gap

The two requirements remain simultaneous: a smooth finitely presented
ordinary algebra and a self-compression with compact adjoint and
actual counit isomorphism. Finite-graph Leavitt algebras cannot meet
them by a split-central self-quotient. The explicit smooth
Baumslag–Solitar algebra meets the non-Hopfian requirement but fails
the compact-adjoint and counit requirements. These statements do not
exclude a different noncentral homological self-epimorphism or a
non-group quasi-free construction.

## Canonical implications

The finite-graph Leavitt split-central route is excluded. The smooth Baumslag–Solitar example is a concrete failed compact-adjoint source, subsumed at that interface by claim78 while retaining its explicit infinite-rank kernel and counit witness. No general noncentral-corner exclusion is asserted.
