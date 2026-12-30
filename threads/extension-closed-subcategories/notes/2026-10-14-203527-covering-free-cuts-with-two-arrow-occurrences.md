# Covering-free cut extraction with two arrow occurrences

Date: 2026-10-14T20:35:27+09:00
Agent: OpenAI coding agent
Status: proved/agent; constructing-agent proof, not independently audited or owner-checked.
Question: covering-free-string-proofs

## Scope and outcome

The owner requested simpler proofs without covering techniques. This note gives
a direct proof of the intrinsic-simple cut criterion for every
representation-finite quadratic string algebra, hence every representation-finite
gentle algebra. Repeated arrows are included. More generally, it treats every
selected string in a representation-finite string algebra in which each
underlying arrow occurs at most twice. The unrestricted nonquadratic case is
not resolved by this proof.

There is also a result beyond finite type: if C consists of sums of strings,
a selected word using each *oriented letter* at most once satisfies the cut
criterion. Thus an arrow and its inverse may both occur.

These are replacement proofs and a strengthening of the earlier direct
rank argument, not a new claim of the finite-type cut theorem itself. Neither
local extension-closure sufficiency nor the elementary K_0 presentation is
used. Their covering-free replacements, and therefore the full covering-free
recognition/Jordan–Hölder package, remain open here.

Work over any field with representations M(a):M_s→M_t. All algebras in the
note are string algebras with monomial relations. All subcategories are full,
additive, isomorphism-, summand- and extension-closed. A cut removes one
coefficient edge; its two pieces are nonzero modules, even if a word is trivial.

## 1. Pointed strings can be compared by one graph map

Remove an arrow a from a coefficient path. A resulting endpoint at s(a) from
which a can be reattached is an *outgoing endpoint*. Its coordinate functional
is denoted λ. Dually an endpoint at t(a) to which a can be reattached is an
*incoming endpoint*, with coordinate vector e. In applications below the
pieces themselves have no occurrence of a.

For two strings P,Q with outgoing endpoints for the same arrow a, there is
a graph map in at least one direction satisfying

    λ_Q f = λ_P,       or       λ_P g = λ_Q.                 (1)

For incoming endpoints there is a graph map in at least one direction taking
one distinguished coordinate vector to the other.

Here is the direct construction. Read both strings away from their distinguished
endpoints and match their longest common prefix. At the initial position there
is at most one possible outgoing edge other than a, and at most one incoming
edge which can precede a. At a later position there is again at most one possible
continuation of each orientation: use the string-algebra continuation condition
and exclusion of immediate inverses. Consequently the first unequal letters,
if both exist, have opposite orientations. The common prefix is a quotient
occurrence on one side and a submodule occurrence on the other. Identity on
that prefix and zero elsewhere gives the desired map. If one word ends first,
the same construction works in the direction determined by the other word's
next edge; equal pointed words give an isomorphism. The incoming assertion is
dual. The maps align occurrences, not just vertex supports, so repetitions
of other vertices or arrows cause no difficulty.

An additional instance will be useful. Suppose one nontrivial string P has
two incoming endpoints for a. Compare its two pointed readings. The common
prefix is proper: a nonempty reduced word cannot equal its inverse. The
resulting endomorphism h sends one endpoint vector to the other and kills
the latter. It is noninvertible and hence nilpotent, by Fitting's lemma for
the indecomposable M(P). Therefore 1+t h is an automorphism for every t.
Every vector with nonzero coefficients at both endpoints can consequently
be sent to one endpoint vector up to scalar. Which endpoint survives is
fixed by the direction of h. There is a dual assertion for two outgoing
endpoint functionals.

Only the explicit graph-map construction is needed, not completeness of the
Hom basis. For literature context, Brüstle–Douville–Mousavand–Thomas–Yıldırım,
*On the combinatorics of gentle algebras*, arXiv:1707.07665v2, local
`source/arxiv-source.tex:613–632`, defines these maps and states Crawley-Boevey's
basis theorem in string-algebra scope. The local catalog and this source were
checked; no claim of novelty is made for endpoint comparison.

## 2. What positive arrow-rank defect means

Fix an exact sequence

    0 → U --i→ E --q→ V → 0,       E=M(w).                  (2)

Identify U with its image. For an arrow a put

    δ_a = rank E(a) − rank U(a) − rank V(a) ≥ 0.

Write T=im E(a), R=E(a)(U_s), and W=T∩U_t. Then

    R ⊆ W ⊆ T,             dim W − dim R = δ_a.            (3)

A modification E'(a)=E(a)−D preserves the two maps in (2) whenever

    D(U_s)=0,              im D⊆U_t.                       (4)

If the modified quiver representation is isomorphic to a literal cut of E,
it is automatically an A-module. This is how we verify the relations below;
we do not assume that an arbitrary rank-lowering perturbation preserves them.

When a occurs once and δ_a>0, both endpoint arrow maps are zero. Deleting
that coefficient edge satisfies (4), so its cut middle still fits into (2).

Now suppose a occurs twice. Let x_1,x_2 be its coefficient sources and
y_1,y_2 their respective targets. Its matrix identifies these two-dimensional
coordinate spaces. If δ_a=2, both endpoint arrow maps are again zero, and
either single edge can be deleted while preserving (2).

It remains to consider δ_a=1. There are two cases:

- **Case A:** R=0 and W is a line. Then U_s⊆ker E(a). Write a generator
  of W as u=αy_1+βy_2. If the line is coordinate, delete that edge.
  Otherwise αβ≠0. Either of the following changes satisfies (4):

      E'(a)x_1=−(β/α)y_2,   E'(a)x_2=y_2;                (5)

      E'(a)x_1=y_1,         E'(a)x_2=−(α/β)y_1.          (6)

  Leave the arrow zero on its original kernel. Indeed, subtract respectively
  u times the coordinate functional x_1^*/α or x_2^*/β.

- **Case B:** R is a line and W=T. If R is coordinate, delete the other
  edge. Otherwise take u=αy_1+βy_2 spanning R, with αβ≠0. Either map

      E'(a)x_1=u/α,         E'(a)x_2=0;                  (7)

      E'(a)x_1=0,           E'(a)x_2=u/β                 (8)

  agrees with E(a) on U_s and has the same quotient map: it is a projection
  onto R fixing R, while the correction has image in T⊆U_t.

All other arrow matrices remain unchanged. The next sections choose among
these maps and identify the result with a cut.

## 3. Two occurrences in opposite directions

Deleting both occurrences separates w into three nonzero strings L,M,N.
First suppose both arrows point from the outer pieces L,N into the middle
piece M. Thus x_1,x_2 are outgoing endpoints of L,N, and y_1,y_2 are the
two incoming endpoints of M.

In Case A compare L,N using (1). If there is f:L→N with λ_N f=λ_L,
choose (5). An invertible block shear on L⊕N eliminates the x_1 component
of its sole arrow row. The result is L plus M joined to N at the original
second edge: exactly the cut at the first occurrence. If the comparison
map goes from N to L, use (6) and the opposite shear instead.

These shears are module automorphisms after setting a=0. They preserve
M, so they do not alter the target vector of the remaining a-map. They
therefore give genuine isomorphisms of quiver representations, not only
row-rank comparisons.

In Case B use the endomorphism comparison of the two incoming endpoints
of M from Section 1. If it can send u to αy_1, choose (7); if it can send
u to βy_2, choose (8). Extend that automorphism by the identity on L,N.
The remaining edge is now the corresponding original edge, and the other
outer piece is isolated. Again the result is a literal cut of E.

If both a-arrows point out of M, apply the proved argument to the dual
sequence. This proves the following all-field statement without a finite-type
assumption:

**Opposite-occurrence lemma.** If a occurs exactly twice in w, in opposite
directions, and δ_a>0, some literal arrow cut of w gives a middle E' in
an exact sequence with the same endpoints U,V as (2).

The construction allows a change of basis. It does not assert that deleting
a standard coefficient edge preserves the original maps before that change.
This is the distinction needed in the earlier mixed-extension example.

## 4. Two occurrences in the same direction in finite type

Assume A is representation-finite. Reverse w if necessary and write

    w = L a M a N,                                        (9)

where L,M,N contain no a. The two a-arrows now form a chain from L to M
to N. We claim there are endpoint graph maps

    f:L→M,     λ_M f=λ_L,        and
    g:M→N,     g(y_1)=y_2.                                (10)

For the first assertion compare L and M from their outgoing endpoints.
Suppose no map in the required direction exists. Let d be the maximal
directed suffix of M, possibly empty. The comparison construction in
Section 1 shows that L must end with all of d: stopping or diverging earlier
would provide a quotient-prefix/submodule-prefix map L→M.

If M is entirely directed, the same comparison says that L must continue
backwards beyond the whole of M by another incoming edge. Its label must
be a, by uniqueness of a nonzero predecessor of the first arrow of M,
since aM is valid. This contradicts absence of a in L. If M is trivial,
use uniqueness of the predecessor of a in the valid path a² instead.

If M contains an inverse letter, the cyclic word aM can be repeated
arbitrarily. To check this, its internal runs already occur in w. The only
new directed run at a cyclic join is

    d a e,

where e is the maximal directed prefix of M. Since L ends with d, this
whole run occurs in L a M and obeys every original monomial relation.
No inverse run crosses the direct letter a. Adjacent cancellation is
excluded by the two occurrences aM and Ma in w. Therefore every power
of aM is a string. This contradicts representation finiteness, since
strings of unbounded length give indecomposables of unbounded dimension.
The first assertion of (10) follows. The second is its dual, applied
from the other end of (9).

In Case A of Section 2 choose (5). The map f and a block shear on L⊕M
eliminate the first source component. Its target lies in N, outside these
two components. The result is the cut isolating L.

In Case B choose (7). The automorphism of M⊕N given by a scalar multiple
of g eliminates the y_2 component of u, leaving y_1. Its only source lies
in L, outside these components. The result is the cut isolating N.

All these changes are again isomorphisms of quiver representations to
literal cuts, so the longer monomial relations are preserved. Together
with the preceding section this proves:

**Two-occurrence lemma.** Over a representation-finite string algebra,
if a occurs at most twice in w and δ_a>0, some literal cut of w is also
an extension middle for the same endpoints U,V.

## 5. Extracting a positive defect and proving simplicity

For any direct sum X of strings, write c(X) for its number of indecomposable
summands, with multiplicity. Counting coefficient vertices and edges gives

    c(X)=Σ_v dim X_v−Σ_a rank X(a).

Thus, if U,V are nonzero sums of strings in (2),

    Σ_a δ_a=c(U)+c(V)−1>0.                                (11)

If w uses each oriented letter at most once, every underlying arrow occurs
once or twice in opposite directions. Choose a positive δ_a. The one-edge
argument or the opposite-occurrence lemma provides a cut middle E' with
endpoints U,V. Extension and summand closure put both cut pieces in C.
The converse is the ordinary cut sequence.

This proves the criterion for such w in every string-only C, without
representation finiteness. In finite type the same proof using Section 4
works for every w with at most two occurrences of each underlying arrow.
The endpoints of (2) need not be indecomposable; the general binary
nonsimplicity theorem is not needed.

## 6. Why this covers every finite-type quadratic string algebra

Suppose all defining relations have length two. If a valid word repeats
one oriented letter, take the segment from the first occurrence up to,
but not including, the second. It is a nonempty closed walk. All adjacent
pairs at its cyclic join occur in the given word. Because validity is
determined by adjacent pairs, every power of this segment is a valid
string. This contradicts representation finiteness.

Hence every string in a representation-finite quadratic string algebra
uses each oriented letter at most once. Section 5 proves the full intrinsic-
simple cut criterion in this class, over every field, without coverings.
It includes gentle algebras but does not require the extra gentle condition
on forbidden continuations.

## 7. What is not yet replaced

For longer relations, a word can repeat an oriented letter without giving
arbitrarily long strings: a relation may first appear across a later cyclic
join. Section 4 handles two occurrences, but the present matrix argument
does not handle a positive-defect arrow occurring three or more times.
Such strings occur even in finite type. No conclusion about the full
covering-free proof follows merely from the two-occurrence result.

The precise next task is cut extraction at a positive-defect arrow with
at least three occurrences, using the subspaces R⊂W of (3) and the
pointed-string comparisons. With two occurrences the flag has only one
noncoordinate line; with more occurrences, simultaneous normalization must
also respect a-edges incident to the components being changed. Arbitrary
row/column operations on those components are not justified.

The elementary extension-closure and K_0 additivity proofs also retain their
covering dependencies. In particular this note does not give a covering-free
proof of the original elementary Jordan–Hölder test or of input-only simple-
family recognition. It does not revive the shelved full monoid problem.

No computations or data outputs were used. The proof uses coefficient matrices,
explicit graph maps, Fitting's lemma, the elementary string classification,
and the fact that finite representation type bounds string length.

## Canonical implications

- Strengthen the broad direct rank criterion from no repeated underlying
  arrows to no repeated oriented letters, retaining its string-only scope.
- Link this alternative proof to the full cut theorem, explicitly restricted
  to the two-occurrence case and, in particular, all finite-type quadratic
  string algebras. Do not change the full theorem's status or pretend its
  unrestricted covering proof has been replaced.
- Keep the covering-free question general and live. Its cut-extraction
  obstruction is now three or more occurrences of a positive-defect arrow;
  closure and elementary additivity remain separate unfinished obligations.
