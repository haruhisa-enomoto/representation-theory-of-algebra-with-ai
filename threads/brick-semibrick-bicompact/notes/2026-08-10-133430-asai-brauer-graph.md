# Asai's conjecture for Brauer graph algebras

Date: 2026-08-10T13:34:30+09:00
Agent: codex

## Result

Let `A` be a finite-dimensional Brauer graph algebra over an algebraically
closed field.  Then every bicompact torsion class in `mod A` is functorially
finite.

This extends the finite-state boundary mechanism for gentle algebras to the
ribbon graph order used in the Chan--Demonet classification.  The order is
infinite-dimensional and has periodic null strings, so the gentle proof does
not transfer verbatim.  The replacement is the following dichotomy:

```text
a finite-state boundary has a non-null periodic leaf,
or every leaf has eventually null tails and a finite signed-walk core.
```

Bicompactness excludes the first alternative.  In the second alternative the
finite cores form a complete admissible set of signed walks, hence a two-term
tilting complex by Adachi--Aihara--Chan.

## Torsion classes through the ribbon graph order

Let `Lambda` be the ribbon graph order of the underlying ribbon graph and let
`A=Lambda/I` be the Brauer graph algebra.  Chan--Demonet, *Classifying torsion
classes of gentle algebras*, arXiv:2009.10266v1, prove that restriction and
extension give a complete lattice isomorphism

```text
tors(fl Lambda)  <->  tors(mod A)
```

and consequently parametrize `tors(mod A)` by the same parametrized maximal
noncrossing data `(S,lambda)` as for `Lambda` (source lines 2920--2996).  Their
proof also identifies the bricks on both sides; the Brauer commutation ideal
annihilates every brick.

Let `T` be bicompact and let `(S,lambda)` be its datum.  Compactness and
cocompactness as defined by Asai imply ordinary lattice compactness and
cocompactness.  The periodic-coordinate argument from
`2026-08-10-120216-asai-domestic-gentle.md` is entirely lattice-theoretic and
therefore applies here.  For a non-null periodic string `gamma in S`, it would
make `lambda(gamma)` both finite and cofinite in
`irr k[T,T^{-1}]`, an infinite set.  Hence

```text
S^p = empty.                                      (1)
```

Compactness also gives a finite semibrick `D` with `T=T(D)`.  Under the brick
identification and the Chan--Demonet one-brick construction, the underlying
confined torsion set `C` of `T` is therefore

```text
C = Tors(R) = Filt Fac(R),                         (2)
```

for a finite family `R` of confined and periodic strings of `Lambda`.

## Finite-state dichotomy with null cycles

The regular-language construction in
`2026-08-10-132425-asai-all-gentle.md` uses only that the gentle quiver and the
family `R` are finite.  It therefore applies to the ribbon graph order despite
its infinite dimension.  Briefly, `C` is regular by (2); the walks whose
confined factors lie in `C` form a sofic system; and avoidance of all finite
positive-crossing witnesses is another regular condition.  Thus there is a
finite labelled directed graph `H_G` whose infinite paths are precisely the
oriented representatives of the strings in `G(C)=S`.

For a ribbon graph order, a null tail is a tail consisting entirely of direct
arrows or entirely of inverse arrows.  The periodic repetitions of such tails
are the null strings associated to Brauer cycles (Chan--Demonet, lines
2964--2974).

**Lemma.** If `S=G(C)` contains no non-null periodic string, every string in
`S` is eventually null at each unbounded end.

**Proof.** Follow a right-unbounded end in `H_G`.  Its path eventually remains
in one strongly connected component.  If that component contains both a
direct-arrow edge and an inverse-arrow edge, strong connectivity supplies a
closed directed walk containing both kinds of edges.  Repeating it gives a
non-null periodic path in `H_G`, hence a non-null periodic member of `S`.
Therefore the terminal component has only direct edges or only inverse edges,
and the original end is eventually null.  Apply the same argument to a
left-unbounded end.  QED.

By (1), the lemma applies to the datum of `T`.

## Finite cores and signed walks

Remove the maximal null tail at both ends of every non-null `gamma in S`.
What remains is a finite sequence of turns in the ribbon graph.  Recording the
successive half-edges and assigning signs according to whether the
corresponding projective occurs in degree zero or minus one gives a finite
signed walk `W_gamma` in the sense of Adachi--Aihara--Chan, *Classification of
two-term tilting complexes over Brauer graph algebras*, arXiv:1504.04827v4,
source lines 301--314.

There is also an algebraic way to see that this is the correct dictionary.
Chan--Demonet interpret an infinite string as a projective presentation, with
an unbounded direct or inverse path interpreted as a zero map (source lines
1354--1365).  Thus an eventually-null `gamma` gives a finite two-term short
string complex `P_gamma`.  Adachi--Aihara--Chan prove that finite signed walks
are in bijection with exactly these short string complexes (source lines
1048--1105).  This identifies `W_gamma` uniquely, including its endpoint
signs.

This finite-core operation is the usual dictionary between the two models:

- the two null tails give the virtual endpoint edges of the signed walk;
- a change between direct and inverse letters gives the alternating signature;
- a self-crossing of the completed infinite string is exactly a failure of the
  sign or self-noncrossing condition for the signed walk; and
- a crossing between two completed strings is exactly a failure of pairwise
  admissibility of their signed walks.

These statements follow directly by comparing the two local cyclic-order
diagrams: Chan--Demonet's positive crossings are at source lines 1497--1521,
while the signed-walk sign and noncrossing conditions are at
arXiv:1504.04827v4 lines 373--441.  Conversely, adjoining the unique null tails
specified by the two virtual endpoint edges reconstructs the completed
infinite string.  Equivalently, Chan--Demonet's crossing/Hom dictionary
(lines 1522--1530) and the Adachi--Aihara--Chan pretilting/admissibility theorem
identify pairwise noncrossing completions with pairwise compatible short
complexes.  Thus finite core and null completion are inverse operations
between non-null eventually-null members of `S` and admissible signed walks.

Let

```text
W = { W_gamma | gamma in S is non-null }.
```

It is pairwise admissible.  Every finite subset corresponds to a two-term
pretilting complex, so it has at most `n` members, where `n` is the number of
edges of the Brauer graph.  Hence `W` itself is finite.  Maximality of `S`
shows that `W` is complete: an additional admissible signed walk could be
completed by null tails and adjoined to `S`.

Adachi--Aihara--Chan prove that complete admissible sets of signed walks are
in bijection with basic two-term tilting complexes (source lines 1121--1153),
and construct the corresponding summands as minimal projective presentations
of short string modules (lines 1048--1105).  Let `P_W` be the two-term tilting
complex attached to `W`.

Under the finite-core dictionary, the null completion of its indecomposable
presentation strings is exactly `S`.  Confined factors of those strings are
the string factors generating `Fac H^0(P_W)`; there are no band parameters by
(1).  Therefore the Chan--Demonet datum of the AIR torsion class

```text
Fac H^0(P_W)
```

is precisely `(S,lambda)`.  Injectivity of the Chan--Demonet classification
gives

```text
T = Fac H^0(P_W).
```

The right side is functorially finite, completing the proof.

## Scope and audit point

The algebraically closed hypothesis is retained because it is part of the
standing conventions of the Adachi--Aihara--Chan classification (source lines
217--235).  The finite-state and torsion-lattice portions are valid over an
arbitrary field.  Removing the field hypothesis only requires checking the
signed-walk/two-term-tilting dictionary over a general field; it is not claimed
here.

The load-bearing comparison is the finite-core dictionary.  It uses local
cyclic-order definitions in both primary sources, rather than identifying the
two classifications merely from their abstracts.

## Canonical implications

- Asai's bicompact-torsion conjecture holds for finite-dimensional Brauer graph
  algebras over algebraically closed fields.
- Together with the gentle theorem, the finite-state method now covers both
  finite-dimensional gentle algebras and symmetric special-biserial algebras
  presented as Brauer graph algebras.
- Beyond these classes, the reusable criterion is a finite-state torsion
  boundary whose non-periodic paths admit finite two-term-silting cores.
