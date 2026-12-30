# The loop-square correction is exactly multiplication by two

Date: 2026-08-25T15:09:55+09:00
Agent: codex

## Purpose

Claim 26 proves that no one-line diagonal correction survives. The smallest
possible diagonal obstruction must therefore return through a composition
law. At a penny-farthing site, the competing long cycle has the same leading
ray as the square of a loop; the next radical term is a multiple of the loop
cube.

The normalization of that one higher term is elementary. Replacing the loop
by a unit multiple plus a radical correction changes its square by twice a
cross term. This note computes the complete local normal form and identifies
the negative-loop gauge `x↦2x` of Claims 15 and 24 without importing any
BGRS classification theorem.

## Abstract square-return block

Let `R` be a local `k`-algebra and let `ρ∈rad R` satisfy

`ρ³≠0`,  `ρ⁴=0`.                                    `(82.1)`

Suppose a competing return `w` has the form

`w=Aρ²+Bρ³`,  `A∈k×`,  `B∈k`.                      `(82.2)`

We allow the two changes intrinsic to a choice of ray representatives:

1. replace the loop generator by

   `ρ′=aρ+cρ²+dρ³`,  `a∈k×`;

2. rescale the competing return by `w′=ηw`, `η∈k×`.

The second change is realized by rescaling one arrow of the competing cycle.

### Proposition 82 — Loop-square fold normal form

Under the preceding changes:

1. if `char(k)≠2`, every pair `(ρ,w)` is equivalent to
   `w′=(ρ′)²`;
2. if `char(k)=2` and `B=0`, the same standard normal form exists;
3. if `char(k)=2` and `B≠0`, the pair is equivalent to

   `w′=(ρ′)²+(ρ′)³`,                                `(82.3)`

   and is not equivalent to the standard normal form.

Thus the local marked invariant is exactly `B=0` versus `B≠0` in
characteristic two.

#### Proof

Using `(82.1)`, expand the new square:

`(ρ′)²=a²ρ²+2acρ³`.                                `(82.4)`

All terms involving `d`, and the term `c²ρ⁴`, vanish. Similarly,

`(ρ′)³=a³ρ³`.                                      `(82.5)`

To obtain the standard form `ηw=(ρ′)²`, one must solve

`ηA=a²`,  `ηB=2ac`.                                 `(82.6)`

If `2≠0`, take `a=1`, `η=A⁻¹`, and `c=B/(2A)`. If `2=0`, equations `(82.6)`
are solvable exactly when `B=0`.

Now assume `char(k)=2` and `B≠0`. To obtain `(82.3)`, equations `(82.4)` and
`(82.5)` require

`ηA=a²`,  `ηB=a³`.

Take `a=B/A` and `η=a²/A`. This gives the marked normal form. It cannot be
standard by the second equation of `(82.6)`, because its cubic coefficient
is nonzero while every changed square has zero cubic coefficient in
characteristic two. ∎

## The signed-gain interpretation

After the leading coefficient has been normalized, changing the loop by

`ρ↦ρ+cρ²`

changes the cubic defect by

`B↦B-2c`                                            `(82.7)`

up to the harmless convention for the sign of the correction. Hence its
additive gauge map is exactly

`k→k`,  `c↦2c`.

This is the negative-loop row of the signed incidence complex: one variable
returns to the same correction coordinate with the opposite incidence, so
the two contributions add. Its integral cokernel is `ℤ/2`. Tensoring with
`k` clears the defect when `2` is invertible and leaves one line when
`char(k)=2`; endpoint scaling then has the two orbits `{0}` and `k×`.

## Relation to the penny-farthing basis problem

The calculation explains the local change of loop representative used in
the classical penny-farthing analysis, but it does not import the assertion
that every exceptional contour is a penny-farthing. Within this campaign it
establishes only the following conditional local fact:

> once a support-minimal diagonal return has been reduced to a loop square
> with one cubic correction and fourth power zero, its entire form theory is
> the standard/marked dichotomy of Proposition 82.

In the marked characteristic-two case, a normed multiplicative basis is
obtained by relocating the nonzero correction from the contour equality to
the modified base-category product at the split cycle. Proposition 82 alone
does not prove that relocation, its associativity, or its compatibility with
other sites. Those remain part of Aim IIb.

The global structure theorem still has to prove:

- every translation-rigidity failure reduces to the square-return block
  `(82.1)`–`(82.2)`;
- distinct blocks do not overlap incompatibly; and
- the marked product relocation is associative and preserves
  representation-finiteness.

## Canonical implications

- The factor `2` at a folded site is the literal cross term in a changed
  loop square.
- A loop-square cubic correction always clears outside characteristic two.
- In characteristic two, its complete local invariant is zero versus
  nonzero.
- The remaining difficulty is global recognition and compatibility of the
  square-return block, not its local scalar normalization.
