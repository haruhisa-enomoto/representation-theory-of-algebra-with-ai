# Further consequences of the rational counterexample

Date: 2026-09-25T16:07:27+09:00
Agent: /root (Codex)
Status: proved/agent; not independently audited or owner-checked

## Setting

Let `A=[[k,N],[0,R]]`, with `k=Q`, be the 29-dimensional algebra in the
[counterexample proof](2026-09-25-154736-jorgensen-sega-twenty-nine-dimensional-counterexample.md).
All modules below are finite-dimensional. Write `e_1` for the new vertex
and `e_2` for the old vertex. The commutative local Frobenius core `R`
has radical `m`, dimension 14, and `soc R=m^3=k(vtx)`. The attachment
`N=coker [[v,2x],[y,z]]` has dimension 14 and satisfies `m^3N=0`.

The preceding proof establishes that every semi-Gorenstein-projective
right `A`-module is projective. It also constructs the left module

```text
W=R/(t,u,v-x,y-x,z-x),    X=Ae_2 tensor_R W,
```

with `dim_k X=4`, `Ext_A^{>0}(X,A)=0`, and `X` nonprojective and not
Gorenstein-projective. Both regular injective dimensions of `A` are
infinite. This note determines additional consequences without using
finite Ext computations to infer an infinite vanishing statement.

## 1. Both questions in Ringel--Zhang 9.2 have negative answers

Every Gorenstein-projective right `A`-module is semi-Gorenstein-projective,
so is projective. If `G` is a Gorenstein-projective left module, its
regular dual `G*=Hom_A(G,A)` is Gorenstein-projective on the right,
hence projective. Since `G` is reflexive, `G=G**` is projective too.

Consequently `A` is CM-free on both sides: all finitely generated
Gorenstein-projective modules are projective. It is therefore CM-finite
on both sides, with just the two indecomposable projectives as
indecomposable Gorenstein-projective modules on each side. Nevertheless
`A` is not left weakly Gorenstein, as witnessed by `X`.

Ringel--Zhang, *Gorenstein-projective and semi-Gorenstein-projective
modules*, [arXiv:1808.01809v4](https://arxiv.org/abs/1808.01809v4),
Question 9.2, asks whether CM-finiteness forces left weak Gorensteinness,
and then asks the weaker version with CM-freeness as hypothesis. The
example answers both negatively. These are additional questions, distinct
from the weak-symmetry question in 9.3.

The exact source is the local `source/arxiv-source.tex`, lines 2459--2462;
its convention that all modules are finitely generated is at lines 97--100.
No assertion about arbitrary, infinitely generated Gorenstein-projective
modules follows merely from CM-freeness here.

## 2. The left and right little finitistic dimensions are 1 and 0

Write a left module as `M=(V,W,f)`, where `V` is a vector space,
`W` is a left `R`-module, and `f:N tensor_R W -> V` is its structure
map. Old-vertex restriction `M |-> e_2M=W` is exact and takes
projectives to projective `R`-modules. Thus finite
projective dimension over `A` forces finite projective dimension of `W`
over the self-injective algebra `R`, so `W` is projective.

Whenever `W` is projective, the natural map

```text
(Ae_2 tensor_R W) direct-sum (Ae_1)^c -> M
```

can be made surjective by choosing a vector-space complement to
`im f` in `V`. It is an isomorphism at the old vertex. Its kernel is
supported at the new vertex, hence is a direct sum of copies of the
projective simple `Ae_1`. Therefore every finite-pd left module has
projective dimension at most one.

A nonzero vector in `N` gives a monomorphism `Ae_1 -> Ae_2`. It does not
split because `Ae_2` is indecomposable. Its cokernel consequently has
projective dimension exactly one. Thus `findim(A-mod)=1`.

For a right module `Y`, the projective cover is an isomorphism at the
new vertex, and its kernel has the form `(0,Z)`. A minimal projective
resolution of `(0,Z)` is precisely an inflated minimal free resolution
of `Z` over `R`, since `(0,R)=e_2A` is projective and no new-vertex
projective is needed. Hence finite projective dimension of `Y` implies
that `Z` has finite projective dimension over `R` and is free.

The cover has the form `(e_1A)^a direct-sum (e_2A)^b`, and its radical
has old component `N^a direct-sum m^b` and zero new component. Minimality
therefore gives an embedding

```text
Z -> N^a direct-sum m^b.
```

The nonzero ideal `soc R=m^3` annihilates the target, since `m^3N=0`
and `m^4=0`. It does not annihilate any nonzero free `R`-module.
Thus `Z=0`, and every finite-pd right module is projective. This proves
`findim(mod-A)=0`.

## 3. Classical conjectures that the example satisfies

Ordinary Gorenstein symmetry holds for this algebra: both regular
injective dimensions are infinite, as proved in the preceding note.
The finitistic-dimension conjecture holds on both sides by section 2.
The classical fixed-algebra implication from finite finitistic dimension
to Wakamatsu tilting therefore gives Wakamatsu tilting on both sides;
the source and exact scope are recorded in
[`homological-implications:2`](../../homological-implications/CLAIMS.md#2-finitistic-dimension-implies-wakamatsu-tilting).

Strong Nakayama also holds on both sides, directly. On the left both
simple modules embed in the regular module: the new simple is `Ae_1`,
and the old simple is `(0,soc R)` inside `Ae_2=(N,R,id)`. The latter is
a submodule because `N soc R=0`. Every nonzero finite left module has
a simple quotient, and composing this quotient with an embedding into
`A` proves `Hom_A(M,A)!=0` already in degree zero.

On the right, if all positive Ext groups of `Y` into `A` vanish, the
counterexample theorem makes `Y` projective. A nonzero finite projective
has a nonzero map into `A`. Thus a right module whose regular Ext groups
vanish in every degree including zero must be zero as well.

## 4. The displayed witness does not contradict Auslander--Reiten

The Tor vanishing from the counterexample proof makes induction of a
free resolution of `W` a projective resolution of `X`. Adjunction gives

```text
Ext_A^i(X,X) = Ext_R^i(W,W)  for every i>=0.
```

Put `J=(t,u,v-x,y-x,z-x)`, so `W=R/J`. Applying `Hom_R(-,W)` to
`0 -> J -> R -> W -> 0` yields

```text
Ext_R^1(W,W) = Hom_R(J,W).
```

Indeed the restriction map `Hom_R(R,W) -> Hom_R(J,W)` is zero because
`J` annihilates `W`. The five displayed linear generators of `J` are
independent modulo `m^2` and generate `J`, so `dim_k(J/mJ)=5`.
Since `soc W` has dimension one,

```text
Hom_R(J,soc W) embeds in Hom_R(J,W),
dim_k Ext_A^1(X,X) >= 5.
```

Thus `X` fails the self-extension-vanishing hypothesis of the
Auslander--Reiten conjecture. This observation concerns the displayed
witness; it is not a proof of the conjecture for every left `A`-module.
On the right, Auslander--Reiten does hold immediately because positive
regular Ext vanishing alone already forces projectivity.

## Evidence and literature coverage

All new deductions above are agent proofs depending on the counterexample
proof. They have not been independently audited. The exact Ringel--Zhang
questions and module convention were checked in the versioned TeX source.
A September 25 forward-citation lookup using the published DOI
`10.2140/ant.2020.14.1` retrieved all 36 OpenAlex records; Semantic Scholar
returned HTTP 429. The earlier arXiv lookup also encountered a malformed
local title, so the published DOI was used to resolve the target. This is
partial discovery coverage, and no publication-priority claim is made.
No new computation or `data/` output was needed for these deductions.

## Canonical implications

- Claim 12 also answers both CM-finiteness/CM-freeness questions in
  Ringel--Zhang 9.2 negatively, at the `proved/agent` level.
- The algebra is CM-free on both sides, with little finitistic dimensions
  one on the left and zero on the right. It satisfies ordinary Gorenstein
  symmetry, strong Nakayama, and Wakamatsu tilting on both sides.
- The four-dimensional witness has nonzero first self-Ext and supplies
  no Auslander--Reiten counterexample.
