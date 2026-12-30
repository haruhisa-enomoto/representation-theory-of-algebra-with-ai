Date: 2026-09-09T09:49:22+09:00
Agent: Codex; audit by independent subagent ext_submodule_audit

Original audit date: 2026-09-09T09:41:37+09:00
Agent: Codex /root/ext_submodule_audit

# Independent audit of the A9 whole-Ext counterexample

Candidate: `barbell-whole-ext-counterexample.md` in this directory.
Scope: mathematical correctness with the classical finite-dimensional
string/band classification admitted at precisely the scope stated below.
The classification's external proof and source dependency are being checked
separately by the lead; this audit does not certify that source branch.
No canonical claims, prior external audit verdicts, computational results,
or classification of minimal representation-infinite algebras were used.
No computation or canonical edit was performed.

## Verdict

The proposed counterexample is correct under the admitted string/band
classification. The explicit A9 is distributive and minimal
representation-infinite, and it has no nonzero indecomposable pair U,V with
`Hom_A(U,V)=0` and a whole Ext bimodule top of dimension at least two.
All steps pass in arbitrary characteristic, including characteristic two.

Two wording corrections should be incorporated before recording the proof:

1. A band word must be a primitive cyclic string **all of whose positive
   powers are admissible strings**. Merely saying “cyclic nonbacktracking”
   does not include the relations at the cyclic junction. For example, a
   single square-zero loop is nonbacktracking but cannot define a band.
   The candidate's actual argument uses the full admissibility condition.
2. In the seven-letter bound for `A/(αβ)`, the interior traversal is
   `β δ⁻¹ γ^± δ β⁻¹`, or its inverse, rather than the presently listed
   `β,δ,γ,δ⁻¹,β⁻¹`. The latter is not composable in path order. This is a
   path-direction typo; the bound is correct. For example,
   `α⁻¹ β δ⁻¹ γ δ β⁻¹ α` is an admissible length-seven string.

The broader detection statement allowing stable Ext subbimodules and the
existence of consecutive lengths are outside this verdict.

## Admitted classification and its applicability

The input used is the following theorem for a finite-dimensional monomial
string algebra over an algebraically closed field: each indecomposable
finite-dimensional module is a string module or a band module. A string word
of l letters has total dimension l+1. Bands are obtained from primitive
cyclic string words with all positive powers admissible, together with an
invertible indecomposable parameter; their arrow maps have the usual
occurrence-by-occurrence block construction.

The specified A and both quotients satisfy the theorem's hypotheses.
Their presentations are monomial. In A, every nonzero path has length at
most two, and the ideal of relations is admissible: it lies in the square
of the arrow ideal and contains its cube. Adding either αβ or γδ as a
relation preserves these facts. At vertex 1 the outgoing arrows are α,β
and the only incoming arrow is α. At vertex 3 the corresponding arrows
are γ,δ and γ. Vertex 2 has two incoming arrows and no outgoing arrows.
Thus the bound of two arrows entering or leaving each vertex holds.

For each arrow there is at most one predecessor and at most one successor
whose composition survives. The only surviving length-two paths in A are
αβ and γδ. Passing to either quotient removes one of these possibilities
and introduces none. This verifies the string-algebra continuation
conditions explicitly, including the loop arrows.

This audit does not silently extend the classification to arbitrary
special biserial algebras with nonmonomial relations or to modules over
the infinite-dimensional algebra T appearing later. The latter is treated
by elementary arguments only.

## Distributivity, proper quotients, and infinitude

The nine paths
`e1,e2,e3,α,γ,β,αβ,δ,γδ` form a basis. Every primitive corner has a chain
of subbimodules: the diagonal corners are two dual-number rings and k,
and each of the two bridge corners is a regular length-two module for
its source dual-number ring with scalar target action. For an ideal I,
its components `ei I ej` recover I by direct sum. This component operation
preserves sums and intersections, embedding the ideal lattice as a
sublattice of a product of chains. The distributivity argument is valid.

Every nonzero ideal has a nonzero primitive component. A nonzero component
in a bridge corner contains its socle vector αβ or γδ. A nonzero component
in either loop corner contains that loop, since the only nonzero ideals
of a dual-number ring are its radical and the ring itself; multiplying by
the outgoing arrow gives the corresponding bridge socle vector. A nonzero
component at vertex 2 contains e2, whose left multiples include both socle
vectors. Thus every nonzero ideal contains `kαβ` or `kγδ`.

In `A/(αβ)`, a nontrivial cyclic admissible word visiting vertex 1 from
vertex 2 would have to contain `β⁻¹ α^ε β`: immediate return is forbidden
by cancellation, and there can be only one loop letter. For ε=+1 it
contains the forbidden αβ; for ε=−1 it contains the forbidden inverse
`β⁻¹α⁻¹`. A cyclic admissible word confined to the loop at vertex 1 is
also impossible because its square is forbidden. Therefore a band word
cannot visit vertex 1.

On vertices 2 and 3 alone, arriving at vertex 2 along δ leaves only the
immediate inverse δ⁻¹, which is forbidden. A cyclic word confined to γ
is excluded by γ²=0 and its inverse relation. Thus the quotient has no
band word. More strongly, every occurrence of α or α⁻¹ in an ordinary
string is at one of its ends: α cannot be followed by β, and α⁻¹ cannot
be preceded by β⁻¹, while another loop letter would cancel or violate a
square-zero relation. Between those possible end letters a string can
make at most the single traversal
`β δ⁻¹ γ^ε δ β⁻¹`, in either orientation. Hence its length is at most
seven. The finite alphabet and bounded length give finitely many strings;
the admitted classification gives representation finiteness. The
quotient by γδ is obtained by interchanging vertices 1 and 3 and has the
same conclusion. Since any nonzero ideal contains one of these two lines,
every proper quotient of A is a quotient of a representation-finite
algebra and is representation-finite.

Infinitude does not require another classification. Rechecking the
specified endpoints directly, let U have spaces `(R,R,0)`, where
`R=k[c]/(c²)`, β=id and α multiplication by c; let V have spaces
`(0,0,S)`, where `S=k[a]/(a²)`, with γ multiplication by a. Their supports
give `Hom(U,V)=0`, and their local endomorphism rings prove that both
are indecomposable. The cover `e3A→V` has kernel
`kδ⊕kγδ`, supported at vertex 2. As `Hom(e3A,U)=Ue3=0`,
`Ext_A^1(V,U)=Hom_k(kδ⊕kγδ,R)` has dimension four. Write f1 for the map
γδ↦1, δ↦0 and f0 for δ↦1, γδ↦0. Postcomposition by c acts on the
values, and the right-A-linear lift `p↦γp` of the a-endomorphism gives
`f1 a=f0`, `f0 a=0`. This is the regular module over
`Λ=k[c,a]/(c²,a²)`.

Its radical has basis `f0,cf1,cf0`, and the radical of that submodule is
`kcf0`. The two classes f0 and cf1 therefore give the refined block
embedding. Its proof applies because this radical is stable under both
endpoint actions: the extension compatibility equation may be reduced
inside the submodule, recovering a Kronecker morphism. The endpoint
endomorphism reduction has nilpotent kernel, giving indecomposability
preservation and isomorphism reflection exactly as in the directly
checked block argument. Applying it to `(k,k;1,λ)` gives infinitely many
pairwise nonisomorphic length-six indecomposables as λ varies in k. More
generally it gives the stated 6n families. This establishes infinitude and,
together with the quotient argument, minimal representation infinitude.

## Band arrow maps and passage from a putative pair

For any band word of A, a visit to either source vertex through its bridge
must traverse exactly one loop letter before leaving through the bridge.
Leaving immediately cancels the incoming bridge letter. Two consecutive
loop letters either cancel or are forbidden by a square-zero relation or
its inverse. At vertex 2 an incoming bridge traversal must leave using
the other bridge, as using the same bridge would cancel. A band cannot
be confined to a loop. This forces alternating visits to the two source
vertices, with one loop letter at each visit.

Consequently each position at vertex 1 has exactly one incident β-letter,
and each position at vertex 2 also has exactly one incident β-letter.
These letters provide a perfect matching of the position sets. Each
matching block in a band module is invertible: it is an identity block
or an invertible parameter block, with the appropriate orientation.
Thus β is an invertible block permutation matrix. The same argument
applies to δ. Their vertex dimensions are therefore `(h,h,h)` with h>0.

The loop letters also pair all positions at their respective source
vertices, in disjoint pairs. Each contributes a square-zero two-block
map with invertible off-diagonal block, conjugate to a direct sum of
size-two nilpotent Jordan blocks. Hence each loop on a band has no
size-one block, and h is even. This assertion is independent of the
orientations of the loop occurrences and of the characteristic.

If the proposed whole-Ext pair existed, choose two classes independent
modulo both endpoint radicals. The ordinary block criterion gives
extensions `0→U→M_λ→V→0` with indecomposable pairwise nonisomorphic
middle terms for all λ∈k and fixed total dimension. There are only
finitely many strings of that dimension, since their word length is
fixed and the alphabet is finite. The classification therefore gives a
band among these middle terms. This use of classification requires neither
fixed-dimension finiteness of band words nor uniqueness of band parameters.

For a submodule U of a module whose β and δ maps are invertible, its
corresponding arrow maps are injective. In the quotient V they are
surjective. The resulting inequalities are precisely
`d1=u2−u1≥0`, `d3=u2−u3≥0`, and `di≤h`.

## The Hom inequality and exhaustive cases

If a square-zero module has p size-two blocks and b size-one blocks, its
dimension is 2p+b. For such modules of dimensions u,v and simple-block
counts b,b′, direct block Hom dimensions give
`dim Hom=(uv+bb′)/2`. This is an equality of integers, valid over every
field. The total space of possible vertex maps U→V therefore has dimension
`(u1v1+u3v3+b1(U)b1(V)+b3(U)b3(V))/2 + u2v2`.
The two arrow equations are linear equations in spaces of dimensions
`u1v2` and `u3v2`. Subtracting these dimensions gives a valid lower bound,
without requiring those equations to be independent or surjective.

Substituting `ui=u2−di`, `vi=v2+di`, and `u2+v2=h` yields exactly

`2 dim Hom_A(U,V) ≥ d1(h−d1)+d3(h−d3)+b1(U)b1(V)+b3(U)b3(V)`.

Every term on the right is nonnegative. Hom=0 thus forces
`d1,d3∈{0,h}`. This yields precisely the four candidate configurations;
there is no omitted intermediate integer or parity case.

## The all-isomorphism case and central primary categories

When d1=d3=0, injectivity and surjectivity together with equal dimensions
make all endpoint bridge maps isomorphisms. Identifying the three spaces
by them gives an exact fully faithful equivalence with finite-dimensional
right modules over `T=k<a,c>/(a²,c²)`. Its image is extension-closed, since
an extension of invertible linear arrow maps is invertible. Thus both
Hom and Ext^1, including the endpoint actions, agree with their ambient
A-module versions. Nonzero indecomposable endpoints stay nonzero and
indecomposable under this equivalence.

In T the element `z=ac+ca` is central, with
`za=az=aca` and `zc=cz=cac`. The identities
`ca=z−ac`, `aca=za`, and `cac=zc` reduce all words to the k[z]-span of
`1,a,c,ac`. The primary decomposition of a finite-dimensional module for
the central operator z is a decomposition into T-submodules. Hence an
indecomposable has a single eigenvalue.

For eigenvalue zero, two finite-dimensional modules are modules over
`T/(z^N)` for some common N. This algebra is finite-dimensional, and its
ideal generated by a,c is nilpotent. Indeed,
`(ac)^m=z^(m−1)ac` and `(ca)^m=z^(m−1)ca`, while sufficiently long odd
alternating words similarly contain a factor z^N; all other words already
vanish by a²=c²=0. The quotient by this nilpotent ideal is k. The algebra
is therefore local and has one simple module up to isomorphism.

For λ≠0 set `R=k[z]/((z−λ)^N)`. The element z is a unit in R. There is
an explicit algebra homomorphism
`T/((z−λ)^N)→M2(R)` given by `a↦E12` and `c↦zE21`.
It takes the central element z to z times the identity. Its image contains
all four matrix units and the coefficient ring R, so it is surjective.
The four-element spanning result bounds the source dimension by 4N,
equal to the target dimension, proving it is an isomorphism. Equivalently,
the candidate's elements `ac/z,ca/z,a,c/z` are the matrix units directly.
This argument also verifies that no unintended kernel in the central
coefficient ring has been assumed away.

The matrix algebra over the local ring R has one simple module up to
isomorphism. Over either primary algebra, any two nonzero modules have a
nonzero Hom in either direction: take a simple quotient of the source
and embed an isomorphic simple into the target's socle. The resulting
composite is nonzero. Thus Hom(U,V)=0 forces the two central eigenvalues
to be distinct. An extension between distinct central primary modules
splits by the primary decomposition of its middle term. Therefore
`Ext_T^1(V,U)=Ext_A^1(V,U)=0`, contradicting the whole-top hypothesis.

No division by 2 occurs in the central algebra argument: at characteristic
two, `ca=z−ac` simply becomes `ca=z+ac`, and all matrix identities persist.

## Extreme configurations and nonzero endpoints

If d1=h and d3=0, the dimensions force
`U=(0,h,h)` and `V=(h,0,0)`, with δ_U an isomorphism. Indecomposability
reduces each endpoint to an indecomposable dual-number module of dimension
h, so h is 1 or 2. The band loop matching proves h is even, hence h=2.
The symmetric direct projective-cover computation above then gives the
regular four-dimensional Λ-module as Ext, whose whole top has dimension
one. The case d1=0,d3=h is the already computed orientation.

The alternative h=1 check is also correct: for V the source simple, the
kernel of its projective cover has the loop vector and the two bridge
vectors; a map into U must kill the loop and the length-two bridge vector,
leaving only the first bridge value free. Since the Hom from the projective
cover to U vanishes, Ext has dimension one. Thus the conclusion would
also follow without using the band loop block size at this point.

Finally, if d1=d3=h, then `U=(0,h,0)` and `V=(h,0,h)`. The latter is the
direct sum of its two source-supported modules, each nonzero because h>0,
contradicting indecomposability. In the d1=d3=0 case, nonzero U and V
likewise ensure their common vertex dimensions are each positive, as
required for the simple quotient/submodule Hom argument.

Every configuration contradicts the hypothesized whole-Ext top of
dimension at least two. The resulting nonexistence applies to all
nonzero indecomposable endpoint pairs for this A, rather than only the
displayed pair. Combined with the earlier distributivity and minimality
arguments, it refutes the stated universal whole-Ext detection proposal,
conditional only on the admitted classical classification and the
elementary block-extension proof checked here and in the preceding audit.

## Addendum: transport through exact fully faithful functors

The proposed additional corollary is correct. Let F be an exact fully
faithful k-linear functor between categories of finite-dimensional modules.
It identifies the endpoint End algebras and Hom spaces. It preserves
nonzero objects and indecomposability: the endomorphism algebra is unchanged,
and a nonzero identity cannot become zero under a faithful functor.

Applying F to short exact sequences gives a natural k-linear map
`Ext^1(V,U)→Ext^1(FV,FU)`. It is injective. If two image extensions are
equivalent, the equivalence is a middle-term isomorphism commuting with
the identity endpoint maps. Fullness lifts the isomorphism and its inverse;
faithfulness verifies both inverse identities and the endpoint
commutation relations. Thus the original extensions are equivalent.
The same reasoning reflects splitting. Naturality for pushout and pullback
shows that the injection is a bimodule map for the identified endpoint
endomorphism algebras.

Therefore the image of any stable subbimodule E0 is a stable subbimodule
of the ambient Ext space, isomorphic to E0 with its endpoint actions.
Its own radical quotient has exactly the same dimension. All hypotheses
of the refined criterion transport, and so do its conclusions by applying
that criterion in the target module category. This claim concerns the
criterion; an arbitrary exact functor need not preserve composition length
by a single global scalar, so the target length formula uses length(FU)
and length(FV).

The specific examples distinguish two mechanisms. Inflation `mod D→mod C`
is exact and fully faithful, but its image need not contain every C-extension
of its objects. It embeds `Ext_D` as the proper stable subbimodule
`rad Λ Ext_C`, which loses its two-dimensional top when measured in the
whole target Ext quotient. By contrast, the displayed functor `mod C→mod A`
has extension-closed image; it identifies the entire Ext bimodule. It
preserves the whole-top criterion as well as the refinement and carries
the already established distinction into A. Thus the loss of the
whole-top property occurs at inflation, not at that localization equivalence.

Durable counterexample proof: [2026-09-09-094922-a-nine-dimensional-counterexample-to-whole-ext-detection.md](2026-09-09-094922-a-nine-dimensional-counterexample-to-whole-ext-detection.md). Mathematical and source verdicts are combined there, with the stated inspection limits and the requested notation repairs preserved.
