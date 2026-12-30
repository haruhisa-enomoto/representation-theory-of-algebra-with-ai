Date: 2026-08-07T16:59:23+09:00
Agent: codex

# Rank-two Green-hyperwalk mouth modules cannot be depth-three rigid

## Statement

Let `A` be the symmetric special multiserial algebra of a connected Brauer
configuration with exactly two polygons.  If `M` is one of Duffield's
distinguished modules associated with a periodic Green hyperwalk, then

```text
Ext_A^i(M,M) != 0
```

for at least one `i` in `{1,2,3}`.  Thus this explicit tube-mouth mechanism
cannot solve the rank-two depth-three rigidity target.

## Hyperwalk bound

Polygons of a Brauer configuration correspond to simple modules of its
algebra (Duffield, arXiv:2005.10139v2, source lines 246--281).  The Green
hyperwalk classification at source lines 548--641 has two consequences.

- A nonterminating walk that meets a 4-gon forces the whole configuration to
  consist of that 4-gon and four attached truncated edges.  It therefore has
  five polygons.
- A nonterminating walk that meets a 3-gon forces that 3-gon and two attached
  truncated edges to occur.  It therefore has at least three polygons.

Consequently, in a two-polygon configuration every step of a periodic Green
hyperwalk lies in a 2-gon.  Such a step is necessarily a singleton of type
`G1` (source lines 338--346 and 426--430).  There are at most four germs in
the two 2-gons, so the deterministic periodic walk has period `p <= 4`.

Duffield's bijection `omega` between Green-hyperwalk steps and the
distinguished modules, together with the projective-resolution theorem
(source lines 666--728), gives

```text
Omega^p(M) = M
```

with the same minimal period `p <= 4`.

## Self-Ext obstruction

If `p <= 3`, the stable identity of `M` gives

```text
Ext_A^p(M,M) = stableHom_A(Omega^p M,M) != 0,
```

because `M` is a nonprojective mouth module.

It remains to consider `p=4`.  The algebra `A` is symmetric, so its stable
module category has Serre functor `Omega`.  Stable Serre duality gives

```text
D stableHom_A(Omega^3 M,M)
    = stableHom_A(M,Omega^4 M)
    = stableEnd_A(M),
```

which is nonzero.  Hence `Ext_A^3(M,M) != 0` also in this case.

The argument is independent of the field and of the vertex multiplicities.
It concerns the explicit modules arising from periodic Green hyperwalks; it
does not exclude other modules over two-polygon Brauer-configuration
algebras.

## Canonical implications

- Do not enlarge the earlier small Brauer-configuration census merely to
  enumerate Green-hyperwalk mouth modules: all such modules are obstructed
  uniformly at rank two.
- Brauer-configuration algebras remain possible only through modules outside
  this distinguished periodic-mouth family.
