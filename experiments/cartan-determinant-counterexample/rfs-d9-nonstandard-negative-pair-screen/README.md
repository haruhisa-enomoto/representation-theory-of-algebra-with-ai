# Nonstandard RFS `D9` negative-pair screen

This verifier constructs Asashiba's characteristic-two nonstandard
representation-finite selfinjective algebra of type `(D9,1/3,1)`, traverses
its complete stable Auslander--Reiten component, and identifies it with
`Z D9/<tau^5>`.

It computes every complementary stable-mesh minor selected by one or two
stable vertices.  For all eighty pairs with determinant `-1`, it constructs
the corresponding rank-five algebra

```text
End_A(A direct_sum X direct_sum Y)^op
```

and certifies infinite global dimension by an exact direct-summand recurrence
in a simple relative resolution.

For every one of the eighty pairs, it also constructs the endomorphism algebra
itself.  An indecomposable injective has a nonzero syzygy which recurs as a
direct summand, proving that the algebra has infinite one-sided self-injective
dimension and is not Iwanaga--Gorenstein.  Thus the negative pair algebras
cannot be recycled as inputs to the CM-Auslander compiler.

Finally, it classifies every nontrivial `n`-precluster tilting generator in
this host for `n>=2`.  The stable syzygy has order ten.  Only `n=4` occurs,
with five mutually incompatible singleton choices in one translation orbit.
Using Iyama--Solberg's duality between the corresponding `Z(C)` category and
the Cohen--Macaulay category of the minimal Auslander--Gorenstein endomorphism
ring, the verifier computes all five CM-Auslander Cartan determinants as
`+1`.

It also enumerates connected principal mesh blocks through the first negative
size.  The first negative omitted blocks have size eight.  For all eight
symmetry orbits among the 45 such blocks, the verifier computes the exact
eight-object ideal-quotient Hom matrix and recovers the relative transition
matrix from `I+F=M[J,J]D`; every transition is nonnilpotent.

Run:

```text
UV_CACHE_DIR=/tmp/cartan-uv-cache uv run python \
  experiments/cartan-determinant-counterexample/rfs-d9-nonstandard-negative-pair-screen/verify.py \
  --output data/cartan-determinant-counterexample/nonstandard-rfs-d9-negative-pair-screen-gf2.json
```

The computation uses right modules over `GF(2)` through the QPA Python
binding.  The output contains all eighty simple and injective recurrence
certificates, the complete precluster/CM-Auslander screen, the connected-minor
census, and the eight minimal omitted-block factorizations.
