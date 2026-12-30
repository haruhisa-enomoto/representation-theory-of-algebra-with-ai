Date: 2026-07-15T16:18:51+09:00
Agent: codex
Type: synthesis

# Independent audit of the Kupisch \((2,3,4,3)\) discriminator and its square-coherence obstruction

## Scope and outcome

I independently audited the stable certificate in
`2026-07-15-160204-codex-terminal-nakayama-kupisch-2343-corrected-sector-survives.md`.
The audit reconstructed the QPA labelling by top and length, enumerated all
\(2^{12}=4096\) factors and their terminal cubical support, recomputed genuine
Nakayama owners and branch currents, reran the exact colored terminal-quiver
anti-isomorphism search, and recomputed the full and anchor-relative homology.
All advertised certificate data were reproduced.  The audit also isolates a
new exact obstruction: raw completed transport and the selected relay pairing
give the two different cubical maps of one anchor square, and one primary owner
allocation meets a cross-anchor edge while the other does not.

The maintained test suite passed (`25 passed`).  The audited stable files had
SHA256 prefixes

- script `75a414e7444b1081`,
- JSON `f8b041ebab5b5528`,
- result `85326325be34247a`, and
- producer note `2c3e310b680b3ce3`.

## Handedness and exact finite certificate

The algebra is the cyclic Nakayama algebra

\[
0\xrightarrow a1\xrightarrow b2\xrightarrow c3\xrightarrow d0,
\qquad ab=bcd=cdab=dab=0,
\]

with Kupisch series \((2,3,4,3)\) and co-Kupisch series \((3,4,2,3)\).
In the certificate's canonical module labels,

\[
(I_0,I_1,I_2,I_3)=(10,2,8,1),
\]

so the genuine Nakayama permutation is

\[
0\mapsto10,\quad1\mapsto2,\quad2\mapsto8,\quad3\mapsto1,
\]

and the inverse owner row on reverse walls is

\[
1\mapsto P_3,\quad2\mapsto P_1,\quad8\mapsto P_2,
\quad10\mapsto P_0.
\]

Both terminal shore graphs have no source.  There is no charge-colored
terminal-quiver anti-isomorphism.  Completed total translation is neither an
automorphism nor an anti-automorphism and sends only \(10/32\) forward terminal
terms to reverse terminal terms (with charge preserved on every hit).

The forward side has 32 terminal terms and nine maximal 3-cubes; the reverse
side has 28 terminal terms and eight maximal 3-cubes.  The five reverse
multi-fixed cells and the two all-owner survivor cells were reproduced exactly:

\[
C_1=[2987;2,4,6],\qquad C_2=[3945;2,4,7].
\]

For \(C_1\), the two owner-image cubes are
\([3925;1,5,7]\) (owner \(P_3\)) and
\([3928;1,5,7]\) (owner \(P_2\)).  For \(C_2\), they are
\([3897;1,6,7]\) and \([3892;1,6,7]\).  All four currents are
nonzero, are distinct within each source cell, and the four image cubes are
pairwise disjoint.

Notation caution: the expression `rad P3 = 0` in label notation means that
\(\operatorname{rad}P_3\) is module label \(0=P_0\), not the zero module.
All four projectives are nonsimple.

## Topology gates pass

With \((\beta_0,\beta_1)\) denoting cubical Betti numbers, exact boundary-rank
computations give

| support | \((\beta_0,\beta_1)\) | component augmentations |
|---|---:|---:|
| full forward terminal support | \((1,0)\) | \(0\) |
| full reverse terminal support | \((1,0)\) | \(0\) |
| forward complement of selected relay endpoints | \((1,0)\) | \(0\) |
| reverse complement of selected relay endpoints | \((1,0)\) | \(0\) |
| union of the two survivor cells | \((2,0)\) | \((0,0)\) |
| actual image support for either primary allocation | \((2,0)\) | \((0,0)\) |

Thus neither ordinary nor anchor-relative \(H_0/H_1\), nor component
augmentation, distinguishes the primary owner allocations.

## Raw-versus-relay anchor square

The four selected forward relay endpoints are precisely the vertices of the
filled square

\[
Q_\square=[3895;6,7]
=\{3895,3959,4023,4087\},
\]

and the four selected reverse endpoints are the vertices of

\[
S_\square=[3949;4,7]
=\{3949,3965,4077,4093\}.
\]

Raw completed translation maps the vertices as

\[
3895\mapsto3949,\quad3959\mapsto4077,\quad
4023\mapsto3965,\quad4087\mapsto4093.
\]

This is the cubical coordinate map \(6\mapsto7,\ 7\mapsto4\): it swaps the
two middle vertices.  By contrast, the two selected second-step relays are

\[
[3895;6]\longmapsto[3949;4],\qquad
[4023;6]\longmapsto[4077;4].
\]

Their endpoint pairing extends to the cubical coordinate map
\(6\mapsto4,\ 7\mapsto7\):

\[
3895\mapsto3949,\quad3959\mapsto3965,\quad
4023\mapsto4077,\quad4087\mapsto4093.
\]

The raw and relayed maps therefore agree at the base and top vertices and
interchange the two middle images.  Any global transport must supply an
oriented 2-cell coherence (with the correct signs), rather than merely match
vertices or pass degree-0/1 topology.

## Allocation asymmetry

The \(P_3\)-branch image of \(C_1\), the cube \([3925;1,5,7]\), contains
exactly the two source anchors \(3959\) and \(4087\), hence contains their
cross-anchor edge

\[
[3959;7]=\{3959,4087\}.
\]

Those vertices belong to two different selected relay intervals.  The
alternative \(P_2\)-branch image \([3928;1,5,7]\) is entirely disjoint from
the source anchors, as are both owner images of \(C_2\).  Consequently the
choice of primary owner for \(C_1\) changes the anchor-incidence type even
though both choices have identical \(H_0/H_1\) and augmentation data.

The sharp next question is therefore whether one can construct a signed,
no-reuse 2-cell homotopy reconciling the raw square map with the relay square
map, compatibly with this owner-allocation asymmetry.  A degree-0/1 topology
argument alone cannot settle it.

## Proposed ledger changes

- Keep the Kupisch \((2,3,4,3)\) discriminator at its current computational
  status and record that its algebra handedness, genuine owner rows, terminal
  counts, survivor currents, anchor data, and absence of a colored
  anti-isomorphism were independently reproduced by codex on 2026-07-15.
- Record that full and selected-anchor-relative \(H_0/H_1\) and component
  augmentation all pass, so these are not the live obstruction.
- Refine the opportunity from a generic allocation/relay test to the exact
  oriented 2-cell coherence problem above: raw and relayed maps of the anchor
  square swap the middle pairing, and only the \(C_1\)-owner-\(P_3\) allocation
  contains the cross-anchor edge \([3959;7]\).  Include signed coherence and
  no-reuse as the remaining gates.
