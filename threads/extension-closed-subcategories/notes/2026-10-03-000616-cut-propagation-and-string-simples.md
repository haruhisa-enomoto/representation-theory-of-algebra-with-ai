# Cut propagation classifies string simples and Jordan–Hölder

Date: 2026-10-03T00:06:16+09:00
Agent: /root
Status: proved/agent; constructing-agent proof, not independently audited
or owner-checked.

Let A be a representation-finite string algebra over any field and C⊆mod A
full additive, summand- and extension-closed, with its inherited exact
structure. Its intrinsic simples are precisely the selected strings with
no arrow cut into two selected strings. There is no restriction on repeated
arrows or closure under images, kernels, or cokernels.

The missing mechanism is local: a cut of either endpoint of an elementary
overlap forces a cut of at least one middle string. A reverse elementary
chain starting with uncut strings can therefore never perform an arrow
cut. Finite covers supply such a chain for any exact sequence, and its
summand counts prove the full simplicity theorem.

## 1. Selected strings and overlap conventions

Write S=ind C, identifying words with their inverses. A word is selected
when its module belongs to C. An allowed cut deletes one coefficient edge
and leaves two selected nonzero modules. Trivial words are allowed pieces:
they are vertex simples, not zero modules. Call a selected word uncut if
it has no allowed cut. All substrings below are specified occurrences,
including when arrows or vertices repeat.

Write words in traversal order from left to right. Concatenation identifies
the meeting coefficient vertex. Orient the words of an elementary overlap
so that their common occurrence m reads in the same direction, and write

    x=LmR,    y=PmQ,    e=LmQ,    f=PmR.

The arms L,R,P,Q may be empty. The common string m represents a nonzero
module, possibly a vertex simple. It is a factor occurrence in x and a
submodule occurrence in y: the boundary arrows point out of m in x and
into m in y. At least one of L,P and at least one of R,Q is nonempty.
Both crossed words e,f must satisfy all original relations. The sequence is

    0 → M(x) → M(e)⊕M(f) → M(y) → 0.                       (1)

These are the conventions of the
[local closure theorem](2026-10-02-220233-local-extension-closure-for-finite-string-algebras.md).
If x,y are selected, extension and summand closure select e,f. Every
allowed cut likewise supplies an arrow-extension short exact sequence.

## 2. Propagating a cut through an overlap

**Lemma 1.** In (1), suppose the endpoints are selected. If x or y has
an allowed cut, then e or f has an allowed cut. Equivalently, if e and f
are uncut, then x and y are uncut.

**Proof.** First cut x, and denote the selected pieces by A,B from left
to right.

If the cut lies in L, including its joining edge to m, then B=L′mR for
a possibly empty shortened arm L′. Overlap B with y along m. Its crossed
words are L′mQ and f. They are valid: the former is a subword of e,
and the latter is the original f. Factor and submodule boundary conditions
persist. If this overlap is two-sided, its sequence selects L′mQ.
The only possible failure of two-sidedness is L′=P=empty, in which case
L′mQ=y is already selected. Thus e has the allowed cut into A and L′mQ.

If the cut lies in R, including its joining edge from m, overlap A=LmR′
with y. Its crossed words are e and PmR′, so PmR′ is selected. In the
degenerate case R′=Q=empty this word is y and already selected. Hence
f has an allowed cut into PmR′ and B.

It remains to cut inside m. Write m=m₋ a m₊ at the deleted edge, so

    A=Lm₋,                  B=m₊R.

Both m₋ and m₊ are nonzero modules. There are two directions for a.

- If a points from left to right, m₊ is a submodule occurrence in y:
  the new left boundary arrow points into it. It is a factor occurrence
  in B, whose left arm is empty. Their overlap is two-sided: y has the
  left arm containing a, and the original overlap has a right arm.
  The crossed words are m₊Q and f. Thus m₊Q is selected, and e has
  the allowed cut into A and m₊Q.
- If a points from right to left, m₋ is a submodule occurrence in y
  and a factor occurrence in A. Their two-sided overlap has crossed
  words e and Pm₋. Thus Pm₋ is selected, and f has the allowed cut
  into Pm₋ and B.

This treats every coefficient edge of x. A cut of y follows by applying
the proved argument to vector-space duality over A^op. Duality exchanges
the endpoints, preserves the selected dual support, and preserves cuts.

All newly used words are original middle words or their subwords. They
therefore satisfy every original monomial relation, including nonquadratic
ones. The proof tracks occurrences, so repetitions and coincident
isomorphism classes create no exception. ∎

## 3. Elementary chains after a finite cover

Here is the exact input from the existing cover and binary-generation
proofs. Let L bound all A-string arrow lengths. There is a finite regular
cover F:B→A of degree d whose underlying undirected quiver has no reduced
closed walk of length at most 2L+2. Lift the original monomial relations.
The construction and all-field properties are proved in
[the finite-cover note, Sections 3–5](2026-10-02-220233-local-extension-closure-for-finite-string-algebras.md#3-a-finite-cover-without-short-undirected-cycles).

Every B-string has length at most L. The full induced support of any two
is a forest, so every nonsplit indecomposable-endpoint extension upstairs
has an elementary arrow or overlap middle. This is the forest lemma,
including its inflation to a gentle algebra for nonquadratic relations.

Let C̃ be the additive category of all lifts of selected strings.
An elementary extension upstairs pushes down to an elementary extension
in C, so all its middle strings are selected. Binary detection therefore
makes C̃ extension-closed. Pull-up and push-down are exact, with

    F*M(w) ≅ ⊕_{g=1}^d M(w̃_g),       FλM(w̃_g) ≅ M(w).

For any exact σ:0→U→E→V→0 in C, pull up and use
[binary generation](2026-10-02-224214-elementary-grothendieck-relations.md#2-binary-generation-of-extension-order-and-monoid-relations).
It gives a forward chain from F*U⊕F*V to F*E, replacing two
indecomposable summands by an extension middle with a common direct-sum
context, all in C̃. The forest property makes every nonsplit step
elementary. Push the chain down and read backwards to get

    E^{⊕d}  →  …  →  U^{⊕d}⊕V^{⊕d}.                         (2)

Each nontrivial step is an arrow cut or a reverse elementary overlap,
and every string is selected. Projection preserves the chosen occurrences
and boundary conditions. Split steps may be omitted.

This chain retains all multiplicities. It is not inferred from a group
equality or from extracting a d-th root in a monoid.

## 4. The full simplicity theorem

**Theorem 2.** For A and C as above, the intrinsic simples are precisely
the uncut selected strings.

**Proof.** An allowed cut gives a nontrivial exact decomposition. Conversely,
let E be uncut and suppose 0→U→E→V→0 is exact in C with U,V nonzero.
Start chain (2). Initially all d summands are the uncut string E.
Inductively, an arrow cut of a current uncut summand is impossible.
A reverse overlap replaces two uncut middle strings by two uncut endpoints,
by Lemma 1, and preserves the number of summands. Thus all steps preserve
the uncut property and the initial number d of summands.

Writing c(M) for the number of indecomposable summands with multiplicity,
the final module has d(c(U)+c(V))≥2d summands, a contradiction.
Hence E is intrinsically simple. Every intrinsic simple is indecomposable,
since a nontrivial direct sum gives a split exact sequence in C. ∎

The same argument proves: if an exact sequence has a middle that is a
direct sum of uncut strings, its endpoints are direct sums of uncut
strings and c(E)=c(U)+c(V). It does not assert equality of factor multisets.

## 5. Complete JHP and composition-length tests

Let B(S) be the set of uncut selected words. Choose one allowed cut of
each cuttable selected string and recurse. Word length decreases, so
this terminates and constructs an intrinsic composition filtration.
Write f(w)∈N^{B(S)} for its multiplicity vector and extend f by direct sums.

**Theorem 3.** C has JHP if and only if every admissible elementary arrow
or overlap sequence with selected endpoints and middle ⊕E_i satisfies

    f(U)+f(V)=Σ_i f(E_i).                                    (3)

**Proof.** Theorem 2 identifies the coordinates as actual intrinsic simples,
so JHP implies (3). Conversely, (3) makes f descend to K₀(C) by the
[integral elementary presentation](2026-10-02-224214-elementary-grothendieck-relations.md#5-the-integral-grothendieck-group-presentation).
It is therefore additive on every exact sequence. Since each intrinsic
simple maps to its coordinate basis vector, every composition filtration
of an object has its prescribed multiplicity vector f. ∎

The outcome is independent of the chosen recursive cuts. A failed
equality gives two explicit composition filtrations of its elementary
middle: the chosen filtrations of the middle summands, and those of U,V
spliced through the sequence. Their multiplicities differ.

Let ℓ(w) be the sum of f(w)'s coordinates. C has unique composition length
if and only if every elementary sequence satisfies
ℓ(U)+ℓ(V)=Σ_iℓ(E_i). The same proof uses values in Z. A failed scalar
equality supplies two filtrations of different lengths.

The structural specializations remain stronger where applicable:
for torsion and torsion-free classes,
[JHP means |B(S)| equals the number of vertices used](2026-10-02-234712-counting-string-simples-for-torsion-jhp.md);
in type A with any orientation,
[JHP means the endpoint graph is a forest](2026-10-02-231523-type-a-simples-and-jordan-holder.md).
Ordinary dimension vectors cannot replace K₀(C) for arbitrary C.

## 6. Scope and dependencies

This resolves the arbitrary representation-finite string case over any
field, including every finite-type gentle algebra. Neither image closure
nor a no-repeated-arrow assumption is needed. The full Grothendieck-monoid
presentation remains unproved and is not required here.

The proof depends on the existing agent proofs of binary generation and
the finite-cover forest reduction. The JHP test also uses the integral
group presentation. Their evidence notes retain their literature inputs
and field conventions. No independent audit has been performed, in
accordance with current owner direction.

The new input is Lemma 1 and the summand-count invariant, not a claim
that every prescribed extension middle is elementary. The recorded
mixed-extension counterexample to that stronger statement still applies.

## Canonical implications

- Record the full cut classification and complete elementary JHP and
  composition-length tests.
- Remove repeated arrows from the current unresolved frontier.
- Preserve the broader infinite-support scope of the thin-string,
  arrow-rank, and image/kernel/cokernel criteria in their own entries.
- Retain the monoid presentation as an unresolved background problem,
  outside the completed intrinsic-simple/JHP target.

