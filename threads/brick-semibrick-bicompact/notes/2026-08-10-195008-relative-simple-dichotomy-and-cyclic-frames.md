# Relative-simple dichotomy and the cyclic-frame obstruction

Date: 2026-08-10T19:50:08+09:00
Agent: codex

## Result

Let `(T,F)` be a bicompact torsion pair in `mod A`.  Write

```text
D = D(T),       U = U(T)
```

for its finite lower and upper brick-label semibricks.  Let `simp(T)` be the
relative `T`-simple modules (all proper submodules lie in `F`) and let
`simp(F)` be the relative `F`-simple modules (all proper quotients lie in
`T`).  Then:

1. every member of `simp(T)` is a quotient of a member of `D`, and every
   member of `simp(F)` is a submodule of a member of `U`;
2. the composition lengths of both relative-simple collections are therefore
   uniformly bounded;
3. if either collection is infinite, it contains an infinite semibrick of one
   fixed dimension vector;
4. if both collections are finite, then

   ```text
   T = Filt(simp(T)),        F = Filt(simp(F)).
   ```

Thus every bicompact counterexample to Asai's conjecture has a sharp
dichotomy.  It either already exhibits a bounded-dimensional infinite
semibrick, or both halves of the torsion pair are finite-alphabet exact length
categories and all non-finiteness is carried by iterating extensions among
those finitely many relative simples.  The second alternative is the
finite-state form of the phantom-socle obstruction in claim 10.

## Proof

For a torsionfree class, Enomoto's monobrick description says that every
object has a finite filtration by relative `F`-simples and that every nonzero
map between two relative `F`-simples is a monomorphism.  A relative
`F`-simple is torsionfree almost torsion exactly when it is maximal in this
monomorphism order.  Since `F=F(U)` is widely cogenerated, every relative
`F`-simple embeds into some member of the finite set `U`.  This proves the
upper length bound.  The dual statements give the bound for `simp(T)` using
the finite set `D`.

There are only finitely many dimension vectors of bounded total length.  If
`simp(F)` is infinite, choose infinitely many of one dimension vector.  A
nonzero map between two of them is monic, and equality of their dimensions
then makes it an isomorphism.  Distinct members are consequently Hom-orthogonal
in both directions.  Relative simples are bricks, so this is an infinite
semibrick.  The dual proof uses that nonzero maps between relative
`T`-simples are epimorphisms.  The filtration identities in the finite case
are the relative-simple filtration theorem and its dual.

The precise local inputs are Sentieri, *Wide subcategories and
brick-finiteness for length categories*, arXiv:2607.15991v1, source lines
177--260, and Enomoto, *Monobrick, a uniform approach to torsion-free classes
and wide subcategories*, arXiv:2005.01626v1, source lines 570--620 and
760--817.

## A cyclic-frame family eliminating the new finite-field survivors

The bounded search described below produced six apparent numerically
nondisjoint canonical pairs for

```text
Q: 1 --a,c--> 2 --b,d--> 3,
A = kQ/(ab,cb).
```

All six fail cocompactness over every infinite field for the same structural
reason.  Use row-vector representations and let

```text
P = (k,k^2,0),   a=(1,0), c=(0,1),
W_0=(k,k,k),     a=b=0, c=d=1.
```

For `T=T(P,W_0)`, a representation

```text
X=(V1,V2,V3; A,C,B,D)
```

belongs to `F=T^perp` precisely when

```text
A: V1 -> V2 is injective,
(AD,CD): V1 -> V3 direct-sum V3 is injective.
```

Indeed `Hom(W_0,X)=ker A`, while `Hom(P,X)` is the common kernel of
`AD` and `CD`; the relations make the remaining conditions automatic.

Let `L` be a `2 x 2` matrix and let `delta:k^2->k` be a covector such that
`delta` and `L delta` are linearly independent.  Define

```text
U_(L,delta) = (k^2,k^2,k; I,L,0,delta).
```

Then `U_(L,delta)` is a torsionfree almost torsion module for `(T,F)`.
Here is a direct verification.  If `f:U_(L,delta)->X` is a nonzero map with
`X in F`, its first component has `L`-invariant kernel.  If the third
component is nonzero, that kernel is contained in `ker delta`, and cyclicity
of `delta` forces the kernel to vanish.  If the third component is zero,
the two injectivity conditions defining `F` force all components of `f` to
vanish.  Hence every nonzero such map is monic.  If
`U_(L,delta)->X` is monic, injectivity of `A` descends to the cokernel because
`A=I` on the subrepresentation.  If a class in the cokernel is killed by
both induced maps `AD` and `CD`, the basis `(delta,L delta)` gives a unique
element of the embedded `k^2` with the same two values; subtracting it and
using the corresponding injectivity for `X` shows that the class was zero.
Thus the cokernel remains in `F`.  These are exactly the two almost-torsion
conditions.

Put `L` in companion form and fix its cyclic covector.  Distinct monic
quadratic characteristic polynomials give nonisomorphic modules.  Moreover,
an endomorphism must commute with `L` and carry the cyclic covector to a
scalar multiple of itself; the cyclic basis forces the endomorphism to be
scalar.  Hence every member is a brick and, being an upper label of the same
torsion class, distinct members are Hom-orthogonal.

Over `GF(2)` the four modules reported by the bounded census are exactly the
four monic quadratic polynomials.  Over an infinite field there are
infinitely many.  The three-label candidates merely add one or two modules
`W_lambda`; each such label imposes an open condition
`det(L-lambda I) != 0`, equivalently `p(lambda) != 0`, on the characteristic
polynomial `p`.  Finitely many such exclusions still leave infinitely many
monic quadratics.  Therefore none of the six bounded candidates is
cocompact.

## Computational scope

The diagnostic command was

```text
PYTHONPATH=../QPA_rust_python/python \
QPA_DERIVE_UPPER=1 QPA_PRINT_CANDIDATES=1 \
.venv/bin/python \
.research-scratch/brick-semibrick-bicompact/2026-08-10-minimal-pair/search_canonical_pairs.py \
6 3 3 2 2 4,1
```

It used the Python `qpa` binding 0.1.0 to the source-faithful Rust QPA port,
right modules over `GF(2)`, the row-vector convention above, all
indecomposables of composition length at most six, lower labels of length at
most three, and at most three lower labels.  It returned six bounded
candidates for the relation basis `(4,1)`, meaning `(cb,ab)`.  The
computation is only a discovery screen; the cyclic-frame proof, not the
finite census, eliminates the candidates universally over infinite fields.

## Canonical implications

- A bicompact counterexample with infinitely many relative simples already
  supplies a fixed-dimensional infinite semibrick.
- The genuinely residual Asai regime has two finite relative-simple
  monobricks, so its phantom is generated by a finite-state alternating
  extension cycle rather than by an omitted family of relative simples.
- Finite-field upper-label counts must be interpreted as closed points of a
  polynomial parameter space.  The four rational quadratic frames above are
  a second explicit instance, after the companion family in claim 11, where
  bounded rational-point stability conceals infinitely many geometric upper
  labels.
