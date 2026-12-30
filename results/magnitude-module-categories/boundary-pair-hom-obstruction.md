# Boundary-pair Hom obstruction

Status: `verified-computationally`

Consider the incidence algebra over `GF(2)` of the six-point poset with
Hasse arrows

```text
0->1, 0->2, 0->5, 1->4, 2->4, 3->4.
```

Exact uncapped QPA knitting gives its terminal Auslander--Reiten state and
checks that the resulting AR quiver is directed.  Two of its finite
arrow-translation orbits have normalized
injective-end and projective-end labels in the opposite orders

```text
((0,0,0,1,0,0), (1,1,1,0,1,0)),
((1,1,1,0,1,0), (0,0,0,1,0,0)).
```

For each ordered pair, the ordinary Hom spaces vanish in both directions;
therefore the stable Hom spaces vanish as well.  The supports of the two
modules are disjoint, which explains the zero calculation.  Consequently a
finite arrow-orbit boundary pairing need not carry a morphism, much less a
uniformly oriented stable morphism.  This is not a counterexample to the
magnitude conjecture; it refutes only the proposed orientation of boundary
hooks.

For the corresponding incidence order over an algebraically closed field,
Kasjan--Kosakowska's integral-specialization theorem preserves the
dimension-labelled AR quiver and irreducible maps.  The two modules retain
the displayed disjoint supports, so the same zero-Hom obstruction holds
there.  Thus the obstruction is not a finite-field artifact.

There is a stronger hereditary obstruction over every field.  For the
Dynkin `D5` quiver

```text
0->1->4<-2,
       ^
       |
       3
```

two finite arrow orbits pair the simples `S_2` and `S_3` in opposite orders.
The verifier checks zero Hom and zero `Ext^1` in both directions.  Since this
algebra is hereditary, all higher Ext groups also vanish.  Thus a boundary
pair can be completely derived-orthogonal; replacing the finite orbit by an
unoriented extension edge is not valid either.

Verifier:

```text
uv run python \
  experiments/magnitude-module-categories/verify_boundary_pair_hom_obstruction.py \
  --output data/magnitude-module-categories/boundary-pair-hom-obstruction.json
```

Conventions: `qpa` Python binding 0.1.0 (source-faithful Rust port), right
modules, `GF(2)`, left-to-right path composition, and uncapped AR knitting.
The output is deterministic.  Its machine-readable local path is
`data/magnitude-module-categories/boundary-pair-hom-obstruction.json`.
