Date: 2026-08-25T06:08:33+09:00
Agent: codex
Type: theory correction

# A shortest sheet band does not yet prove port-label separation

## Proposed reduction

Fix one grade excess and write

```text
B = disjoint union_i B_i  ->  S
```

for the core-wall port circles in the stable marked complex.  The established
relative criterion identifies the possible odd-primary obstruction with the
map

```text
H_1(B,Z) -> H_1(S,Z),
```

or, more weakly, with the normalized wall-sum functional on its relative
cycles.  The attractive proposed argument was the following.  Unfold a
support-minimal mod-`p` relative cycle into sheets, take a shortest dual band
between two differently labelled boundary circles, and use the boundary of
that band as a simple mixed port cycle.  The existing single-cycle reduction
and the distinct-wall switch exclusion would then forbid the band.

At ordinary oppositely paired sheet edges this is valid: the two stable gate
identities on the sides of the band give an actual alternating correction
circuit.  A connected component meeting two boundary labels therefore does
contain a topological strip between them.

For an integral matrix it is also enough to work over `Q` after clearing
denominators and over the prime field `F_p` in characteristic `p`.  Thus the
usual sheet unfolding into opposite pairs and groups of `p` same-oriented
occurrences is legitimate.  The earlier wording for an arbitrary weighted
field chain was unnecessarily broad.

## First unresolved point: a branched crossing

At a group of `p` same-oriented occurrences, the incidence node is only a
bookkeeping device.  A shortest topological strip may enter through one
prong and leave through another, but the sector between those prongs is not
an additional stable gate.  The two face germs do share the same correction
column and hence the same fixed-excess upper ray, so one expects either a
unit comparison, a proper transit branch, or a fold.  What has not been
proved is that repeated cancellation at all such nodes preserves the two
different endpoint wall labels and produces one of the already treated
simple port circuits.

This is precisely the issue tested by the Smith-`3` fixtures: an abstract
three-pronged column can connect two wall developments although no individual
sheet boundary is a mixed correction cycle.  The local three-proper-branch
lemma and the distinct-wall switch lemma exclude the smallest realizable
seeds, but they have not yet been assembled into a general no-branched-band
lemma.

Cross-corner zero paths are a second, related source check.  Their unique
critical pair supplies a forced wall cut, and wall-transport rigidity prevents
a jump before that cut.  Inserting all such cuts is plausible and finite, but
one must still show that the resulting occurrence source is cleaving without
using the invalid raw surface Euler count.

## Second unresolved point: one label is not yet a power

Even if mixed wall labels were separated, it would not follow merely by
taking “consecutive occurrences” that the Smith content of

```text
H_1(B_i,Z) -> H_1(S,Z)
```

is the winding of a genuine ray-theoretic power.  A mod-`p` relation can have
one boundary copy of `B_i` and an internal `p`-fold stable column.  The routes
between the internal occurrences may meet the same wall several times, and
an abelianized stable word can have content `p` without being a `p`-th power.
The terminal power lemma applies only after all intervening routes have been
reduced to stable paths in one common Hom flag.

Thus the sentence

```text
one wall label  =>  genuine q-th power
```

is not established.  Bautista's positive grade cocycle detects a terminal
oriented return once it has been found; it does not by itself make an
arbitrary port-circle homology vector primitive.

## Strongest valid conclusion

The following ingredients remain proved and useful.

1. An unbranched mixed component supplies a shortest ordinary band and hence
   a simple mixed port cycle.
2. Such a simple mixed cycle is impossible after the distinct-wall switch
   exclusion.
3. Three pairwise proper prongs at one transport output are impossible.
4. Once a repeated correction track has stable intervening paths in one Hom
   flag, it is a genuine power; orders at least three are excluded after the
   comparison/cleaving check.

The missing theorem is a terminal development statement: after splitting
all same-oriented branch occurrences and saturating comparisons and forced
wall cuts, either the development is an unbranched mixed band, a cleaving
representation-infinite occurrence graph, or a single-track fold.  Only in
the last case may the terminal power lemma be invoked.

Evidence status: **open** for port-label separation and for the relative
two-primary theorem.  This note records why the proposed shortest-band proof
does not yet close them.

## Canonical implications

- Do not claim that `H_1(B,Z)->H_1(S,Z)` is injective or has only
  two-primary cokernel from the present band argument.
- Use prime-field sheets, not arbitrary weighted field sheets.
- The next proof must control same-oriented branch nodes and must separately
  identify one-label Smith content with a genuine power return.
- The distinct-wall switch and three-branch exclusions are local inputs to
  that terminal development theorem, not yet its proof.
