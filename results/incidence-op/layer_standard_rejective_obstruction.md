# Layer-standard/rejective obstruction in type A3

Date: 2026-07-12

## Command and conventions

```text
gap -q experiments/incidence-op/layer_standard_rejective_obstruction.g
```

The run uses QPA over `GF(2)`, right modules, and 1-based word positions.
For a subset `C` of layer positions, the coordinate ideal is `E e_C E`, where
`E=End(direct-sum_i L_i)`.  The PDS test is the suffix left-ascent test used in
the incidence campaign.  The paired certificate is
`data/incidence-op/layer_standard_rejective_obstruction.json`.

## Two-sector AIRT word

For `H=k(1->2->3)` and `T=P1 direct-sum P3 direct-sum S1`, the tilted algebra
`B=End_H(T)` is, up to opposite, the three-vertex zero-relation line.  In the
right-module convention the two finite sectors give

```text
a=2321,  b=2,  Omega=23212.
```

The five preprojective layers have Hom matrix

```text
1 1 0 0 1
0 1 1 1 0
0 0 1 1 0
0 0 0 1 1
0 0 0 0 1
```

so their endomorphism algebra has dimension `11`.  The ordinary Auslander
algebra of `B` has dimension `10`.  Hence the additive layer category is not
`ind(mod B)`, even after taking opposites.

## Arbitrary-word rejectivity

For `123212=w0(A3)`, the layer algebra is the 14-dimensional monomial algebra
with arrows

```text
1->2, 2->3, 2->6, 3->4, 4->5, 5->6
```

and zero relations on the paths `1->2->6`, `2->3->4`, and `4->5->6`.
Path-basis projectivity gives:

```text
right:  2=>1, 3=>2, 5=>4, profile [1,3,5,6,5,3,1], total 24;
left:   2=>6, 3=>4, 5=>6, profile [1,3,6,8,7,4,1], total 30.
```

There are 24 positive/PDS diagrams, with profile
`[1,3,5,6,5,3,1]`.  Thus the left family already has the wrong cardinality.
The right profile agrees only numerically: the right family is
intersection-closed, while the PDS family is not (`{2,5}` and `{3,4,5}` are
positive but their intersection `{5}` is not).  Consequently no permutation
of the layer coordinates identifies the two families.

The script recomputes the layers from preprojective ideals, their Hom spaces,
both coordinate-projectivity families, and the PDS family, then exits only
after all exact assertions pass.
