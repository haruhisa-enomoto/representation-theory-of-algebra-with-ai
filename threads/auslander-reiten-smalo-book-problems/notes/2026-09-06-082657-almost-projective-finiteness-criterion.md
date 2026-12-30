# A finite criterion for almost-projective finiteness

Date: 2026-09-06T08:26:57+09:00
Agent: codex
Evidence status: proved/agent

## Statement and scope

Let A be a finite-dimensional algebra over an algebraically closed field k.
An **almost projective** module means a nonprojective finite-dimensional left
module C such that a projective cover pi:P->C restricts to a split epimorphism
pi^{-1}(U)->U for every proper submodule U<C. This is the definition in ARS,
V.3, printed p.137. It is invariant under changing the projective cover.

There is a finite, explicit algebraic criterion deciding whether A has
finitely many almost-projective isomorphism classes. It applies to every A
in this field scope, with no representation-type or homological restriction.
It consists of finitely many dimension tests on explicitly constructed
polynomial rank loci. Over effective coefficient fields the prescribed
algebraic operations terminate.

The proof also determines exactly which projective-cover and kernel
multiplicities can occur. Equivalences of module categories preserve
projective covers, subobjects and splitting, so P6 is Morita invariant.
Pass to a basic algebra and write

    A = direct_sum_i P_i,
    JP_i = direct_sum_s X_s^{m_si},

where the P_i are pairwise nonisomorphic indecomposable projectives and the
X_s are the distinct indecomposable summand types occurring among the JP_i.
For nonzero multiplicity vectors a,b, put

    K_a = direct_sum_s X_s^{a_s},    P_b = direct_sum_i P_i^{b_i}.

**Exact presentation-type criterion.** There is an almost projective C
with projective cover P_b and kernel isomorphic to K_a if and only if

    a_s + b_i <= m_si + 1                                  (1)

for every pair with a_s>0 and b_i>0.

In particular, if D=max m_si, all nonzero a_s,b_i are at most D. Every
almost projective module over the basic algebra satisfies

    dim_k C <= D dim_k A - 1 <= (dim_k A)^2 - 1.             (2)

If J=0 there are no almost projective modules, and no maximum D is needed.

This answers [ARS P6](../QUESTIONS.md#p6-finitely-many-almost-projective-modules)
in algorithmic form over algebraically closed fields. It does not give a
general quiver-only classification, settle the arbitrary-Artin-ring question,
or establish publication novelty.

## 1. Testing maximal submodules using a projective cover

It suffices to test maximal submodules of C: a section over a maximal
submodule restricts to a lift of the inclusion of any smaller submodule,
which is equivalent to splitting its pullback.

Let pi:P->C be a projective cover with nonzero kernel K and inclusion f.
Thus f(K) is contained in JP. Write P as a direct sum of indecomposable
projectives with repetitions. For a fixed type P_i and a nonzero row
lambda in k^{b_i}, let p_lambda:P->P_i be the corresponding scalar linear
combination of projections to its copies. This is a split epimorphism.
Let P' be its kernel, so P=P' direct_sum P_i.

Since A is basic and k is algebraically closed, the maximal submodules of
C correspond exactly to the nonzero rows lambda, up to a scalar, for all
types i with b_i>0. Their inverse images in P are

    P' direct_sum JP_i.

The inclusion of K in such an inverse image has components (f',f_i),
where f_i=p_lambda f, viewed as a map into JP_i. We claim that the
restriction over this maximal submodule splits if and only if f_i is
a split monomorphism.

One implication is immediate: a left inverse of f_i, composed with the
projection P' direct_sum JP_i -> JP_i, is a left inverse of (f',f_i).

Conversely, suppose h'f'+h_i f_i=1_K. The image of f' lies in JP'.
Consequently the endomorphism f'h' of P' has image in JP', and its powers
eventually vanish: an A-linear map with image in JP' maps J^rP' into
J^{r+1}P'. Thus 1-f'h' is invertible. The elementary identity

    (1-h'f')^{-1} = 1 + h'(1-f'h')^{-1}f'

shows that h_i f_i=1-h'f' is invertible. Hence f_i has a left inverse.

We have proved the exact criterion

    C is almost projective
    iff p_lambda f:K->JP_i is split monic
        for every i and every nonzero lambda in k^{b_i}.  (3)

In particular, K is isomorphic to a direct summand of every JP_i whose
projective type occurs in P. This already restricts K to the finitely many
types X_s specified above.

For completeness, almost projective modules are indecomposable. If
C=C_1 direct_sum C_2 with both summands nonzero, both proper inclusions
lift through pi. Composing each lift with the corresponding retraction
of C gives C_j as a direct summand of P, so both C_j are projective.
This contradicts the definition of C.

## 2. The coefficient blocks and their exact size bound

For each s,i choose a decomposition of JP_i as above. A map X_s->JP_i
gives m_si endomorphisms of X_s by projecting onto its isomorphic
summands and identifying them with X_s. Reduce these endomorphisms modulo

    rad End_A(X_s).

The quotient End_A(X_s)/rad End_A(X_s) is k. We therefore obtain a
surjective linear map

    q_si:Hom_A(X_s,JP_i) -> k^{m_si}.

Maps to the other indecomposable summand types contribute zero to this
quotient. These are coordinates in the semisimple quotient of the additive
category generated by the X_s.

For a map h:K_a->JP_i, the s-th block in this quotient is a matrix of
size m_si by a_s. Such an h is split monic if and only if each of its
blocks has full column rank. Indeed a left inverse gives left inverses
of the blocks. Conversely, left inverses of all blocks lift to a map g
with gh=1+r, where r lies in rad End_A(K_a); this endomorphism is
invertible, and (gh)^{-1}g is a left inverse.

A map f:K_a->JP_b now determines, for each active pair s,i, a bilinear map

    B_si(f): k^{b_i} x k^{a_s} -> k^{m_si}.                 (4)

Its coordinates are obtained by taking q_si on the component maps of f.
Condition (3) is precisely

    B_si(f)(u,v) != 0 whenever u!=0 and v!=0.              (5)

The coefficient maps from Hom_A(K_a,JP_b) onto the separate spaces of
bilinear maps (4) are jointly surjective: the components of a homomorphism
between direct sums can be prescribed independently, and each q_si is
surjective.

Here is the elementary algebraic-geometric fact needed to classify
possible blocks. Over an algebraically closed field there is a bilinear
map k^b x k^a -> k^m satisfying (5) if and only if

    m >= a+b-1.                                          (6)

For necessity, its common zero equations define m hyperplane sections
of the Segre variety P^{b-1} x P^{a-1}. This projective variety has
dimension a+b-2. At most that many hyperplanes cannot have empty
intersection with it, by the projective dimension theorem. Thus an
empty intersection requires m>=a+b-1.

For sufficiency, identify the two spaces with polynomials of degrees
less than b and a. Polynomial multiplication is a bilinear map into
the polynomials of degree at most a+b-2, of dimension a+b-1. Products
of nonzero polynomials are nonzero. Include this space into k^m.

It follows that all the required blocks exist independently exactly
when (1) holds. A lift f of those blocks is automatically monic:
for any fixed active i and any nonzero lambda, p_lambda f is split
monic into JP_i. Its cokernel C has P_b as projective cover, since its
image is in JP_b; it is nonprojective since K_a is nonzero. Condition
(3) proves that C is almost projective.

This proves both directions of (1), including existence for every
admissible pair. The bounds a_s,b_i<=D follow because a_s,b_i>=1 on
active pairs. Therefore P_b is a summand of A^D, proving (2).
The numerical dimension statement is for the basic algebra; Morita
equivalence is used only to transport the finiteness property.

## 3. Finite polynomial tests for isomorphism-class finiteness

Enumerate all nonzero vectors a,b with coordinates between 0 and D
and retain the pairs satisfying (1). This is a finite list.

For each such pair set

    H_ab = Hom_A(K_a,JP_b).

Treat H_ab as an affine space using a basis. Let F_ab be the locus of
maps satisfying all the conditions (5). It is nonempty by Section 2
and is Zariski open: for each pair s,i, failure is the image of the
closed incidence set

    B_si(f)(u,v)=0
    in H_ab x P^{b_i-1} x P^{a_s-1}.

Projection from the projective factors is closed.

The locus is explicitly computable. For each projective chart fix
one u-coordinate and one v-coordinate to 1, impose the m_si bilinear
equations, and perform exact existential elimination of the remaining
u,v coordinates. Unite the finitely many resulting constructible sets,
then take the complement. This specifies finite polynomial operations,
not an unevaluated quantifier over modules. Projective saturation gives
an alternative computation of the same closed failure set.

Let

    G_ab = Aut_A(K_a) x Aut_A(P_b),

acting by (u,v).f = v f u^{-1}, with f regarded as a map into P_b.
The JP_b condition is preserved by this action.

The G_ab-orbits in F_ab correspond exactly to almost-projective
isomorphism classes with cover P_b and kernel type K_a. One direction
comes from taking cokernels. In the other direction an isomorphism of
cokernels lifts to an isomorphism of their projective covers. It maps
one kernel onto the other and gives the required pair of automorphisms.
Different pairs a,b cannot describe the same module, by uniqueness of
projective covers and Krull--Schmidt decompositions.

The orbit dimension is also a polynomial rank calculation. Form the
linear map, depending linearly on f,

    L_f:End_A(K_a) direct_sum End_A(P_b) -> Hom_A(K_a,P_b),
    L_f(u,v)=v f-f u.

The stabilizer of f is the open subset of ker L_f on which u and v
are invertible. It contains (1,1), so its dimension is dim ker L_f.
The group G_ab is open in End_A(K_a) direct_sum End_A(P_b). Hence

    dim(G_ab.f) = rank L_f.                               (7)

This uses the actual stabilizer as an open subset of a vector space;
there is no inseparability assumption on an orbit differential.

For every possible integer r, construct the locally closed rank locus

    F_ab,r = {f in F_ab : rank L_f=r}

by minors. The desired criterion is

    A has finitely many almost-projective classes
    iff dim F_ab,r <= r for every retained a,b and every r. (8)

We use dim(empty)=-1. All the spaces and matrices in (8) have already
been explicitly specified.

To prove (8), first suppose there are finitely many orbits. Each
F_ab,r is a finite union of r-dimensional orbits, so its dimension is
r if it is nonempty.

Conversely, assume dim F_ab,r<=r. Every orbit in this locus has
dimension r. The group G_ab is connected, since each unit group is
an open subset of an affine space. Thus each orbit is irreducible,
and its closure in the locus is an irreducible component of dimension
r. An orbit is locally closed, hence open in that closure. Two
different orbits cannot both be dense open subsets of the same
irreducible component. There are finitely many components, so there
are finitely many orbits in each rank locus. There are finitely many
rank loci and finitely many pairs a,b.

It is essential to test every rank locus; a generic orbit calculation
alone does not rule out infinitely many orbits on a smaller locus.

## 4. Effectivity and scope of the algorithm

The finite input may be a basic bound-quiver presentation or an
explicit multiplication table together with a basic reduction. Compute
the indecomposable projectives, their radicals and finite Krull--Schmidt
decompositions, the required Hom spaces, and endomorphism-algebra
radicals. These are finite module and finite-dimensional algebra
calculations. The remaining steps are polynomial elimination, minors,
and Krull dimensions. A constructible clause V(I) intersect D(g) has
dimension equal to that of the ideal (I,tg-1) in one added variable.
Finite unions take the maximum. Gröbner calculations therefore
complete the test.

For an implementation, exact coefficients and effective algebraic
operations are required. For example, coefficients in a finitely
presented computable subfield may be handled in its effective algebraic
closure, with finite algebraic extensions as needed for decompositions.
The assertion is not a black-box algorithm on arbitrary unencoded
complex numbers. For an abstract algebraically closed field, (8) is
the same finite algebraic criterion.

This note specifies the general algorithm and proves its termination.
The accompanying program checks selected complete presentation strata;
it is not a general-purpose implementation of the whole algorithm.

## 5. Examples and a nonhereditary parameter family

Quiver representations below assign a vector space to each vertex and
a linear map in the arrow direction. The QPA computation uses right
modules with traversal-order path multiplication, equivalently left
modules over the opposite presentation. No left-right invariance of
almost-projective finiteness is assumed.

For the one-arrow algebra, the sole almost projective is the
nonprojective simple. The only presentation locus has dimension 1
and its orbit has dimension 1.

For A=k[x]/(x^3), JP is indecomposable and D=1. The only possible
kernel and cover are JP and P. Every allowed map has image JP, so
again the sole almost projective is the simple. The Hom space has
dimension 2, its good locus is open of dimension 2, and the orbit
dimension is 2. This example is nonhereditary.

For either the Kronecker algebra or k[x,y]/(x,y)^2, the stratum
K=S, P=P_i with two copies of S in JP_i is k^2 minus zero. Its
orbits have dimension 1, giving the familiar projective line of
distinct almost-projective cokernels.

More significantly, multiplicity-free projective radicals do not
imply finite almost-projective type. Take the quiver

    i --a--> v <--b-- j,       x:v->v,

with relation x^2=0. This algebra has dimension 8. Its projective
radicals are

    JP_i ~= P_v,    JP_j ~= P_v,    JP_v ~= S_v,

so every m_si is 0 or 1. Besides the three nonprojective simples,
its almost projectives are exactly the modules C_t for t in k with

    (dim at i, dim at j, dim at v) = (1,1,2),
    C_t(v) = k[x]/(x^2),
    a(1)=1,     b(1)=1+t x.

Both maximal submodules are projective, isomorphic to P_i and P_j.
Therefore C_t is almost projective. Any isomorphism C_t->C_s must,
by commuting with x, act at v by multiplication by a unit c+d x.
Compatibility with a forces d=0, and compatibility with b then
forces t=s.

For exhaustiveness, (1) permits only the three simple-module
presentations and K=P_v, P=P_i direct_sum P_j. In the latter case
each component of f identifies P_v with a projective radical.
A common automorphism of P_v normalizes one component to 1; scalar
automorphisms of P_i and P_j normalize the other to 1+t x. Thus
the stated list is complete. For this pair, F_ab is 4-dimensional,
G_ab is 4-dimensional, and every stabilizer is 1-dimensional.
Its 3-dimensional orbits detect the parameter in (8).

Finally, the algebraically closed hypothesis in (1) cannot be
discarded. Multiplication in F_4 gives a nonsingular bilinear map

    F_2^2 x F_2^2 -> F_2^2,

although 2+2>2+1. Over the two-arrow Kronecker algebra over F_2 it
gives almost-projective presentations with a=b=m=2. Over an
algebraic closure the bilinear condition fails. The finite census
checks this field boundary explicitly.

## 6. Literature position and novelty assessment

The book statement is ARS, *Representation Theory of Artin Algebras*,
Cambridge Studies in Advanced Mathematics 36 (1995), printed p.411,
P6 in the repository catalog; the definition is on printed p.137.
The existing OCR and source images are cataloged under the ARS book.
The bounded-length observation is also present in ARS, XI,
Exercise 15(g), printed p.404. Boundedness itself is not new here.

Roberto Martínez-Villa, *Almost projective modules and almost split
sequences with indecomposable middle term*, Communications in Algebra
8 (1980), 1123--1150,
[DOI 10.1080/00927878008822512](https://doi.org/10.1080/00927878008822512),
already gives the irreducible-kernel description in Proposition 2,
the decomposable-map criterion in Theorem 4, and the nonsingular
bilinear coefficient criterion in Proposition 5 and its corollary,
printed pp.1126, 1130, 1132--1133. Those four source pages were
visually checked. The reusable text is
`references/derived/text/martinez-villa-almost-projective-indecomposable-middle.txt`;
images are under
`references/derived/pages/martinez-villa-p6-irreducible/`.
Sections 1--2 above give a direct proof from the projective-cover
definition, but the underlying matrix description must be credited
to this older work.

Martínez-Villa's *Almost projective modules over an hereditary algebras*,
Anales del Instituto de Matemáticas, Universidad Nacional Autónoma de
México 20 no.1 (1980), 1--89, expressly uses the action of
Aut(L) x Aut(P) on an open irreducible-map locus; its introductory
discussion on printed p.11 states this method, and Theorem 3.15 gives
a structural hereditary classification. The existing derivative is
`references/derived/text/martinezvilla-almost-projective-hereditary.ocr.txt`,
lines 1360--1442 for the orbit-method discussion. It is therefore
incorrect to claim the orbit approach itself as new.
The original printed p.11 was also visually checked; its image is
under `references/derived/pages/martinez-villa-p6-hereditary/`.

The institutional abstract of Kaynarca--D'Este--Keskin Tütüncü,
*Almost Projective Modules Over Non-Hereditary Algebras*,
Contemporary Mathematics 785 (2023), 167--177,
[DOI 10.1090/conm/785/15784](https://doi.org/10.1090/conm/785/15784),
reports examples and asymmetry under passage to the opposite algebra.
Its full text was not used as mathematical evidence here.
The recent Cerulli Irelli--Feigin--Reineke paper
[arXiv:2607.20336v1](https://arxiv.org/abs/2607.20336v1),
*Extremality of principal quiver Grassmannians*, uses almost
projective representations in the Dynkin setting: local
`references/items/arxiv/2607.20336v1/source/Final.tex`,
lines 255--257 and 375--409 establish that scope and definition.
It does not supply a general P6 criterion.

The internal catalogs and settled index contained no P6 resolution.
Current exact-statement, algorithm, orbit and finiteness searches did
not locate the full criterion (8). Forward-citation checks of the
1980 Communications in Algebra paper and the 2023 chapter exhausted
OpenAlex's 7 and 0 records respectively; the first list merged to 6
distinct citing works. Semantic Scholar returned HTTP 429 in both
checks, so combined coverage is incomplete. The most direct recent
leads are the 2023 chapter and the 2026 Dynkin paper above.

The conservative assessment is an explicit general decision procedure
assembled from classical almost-projective structure and effective
algebraic geometry, with the exact multiplicity feasibility statement
made explicit. It is not presently a supported standalone publication
claim. An algorithmic answer to the book's broad “describe” request
should be distinguished from a useful structural classification of all
algebras satisfying it.

## 7. Verification

The [verification program](../../../experiments/auslander-reiten-smalo-book-problems/almost_projective_finiteness.py)
and [computation record](../../../results/auslander-reiten-smalo-book-problems/almost-projective-finiteness.md)
check five symbolic presentation loci, the polynomial-multiplication
block of dimensions (2,2,3), and all 584 coefficient tensors for the
specified eight strata over F_2. QPA checks the literal projective-cover
definition on 4,944 nonzero proper submodule inclusions of their 468
monomorphic presentations. The additional fork family is checked
over F_3, including distinct isomorphism classes, projective kernels
and endomorphism dimensions. These computations support the proof;
they do not extend their finite scope or independently certify the
general theorem.

The authoring-agent audit checked the reduction to maximal submodules,
the left-inverse argument, both directions and realizability in (1),
the complete list of presentation types, the orbit/isomorphism
bijection, the stabilizer dimension in every characteristic, and the
need to test nongeneric rank strata. No independent-agent or owner
proof audit is asserted.

## Canonical implications

ARS P6 is resolved in algorithmic form at proved/agent for every
finite-dimensional algebra over an algebraically closed field.
The full Artin-ring question and a general structural classification
remain outside this result. The proof adds no homological implication
edge and does not change any FD Atlas question's status.
