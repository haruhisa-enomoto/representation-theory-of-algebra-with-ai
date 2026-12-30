# Brick accessibility for representation-finite biserial algebras

Date: 2026-10-17T23:19:24+09:00
Agent: OpenAI coding assistant (constructing lead)
Status: proved/agent; not independently audited and not owner-checked

## Scope, authorization and conclusion

The owner requested: “Then try to settle rep-fin biserial algebra no-gap
conjecture!” This resumes mathematical work on that class, not the unrestricted
representation-finite problem or an unrelated target. No manuscript editing
or persistent harness goal creation was requested.

**Theorem.** Let k be algebraically closed and let A be a basic
finite-dimensional representation-finite biserial k-algebra. Every nonsimple
brick M has a brick submodule or a brick quotient of k-dimension `dim M−1`.
Consequently every brick is recursively accessible through bricks, and, for
nonzero A, its brick dimension spectrum is `{1,2,…,D}` for some finite D.

The proof works in every algebraically closed characteristic. Modules below
are right modules; k-duality gives the identical conclusion for left modules.
Paths are written in traversal order. This is stronger than existence of an
unrelated smaller brick. It does not contradict the earlier inaccessible
brick: that algebra is not biserial (its arrow u has two nonzero successors).

Its two
new ingredients are:

1. the faithful quotient of a **brick string module** is gentle;
2. for a nontrivial gentle string, the differences between simple Hom and
   Ext dimensions depend only on its two endpoints. Failure of all the
   required inequalities forces a band or a nonzero simple top-to-socle map.

The existing finite-type local-cut criterion then supplies an actual brick
submodule or quotient. The argument is independent of the exploratory
finite computations mentioned at the end.

## 1. A faithful brick string has a gentle acting algebra

Recall that a string algebra is a monomial bound-quiver algebra with at most
two incoming and two outgoing arrows at each vertex, and with at most one
nonzero successor and predecessor for each arrow. A gentle algebra additionally
has quadratic defining relations and at most one zero successor and
predecessor for each arrow.

A string module has a basis indexed by the positions of a reduced word in
arrows and inverse arrows. Its coefficient quiver is an oriented line: each
edge is labelled by an arrow, and each arrow sends a position basis vector
to the adjacent one indicated by that edge, or to zero. All nonzero edge
coefficients can be taken to be one.

**Lemma 1.** Over any field, if M is a brick string module over a
finite-dimensional string algebra A, then `B=A/ann_A(M)` is a gentle algebra
in its induced bound-quiver presentation. No representation-finiteness
assumption is needed for this lemma.

### The annihilator is monomial

For any two coefficient positions, there is at most one directed path in the
coefficient line between them. Thus the action matrices of two distinct paths
have disjoint supports in matrix-unit coordinates. A nontrivial path has no
diagonal entry, whereas a vertex idempotent acts diagonally on its positions.
It follows that all distinct paths acting nontrivially on M have linearly
independent action matrices. Hence the annihilator is spanned by paths acting
as zero. Delete unused vertices and arrows. The resulting B is a string
algebra, M is faithful over it, and every nonzero path of B occurs as a
directed segment of the coefficient line.

### A minimal relation cannot have length at least three

Suppose `a₁ a₂ … a_n=0` is a minimal monomial relation of B, with `n≥3`.
Set `u=a₂ … a_(n−1)`. Minimality and faithfulness give occurrences of the
nonzero paths `a₁u` and `u a_n` in the coefficient line.

In the occurrence of `a₁u`, the arrow a₁ enters the segment u. At its other
end an outgoing boundary arrow, if present, would have to be a_n: uniqueness
of the nonzero successor of a_(n−1) follows from the existence of `u a_n`.
But that would give the forbidden full relation. Thus the other boundary
is absent or points **into** u. This occurrence of u spans a submodule
isomorphic to M(u).

In the occurrence of `u a_n`, the arrow a_n leaves u. An incoming boundary
at its other end would have to be a₁ by the uniqueness of the nonzero
predecessor of a₂, again contradicting the relation. Thus that boundary is
absent or points **out of** u. Projection onto this occurrence gives a
quotient isomorphic to M(u).

These boundary assertions are assertions about the oriented coefficient
line and are unchanged if an occurrence is read backwards in the string
word. Projection to the second occurrence followed by inclusion of the
first gives a nonzero endomorphism of M of rank `dim M(u)=n−1`. Since M
contains the segment a₁u, it has dimension at least n, so this endomorphism
is not invertible. This contradicts brickness. Consequently all minimal
relations of B are quadratic.

### A forbidden fork produces a common top and socle simple

Suppose an incoming arrow a at a vertex v has two zero successors b,c.
Faithfulness gives a nonzero image of a, and this image lies in the common
kernel of all arrows leaving v. Thus S_v occurs in soc M.

There is at most one other incoming arrow d. It has at most one nonzero
successor, so at least one of b,c, say b, is killed after **every** incoming
arrow at v. Since b acts nontrivially, the sum of the incoming images is a
proper subspace of M_v. Hence S_v also occurs in top M.

A nonzero map `M → top M → S_v → soc M → M` is a noninvertible endomorphism
of the nonsimple module M, a contradiction. Dually an arrow cannot have two
zero predecessors. This proves all the gentle conditions and Lemma 1.

**Transport guard.** Passing to B preserves the underlying vector spaces,
submodules, quotients and endomorphism rings of modules annihilated by
ann M. It need not preserve Ext groups. In what follows all Hom/Ext
inequalities are evaluated over B, not transported from A.

## 2. The endpoint Hom/Ext identities for gentle strings

Let B be any finite-dimensional gentle algebra and let `M=M(w)` be a string
module with word length at least one. The two **endpoint occurrences** of
its coefficient line are kept distinct even if they have the same vertex.
An endpoint is of top type T when its incident edge points away from it,
and of socle type S when that edge points toward it.

For each endpoint occurrence E at vertex v define:

- an **outgoing extension** to be an arrow v→z by which one can extend that
  end of w to a string, adding one coefficient position;
- an **incoming extension** to be an arrow z→v with the analogous property.

There is at most one extension of each kind at each endpoint. At a T end,
an outgoing extension uses the other outgoing arrow, and an incoming one
must be the unique allowed predecessor of the used arrow. At an S end,
an outgoing extension is the unique allowed successor, and an incoming
one uses the other incoming arrow. These descriptions include loops, with
cancellation forbidden as usual.

Write `ε_v` for the unit vector at v and define vectors

```text
s_i = dim Hom_B(S_i,M),       t_i = dim Hom_B(M,S_i),
b_i = dim Ext¹_B(M,S_i),      c_i = dim Ext¹_B(S_i,M).
```

**Lemma 2 (endpoint identities).**

```text
s−b = Σ_(S-type endpoint E) ε_(vertex E)
      − Σ_(outgoing endpoint extensions E→z) ε_z,

t−c = Σ_(T-type endpoint E) ε_(vertex E)
      − Σ_(incoming endpoint extensions z→E) ε_z.
```

Each endpoint occurrence contributes separately to these sums.

### Proof by the minimal projective cover

An internal coefficient position is a peak if both adjacent edges point
away from it, and a valley if both point toward it. The simple top of M
has one basis vector for each internal peak and each T endpoint. Its simple
socle similarly has one for each internal valley and each S endpoint.

Take one indecomposable projective for each top basis position, mapping its
generator to that position. This is the minimal projective cover `P→M`.
Along either outgoing branch, its path basis maps to the consecutive
coefficient positions until the next valley or S endpoint. The kernel is
generated as follows:

1. At every internal valley, the two paths from the adjacent peaks map to
   the same coefficient vector. Their difference is a kernel generator
   whose top is the simple at that valley.
2. At a T endpoint, any unused outgoing branch begins with its outgoing
   extension arrow. That arrow is a kernel generator whose top is at the
   extension's target.
3. At an S endpoint, if the terminal used path has a nonzero outgoing
   continuation, the used path followed by its extension arrow is a
   kernel generator whose top is at the extension's target.

These generators account for the whole kernel. After an internal valley,
each possible continuation extends at most one of the two incident incoming
arrows; multiplying their difference by that arrow therefore generates
exactly that remaining path. There is no additional initial generator
beyond the valley. Away from valleys all unused paths are descendants of
one of the endpoint generators just listed. Quadraticity is essential here:
no additional obstruction first appears inside a used directed segment.

The generators are minimal and independent modulo the radical of the
kernel. A valley generator is the only listed generator involving the two
used path-basis vectors ending at that valley. Endpoint generators begin
unused branches or first cross the end of a used branch. None of those
initial path vectors is a positive-path multiple of another listed
initial generator. This can also be read separately on the two path-basis
branches of each covering projective. Thus the top of the kernel consists
of one simple for every internal valley, together with the targets of all
outgoing endpoint extensions.

For a minimal projective cover, its kernel lies in rad P, so restricting
`Hom(P,S_i)` to the kernel is zero. Hence `Ext¹(M,S_i)` is the i-th
multiplicity in the top of that kernel. The valley contributions cancel
against the internal socle contributions and give the first identity.
Duality, applied to the opposite gentle algebra, gives the second. ∎

## 3. Failure of the endpoint inequalities forces a band

A cyclically reduced closed word all of whose cyclic adjacent pairs are
allowed has every power a string, because B is quadratic. Passing to its
primitive root gives a band, unless it is wholly directed; a wholly directed
allowed cycle would already contradict finite dimensionality. A
representation-finite string algebra has no band, by the string/band
classification.

**Lemma 3.** Let B be a representation-finite gentle algebra over an
algebraically closed field and let M be a nonsimple brick string. Then
some coordinate of s−b or t−c in Lemma 2 is strictly positive.

Assume the contrary. We give all endpoint-type cases. Write w from its
left endpoint x to its right endpoint y.

### Both endpoints have socle type

The positive part of s−b is `ε_x+ε_y`, with multiplicity two if x=y.
There are at most two outgoing extensions. Nonpositivity therefore forces
both to exist and their target multiset to equal `{x,y}`.

First suppose they are loops ρ at x and σ at y. Write the first letter of
w as a⁻¹ and its last letter as b. Validity of the extensions says that
`aρ` and `bσ` are nonzero. Thus ρ≠a and σ≠b: equality would make a loop
square nonzero, and all its powers would then survive in a quadratic
algebra. The closed word

```text
w σ w⁻¹ ρ
```

is cyclically reduced and all its adjacent pairs are allowed. In particular,
σ followed by b⁻¹ and ρ followed by a⁻¹ do not cancel, while the two
same-direction pairs are precisely the two assumed extensions. This is a
band contradiction. This argument also covers x=y.

Otherwise x≠y and the extensions cross: ρ:x→y at the left end and σ:y→x
at the right end. The word `wσ` is a band unless its cyclic join cancels,
which happens only if σ=a. Likewise `w⁻¹ρ` is a band unless ρ=b. If both
cancellations occur, extension validity says that both ab and ba are
nonzero. Their arbitrary alternating powers survive, contrary to finite
dimensionality. This exhausts the socle/socle case.

### Both endpoints have top type

Apply the preceding argument to the dual module over the opposite algebra.
It is the identical case with incoming extensions in place of outgoing ones.

### Opposite endpoint types

Reverse w if necessary so that x is T and y is S. The first and last
letters are then arrows a and b, respectively. We have x≠y, since otherwise
S_x occurs in both top M and soc M, giving a nonzero noninvertible
endomorphism.

Nonpositivity of t−c forces an incoming extension with source x. It is
either a loop ρ at x, with ρa nonzero, or a cross arrow ρ:x→y entering the
right endpoint, necessarily different from b. Nonpositivity of s−b
likewise forces an outgoing extension with target y: either a cross arrow
σ:x→y leaving the left endpoint, different from a, or a loop σ at y with
bσ nonzero. There are four combinations:

1. **Two loops.** We have ρ≠a and σ≠b, since a nonzero loop square is
   impossible. Again `wσw⁻¹ρ` is a cyclically reduced allowed word: the
   cyclic same-direction join is ρa and the other same-direction join is
   bσ. This gives a band.
2. **Two cross arrows.** Distinct parallel arrows themselves give the band
   `ρσ⁻¹`, so representation-finiteness forces ρ=σ=q. Because q differs
   from both a and b, `wq⁻¹` is a cyclically reduced allowed word and is a
   band.
3. **Loop at x and cross arrow leaving x.** The arrows a and σ are distinct
   outgoing arrows at x. The loop ρ differs from a, because ρa is nonzero.
   As at most two arrows leave x, ρ must equal σ, contradicting x≠y.
4. **Cross arrow entering y and loop at y.** Dually, b and ρ are distinct
   incoming arrows, the loop σ differs from b, and the indegree bound forces
   σ=ρ, again contradicting x≠y.

Every possibility is excluded, proving Lemma 3. ∎

## 4. From a strict inequality to a brick simple cut

We use the existing [local-cut criterion](2026-10-04-161543-numerical-criterion-for-brick-simple-cuts.md)
(Claim 45, constructed by `/root/brick_nogap_sources`). Its argument is
reproduced here as an input, not newly attributed to this session.

**Local-cut criterion.** For a nonsimple brick M over a basic
representation-finite algebra over an algebraically closed field, either
inequality

```text
dim Hom(S,M) > dim Ext¹(M,S),
dim Hom(M,S) > dim Ext¹(S,M)
```

produces, respectively, a brick quotient or a brick submodule of codimension
one. No rigidity hypothesis is required.

For the quotient assertion put r=dim Hom(S,M) and e=dim Ext¹(M,S).
Simple embeddings S→M up to scalar form projective space of dimension
r−1. There are finitely many quotient isomorphism classes. For a fixed
quotient N, epimorphisms M→N are open in Hom(M,N), and quotienting by
Aut(N) records their kernels. Therefore one quotient class has

```text
dim Hom(M,N) − dim End(N) = r−1.
```

Since S cannot also occur in top M, `Hom(M,S)=0`; applying Hom(M,−) to
the quotient sequence gives `dim Hom(M,N)≤1+e`. Thus
`dim End(N)≤e−r+2≤1`, and N is a brick. Duality gives the submodule
assertion. Basicness makes the removed simple one-dimensional.

Combining this criterion with Lemma 3 proves brick accessibility for every
representation-finite gentle algebra.

## 5. Completion for string and biserial algebras

Let M be a nonsimple brick over a representation-finite string algebra A.
It is a string module: bands would produce infinitely many indecomposables.
Lemma 1 makes `B=A/ann M` gentle. B remains representation-finite. Lemmas
2–3 and the local-cut criterion, **over B**, give a brick submodule or
quotient of M of dimension dim M−1. Inflation to A preserves both the
exact cut and brickness. This proves accessibility for the whole string
class, including nonquadratic string algebras.

Now let A be special biserial and representation-finite. Let S be the sum
of the socles of its exceptional nonuniserial indecomposable
projective-injectives. The standard string quotient A/S is
representation-finite, and every indecomposable other than those exceptional
projective-injectives is a module over it. A brick of that kind is covered
by the string case and the cut inflates to A.

If M is exceptional projective-injective and is a brick, choose any simple
submodule L. Every nonzero quotient of a projective brick is a brick:
an endomorphism of a quotient lifts along the quotient map to an
endomorphism of the projective, hence is scalar. Thus M/L is the required
brick. This uses the corrected reduction and does not assert that the
exceptional modules are nonbricks or that A and A/S have equal spectra.

Finally, every representation-finite biserial algebra over an algebraically
closed field is special biserial, by Skowroński–Waschbüsch. We have proved
the stated theorem. Iterating the simple cut yields every smaller positive
dimension. Representation-finiteness gives a maximal brick dimension D. ∎

## 6. Dependencies, provenance and checks

### Load-bearing literature

- Butler–Ringel, *Auslander–Reiten sequences with few middle terms and
  applications to string algebras*, Comm. Algebra 15 (1987), 145–179:
  string/band constructions and the classification theorem on p. 161.
  Local derivative `references/derived/text/butler-ringel-string-algebras.txt`,
  PDF pages 13–17. Their path order is opposite to the traversal convention
  used here; the proof above fixes its own convention explicitly.
- Wald–Waschbüsch, *Tame biserial algebras*, J. Algebra 95 (1985), 480–500,
  §2, p. 485: the exceptional projective-injective socle quotient.
- Skowroński–Waschbüsch, *Representation-finite biserial algebras*, J. reine
  angew. Math. 345 (1983), Lemma 2, p. 175, together with finite-type
  distributivity recalled on p. 173.

The local-cut criterion is existing proved/agent work with its constructing
agent preserved above. Lemmas 1–3 and their combination here were constructed
in this session. No independent second proof audit was commissioned; the
owner's standing audit deferral applies to this new result.

### Literature-status check

The exact target is the owner's explicit biserial restriction of Mousavand's
Brick Lodge question, already recorded in this thread; it has no identified
source preprint on which to run a target-paper forward-citation query.
The local catalog and the recent string-brick automata sources were checked
for a matching result. A forward-citation query on arXiv:2603.18820v1
completed for Semantic Scholar and OpenAlex and found one follow-up,
Sengupta's *Tree Bricks and Finite Tree Automata*, arXiv:2609.22406v1.
Its source was fetched and its introduction and result statements screened;
it gives automata/graph-map criteria, not brick-length descent. Neither
automata paper is used as a proof ingredient. This is a focused status check,
not a comprehensive priority or citation audit.

### Exploratory computations

Scratch probes generated finite quadratic string examples and compared the
endpoint identities with exact QPA Hom/Ext calculations. A deterministic
seeded diagnostic on 1,000 representation-finite gentle presentations checked
6,607 nontrivial strings, including 3,075 bricks, over F₅; all identities
matched and each tested brick had a positive local margin. These are finite
sanity checks only and are not dependencies of any unrestricted claim.
Their scripts and logs remain under
`.research-scratch/brick-conjectures/2026-10-17-biserial-no-gap/`.
No new durable `data/` output was needed for this proof.

## Canonical implications

- The owner-selected representation-finite biserial no-gap problem is
  resolved positively at **proved/agent** level, in every algebraically
  closed characteristic, by the stronger brick-accessibility theorem.
- Replace the former equivalence-only Claim 53 with that theorem.
- Record Lemma 1 separately because it applies to brick strings without
  finite-type assumptions and is useful beyond this proof.
- The unrestricted representation-finite no-gap question remains open and
  its broader campaign remains paused. No counterexample to it is claimed,
  and the earlier failure of accessibility outside the biserial class remains.
- No live manuscript was edited, and no independent or owner audit is claimed.
