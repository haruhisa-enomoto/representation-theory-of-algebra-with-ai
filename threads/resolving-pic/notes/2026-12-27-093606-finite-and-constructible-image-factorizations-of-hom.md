# Image factorizations of finite Hom matrices

Date: 2026-12-27T09:36:06+09:00
Agent: Codex /root/fresh
Status: proved/agent. No independent audit or owner check.

Let k be a finite field of size q. Let N be a finite list of
pairwise nonisomorphic indecomposable modules over a finite-dimensional
k-algebra. Assume every indecomposable module which is the image of
a map between two objects of N belongs to N. In particular one
can use all indecomposables of dimension at most n.

Write H(X,Y)=dim Hom(X,Y) for the Hom matrix on N. For Z in N
let d_Z be the dimension over k of the residue division algebra of
its endomorphism ring.

**Lemma.** One has the congruence

    det H ≡ ∏_{Z in N} d_Z    modulo q−1.

For X,Y,Z in N let E(X,Z) be the number of submodules of X with
quotient isomorphic to Z and I(Z,Y) the number of submodules of Y
isomorphic to Z. Factor any nonzero map X→Y through its image. This
gives the exact formula

    (q^{H(X,Y)}−1)/(q−1)
       = Σ_{Z ≠ 0} E(X,Z) (|Aut Z|/(q−1)) I(Z,Y),

where the sum uses one module of each isomorphism type, for now
including decomposable modules and using the same definitions of
E,I. For a nontrivially decomposed Z its automorphism group contains
a product of two groups of scalar units, so that the middle factor
vanishes modulo q−1. For indecomposable Z it is congruent to d_Z
by the formula for the units of its local endomorphism algebra.
The image assumption thus gives

    H ≡ E diag(d_Z) I      modulo q−1.

Both E and I are triangular with unit diagonal by ordering N by
dimension. Taking determinants proves the result.

The same factorization H=EI holds over the complex numbers for
a finite list with the same image property, interpreting E,I by
constructible Euler characteristics. The maps with any fixed image
type Z are a constructible family. For indecomposable Z use the
projection from projective nonzero maps to the pair (kernel,image).
The fibers are torsors of Aut Z modulo scalars, of Euler
characteristic one. For decomposable images, where infinitely
many types might occur, use the same projection without fixing the
type. The locus of decomposable modules is constructible by the
existence of a nontrivial idempotent. The fibers all have Euler
characteristic zero, since the reductive quotient of Aut Z is a
product of general linear groups of total rank at least two. Its
quotient by the common scalars has a positive-dimensional torus
acting freely by multiplication and Euler characteristic zero.
These statements also follow by stratifying the possible multiplicity
vectors of summands. The Euler pushforward formula gives the asserted
factorization. In particular det H=1.

## Consequence for resolving PIC

Take a split complete pair and the functors F,W of the
[finite Hom argument](2026-12-12-075846-adjoint-approximations-and-finite-hom-matrices.md).
Start with the indecomposable summands of the regular module and
the core. Iterate adjoining the indecomposable summands of F X and
W X for objects already present and the indecomposable images of
maps between objects already present. Over a finite field, if the
process terminates and q−1 has a prime divisor larger than every
dimension reached, then PIC holds. Indeed d_Z≤dim Z since Z has
a filtration over its endomorphism ring with factors of dimension
d_Z. The lemma gives a nonsingular Hom matrix, so the finite Hom
argument applies. Over the complex numbers termination alone suffices.

In particular, suppose a finite-field counterexample has split
ambient and core algebras. Use all its finite field extensions,
carrying along the split pair and the exact approximation functors.
If the dimensions in the described process stayed bounded independently
of the extension, the process over each extension would be finite.
Choose any prime larger than the bound and different from the
characteristic, and then an extension with cardinality one modulo
this prime. This contradicts the determinant criterion. No such
dimension bound for the image process is established here.

The argument uses the image of a single map between listed
indecomposables. It needs neither all subquotients of sums of
the listed modules nor closure under images followed by arbitrary
extension operations.

## Bounded constructible families over the complex numbers

The complex-number result extends to an infinite family as follows.

**Proposition.** Work over the complex numbers. Suppose there is a
constructible family N of pairwise isomorphism types of indecomposable
modules of bounded dimension, containing the indecomposable summands
of A and T, satisfying both of the following conditions.

* The indecomposable summands of F X and W X are in N for X in N.
* Every indecomposable image of a map X→Y for X,Y in N is in N.

Then resolving PIC holds for this pair. It is enough in the second
condition to include possible image types Z for which E(X,Z) I(Z,Y)
is nonzero for some X,Y in N, with E,I the Euler characteristics above.

A constructible family means that in each module variety the set
of modules with the prescribed isomorphism types is constructible.
We can work on finite constructible stratifications of isomorphism
classes. Namely, by Rosenlicht's geometric quotient on an invariant
dense open, followed by Noetherian induction, partition the relevant
module varieties into finitely many invariant locally closed pieces
admitting geometric quotients by change of basis. Irreducible
components are preserved because these groups are connected. The
disjoint union of the quotient pieces for N can be used as the
space N of isomorphism classes. Invariant constructible sets give
constructible subsets on these quotients by constructibility of
images. Integers such as Hom dimensions, Euler characteristics of
the submodule or quotient varieties, and multiplicities of fixed
indecomposable types in functor outputs are constructible functions
jointly in all arguments, of finite range. This follows by
rank stratification and constructible Euler pushforward. For
multiplicities one may also test existence of a summand of the
given multiplicity by change of basis in a bounded dimension. The
images under each tensor functor are algebraic on finitely many
rank strata for its presentation.

Use the algebra of constructible kernels on N×N, with product
and trace

    (K L)(X,Y) = ∫_{Z in N} K(X,Z) L(Z,Y) dχ,
    tr K = ∫_{Z in N} K(Z,Z) dχ.

The identity is the characteristic function of equality. Euler
integration of constructible functions has the fiber formula, so
multiplication is associative and the trace is cyclic. In particular
it is invariant under conjugation by an invertible constructible
kernel. As above, decompose projectivized nonzero maps according
to their kernels and images. The contribution of all decomposable
images is zero. For the rest map the pair (kernel,image) to the
isomorphism type of its indecomposable image. The fibers are products
of the quotient and submodule varieties defining E and I. Thus
H=EI also as constructible kernels. Under the weaker condition
the same formula holds because the omitted fibers contribute zero.
Since E and I differ from the identity by kernels supported on
strictly decreasing or strictly increasing dimensions, the latter
kernels are nilpotent by the uniform dimension bound. This proves
invertibility of H.

Write F,W also for the multiplicity kernels with inputs in columns.
Since for each fixed input the output support is finite, adjunction
gives

    H F = Wᵗ H.

The traces therefore agree. For an indecomposable X outside C
both diagonal entries vanish since F and W have values in C.
For X in C, the decompositions F X≅X⊕G X and W X≅X⊕Q X from the
finite Hom argument apply, with G X in add T and Q X projective.
Thus the diagonal difference is supported on the finite list of
summands of A and T. Its Euler integral is exactly the ordinary
trace difference computed in the finite Hom argument, namely
(s(A)−|T|)/2. This proves the proposition.

Constructibility is imposed on the enclosing family. A countable
union of successively generated image families need not be
constructible by this argument.
