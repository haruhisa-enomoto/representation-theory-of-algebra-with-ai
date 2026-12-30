# No-gap conjecture: wild-hereditary obstruction checkpoint

Date: 2026-08-13T08:44:05+09:00
Agent: Codex (GPT-5)

## Exact target and current status

Brüstle--Dupont--Pérotin conjecture that, for an ordinary cluster quiver `Q`,
the set of lengths of maximal green sequences is an integer interval
(*On Maximal Green Sequences*, arXiv:1205.2050v2, TeX lines 814--832).  In the
hereditary formulation the owner allocated here, `Q` is a finite acyclic
ordinary quiver over an algebraically closed field.

This campaign checkpoint does **not** resolve the conjecture.  The Dynkin and
tame hereditary cases are known, while the unresolved scope begins with wild
acyclic quivers.  Exact-phrase, citation, and recent-source searches current to
the date above found no proof or counterexample at that scope.  Hermes--Igusa,
arXiv:1601.04054v1, prove the stronger polygonal-connectivity statement for
tame hereditary algebras (TeX lines 549--559).  Gorsky--Williams,
arXiv:2301.08681v3, still describe no-gap for acyclic quivers as a consequence
of their stronger comparison conjecture (TeX lines 1357--1360); the repository
has refuted that stronger conjecture for a nonhereditary algebra, but not in the
present hereditary scope.

## Why the tame proof does not formally extend

Hermes--Igusa use three linked assertions:

1. every maximal green sequence passes through a transitional cluster;
2. a transitional cluster has only finitely many comparable clusters, so all
   maximal green sequences through it are polygonally equivalent; and
3. the graph of transitional clusters is connected.

The construction is organized by the unique tame null root `eta`: transitional
cluster cones cross the hyperplane `H(eta)`, and the finite strip between two
translated semi-invariant regions supplies the finiteness and connectivity
needed in the proof (arXiv:1601.04054v1, TeX lines 333--415 and 536--555).

For a wild hereditary algebra there is no single null root defining such a
separating hyperplane and finite strip.  Moreover, Brüstle--Dupont--Pérotin
explicitly note that wild hereditary algebras have regular tilting modules, so
the exclusion used in their affine and three-vertex arguments fails
(arXiv:1205.2050v2, TeX lines 1329--1337).  Thus “repeat the tame proof with a
wild imaginary root” is not a proof route: one first needs a replacement finite
transversal met by every maximal green sequence, together with connectivity of
that transversal.

## Exact finite-reduction result

Igusa--Zhou, arXiv:1902.07375v1, prove that maximal green sequences of an
acyclic quiver with multiple edges are precisely a constrained subset of the
maximal green sequences of the quiver obtained by deleting every multiple
edge; multiplicities at least two do not matter beyond their positions and
orientations (TeX lines 77--103 and 299--327).

This gives a complete finite computation whenever the multiple-edge-free
reduction is of Dynkin type, possibly disconnected.  The exact
simultaneous-mutation census in
[`no-gap-wild-hereditary-screen.md`](../../../results/paper-conjecture-resolutions/no-gap-wild-hereditary-screen.md)
checked every topologically labeled connected pattern of ranks three through
five, with multiplicities normalized to `0,1,2`.  All `36,561` wild patterns
had interval length spectra:

```text
rank 3:     16 spectra, no gaps
rank 4:    507 spectra, no gaps
rank 5: 36,038 spectra, no gaps
```

Consequently, the no-gap conjecture holds for every acyclic quiver of rank at
most five whose multiple-edge-free reduction is of Dynkin type.  This is an
exact closed family, not a bounded absence result.  One-double-edge extensions of
standard `A6`, `D6`, and `E6` orientations also had no gaps in all ten possible
placements for each orientation; that rank-six check is diagnostic only.

## Direct wild screens and the counterexample obstruction

The same program exhaustively enumerated terminal green words only through a
fixed length for the genuinely wild reductions:

```text
all 19 simple wild rank-four topological orientations: no gap through 30;
all 591 simple wild rank-five topological orientations: no gap through 12;
all 605 connected wild rank-four patterns with multiplicities 0,1,2:
    no gap through 15.
```

For the 19 simple wild rank-four quivers, every terminal word found through
length 30 has length at most 10, but random green walks readily produce
nonterminal prefixes of length 200.  For the transitive `K4` orientation, a
deterministic backward basin of depth 12 from all nine terminal seeds has
28,252 states; none of 20,000 seeded random walks of length at most 300
re-entered that basin after step 30.

This isolates the exact counterexample-search obstruction.  A bounded search
can prove that a particular intermediate length is absent, but a counterexample
also needs a later terminal word.  Long wild green prefixes are easy to make;
steering one back to an all-red seed is the hard part.  Conversely, the absence
of such a return in a bounded or random search cannot certify that no late
maximal green sequence exists.

## Handoff boundary

The two credible continuations are now precise.

- **Proof route:** construct, for every wild hereditary quiver, a finite
  connected transversal of the oriented exchange graph which every maximal
  green sequence meets.  This would replace the tame `H(eta)` strip and make
  the Hermes--Igusa polygon argument available.  No candidate with the needed
  finiteness is presently established.
- **Counterexample route:** for one of the simple wild rank-four quivers,
  prove nonexistence at one of the already exhausted lengths `11,...,30` and
  exhibit a later terminal word.  The computation already supplies the first
  half; the missing object is a point-of-return construction from the long
  green region to an all-red seed.

Repeating shallow breadth-first or unguided random searches has diminishing
expected value.  A future continuation should begin with a structural
point-of-no-return/point-of-return invariant, not by rerunning these ranges.

## Canonical implications

- Add the exact rank-at-most-five Dynkin-reduction family to the claim catalog
  as a reusable verified boundary.
- Keep the full wild-hereditary no-gap conjecture open.
- Treat the lack of a finite wild transversal and the late-terminal return
  problem as the present proof and counterexample obstructions, respectively.
