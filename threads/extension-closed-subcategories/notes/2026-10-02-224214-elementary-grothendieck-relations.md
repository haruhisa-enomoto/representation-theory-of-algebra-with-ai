# Elementary Grothendieck relations: binary reduction, forests, and groups

Date: 2026-10-02T22:42:14+09:00
Agent: /root

Status: proved/agent for the theorems below. These are constructing-agent
arguments, not independently audited or owner-checked. The full monoid
presentation for representation-finite string algebras remains open.

## 1. Scope and notation

Let C be a full additive, summand- and extension-closed subcategory of
finite-length modules over an Artin algebra. Give C its inherited exact
structure. Write F(C) for the free commutative monoid on its indecomposable
isomorphism classes. For a module E, write d(E) for its Krull–Schmidt
multiplicity vector in F(C). The Grothendieck monoid M(C) is F(C) modulo
the relations d(E)=d(U)+d(V) from all short exact sequences
0→U→E→V→0 in C. Its group completion is K₀(C).

For a string algebra, an elementary relation means the relation of an
admissible arrow or overlap extension, with endpoints and all middle
summands in C. All words must obey the original monomial relations.
Write P(C) for the quotient by just these elementary relations, and G(C)
for the abelian group with the same generators and relations. There are
canonical surjections P(C)→M(C) and G(C)→K₀(C).

The campaign asks whether the first map is an isomorphism for every
representation-finite string algebra over any field. This note proves it
for forest quivers and proves that the second map is an isomorphism at
the full requested scope.

## 2. Binary generation of extension order and monoid relations

**Theorem 1.** For every short exact sequence 0→U→E→V→0 in C, there is a
finite chain from U⊕V to E, each step replacing two indecomposable
summands X,Y by the middle Z of a short exact sequence
0→X→Z→Y→0, with a common direct-sum context. Every module in the chain
belongs to C. Consequently the relations with indecomposable endpoints
present M(C).

This is stronger than binary detection of extension closure: the chain
retains all multiplicities, uses the extension direction only, and does
not cancel a common summand in a monoid equation.

Here is a direct induction. Measure a sequence by the lexicographically
ordered pair

    (length_R E, length_R End_A(U⊕V)),

where R is the commutative Artinian base. A nonsplit sequence
0→L→B→N→0 satisfies, for every common summand W,

    length_R End_A(B⊕W) < length_R End_A(L⊕N⊕W).       (1)

For completeness, left exactness of Hom gives both Hom inequalities
against L⊕N. The inequality Hom(B,L)≤Hom(L⊕N,L) is strict, because
lifting the identity of L would split the injection. Thus
[B,B]≤[L⊕N,B]≤[L⊕N,L⊕N], with strictness alternatively obtained by
the inequalities [B,B]≤[B,L⊕N]<[L⊕N,L⊕N]. The cross terms with W
are weak inequalities, proving (1). Brackets denote R-lengths of Hom.

Split sequences require no step. If both endpoints are indecomposable,
the desired sequence itself is one allowed step. Otherwise suppose first
that U=U₁⊕U₂ with both summands nonzero. Put E₁=E/U₂. The sequences

    0→U₁→E₁→V→0,       0→U₂→E→E₁→0                         (2)

belong to C: extension closure puts E₁ in C. The first has smaller
middle length. If it is nonsplit, the second has smaller secondary
measure by (1). Induction first replaces U₁⊕V by E₁, leaving U₂ as
context, and then replaces U₂⊕E₁ by E.

If the first sequence splits, the class of the original extension has
zero component in Ext¹(V,U₁). Additivity of Ext yields E≅U₁⊕E₂ for
some 0→U₂→E₂→V→0. This has smaller middle length; apply induction
with U₁ as context. Summand closure puts E₂ in C.

If U is indecomposable but V=V₁⊕V₂, take E₁ to be the inverse image
of V₁. Use 0→U→E₁→V₁→0 and 0→E₁→E→V₂→0. The nonsplit and
split cases are identical, using the other variable of Ext. This proves
the induction and the theorem.

The strict measure is the one used in the earlier
[binary closure proof](2026-09-15-222757-binary-extension-implications-and-hom-hammocks.md#2-a-strict-measure-for-splitting-an-extension).
The additional conclusion here is the multiplicity-preserving chain.

## 3. The monoid theorem on forests

**Theorem 2.** If A=kQ/I is a string algebra whose underlying undirected
multigraph is a finite forest, then P(C)→M(C) is an isomorphism for
every C as above, over any field. Every extension relation admits a
forward chain of elementary arrow and overlap replacements.

The [forest lemma](2026-10-02-220233-local-extension-closure-for-finite-string-algebras.md#2-the-same-local-conclusion-for-string-algebras-on-forests)
shows that every nonsplit extension with indecomposable endpoints has
the middle term of an admissible elementary extension. Its proof
inflates to a gentle algebra on the same forest and uses the fact that
the relevant Ext space has dimension at most one. Combine this with
Theorem 1. This argument allows arbitrary monomial relations, not just
quadratic gentle relations.

The same reasoning works whenever every nonsplit indecomposable-endpoint
extension in C has an elementary middle. In particular, it works for an
extension-closed string support in a gentle algebra when every ordered
pair in that support has Ext dimension at most one.

## 4. Covers of coprime degrees

The finite-cover proof of local closure used a finite group separating
all reduced arrow words through a prescribed length R. We need a
strengthening: the group can have prime-power order for any prime p>R.

Let x₁,…,x_m be noncommuting variables over F_p. Let J be the ideal of
positive-degree elements in the algebra truncated above degree R. The
group 1+J is finite, of order p^N, where N=m+m²+⋯+m^R. Send the i-th
free generator to 1+x_i. These elements are invertible because J is
nilpotent.

To see that no nonempty freely reduced word w of length at most R maps
to 1, write it in maximal syllables

    w=z_(i₁)^(e₁) ⋯ z_(i_r)^(e_r),

where adjacent i_j differ and 0<|e_j|≤R. The coefficient of the
degree-r monomial x_(i₁)⋯x_(i_r) in its image is e₁⋯e_r, which is
nonzero modulo p. Indeed a contribution taking degree at least two
from a syllable would produce adjacent equal variables, absent from
this monomial. Thus every syllable must contribute exactly its linear
term. This also covers negative exponents via the truncated inverse
series. Since r≤R, truncation does not affect the coefficient.

Use the subgroup generated by the 1+x_i as deck group; it is still a
p-group. Two distinct primes greater than R therefore give covers of
coprime degrees. The construction is purely combinatorial. These primes
have no connection with the characteristic of the module field k.

## 5. The integral Grothendieck-group presentation

**Theorem 3.** For every representation-finite string algebra A over any
field and every C as in Section 1, the canonical map

    G(C) → K₀(C)

is an isomorphism. In particular, a function on ind C with values in
any abelian group is additive on all short exact sequences if and only
if it satisfies all elementary arrow and overlap relations.

Choose a bound L on the lengths of all A-strings, and put R=2L+2.
Use Section 4 to make a regular finite cover F:B→A with no reduced
undirected cycles of length at most R. All the properties of the
[finite-cover construction](2026-10-02-220233-local-extension-closure-for-finite-string-algebras.md#3-a-finite-cover-without-short-undirected-cycles)
continue to hold. In particular:

- B is a representation-finite string algebra, with all strings of
  length at most L;
- the full induced support of any two B-strings is a forest;
- every indecomposable-endpoint extension upstairs is elementary;
- pull-up F* is exact, and F*M(s) is the direct sum of all d lifts of s,
  where d is the cover degree;
- push-down is exact and sends each lifted string to its original string.

Let C̃ be the additive category of all lifts of strings in C. It is
extension-closed. To justify this directly, an elementary extension
upstairs pushes down to an exact sequence whose endpoints are in C;
each projected middle string is therefore in C. Thus C̃ is closed under
all binary middle terms, and binary detection gives extension closure.

Theorem 1 and the forest property give an elementary presentation of
M(C̃). Moreover, pushing down each elementary relation upstairs gives
an elementary relation downstairs. Its chosen overlap occurrence or
concatenating arrow projects to precisely the same local construction;
all projected middle words are A-strings.

Take any exact sequence σ:0→U→E→V→0 in C. Pull it up, express its
relation using elementary relations in C̃, and push those relations
down to P(C). Since each indecomposable has d lifts, this proves

    d·d(E) = d·(d(U)+d(V)) in P(C).                         (3)

In G(C), let rσ=d(E)−d(U)−d(V). Equation (3) says d rσ=0.
Performing the construction for two distinct primes p,q>R gives
d_p rσ=d_q rσ=0 with gcd(d_p,d_q)=1. Bézout's identity yields rσ=0.
Every defining relation of K₀(C) consequently holds in G(C), proving
the theorem.

This does not prove P(C)=M(C). Even equalities for all sufficiently
large multiples need not imply equality of elements of a commutative
monoid. The monoid on a,b with 2a=a+b=2b already demonstrates this:
a and b are distinct, while na=nb for every n≥2. These are also the
equalities appearing between two distinct intrinsic simples in
Enomoto's finite noncancellative example; see arXiv:1908.05446v3,
`source/arxiv-source.tex`, lines 3031–3168.

## 6. Intrinsic simples and Jordan–Hölder

Under the hypothesis of Theorem 2, there is an explicit local criterion.
An indecomposable string X in C is simple for the inherited exact
structure if and only if no arrow cut of X has both nonzero pieces in C.

One direction follows from the short exact sequence associated with a
cut. Conversely, suppose X has no such cut. In the elementary monoid
presentation the single generator X admits no first nontrivial rewrite:
an overlap relation has two generators on both sides, and an arrow
relation can start from X alone only by cutting X. Thus X cannot equal
a sum of two nonzero objects. A nontrivial exact sequence with middle X
would supply just such an equality. Therefore X is intrinsically simple.

Choose one permitted arrow cut for every string that admits one and
iterate. Ambient length strictly decreases on the pieces. This gives
for each X a vector f(X) of multiplicities of the uncut strings. These
are actual intrinsic composition factors under Theorem 2, by splicing
the short exact sequences of the cuts.

**Corollary 4 (forest case).** C has the Jordan–Hölder property if and
only if every elementary relation U+V=⊕E_i satisfies

    f(U)+f(V)=Σ_i f(E_i).                                    (4)

If (4) holds, f identifies M(C) with the free commutative monoid on the
uncut strings: the map in the other direction sends a basis vector to
its string, and the chosen cuts prove the two composites are identities.
Conversely, Jordan–Hölder makes the composition vectors additive on
every exact sequence. A failed equality in (4) supplies two different
composition-factor multisets for its middle, hence an explicit witness.

There is also a full-scope sufficient test, requiring no monoid theorem.
For any representation-finite string algebra, perform the same chosen
cuts and define f in the free abelian group on the uncut strings. If all
elementary relations satisfy (4), Theorem 3 makes f additive on every
exact sequence. Every nonzero object has a nonzero vector in the
nonnegative orthant, so an uncut string with vector a basis element
cannot have a nontrivial exact decomposition. Hence the uncut strings
are exactly the intrinsic simples, and additivity of f proves
Jordan–Hölder. Necessity of this particular cut test at the full scope
is not established here.

Enomoto's general equivalence between Jordan–Hölder and a free
Grothendieck monoid is background, not a new result here. Source:
arXiv:1908.05446v3, `source/arxiv-source.tex`, lines 1080–1167. The new
conclusions are the local presentations and the resulting cut tests.

## 7. Remaining monoid problem

By Theorem 1, only exact sequences with two indecomposable endpoints
remain. A sufficient strengthening would be: every such extension is
obtained by a forward chain of elementary string replacements. It is
not enough to know a basis of Ext¹, since arbitrary linear combinations
can have additional middle isomorphism classes. It is also not enough
to know all support implications or all Hom-order comparisons.

Exploratory QPA calculations over F₃ support the forward-chain statement
in small gentle and some monomial-quotient examples. They are scratch
probes, not durable computational certificates or an all-field result.
The computations do encounter middles not themselves elementary for
the prescribed endpoints; those examples require multiple moves.

## Canonical implications

- Add the general multiplicity-preserving binary generation theorem.
- Add the full integral group presentation and the forest monoid theorem.
- Keep the requested full monoid presentation explicitly open. The cover
  argument proves multiples in the monoid and equality in its group
  completion; it does not justify cancellation in the monoid.
