# A brick characterization of global torsion Jordan–Hölder

Date: 2026-10-03T10:56:24+09:00
Agent: /root
Status: `proved/agent`; constructing-agent proof, not independently audited
or owner-checked. Publication novelty is not certified.

## Scope and conclusion

The owner requested a clear description of algebras with global torsion
JHP, explicitly excluding investigation of left Schur subcategories.
This is a directed investigation in the existing thread, without paper
editing or a new research campaign. The following converse closes the
gap left in the preceding discussion.

**Theorem.** Let A be a finite-dimensional split algebra over any field.
The following conditions are equivalent:

1. Every torsion class of finite-dimensional right A-modules has JHP
   in its inherited exact structure.
2. Every brick B is uniserial, and its simple socle S occurs exactly
   once among the ordinary composition factors of B.
3. For every brick B, its nonzero submodules form a chain of bricks.

The same equivalence holds if condition 1 only quantifies over
functorially finite torsion classes. In particular it applies over an
algebraically closed field. A brick means a nonzero module with division
endomorphism ring. Uniserial means that submodules are totally ordered.
The socle condition in 2 is a composition-multiplicity condition, not
just the assertion that the socle is simple.

The necessity is the previously recorded Claim 38. The new point here
is sufficiency, proved below without enumerating torsion classes,
using monobrick theory, or invoking a Grothendieck-group comparison.
The proof also explicitly lists all bricks as the nonzero submodules
of n canonical uniserial modules, one for each ordinary simple.

A second consequence gives an algebraic characterization when the
property is imposed on both sides:

**Two-sided theorem.** For such A, write
I_0(A)=intersection of the annihilators of all right A-bricks. Then

```text
global torsion JHP for both A and A^op
  ⇔ every brick is uniserial and composition-multiplicity-free
  ⇔ A/I_0(A) is Nakayama.
```

The first theorem is an exact module-theoretic characterization of
the one-sided property. A classification of all one-sided examples by
quivers and relations has not been obtained here.

## Modules with a socle occurring once

Let M be a finite-length module with simple socle S and [M:S]=1.
Every nonzero submodule contains S. If a nonzero endomorphism f of M
has nonzero kernel, its kernel contains S. Then im f is a quotient
of M/S, which has no S composition factor, but is also a nonzero
submodule of M, which contains S. This is impossible. Thus f is
injective, hence invertible. Consequently M is a brick.

Every nonzero submodule of M has the same socle S occurring once,
so it is also a brick. The argument works over Artin algebras without
any splitting assumption. In fact every nonzero map between two
modules with the same simple socle occurring once is injective, by
the same kernel/image argument.

Fix an ordinary simple S and its injective hull I(S). There is a
largest submodule H(S) of I(S) in which S occurs once. To see this,
take the sum of all submodules with that property. If U,V are two
nonzero such submodules, both contain the fixed socle S of I(S), and

```text
[U+V:S] = [U:S]+[V:S]−[U∩V:S] = 1.
```

Finite length reduces the entire sum to a finite sum, so it still
has S once. Thus H(S) exists and is a brick. Every module with
socle S occurring once embeds in H(S): it embeds in I(S), by
extending its socle inclusion and using essentiality of its socle,
and maximality then applies.

In a basic split presentation, this is an explicit module. Let
J=rad A, let e_i correspond to S_i, and let D=Hom_k(−,k). Then

```text
H_i = H(S_i) = D(Ae_i / A(e_i J e_i)) ⊆ D(Ae_i) = I(S_i).
```

Indeed the left quotient on the right has simple top at i and
one-dimensional i-component. Any quotient of Ae_i whose i-component
is one-dimensional kills e_i J e_i, and therefore kills the left
submodule A(e_i J e_i). Dualizing gives precisely the maximality
property just proved. No enumeration of bricks is needed to
construct the H_i.

## Sufficiency of the brick condition

Assume that every brick is uniserial and its socle occurs once.
Let T be an arbitrary torsion class. Recall that a nonzero B∈T is
relative simple exactly when it has no nonzero proper submodule
belonging to T: all its quotients automatically belong to T.
Every object of T has a finite relative composition series, by
induction on ordinary length.

Every relative simple B is a brick. For a nonzero endomorphism f,
the image is a quotient of B, hence belongs to T; relative simplicity
forces im f=B, so f is invertible. Therefore B has a simple socle
occurring once, by our hypothesis.

We claim that there is at most one relative-simple isomorphism
class in T with a specified ordinary socle S. Let B,C be two such
objects, and embed them into I(S). Their sum U=B+C inside I(S)
has socle S occurring once, by the preceding calculation. Hence U
is a brick. The assumed condition makes U uniserial, so the embedded
copies of B,C are comparable. If, say, B is a proper submodule of C,
then B∈T contradicts the relative simplicity of C. Otherwise they
are isomorphic. This proves the claim.

Let s be the number of ordinary simple types in the support of T.
Every relative simple has its socle among these types, so there
are at most s relative simples, say B_1,...,B_r with r≤s.
Their ordinary composition vectors span the full rational vector
space on the support of T. In detail, every vector v(X), X∈T,
is a sum of v(B_j), by a relative composition series. For an
ordinary composition series

```text
0=X_0 ⊂ X_1 ⊂ ... ⊂ X_m=X,
```

all quotients X/X_a belong to T. Differences
v(X/X_(a−1))−v(X/X_a) are the coordinate vectors of the ordinary
composition factors X_a/X_(a−1). As X ranges over T, these include
every support coordinate. Thus the v(B_j) span a space of dimension
s. Since r≤s, we have r=s and these vectors are linearly independent.

Any two relative composition series of the same object X have
multisets of factors among the B_j and give the same vector v(X).
Linear independence forces equality of every multiplicity. Thus T
has JHP. Since T was arbitrary, this proves condition 2 ⇒ 1.

This argument does not require T to be functorially finite. In
fact it proves the same sufficient condition for an arbitrary
Artin algebra. Splitting is needed for the converse already
established in Claim 38; that claim records a nonsplit counterexample
to necessary uniseriality.

## Equivalence with chains of bricks

Condition 2 implies 3 by uniseriality and the socle-once lemma.
Conversely, suppose condition 3 holds and B is a brick. Its
submodules form a chain, so its socle S is simple. If S occurs
again in an ordinary composition series, choose a submodule U
whose top is that later occurrence of S. Then U has length at
least two and there is a nonzero noninvertible endomorphism

```text
U → top U ≅ S → soc U ⊆ U.
```

This contradicts the requirement that U be a brick. Hence [B:S]=1.
This proves 3 ⇒ 2 and completes the main equivalence, using
Claim 38 for necessity of 2 from 1. Its functorially finite version
also follows from Claim 38.

## An explicit finite description of the entire brick set

Under these equivalent conditions every H_i is a uniserial brick,
since it always has its socle S_i occurring once. Its nonzero
submodules are exactly

```text
H_i, rad H_i, ..., rad^(ell(H_i)−1) H_i.
```

Every one is a brick, and every brick embeds in its corresponding
H_i. Modules at distinct positions in this list have distinct
lengths, and lists for different i have different socle types.
Therefore these lists are complete and have no repetitions:

```text
brick A = { rad^j H_i : 1≤i≤n, 0≤j<ell(H_i) } / isomorphism.
```

In particular

```text
number of bricks = Σ_i ell(H_i).
```

For a basic split algebra, this equals
Σ_i dim_k(Ae_i/A(e_i J e_i)) and is at most dim_k A. In arbitrary
split Morita presentations the length formula is the invariant
statement. Brick finiteness, and hence tau-tilting finiteness, also
follow; the proof of JHP above did not need them in advance.

There is a useful exact recognition formulation: compute the H_i;
the property holds precisely when they are uniserial and the displayed
finite family is the whole brick set. The uniseriality check alone
is insufficient. This formulation does not claim that
absence of additional bricks has a trivial finite test.

Under the equivalent conditions the common brick annihilator also has
the explicit formula

```text
I_0(A) = Ann_A(H_1 direct-sum ... direct-sum H_n).
```

Every H_i is itself a brick, which gives one inclusion. Conversely
every brick embeds in some H_i, so an element annihilating all the
H_i annihilates every brick. Thus the brick reduction can be computed
from these n modules once the criterion is established.

For any torsion class T, the proof additionally shows that its
relative simples have exactly one representative for each ordinary
simple type in its support, indexed by their socles. Each is one
of the modules in the displayed list. This gives a uniform reason
for JHP rather than a case-by-case test of torsion classes.

## Brick quotients and the two-sided characterization

First, the main criterion gives quotient invariance directly in
the split finite-dimensional scope. If an ideal I annihilates
every brick, inflation identifies the bricks of A/I and A. The
submodule lattices and ordinary composition factors of these
modules do not change. Thus condition 2, and hence global torsion
JHP, is invariant under A→A/I.

Now suppose both A and A^op have global torsion JHP. From the
criterion on A, every brick B is uniserial and every nonzero
submodule U⊆B is a brick. From the criterion on A^op and ordinary
duality, the top of every brick U occurs exactly once in U.
If a simple type repeated in B, take the radical tail U beginning
at its first occurrence. Its top would occur again later in U,
a contradiction. Thus every brick is composition-multiplicity-free.

Conversely, if all bricks are uniserial and multiplicity-free,
the criterion holds for A and, by duality, for A^op. This proves
the first equivalence in the two-sided theorem.

Pass by Morita equivalence to basic split A and put B=A/I_0(A).
For a multiplicity-free brick M, every vertex space M e_i has
dimension at most one. Each element of e_i J e_i acts nilpotently
on this space and therefore acts as zero. Hence

```text
e_i J e_i ⊆ I_0(A)  for every i.
```

In particular the Gabriel quiver of B has no loops. B still has
global torsion JHP by the preceding quotient argument. The recorded
loopless classification makes B Nakayama. Its elementary obstruction
also verifies the field scope directly: an outgoing fork gives the
brick with one-dimensional vertex spaces and two socle factors; an
incoming fork gives a nonuniserial brick with one-dimensional vertex
spaces; two parallel arrows give the brick with maps k→k² onto its
two coordinate lines and nonsimple socle. Set all other arrows to
zero. All length-two paths act as zero in these witnesses, so every
admissible relation is satisfied. The criterion excludes them.
Thus every vertex has at most one incoming and one outgoing arrow,
and the resulting loopless bound quiver is Nakayama.

Conversely, suppose A/I_0(A) is Nakayama. A brick over a Nakayama
algebra is uniserial and composition-multiplicity-free in the split
scope. For completeness, on an oriented path the factors cannot
repeat. On an oriented n-cycle an indecomposable of length greater
than n has a proper nonzero radical tail of the same top as the
whole module; Nakayama modules of a given top are determined by
length and the whole module surjects onto that tail. Composing with
the inclusion produces a nonzero noninvertible endomorphism.
Thus a brick has length at most n and no repeated simple. The
one-vertex case gives only the simple brick.

Inflation identifies the bricks of this quotient with all A-bricks,
and preserves submodules and ordinary factors. Therefore all
A-bricks are uniserial and multiplicity-free. This proves the
remaining implication and the two-sided theorem.

In a basic presentation the Nakayama brick reduction has corner
algebras e_i B e_i=k. Its cyclic components consequently kill the
full circuit. Equivalently their projective lengths are at most
the number of vertices of the corresponding cycle. This is more
specific than an unrestricted Nakayama algebra, and is automatic
because the quotient under discussion is already brick-reduced.

## Scope checks and comparison with examples

- Local algebras have only the ordinary simple brick. Here H is
  simple and both sides have JHP, regardless of representation type
  or the number of loops in the original algebra.
- Nakayama algebras satisfy the criterion because their bricks are
  uniserial and multiplicity-free.
- A simple socle occurring once without uniseriality is insufficient:
  the sink-fork algebra has the brick of dimension (1,1,1) with
  incomparable length-two submodules. This is the sum obstruction
  isolated in the sufficiency proof.

No claim about every indecomposable module being uniserial is made.
No ordinary-quiver classification over nonsplit fields is inferred.

## Dependencies, sources, and provenance

The necessary direction is inherited from
[the full Artin-scope theorem](2026-09-08-081541-gorsky-williams-jhp-conjecture-over-artin-algebras.md),
Claim 38, whose Sections 1–2 and final split-field paragraph give
the exact scope used. Its proof was not independently re-audited.
The sufficiency, canonical H_i description and two-sided consequence
are constructing-agent arguments in this note.

The loopless classification is recorded in
[Claim 39's evidence](2026-09-06-162957-global-torsion-jhp-beyond-nakayama.md)
and the split-field part of Claim 12.
The common brick annihilator and its quotient originate in
Demonet–Iyama–Reading–Reiten–Thomas, arXiv:1711.01785v4. The brick-finiteness/tau-tilting
consequence uses Demonet–Iyama–Jasso, arXiv:1503.00285v6, source
`content.tex`, lines 1014–1049, as documented in Claim 38's note.

The catalog was searched for uniserial-brick and brick-serial terminology;
focused public searches for the uniserial-brick/JHP/socle connection
did not locate an exact prior characterization. This limited search
does not establish novelty. No computational census was used, no
QPA calculation is claimed, and no `data/` files were produced.

## Canonical implications

Record the necessary-and-sufficient brick criterion, with the finite
canonical brick list, and the two-sided Nakayama brick-reduction
characterization. The previously unresolved converse for uniserial
bricks with socle occurring once is now proved/agent in split finite
dimension.

The remaining structural question is an explicit classification by
quivers and relations of the brick reductions satisfying the one-sided
criterion. Left Schur
subcategory questions are excluded from this directed investigation
by the owner's instruction, and no manuscript work is authorized.
