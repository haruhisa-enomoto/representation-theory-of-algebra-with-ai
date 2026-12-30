# Independent audit of the biserial brick-accessibility proof

Date: 2026-10-18T07:09:43+09:00
Agent: OpenAI Codex /root (auditing agent)
Status: audit accepted; theorem remains proved/agent, not owner-checked

## Scope and verdict

The owner requested an audit of our proof and the claims sufficient to deduce
no gaps for representation-finite biserial algebras. This explicitly authorizes
this audit despite the standing deferral of independent audits elsewhere.
The object audited is the
[October 17 proof](2026-10-17-231924-biserial-brick-accessibility-via-gentle-endpoints.md),
including the strict-inequality part of
[the local-cut criterion](2026-10-04-161543-numerical-criterion-for-brick-simple-cuts.md).
The audit reconstructs the arguments; it does not infer correctness from the
recorded status or the exploratory computations.

**Verdict: the proof is accepted. No substantive mathematical gap was found.**
It proves the stronger statement in Claim 53: over every algebraically closed
field, every nonsimple brick over a basic finite-dimensional representation-finite
biserial algebra has a brick submodule or quotient of dimension one less.
Iteration gives the no-gap conclusion. Claim 56, concerning faithful quotients
of brick strings, is also accepted in its stated arbitrary-field scope.

The audited dependency chain is:

1. the faithful quotient of a brick string is gentle;
2. gentle-string endpoint identities compute the relevant Hom/Ext differences;
3. if all differences are nonpositive, the endpoint configurations force a
   band or a common top and socle simple;
4. a strict inequality produces a brick simple cut in finite representation type;
5. string classification and the special-biserial and biserial reductions
   complete the theorem.

This audit does not cover all the additional maximal-rank and Euler assertions
catalogued under Claim 45, nor unrelated earlier claims. None of those additional
assertions is needed here.

## Faithful quotient: Claim 56

The annihilator argument is valid, including repeated quiver vertices and
arrows. For a string basis, a directed path in the coefficient line between
two given positions is unique if it exists. Distinct paths therefore have
disjoint supports in matrix-unit coordinates. Nontrivial paths have no diagonal
entries, and vertex idempotents have disjoint diagonal supports. Consequently
the nonzero path actions are linearly independent, so the annihilator is
monomial. Deleting unused vertices and arrows gives the induced string
presentation of the faithful quotient.

For a minimal relation `a₁…a_n` of length at least three, write
`u=a₂…a_(n−1)`. The two proper subpaths `a₁u` and `u a_n` act nontrivially
and hence occur in the coefficient line. In the first occurrence, any outgoing
boundary at the far end of u would have to be a_n, by uniqueness of the
allowed successor, contradicting the full relation. Thus u is a submodule
segment. The dual boundary argument in the second occurrence makes u a
quotient segment. Their composite is a nonzero endomorphism of rank n−1,
whereas the full module has dimension at least n. This contradicts brickness.
The two occurrences need not be disjoint: surjectivity onto the abstract
string M(u) followed by its injective realization still has rank n−1.

For a forbidden fork `ab=ac=0`, the nonzero image of a lies in the socle
at the intermediate vertex v. There is at most one other incoming arrow d,
and at least one of b,c kills its image as well. Since that outgoing arrow
acts nontrivially, the sum of all incoming images is proper in M_v. Thus
S_v occurs in both top and socle. The resulting rank-one endomorphism is
nonzero and noninvertible. The dual argument excludes forbidden predecessor
forks. These arguments also allow loops. The simple-string case gives the
quotient k directly.

There is no field restriction in these arguments, and no finite-type
assumption. Passing to the quotient preserves submodules, quotients and
endomorphism rings of the module. The proof correctly recomputes Ext over
the gentle quotient; it does not assert that Ext is preserved by inflation.

## Endpoint identities and the projective-cover kernel

Use the notation in the proof: `s_i=dim Hom(S_i,M)`,
`t_i=dim Hom(M,S_i)`, `b_i=dim Ext¹(M,S_i)` and
`c_i=dim Ext¹(S_i,M)`. The identities in Lemma 2 are valid for any
nontrivial string over a finite-dimensional gentle algebra. Endpoint
occurrences are counted separately even when their quiver vertices coincide.

The main point needing careful verification is the claimed minimal set of
generators for the kernel K of the projective cover P→M. Here is a more
explicit justification.

Take one projective summand for every top position in the coefficient line.
Each path-basis vector in P maps either to zero or to one position vector.
A used position has one preimage, except that an internal valley has two,
coming from its two adjacent top positions. Thus K has a vector-space basis
consisting of one difference at each valley and all zero-image path vectors.

At an interior point of a used directed segment, an additional nonzero
continuation cannot depart along another arrow: the allowed successor is
unique. At an internal valley, multiplication of its difference by an outgoing
arrow leaves at most one of the two paths nonzero, because an outgoing arrow
has at most one allowed predecessor. It therefore generates the corresponding
zero-image path after that valley. All further continuations are multiples of
these paths. The remaining zero-image paths first leave the coefficient line
at an endpoint: an unused outgoing branch at a top endpoint, or a continuation
beyond a socle endpoint. Their first-exit paths are precisely the endpoint
generators listed in the proof. Quadraticity ensures that no longer relation
creates a further initial obstruction along a used segment.

These generators are minimal. A valley difference involves used path vectors,
whereas multiplying any kernel generator by a positive-length path yields
only zero-image path vectors. An endpoint first-exit path has no earlier
zero-image prefix or valley on its covering branch, so it cannot be a positive
path multiple of another generator. Distinct covering summands and path
positions remain distinct even if their terminal quiver vertices agree.
This proves the asserted description of K/rad K, including multiplicities.

Since K lies in rad P, all maps P→S_i restrict to zero on K. The projective
cover sequence therefore identifies Ext¹(M,S_i) with Hom(K,S_i). The
internal valley contributions cancel against those in the socle of M, leaving
exactly the first endpoint identity. Duality gives the second. Differences
of paths have coefficients ±1; the argument remains valid in characteristic
two.

## Exhaustion of the endpoint configurations

The band obstruction in Lemma 3 is valid. Because the defining relations
are quadratic, a cyclically reduced closed word whose cyclic adjacent pairs
are allowed has all powers allowed. A primitive root is a band unless the
word is wholly directed; an allowed wholly directed cycle would contradict
finite dimensionality. String/band classification excludes bands in finite
representation type.

For two socle endpoints x,y, nonpositivity of s−b forces both outgoing
extensions to exist and their targets, with multiplicity, to be x,y.
There are exactly the loop and cross configurations considered in the proof.
In the loop configuration, `wσw⁻¹ρ` has the required joins and no cancellation.
A putative equality between an extension loop and the adjacent used arrow
would make the square of that loop nonzero, impossible in a finite-dimensional
quadratic monomial algebra. This also handles x=y. In the cross configuration,
the two candidate words can both fail only through the stated cancellations;
those cancellations make both ab and ba allowed and again force an infinite
directed path. The two-top case follows by duality.

With a top endpoint x and a socle endpoint y, x=y is excluded by a nonzero
simple top-to-socle endomorphism. Nonpositivity forces an incoming extension
with source x and an outgoing extension with target y. Each can be a loop
at the appropriate endpoint or a cross arrow x→y. The four combinations are
exhaustive. Two loops give the displayed closed word. Distinct cross arrows
give their two-letter band; equal cross arrows give `wq⁻¹`, with both possible
cancellations excluded by extension validity. In either mixed case the
degree-two bound forces the loop to equal a cross arrow, impossible since
x≠y. No extra assumption on overlaps inside w is used.

## The finite-type local-cut criterion

The strict-inequality implication from Claim 45 is accepted independently.
For completeness, the geometric dimension argument can be stated without
assuming the existence of a geometric quotient by an automorphism group.

Suppose `r=dim Hom(S,M)>e=dim Ext¹(M,S)`. Simple submodules of type S
form the projective space P(Hom(S,M)) of dimension r−1. For a fixed quotient
N, the epimorphisms M→N form a nonempty open subset of Hom(M,N). Sending
an epimorphism to its kernel is a regular map to the corresponding
Grassmannian, with image in this projective space. Its fibers are precisely
the free postcomposition orbits of Aut(N), each of dimension dim End(N).
The image is constructible and has dimension

```text
dim Hom(M,N) − dim End(N).
```

Representation-finiteness gives only finitely many quotient isomorphism
classes in this fixed dimension, including decomposable quotients. Their
constructible loci cover the projective space, so at least one has dimension
r−1. For that quotient, Hom(M,S)=0: otherwise S would occur in both top and
socle of the nonsimple brick M. Applying Hom(M,−) to its quotient sequence
gives `dim Hom(M,N)≤1+e`. Hence

```text
dim End(N) ≤ e−r+2 ≤ 1.
```

N is nonzero, so its identity forces equality and N is a brick. Duality
proves the submodule assertion. Algebraic closure is used here, and basicness
makes the removed simple one-dimensional. The argument neither assumes
rigidity nor requires a coordinate endpoint deletion of the original string.

## Literature reductions and the conclusion

The following load-bearing source statements match the uses in the proof.
Their local primary-source derivatives were inspected.

- Butler–Ringel, *Auslander–Reiten sequences with few middle terms and
  applications to string algebras*, p. 161: the complete string/band
  classification. In finite representation type there are no band modules,
  so every indecomposable over a string algebra is a string module.
- Wald–Waschbüsch, *Tame biserial algebras*, §2, p. 485: the ideal given by
  the socles of the nonuniserial indecomposable projective-injectives
  annihilates every nonprojective indecomposable, and the quotient has the
  required string presentation. The remaining projectives are also annihilated:
  in the regular-module decomposition the socle ideal is supported in the
  exceptional summands. Thus only the exceptional projective-injectives need
  separate treatment.
- Skowroński–Waschbüsch, *Representation-finite biserial algebras*, p. 173
  and Lemma 2 on p. 175: finite representation type implies distributivity,
  and a distributive biserial algebra is special biserial. For disconnected
  algebras one applies the result componentwise.

The relevant derivatives are respectively
`references/derived/text/butler-ringel-string-algebras.txt`,
`references/derived/text/wald-waschbuesch-tame-biserial.txt`, and
`references/derived/text/skowronski-waschbuesch-representation-finite-biserial.txt`.
This is a check of proof dependencies, not a comprehensive priority audit.

The exceptional projective case is handled correctly. If P is a projective
brick and q:P→N is a nonzero quotient, an endomorphism f of N lifts through
q to an endomorphism g of P with qg=fq. Since g is scalar, so is f.
Therefore every nonzero quotient of P is a brick, and quotienting a
nonsimple P by a simple submodule gives the desired dimension drop.
No assertion that exceptional projective-injectives are nonbricks is needed.

The faithful gentle quotient remains representation-finite. Its brick cut
inflates to a brick cut over the original algebra. Applying the resulting
theorem repeatedly to the successive bricks yields every smaller positive
dimension. For a nonzero representation-finite algebra, the finitely many
indecomposable isomorphism classes provide a maximal brick dimension D;
the spectrum is therefore exactly `{1,…,D}`.

## Canonical implications

- Claim 53 and Claim 56 retain `proved/agent` and now have an independent
  agent audit accepting their proofs. They are not marked owner-checked.
- The strict-inequality implication of Claim 45 has also been audited; this
  does not independently certify every additional refinement in that entry.
- Update the present-facing ledger, status map and no-gap mandate with this
  audit. Preserve the original proof note's historical construction and
  audit provenance.
- For the separate proof manuscript, spell out the kernel-generator
  minimality and constructible-locus dimension argument above. These are
  exposition improvements, not repairs to a false or missing implication.
- No manuscript was edited, no unrestricted question was resumed, and no
  computational experiments or `data/` files were produced for this audit.
