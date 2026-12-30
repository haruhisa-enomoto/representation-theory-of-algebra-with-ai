# The correction table is one action cocycle, not a family of transition cocycles

Date: 2026-08-25T16:46:03+09:00
Agent: codex

## Purpose

The successive-Dynkin theorem classifies each separated graph lift up to
isomorphism. It does not imply that every residual correction is a
coboundary. The smallest warning is the Dynkin quiver `A₂`: at dimension
vector `(1,1)` its arrow has the two orbits zero and nonzero. Thus “finite
Dynkin orbit problem” is strictly weaker than “all corrections clear.”

That distinction is unavoidable in a nonsplit minimal-socle extension. If
all collision and zero-product corrections vanished, the pointed radical
extension would split. At least one nonzero correction must survive; the
normalization theorem has to place every survivor on a quotient-zero
product, not erase the entire extension.

This note identifies the exact global object which must be normalized. The
syzygy-pushout corrections of Proposition 71 form one normalized action
`1`-cocycle. Associativity is already built into its cocycle identity. Hence
there is no additional undefined Čech-type transition cocycle to be killed
after objectwise classification. The open theorem is a **labelled cocycle
normal-form theorem**: clear its collision labels, move its nonzero support
to zero-product labels, and then remove the remaining scalar holonomy.

## Setup

Use the minimal-socle extension and syzygy data of claim 6:

`0→t→ⁱE→ᵖΩ→0`,

`ζ=[0→Ω→P→s→0]`,

and

`K(X)=im(Hom(E,X)→Hom(t,X))`.

Fix a multiplicative action basis of `K` and a composition-closed basis of
the acting aggregate, as supplied by claims 3 and 4 on the faithful
quotient. For every action-basis vector `f∈K(X)`, choose an extension

`g_f:E→X`,  `g_f i=f`,

and put `g₀=0`.

If `a:X→Y` is a basis morphism and `K(a)f=f′`, where `f′` is either an
action-basis vector or zero, there is a unique map

`h(a,f):Ω→Y`

such that

`h(a,f)p=ag_f-g_f′`.                                `(92.1)`

Uniqueness follows because `p` is an epimorphism. Define

`θ_Y:Hom(Ω,Y)→Ext¹(s,Y)`,  `r↦r_*ζ`,

and write

`δ(a,f)=θ_Y(h(a,f))`.                               `(92.2)`

Proposition 71 identifies `(92.2)` with the correction of the chosen lift
of the hammock action in the finitely constrained Ext flag.

For a zero morphism set `h(0,f)=0`. This agrees with `(92.1)`. Claim 4 makes
the product of two basis morphisms either zero or another basis morphism, so
the convention covers every composite used below.

## Proposition 92 — Action-cocycle formula

For composable basis morphisms `a:X→Y` and `b:Y→Z`, and every action-basis
vector `f∈K(X)`, the factor maps satisfy

`h(ba,f)=b h(a,f)+h(b,K(a)f)`,                      `(92.3)`

with the zero convention above. Consequently

`δ(ba,f)=b δ(a,f)+δ(b,K(a)f)`.                      `(92.4)`

If the chosen extensions are changed by

`g′_f=g_f+r_f p`,  `r_f:Ω→X`,  `r₀=0`,

then

`h′(a,f)=h(a,f)+a r_f-r_{K(a)f}`,                  `(92.5)`

and the corresponding formula after applying `θ` is the ordinary
`1`-coboundary action on `δ`.

**Status:** `proved/agent`.

### Proof

Let `f′=K(a)f` and `f″=K(b)f′`, allowing either to be zero. Using `(92.1)`,

`(b h(a,f)+h(b,f′))p`

`=b(ag_f-g_f′)+(bg_f′-g_f″)`

`=ba g_f-g_f″`

`=h(ba,f)p`.

Since `p` is epic, `(92.3)` follows. Naturality and additivity of pushout
give `(92.4)`.

For the changed extensions,

`a g′_f-g′_f′`

`=(ag_f-g_f′)+(a r_f-r_f′)p`.

Comparison with `(92.1)` and epimorphy of `p` give `(92.5)`. Applying the
natural transformation `θ` gives the asserted coboundary formula. ∎

## Collision and zero labels

The cocycle contains precisely the binary defect table.

- If `K(a)f=K(b)e=f′≠0`, the collision correction is

  `δ(a,f)-δ(b,e)`.

- If `K(a)f=0`, the zero-product correction is `δ(a,f)`.

These are Proposition 71's formulas, now supplemented by the global
associativity identity `(92.4)`. Thus every overlap among products and every
choice of bracketing is already represented inside one finite cocycle. A
future proof should not introduce independent normal forms for the same
columns and then try to compare them afterward.

## Why Dynkin classification is not exactness

Claims 11 and 12 prove that separated correction carriers have only
successive Dynkin gluings and no continuous objectwise parameters. They do
not determine whether a residual Dynkin arrow is zero or nonzero. This is a
discrete invariant under the semisimple endpoint action.

That invariant has different meanings according to its label:

- a nonzero collision label obstructs a pointed multiplicative lift;
- a nonzero zero-product label is permitted and, in a nonsplit socle
  extension, necessary; and
- at a folded return the same class may be relocated to the marked
  characteristic-two product.

Therefore the remaining nonfolded assertion is not simply “the transition
gauges form a coboundary.” It is:

> after changing the quotient action basis and the extensions `g_f` in one
> composition-compatible system, every collision label of `δ` is zero and
> all nonzero zero-product labels represent one common socle generator.

Formula `(92.4)` is the compatibility law for that orbit problem. The binary
rank bound, the thin Dynkin correction theory, and the signed Smith form
constrain its possible support, but none of them alone proves the labelled
normal form.

## Revised attack boundary

The next structural theorem should work directly with `(92.2)`–`(92.5)` and
prove a leaf-pivot or first-return alternative:

1. on an acyclic separated support, use the action-basis changes to push all
   nonzero residues to zero-product boundary labels;
2. show that a support-minimal failure closes to a repeated action return;
3. prove that every such primitive return is the loop-square block; and
4. apply claim 10 to obtain the `2`-invertible/characteristic-two dichotomy.

Only after the additive labelled support has this form does claim 5's
integral torus criterion address the remaining common scalar.

## Canonical implications

- All composition overlap is encoded by the explicit normalized cocycle
  `δ`; there is no separate unspecified transition object.
- Successive Dynkin gluing proves discreteness, not gauge exactness.
- The correct nonfolded target is collision-to-zero-boundary relocation for
  a labelled cocycle.
- The repeated-return theorem and global compatibility are two parts of one
  support-normalization problem rather than independent final gates.
