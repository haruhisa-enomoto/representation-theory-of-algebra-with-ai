# Two A4 boundaries and the role of solid compatibility

Date: 2026-10-03T14:17:17+09:00
Agent: Codex
Type: consolidation and research assessment, not a new theorem.
Scope: no new examples, enumeration, computations, or replacement classification.
Evidence levels below are deliberately separate.

## 1. What the two examples establish

An actual submodule U<=M is solid if Hom(U,M/U)=0. We distinguish
full image closure of add(M) from compatibility of nested solid cuts,

    U<=V solid => Hom(U,M/V)=0.                         (K)

| Module | Image closure of add(M) | Intrinsic solid poset | Evidence |
| --- | --- | --- | --- |
| On 1->2<-3->4, M=[1,2]+[2,4]+[1,3]+[3,4]+[2,3] | No: a map [1,2]+[2,4] -> [1,3]+[3,4] has image [1,4], absent from add(M) | (K) holds, hence a finite lattice | proved/agent; bounded independent no-gap check reported by dot |
| On 1->2<-3<-4, M=[1,4]+[2,3] | Yes, for arbitrary matrix maps and multiplicities | Nested solid cuts are incompatible; an explicit join and meet are absent | proved/agent, NOT independently reviewed |

Here plus denotes direct sum. Both arguments are over arbitrary fields.
Neither row is owner-checked, formally verified, or novelty-certified.
Resolving the row/column convention in the second proof does NOT upgrade
its evidence status to independently reviewed.

The first example has every image between indecomposable observed
summands, but misses a matrix-map image. The second satisfies BOTH
conditions and still fails. Thus replacing matrix-image closure by
indecomposable-image closure cannot repair the sufficient direction.
The second support family is even closed under all nonempty interval
intersections. No further closure hierarchy is justified by these data.

Evidence:
- [First example and exact scope](2026-10-03-133252-alternating-a4-solid-lattice-without-image-closure.md).
- Reported independent check of the first example.
- [Second example and four-bound obstruction](2026-10-03-140037-nested-a4-image-closure-does-not-imply-solid-compatibility.md).
- Explicit column convention and self-contained second proof.

## 2. What image closure misses

Image closure controls maps BETWEEN OBJECTS OF add(M), including
arbitrary matrices of maps between the observed indecomposables.
It does not control maps

    U -> M/V

whose source and target arise by independently taking a submodule and
a quotient. Those need not belong to add(M). This is information about
the ambient embeddings and quotient maps, not merely a missing object
among images of original-summand maps.

The two-summand example makes the distinction exact. Put
X=[1,4], Y=[2,3], P=[1,3]. Then

    Hom(P,Y)=0, killed by the boundary arrow 1->2;
    Hom(X,S3)=0, killed by the boundary arrow 4->3;
    Hom(P,S3)=k.

Passing from X to P removes one boundary; passing from Y to S3
removes the other. The resulting map was invisible to image closure
inside add(X+Y). The overlap Y is already present, so adjoining
missing overlaps cannot address this obstruction.

In the five-summand example, the observed [2,3] eliminates the local
cross-Hom obstruction and makes all nested cuts compatible. The
additional interval [1,4] demanded by a matrix image is irrelevant
to that cancellation. Thus full image closure can simultaneously
ask for objects that are unnecessary for lattice existence and fail
to see maps that prevent it.

This does not reduce to total self-Ext being nonzero: the first
example is nonrigid too. The relevant issue is how particular
extensions interact with the actual cuts.

## 3. Why the two positive theorems remain substantive

### Hereditary rigidity

The reviewed hereditary-rigid theorem has a genuine homological
mechanism, independent of any image-closure conjecture.

If N is rigid over a hereditary algebra, then Ext^1(X,Y)=0 for every
submodule X of N and quotient Y of N. A solid V<=N is itself rigid.
Thus, for solid U<=V,

    Ext^1(U,V/U)=0.

The sequence 0->V/U->N/U->N/V->0 and solidity of U then force
Hom(U,N/V)=0. Compatibility supplies intrinsic join and meet
constructions. This theorem explains a broad natural class using
the familiar condition Ext^1(N,N)=0. Its rigid brick-power cover
statements also remain intact.

The first example shows rigidity is not necessary; the second does
not satisfy rigidity and so does not contradict the theorem.
The hereditary assumption also remains essential to the established
argument. No general tau-rigid replacement is suggested here.

### Equioriented type A

The reviewed equioriented theorem is a classification for ALL finite
modules, including nonrigid ones: lattice existence, (K), interval
intersection closure, and full image closure coincide. It also gives
a unique least repair by adjoining the missing intersections.

Its proof uses the one-directional geometry of tails and prefixes.
A hypothetical cross-Hom between cuts forces a genuinely crossing
pair of observed intervals and its missing overlap. Once the overlap
is present, solidity forces incompatible inequalities for its two
cuts. The necessity proof gives four torsion parts whose missing
bound persists despite arbitrary other summands.

Those are structural conclusions, not a small-instance computation.
Arbitrary orientation permits the two independent boundary blockers
seen above, so the same proof mechanism no longer applies. The new
examples locate the theorem's orientation boundary; they do not
weaken its nonrigid scope or its exact least-repair statement.

Both positive results retain their recorded bounded independent
review scopes, not owner-checked/formal/novelty-certified status.

## 4. Is compatibility tautological?

There are three different assessments.

First, (K) is not the definition of being a lattice. It is a sufficient
module-theoretic condition that supplies the actual universal property

    U join V = t_{T(U direct-sum V)}(M).

Whether lattice existence forces (K) for arbitrary hereditary modules
is unresolved here; the stopped converse route is not reopened.

Second, (K) has useful filtration content. The established compatible-cut
result says that a finite chain U_1<...<U_s can occur in ONE brick chain
filtration precisely when Hom(U_i,M/U_j)=0 for all i<=j.
Thus (K) means every inclusion chain of solid parts can be retained
in one compatible brick filtration. This is stronger information than
the mere existence of individual torsion parts. The input from Ringel
is the correspondence of complete torsion-class chains with complete
brick chains and their induced filtrations, not a new assertion of
priority for that theory.

Third, renaming the class of modules satisfying (K), or presenting
(K) as an intrinsic classification without explaining when it holds,
would add little: it still requires locating the solid cuts and
testing their interaction. No new named condition is introduced.

The exact homological obstruction is visible in the ordinary long
exact sequence. For solid U<=V,

    Hom(U,M/V)
      is isomorphic to
    ker[Ext^1(U,V/U) -> Ext^1(U,M/U)].

The injection is the connecting homomorphism, because Hom(U,M/U)=0.
Replacing (K) by the vanishing of these kernels is only an equivalent
reformulation. Its explanatory use is that hereditary rigidity kills
the entire source Ext group. It is not itself a new recognition theorem.

The genuine existing module-theoretic connections are therefore
rigidity/Ext vanishing and simultaneous brick-filtration refinement.
Neither a hierarchy of renamed cut conditions nor the failed image
closure criterion should be promoted as their replacement.

## 5. One possible next route, proposed but NOT pursued

The only next route proposed here is to study the behavior under an
ELEMENTARY EXTENSION DEGENERATION, rather than strengthen closure
conditions or delete vertices.

Question: given a nonsplit short exact sequence

    0 -> A -> E -> B -> 0

over a finite-dimensional hereditary algebra, how do solid torsion
parts and their simultaneous brick-filtration compatibility change
when E degenerates to A direct-sum B? Can the losses or gains be
explained from the extension class and Hom/Ext data of its ends?

This is a question about a standard operation on modules and their
filtrations. It is NOT an assertion that lattice existence is monotone,
nor a claim that every degeneration has a canonical map of solid posets.
No general preservation conjecture is proposed.

The concrete literature foothold is Nornes--Oppermann,
Degenerations of submodules and composition series, arXiv:1403.1429v1.
In source/arxiv-source.tex:
- lines 150--176, Proposition labelled subdegprop, show that if M
  degenerates to N then every submodule of M degenerates to SOME
  submodule of N, using a Riedtmann sequence;
- lines 208--243 emphasize that the resulting map depends on the
  chosen Riedtmann sequence and need not be injective or surjective;
- lines 246--252 give the corresponding composition-series statement.

These are statements about ordinary submodules and composition series,
not preservation of solidity or simultaneous Hom orthogonality.
They supply a relevant established comparison, not an answer to the
proposed question. For geometric orbit-closure language one may work
over an algebraically closed field; the source's Riedtmann-sequence
formulation has the stated artin-algebra scope.

Why this could matter: it would explain how the obstruction changes
under an actual representation-theoretic operation, rather than
recognize another specially defined class. What would increase
confidence is a transport result or obstruction formula controlled
by the extension data BEFORE listing all solid cuts. Merely rewriting
the connecting-kernel condition, imposing preservation of the very Hom
spaces at issue, or generating more orientation examples would not
justify continuing. The source's noncanonicity makes this a tentative
route, not a promised classification or a newly launched programme.

## Sources and checkpoint scope

- [Hereditary-rigid theorem and argument](2026-10-03-103513-rigid-hereditary-solid-lattices-and-exceptional-covers.md).
- [Equioriented theorem and least repair](2026-10-03-111939-equioriented-type-a-solid-lattices-image-closure-and-repair.md).
- [Existing compatible-cut/refinement theorem](2026-09-05-101536-compatible-cuts-and-extension-refinements.md).
- [Ringel, arXiv:2411.18427v4](https://arxiv.org/abs/2411.18427v4),
  source/bricks5.tex 1607--1655, Sections 11.1(2) and 11.2, checked.
- [Nornes--Oppermann, arXiv:1403.1429v1](https://arxiv.org/abs/1403.1429v1),
  exact passages stated above, checked in the local primary TeX.

No new mathematical claim is added to CLAIMS.md. No data file or
verification script was produced or rerun. No new example, extension
calculation, paper draft, or independent audit was undertaken.
The ledger receives only a pointer to this consolidation and the
single tentative, unstarted route.
