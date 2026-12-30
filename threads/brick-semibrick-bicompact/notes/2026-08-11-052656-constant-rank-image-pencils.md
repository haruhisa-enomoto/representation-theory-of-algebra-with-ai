# Constant-rank image pencils force brick families

Date: 2026-08-11T05:26:56+09:00
Agent: codex

## The image-pencil lemma

Let `A` be a finite-dimensional algebra over an algebraically closed field.
Let `U,S,Z` be bricks and suppose there are maps

```text
U --f-->> S --h--> Z                                      (1)
```

with `f` epic and `h` monic, such that

```text
dim Hom_A(U,S)=1=dim Hom_A(S,Z).                           (2)
```

Put `d=hf`, and let `L` be a projective line in `P Hom_A(U,Z)` containing
`[d]`. If the generic map in `L` has the same total rank as `d`, namely
`dim_k S`, then `A` has infinitely many bricks of one dimension vector and
hence an infinite semibrick.

## Proof

The rank of a matrix is maximal on a nonempty open subset of a matrix
pencil. Since `d` already has rank `dim S`, the hypothesis gives a Zariski
open neighborhood `Omega` of `[d]` on which the total rank is constant.
Apply the same observation after every primitive idempotent of `A`. The sum
of those componentwise ranks is the total rank, so, after shrinking `Omega`,
every image

```text
I_[ell]=im(ell),                    [ell] in Omega,          (3)
```

has dimension vector `dimvec S`.

The images in (3) form a flat algebraic family of `A`-modules: on a
constant-rank neighborhood the image sheaves are vector bundles, and local
trivializations give a morphism from `Omega` to the representation variety
`rep_A(dimvec S)`. At the point `[d]` the fiber is `S`. Upper
semicontinuity of endomorphism dimension, together with
`dim End_A(S)=1`, therefore gives a possibly smaller open neighborhood on
which every `I_[ell]` is a brick.

These brick fibers have infinitely many isomorphism types. Otherwise one
orbit would contain a dense subset of the irreducible curve `Omega`. Its
orbit closure would contain the special fiber `S`. But every brick of the
fixed dimension vector has stabilizer dimension one, hence all these brick
orbits have the same dimension. The boundary of an orbit has strictly
smaller dimension, so the dense-orbit brick would have to be isomorphic to
`S`.

That is impossible for a second point of the pencil. If `im(ell)` is
isomorphic to `S`, choose an isomorphism with its image in `Z`. The
epimorphism `U -> im(ell)` and the inclusion `im(ell) -> Z` belong to the
one-dimensional spaces in (2). Thus `ell` is a scalar multiple of `hf=d`,
so `[ell]=[d]`.

We have obtained infinitely many bricks of the fixed dimension vector
`dimvec S`. The fixed-dimension theorem recorded in claim 6 then supplies
an infinite semibrick.

## Application to the stationary local minimum

Apply the lemma to the projective completion of the outer pencil in claim
44:

```text
span{t,d} subset Hom_A(U,Z),             d=hf.             (4)
```

The two maps are independent, and (1)--(2) are exactly the boundary
properties. Therefore, if `s=dim_k S` and `rho` is the generic rank of
`t+lambda d`, a counterexample must satisfy

```text
dim S < rho < min(dim U,dim Z).                            (5)
```

The right inequality is claim 44; the left inequality is the image-pencil
lemma. Thus neither a full-rank pencil nor a constant-minimum-rank pencil can
survive. The remaining stationary local-minimum pencil has a genuine rank
jump above the factor-through-`S` point while retaining nonzero generic
kernel and cokernel.

## Canonical implications

- A constant-rank pencil through a unique brick factorization
  `U ->> S >--> Z` produces infinitely many fixed-dimension bricks.
- The stationary local-minimum outer pencil in a counterexample has generic
  rank strictly between `dim S` and both endpoint dimensions.
