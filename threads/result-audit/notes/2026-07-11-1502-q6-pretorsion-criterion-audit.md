Date: 2026-07-11 15:02 JST
Agent: codex
Type: proof

# Q6 audit: exact pretorsion criterion and canonical flag

## Verdict

**Pass.**  Theorem A, the automatic morphism axiom, the forced canonical
sequence, the functorial three-layer flag, opposite-algebra invariance, and
partner nonemptiness all independently reconstruct.  No representation-finite
hypothesis is needed for the criterion itself: it holds for finitely generated
modules over any finite-dimensional algebra.  Representation-finiteness is
needed only when the word "count" is intended as a finite numerical invariant.

The clean primary formulation is

```text
r(X) = r(t(X)),                 f(t(X)) -> t(f(X)) is an isomorphism
```

for every module `X`, with the comparison induced by `t(X) -> X -> f(X)`.
Checking indecomposables suffices by additivity.  The older formulation

```text
t(X/r(X)) = t(X)/r(X),          r(X) <= r(t(X))
```

is equivalent, but should be read simultaneously: the second condition first
implies `r(X) <= t(X)`, so the displayed quotient on the right is defined.

## Setup reconstructed

Let `T` be quotient-closed and additive, and `F` submodule-closed and
additive.  Put

```text
t(X) = Tr_T(X),
r(X) = intersection{ker(u) : u:X -> F_0, F_0 in F},
f(X) = X/r(X),
Z = T intersect F.
```

Finite length gives a largest `T`-submodule `t(X)` and an epic `F`-reflection
`eta_X:X -> f(X)`.  Thus `t(X) -> X` is the monic `T`-coreflection and
`eta_X` the epic `F`-reflection.

## Automatic morphism axiom

For `T_0 in T`, `F_0 in F`, and `u:T_0 -> F_0`, the image of `u` is a
quotient of `T_0` and a submodule of `F_0`.  Hence `im(u) in Z`, and `u`
factors through a trivial object.  Therefore

```text
Hom(T_0,F_0) = Triv_Z(T_0,F_0)
```

without any further condition.

## The two relative universal constructions

First, the `Z`-kernel of `eta_X:X -> f(X)` is

```text
eta_X^{-1}(t(f(X))) -> X.
```

Indeed, `eta_X u` is `Z`-trivial exactly when its image is a `T`-submodule of
the `F`-object `f(X)`, equivalently when its image lies in `t(f(X))`.
The inverse image then has precisely the relative-kernel universal property.

Second, the `Z`-cokernel of `t(X) -> X` is

```text
X -> X/r(t(X)).
```

For a map `h:X -> Y`, the restriction `h|t(X)` is `Z`-trivial exactly when it
factors through an `F`-object.  By the universal property of the reflection
`t(X) -> t(X)/r(t(X))`, this is equivalent to `h` killing `r(t(X))`, which is
exactly the universal property of the displayed quotient.

## Why every pretorsion sequence is canonical

Suppose

```text
T_X --a--> X --g--> F_X
```

is short `Z`-exact with `T_X in T` and `F_X in F`.  For every map `T_0 -> X`,
its composite with `g` is automatically `Z`-trivial, so the `Z`-kernel
property factors it uniquely through `a`.  Since relative kernels are monic,
`a` is the monic `T`-coreflection and identifies with `t(X) -> X`.

Dually, every map `X -> F_0` has `Z`-trivial restriction to `T_X`; the
`Z`-cokernel property factors it uniquely through `g`.  Since relative
cokernels are epic, `g` is the epic `F`-reflection and identifies with
`eta_X:X -> f(X)`.  Thus the sequence is forced, not merely a convenient
choice.

## Exact criterion

The canonical sequence is short `Z`-exact precisely when both universal
constructions above agree with its two arrows.

The cokernel half says

```text
r(X) = r(t(X)).
```

The kernel half says

```text
t(X) = eta_X^{-1}(t(f(X))).
```

Once the first equality holds, `r(X) <= t(X)` and the second equality is
equivalent to the natural comparison

```text
f(t(X)) = t(X)/r(t(X))  ->  t(f(X))
```

being an isomorphism.  This proves the clean formulation.

For comparison with the original formulation, `r(X) <= r(t(X))` implies
`r(X) <= t(X)`.  Under that inclusion, restrictions of maps `X -> F_0` form
a subset of all maps `t(X) -> F_0`, so

```text
r(t(X)) <= t(X) intersect r(X) = r(X).
```

Consequently the inequality forces equality.  The remaining trace equality
is exactly the comparison-isomorphism condition.

Trace, reject, and reflection preserve finite direct sums, so it is enough to
test the criterion on indecomposable summands.

## Canonical flag and residual identities

For a pretorsion theory define

```text
z(X) = f(t(X)) = t(f(X)).
```

Then the natural transformations `r <= t <= id` give a functorial flag

```text
0 <= r(X) <= t(X) <= X
```

and ordinary short exact sequences

```text
0 -> r(X) -> t(X) -> z(X) -> 0,
0 -> z(X) -> f(X) -> X/t(X) -> 0.
```

The middle object lies in `Z`: it is a quotient of a `T`-object and a
submodule of an `F`-object.  Conversely `z(Z)=Z` for `Z in Z`, so these
middle objects have additive support exactly `Z`.  The Grothendieck-group
identity

```text
[X] = [r(X)] + [z(X)] + [X/t(X)]
```

follows immediately.

The outer supports reduce to the two halves:

```text
nabla(F)   = add{r(T_0) : T_0 in T},
partial(T) = add{F_0/t(F_0) : F_0 in F}.
```

For the first equality use `r(X)=r(t(X))`; the converse inclusion follows by
taking `X=T_0`.  For the second, the exact sequence above identifies
`X/t(X)` with `f(X)/t(f(X))`; the converse follows by taking `X=F_0`.

## Duality and nonemptiness

The vector-space duality

```text
D: mod A -> mod A^op
```

is contravariant, exchanges quotients with submodules, and reverses a short
`Z`-exact sequence.  Hence

```text
(T,F)  |->  (D F, D T)
```

is a bijection between pretorsion theories for `A` and `A^op`.  In the
representation-finite case this proves equality of the numerical counts.

For every quotient-closed additive `T`, the pair `(T,mod A)` is pretorsion:
its reject is zero, so the clean criterion is immediate.  Dually
`(mod A,F)` is pretorsion for every submodule-closed additive `F`.  Thus both
partner sets are nonempty; this says nothing about the still-open general
intersection-closure/minimal-partner assertion.

## Exact CFY source audit

The local source is Federico Campanini, Francesca Fedele, and Emine Yildirim,
*Lattices of pretorsion classes*, arXiv:2511.19223 (submitted 2025-11-24),
`references/items/papers/campanini-fedele-yildirim-lattices-of-pretorsion-classes/source/CampaniniFedeleYildirim.tex`.

The inputs actually used match exactly:

- lines 117--119 fix finite-dimensional right modules over an algebraically
  closed field;
- lines 219--240 give `Z`-trivial maps, `Z`-kernels/cokernels, short
  `Z`-exactness, and the two pretorsion axioms;
- lines 262--289 identify pretorsion classes with monocoreflective
  subcategories and, in the Noetherian abelian setting, with quotient- and
  coproduct-closed subcategories;
- lines 319--321 specialize this to quotient closure and finite direct sums in
  `mod A`;
- lines 468--475 give the dual submodule-closed description;
- Proposition at lines 1426--1447 gives the lattice construction criteria,
  and the remark at lines 1450--1456 explicitly states `(T,mod A)` and
  `(mod A,F)`;
- lines 1513--1516 state the `kA_2` census of 17, used here only as
  calibration, not as a proof input.

CFY does **not** state the trace/reject criterion audited here.  Its preprint
scope assumes an algebraically closed field, while the reconstructed criterion
and its elementary corollaries are field-independent.  Because the located
source is an arXiv preprint rather than an identified published version, this
audit records exact-source matching but does not promote a claim to
`proved/literature`.

## Proposed ledger changes

- In `result-audit`, record Q6 as **pass**, authorize Phase II as active, and
  advance the frontier to Q7.
- In `pretorsion-partner`, add independent Q6 verification provenance to rows
  1--3 and 11--12.
- Mark only the Q6-invoked portion of row 0 as exact-source matched; leave its
  unaudited distributivity package `unverified`.
- Do not change any open status concerning `phi`, `psi`, or partner-set
  intersection closure.
