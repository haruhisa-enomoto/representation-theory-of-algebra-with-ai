# Gorsky--Williams JHP conjecture: an extension criterion and two broad cases

Date: 2026-08-17T10:23:49+09:00
Agent: Codex (GPT-5)

## Status and source

Status: proved/agent for the theorems stated below; the full paper conjecture
remains open.

Gorsky and Williams conjecture that, for an Artin algebra whose every
functorially finite torsion class has the Jordan--Hölder property (JHP), two
maximal green sequences with the same brick set are square-equivalent.  The
formal statement is in arXiv:2301.08681v3, source
`2023-04-25.tex`, lines 1144--1148.  The present note proves the conjectured
implication for every finite-dimensional split basic algebra with loopless
Gabriel quiver and for every radical-square-zero finite-dimensional split
basic algebra.  It also isolates a sufficient extension-theoretic condition
which does not require the JHP hypothesis.

All modules below are finite-dimensional right modules.  To keep the module
diagrams readable, use the representation convention in which an arrow
`i -> j` gives a length-two module with top `S_i` and radical `S_j`.
Changing left/right conventions reverses every arrow and does not affect the
arguments, because both incoming and outgoing forks are treated.

## 1. The uniserial-extension criterion

Say that an algebra `A` has property `(UE)` if the following holds:

> Whenever `L,N` are bricks with
> `Hom_A(L,N)=Hom_A(N,L)=0`, the middle term of every non-split exact
> sequence `0 -> L -> M -> N -> 0` is uniserial.

Gorsky--Williams prove that such a middle term is automatically a brick
(source lines 830--855).

### Lemma 1 (uniserial insertion)

Let

```text
B_1, ..., B_i, ..., B_k, ..., B_r
```

be a maximal backwards Hom-orthogonal sequence of bricks.  Suppose

```text
0 -> B_i -> M -> B_k -> 0
```

is non-split and `M` is a uniserial brick.  Then `M` occurs as one of the
bricks strictly between `B_i` and `B_k`.

#### Proof

This sharpens the Nakayama insertion argument at source lines 1916--1929: the
only module which needs to be uniserial is `M`.

Try to insert `M` somewhere between `B_i` and `B_k`.  Maximal backwards
Hom-orthogonality gives the usual two possible obstructions: a brick `L`
which would lie after `M` and admits a nonzero map `l:L -> M`, or a brick `N`
which would lie before `M` and admits a nonzero map `n:M -> N`.  An obstruction
outside the interval from `B_i` to `B_k` would, by composing with the injection
or projection in the displayed exact sequence, contradict the original
backwards Hom-orthogonality.  Thus all obstructions lie inside that interval.

If every `L`-obstruction occurs before every `N`-obstruction, there is a cut at
which `M` can be inserted.  Otherwise choose an `N` occurring before an `L`.
The submodules `im(l)` and `B_i` of the uniserial module `M` are comparable.
The inclusion `im(l) <= B_i` would give a forbidden nonzero map `L -> B_i`, so
`B_i < im(l)`.  Similarly, comparability of `ker(n)` and `B_i` shows
`ker(n) < B_i`; the reverse inclusion would make `n` induce a forbidden
nonzero map `B_k -> N`.  Hence `im(l)` is not contained in `ker(n)`, so
`n l` is nonzero.  This contradicts backwards Hom-orthogonality because `N`
occurs before `L`.

There is therefore a valid insertion point.  Maximality of the original brick
sequence forces the inserted brick to be one of its existing terms, strictly
between `B_i` and `B_k`.  QED.

### Theorem 2 (property `(UE)` makes brick sets complete invariants)

If `A` has property `(UE)`, then two maximal green sequences of `A` have the
same brick set if and only if they are square-equivalent.

#### Proof

Only the forward implication needs proof.  Follow the induction used by
Gorsky--Williams for Nakayama algebras (source lines 1937--1948).  Given two
different maximal backwards Hom-orthogonal sequences with the same brick set,
choose an adjacent pair `B,B'` in the first sequence whose order is reversed
in the second; such a pair exists by source lines 884--891.  Both Hom spaces
between the pair vanish.

If `Ext_A^1(B,B')` is nonzero, choose a non-split extension

```text
0 -> B' -> M -> B -> 0.
```

Its middle term is a brick by source lines 830--855 and is uniserial by `(UE)`.
In the second sequence, where `B'` precedes `B`, Lemma 1 forces `M` to occur
between them.  The nonzero injection `B' -> M` and projection `M -> B` force
the same order `B' < M < B` in every backwards Hom-orthogonal sequence which
contains all three.  This is incompatible with the reversed order `B < B'`
in the first sequence.  Since the two sequences have the same brick set, this
is a contradiction.

Thus `Ext_A^1(B,B')=0`.  The brick square criterion at source lines 870--881
allows the adjacent pair to be swapped across a square.  Each swap reduces the
number of inverted pairs, so finitely many swaps transform one sequence into
the other.  QED.

## 2. A fork obstruction forced by the JHP premise

Let `A=kQ/I` be finite-dimensional and split basic, with `I` admissible.
Assume that every functorially finite torsion class in `mod A` satisfies JHP.

### Proposition 3 (no nonloop forks)

After loops are discarded, every vertex of `Q` has at most one outgoing arrow
and at most one incoming arrow, counting arrow multiplicity.

#### Two outgoing arrows

Suppose `a_1:i -> j_1` and `a_2:i -> j_2` are distinct nonloop arrows; the
targets may coincide.  Put `T=Fac(P_i)`.  Since `P_i` is projective and hence
tau-rigid, `T` is a functorially finite torsion class; this is the standard
tau-rigid `Fac` theorem recorded in Adachi--Iyama--Reiten,
arXiv:1210.1036v4, source `TAUTILTING5.tex`, line 461.

Let `S=S_i`.  Let `X_h` be the radical-square-zero quotient of `P_i` supported
on `a_h`.  Let `X_12` retain both arrow images and have one-dimensional top at
`i`.  If the arrows are parallel, the radical of `X_12` is two-dimensional;
otherwise it is `S_{j_1} direct-sum S_{j_2}`.

The four modules

```text
S, X_1, X_2, X_12
```

are relative simples of `T`.  Indeed, every nonzero proper submodule of an
`X` module has top supported away from `i`, hence is not generated by `P_i`.
Conversely, any submodule containing the one-dimensional top must contain all
retained arrow images and is the whole module.

Now set `E=X_1 direct-sum X_2`.  It has the split composition series with
relative-simple factors `X_1,X_2`.  It also contains a diagonal copy of
`X_12`: use the diagonal line in the two-dimensional top of `E`, together
with both arrow images.  The quotient is `S`.  Thus `E` has two composition
series in the exact category `T`, with distinct factor multisets

```text
{X_1,X_2}  and  {X_12,S}.
```

This contradicts JHP.

#### Two incoming arrows

Suppose `a_1:i_1 -> j` and `a_2:i_2 -> j` have distinct sources.  Put
`T=Fac(P_{i_1} direct-sum P_{i_2})`, again a functorially finite torsion
class.  Let `X_h` be the radical-square-zero length-two module on `a_h`, and
let `X_12` have top `S_{i_1} direct-sum S_{i_2}` and one radical copy of
`S_j`, onto which both arrows map.

The four modules `X_1,X_2,S_{i_1},S_{i_2}` are relative simples of `T`: the
only nonzero proper submodule of `X_h` is `S_j`, and `S_j` is not generated by
the selected projectives.  But `X_12` has two composition series

```text
0 -> X_1 -> X_12 -> S_{i_2} -> 0,
0 -> X_2 -> X_12 -> S_{i_1} -> 0.
```

Their factor multisets differ, contradicting JHP.  Parallel incoming arrows
are already covered by the outgoing argument at their common source.  This
proves the proposition.  Notice that extra loops, arrows, relations, and
higher paths do not affect either construction: all displayed modules factor
through the radical-square-zero arrow layer.

## 3. The loopless case

### Theorem 4

The Gorsky--Williams JHP conjecture holds for every finite-dimensional split
basic algebra whose Gabriel quiver is loopless.

#### Proof

Assume the JHP premise.  Proposition 3 says that every connected component of
the Gabriel quiver is an oriented path or oriented cycle, with no multiple
arrows.  An admissible quotient of such a path algebra is a Nakayama algebra:
its indecomposable projective and injective modules are uniserial.  Gorsky and
Williams prove that brick sets determine square-equivalence for Nakayama
algebras at source lines 1937--1948.  QED.

## 4. The radical-square-zero case, with loops allowed

### Theorem 5

The Gorsky--Williams JHP conjecture holds for every radical-square-zero
finite-dimensional split basic algebra.

#### Proof

Write `A=kQ/J^2` and assume the JHP premise.  Let `Abar` be the quotient which
deletes every loop.  By Proposition 3, `Abar` is a Nakayama algebra.

Every brick of `A` is annihilated by every loop.  To see this, fix a loop `x`
at `i` and an `A`-module `M`.  Define an endomorphism `f_x` whose component at
`i` is the action of `x` and whose components at all other vertices are zero.
For an arrow entering or leaving `i`, the module-homomorphism square commutes
because the relevant length-two path is zero; it is tautological for all other
arrows.  Moreover `f_x^2=0`.  A division endomorphism ring has no nonzero
nilpotent, so `f_x=0` when `M` is a brick.

Conversely, a brick over `Abar` remains a brick over `A`.  Hence `A` and
`Abar` have the same bricks and the same Hom spaces between them.  They
therefore have exactly the same maximal backwards Hom-orthogonal brick
sequences (the correspondence with maximal green sequences is recorded at
source lines 477--481).  They also have the same square-deformation edges:
by the square/brick lemma at source lines 803--825, such an edge is exactly an
adjacent swap which again gives a maximal backwards Hom-orthogonal sequence.

The square-deformation graphs for `A` and `Abar` are thus identical.  The
Nakayama theorem for `Abar` proves the result for `A`.  QED.

## Open boundary

The paper's full Artin-algebra conjecture is not resolved here.  Proposition 3
reduces the split-basic field-algebra case to algebras whose loop-deleted
Gabriel quivers are directed paths and cycles.  The radical-square-zero case
then collapses to a Nakayama quotient because every brick kills every loop.
For larger Loewy length, a brick can carry nonzero loop action, so that quotient
argument no longer applies.

Theorem 2 gives a precise sufficient bridge: it would be enough to derive
property `(UE)` from the global JHP hypothesis.  Current arguments do not do
so.  Equivalently for this route, the remaining danger is a non-uniserial brick
which is a non-split extension of two Hom-orthogonal bricks inside a
loop-decorated directed path or cycle.  A proof must turn such an extension
into a JHP-failing functorially finite torsion class; a counterexample search
should concentrate on exactly this loop-active boundary.

## Canonical implications

- The Gorsky--Williams JHP conjecture is proved/agent for loopless
  finite-dimensional split basic algebras and for all radical-square-zero
  finite-dimensional split basic algebras.
- Same-brick square-equivalence holds, without any JHP assumption, for every
  algebra satisfying property `(UE)`.
- Any split-basic field-algebra counterexample satisfying the conjecture's JHP
  premise must have a loop, Loewy length at least three, and a loop-deleted
  Gabriel quiver which is a directed path or cycle.
