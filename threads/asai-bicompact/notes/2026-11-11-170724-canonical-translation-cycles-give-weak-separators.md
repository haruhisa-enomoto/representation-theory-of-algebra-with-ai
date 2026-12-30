# Canonical translation cycles give weak separators

Date: 2026-11-11T17:07:24+09:00
Updated: 2026-11-11T17:10:02+09:00
Agent: OpenAI Codex, session 01a1c5c1
Status: proved/agent; not independently audited or owner-checked.

Let A be a basic finite-dimensional algebra over an algebraically closed
field, and let (T,F) be a bicompact torsion pair of finite-dimensional right
A-modules. Write U for its upper canonical semibrick, so
F = Filt(Sub(add U)). A weak separator is a nonzero integral weight on
dimension vectors that is nonnegative on T and nonpositive on F.

## Proposition

Suppose DA belongs to T. If a nonempty subset S of U is permuted by
tau^{-1}, then (T,F) has a weak separator. More precisely, put
Z = direct-sum(S). Then pd Z <= 1, tau Z is isomorphic to Z, and

    theta(X) = dim Hom_A(Z,X) - dim Ext^1_A(Z,X)

is a nonzero integral weight. Every member of U is theta-semistable;
every member of S is theta-stable. Here semistability means weight zero
and nonpositive weight on submodules, and stability requires strict
negativity on every nonzero proper submodule.

Dually, if A belongs to F and tau permutes a nonempty subset S of the
lower canonical semibrick, then id Z <= 1 and

    theta(X) = dim Ext^1_A(X,Z) - dim Hom_A(X,Z)

is a weak separator, where Z is the sum of S.

### Proof

The permutation assumption gives tau Z = Z up to isomorphism. Since
Z belongs to F and DA belongs to T, Hom_A(DA,tau Z) = 0. Consequently
pd Z <= 1. This is the same projective-dimension criterion used in
[the tilting-form note, Proposition 4](2026-11-11-162341-faithful-common-orthogonals-put-projectives-in-f-and-injectives-in-t.md#tilting-form).
The Auslander--Reiten formula has no injective-factor quotient here:
every injective is in T and has no nonzero map to Z. Thus, for every X,

    dim Ext^1_A(Z,X) = dim Hom_A(X,Z).

It follows that

    theta(X) = dim Hom_A(Z,X) - dim Hom_A(X,Z).                 (1)

For B in U, the two Hom dimensions in (1) are both one if B is in S,
and both zero otherwise, because U is a semibrick. Hence theta(B)=0.
If Y is a proper submodule of B, then Hom_A(Z,Y)=0: composing a nonzero
map from a summand of Z with Y -> B would give an isomorphism between
members of the semibrick and force Y=B. Therefore

    theta(Y) = -dim Hom_A(Y,Z) <= 0.

When B belongs to S and Y is nonzero, the inclusion Y -> B -> Z makes
this inequality strict. This proves the stability assertions. It also
shows that every object of add U is semistable: intersect a submodule
with successive direct summands and use additivity of theta. Every
submodule of such an object consequently has nonpositive weight.
Since theta is additive on short exact sequences, theta <= 0 throughout
F = Filt(Sub(add U)).

For X in T, Hom_A(X,Z)=0, so (1) gives theta(X)>=0. Finally theta is
nonzero. Indeed, take a projective resolution

    0 -> P_1 -> P_0 -> Z -> 0.

The coordinates of theta are the multiplicities in [P_0]-[P_1]. If all
were zero, P_0 and P_1 would be isomorphic and their dimension vectors
equal, forcing dim Z=0 by the resolution. This contradicts S being
nonempty. Duality proves the lower-label assertion. No invertibility
of the Cartan matrix is used.

## Faithful periodic orbits

There is a second obstruction that does not require the intermediate
translates to be canonical labels.

**Lemma.** Suppose Z is a faithful module, tau Z is isomorphic to Z, and
Hom_A(DA,Z)=0. Then pd Z <= 1 and id Z <= 1.

**Proof.** The projective-dimension assertion follows as above. The
Auslander--Reiten equivalence between the category modulo projectives and
the category modulo injectives gives

    End_A(Z) / [projectives]  ~=  End_A(tau Z) / [injectives].

Here the brackets denote the ideals of maps factoring through the indicated
modules. The ideal on the right is zero since Hom_A(DA,Z)=0. Periodicity
therefore makes the dimension on the right equal to dim End_A(Z), forcing
the ideal on the left to be zero as well.

Faithfulness gives an injection A -> Z^r: choose finitely many elements
z_i of Z whose annihilators have zero intersection and send a to (z_i a).
Any map Z -> A, followed by this injection and a projection to Z, factors
through a projective and is therefore zero. The injection then implies
Hom_A(Z,A)=0. Since tau^{-1}Z is isomorphic to Z, the dual
projective-dimension criterion gives id Z <= 1. ∎

Suppose now that tau^{-1}F is contained in F and B is an upper canonical
label with a finite translation orbit. Let Z be the sum of the distinct
modules in that orbit. Then Z belongs to F, tau Z = Z, and
Hom_A(DA,Z)=0. If the orbit is jointly faithful, the lemma gives id B<=1.
The [existing low-homological-dimension label reduction](../../brick-semibrick-bicompact/notes/2026-09-23-130504-removing-finite-canonical-wide-subcategories.md)
excludes this in a least-rank Asai counterexample. In particular, a faithful
upper label cannot be periodic in the tau-stable branch. Dually, when
tau T is contained in T, a jointly faithful finite orbit of a lower label
forces that label to have projective dimension at most one and is excluded.

## Consequence and remaining gap

In an Asai counterexample of least rank, and least dimension within that
rank, A belongs to F and DA belongs to T by
[Claim 29](../CLAIMS.md#29-in-a-least-counterexample-all-projectives-are-torsion-free-and-all-injectives-in-t).
The [weak-separator reduction](../CLAIMS.md#10-weak-separators-give-finite-stable-walls-and-rank-reductions)
excludes any nonzero weak separator. Hence no nonempty subset of upper
canonical labels is permuted by tau^{-1}, and no nonempty subset of lower
canonical labels is permuted by tau.

In particular, the finite directed graph on upper labels with an edge
B -> tau^{-1}B whenever the translate is again an upper label is acyclic.
In the tau-stable branch of Claim 29, a succession of such translations
must leave the label set after at most |U| steps, although it remains in F.
The analogous assertion holds for lower labels and tau.

This answers the finite-permutation discriminator in the current route
map and excludes jointly faithful periodic label orbits in the tau-stable
branch. It does not prove that translations preserve the label set, or
exclude periodic orbits that are not jointly faithful and leave that set.
The nonperiodic orbit of a faithful label also remains possible. Thus the
tau-stable branch and Asai's conjecture remain open. These are route lemmas,
not new claim-catalog entries.
