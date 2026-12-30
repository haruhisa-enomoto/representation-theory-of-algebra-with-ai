# Mesh-port collision census and the sibling-escape mechanism

Date: 2026-08-31T20:56:00+09:00

Agent: Claude (Fable 5)

## Scope and status

In Claim 80's escape forest, say two ports of a three-middle mesh
*collide* when their strips lie on one directed path, so the mesh demand
loses one unit of leaf-routing degree.  This note records an exact
collision census over the full evidence base, identifies the only
observed mechanism, and proves one distinct-strip lemma.  The lemma is
`proved/agent`; the census is `verified-computationally` in its stated
scope only.

## 1. Distinct-strip lemma

**Lemma.** Two distinct lower monic ports of one three-middle mesh whose
cokernel charges are isomorphic lie in different ordinary strips.
Dually, two distinct upper epic ports with isomorphic kernel charges lie
in different strips.

*Proof.* Both occurrences lie in the same total factor order.  Any chain
of consecutive covers joining them passes through the cover directly
above the nearer one.  The nearer occurrence's source is the mesh end
`X` with `alpha(X) = 3`, so by Claim 73 that cover is not a two-middle
smoothing; hence the chain crosses a strip boundary.  The dual statement
uses the dual of Claim 73 at the mesh starting at `tau X`.  ∎

The lemma does not extend to mixed-level pairs (an upper and a lower
port sharing a charge) or to lower epic / upper monic siblings, whose
adjacent covers can be ordinary smoothings at two-middle meshes.

## 2. Exact census

The `--collision-probe` records, for every three-middle mesh, the
partition of its six port strips among forest paths.  Scope: all four
families of the established 748-state corpus (five- and six-point
incidence, realizable relation corpus, `s5` layer, Dynkin `D4`--`D8` and
`E6`--`E8` all orientations) plus the 328-state seven-point stratum, run
in family chunks with identical conventions (`qpa` Python binding 0.1.0,
`GF(2)`, right modules, left-to-right path composition, uncapped
knitting).

```text
three-middle meshes checked               6,234
meshes with a port collision                  2
meshes with one nonleaf port                272
meshes with two nonleaf ports                 4
```

SCOPE CORRECTION (2026-09-01): the 6,234 figure covers the incidence,
relation, `s5`, and seven-point families only; the Dynkin chunks
contain a further 3,744 three-middle meshes that this count missed.
The Dynkin collision runs report zero collision witnesses and zero
nonleaf ports, so the conclusions stand over the full 9,978-mesh
population; see
[`2026-09-01-002454-negative-surplus-leak-anatomy.md`](2026-09-01-002454-negative-surplus-leak-anatomy.md).

The only two collisions are in the `s5` layer
(`s5_S5_11.12.32_rad3_terminal_0` mesh 10,
`s5_S5_11.21.23_rad3_terminal_0` mesh 28).  Both have the same
signature: a lower monic port and an upper epic port of a mixed mesh on
one leaf path at strip distance one.  The mechanism is the
*sibling-escape* configuration: two same-polarity ports of the mesh
share a charge, the intra-mesh nonlocal cover between them is registered
at the mesh itself, and its escape hop (Claim 74) lands on a third port,
bundling the far sibling and the escape port onto one path.  Same-charge
siblings themselves are in different strips, consistent with the lemma.

## 3. Reading for the joint cut

- Port collisions are not the mechanism limiting mesh degrees: in this
  scope the six ports of a three-middle mesh land on six distinct paths
  except twice, and every other degree loss is leakage to a nonleaf
  boundary sink (a simple-charge order whose near extremum is not a
  one-mesh anchor).
- At monochromatic meshes, Claim 72 excludes same-charge siblings on
  the critical side, so the sibling-escape mechanism cannot occur
  there; no monochromatic mesh collides in the census.
- A future counting proof of the joint cut can therefore treat
  collisions as a rare, structurally recognized correction confined to
  mixed meshes with sibling charges, and must control the boundary-leak
  count instead.

## Canonical implications

- Add the distinct-strip lemma and the census as evidence that mesh
  degree loss is leak-driven, not collision-driven.
- The open quantitative question shifts to bounding nonleaf leakage:
  which simple boundary charges absorb port cascades, and why at most
  two ports of a mesh leak in the observed scope.
