# Free arrows detected by double derivations at finite stages

Date: 2026-12-13T07:22:29+09:00
Agent: OpenAI Codex
Status: proved/agent, pending independent audit and owner check.

Use the [minimum model and simple target](2026-12-12-213539-an-injective-epimorphism-to-a-simple-algebra-from-operators-on-long-labels.md)
B⊂F over an algebraically closed field k with strict cut (t,f).
A stage S is a finite subalgebra as there. Use left modules and
D for k-duality. A positive S-simple restricts to a positive
B-label in t, a negative one to a negative label in f. Arrows
from a simple P to a simple N correspond to a basis dual to
Ext¹(P,N).

In basic coordinates R=eSe, write p,q for the primitive idempotents
at P,N. Call an arrow a from P to N **free** if R admits a bound
quiver presentation with that arrow and with defining relations
involving only the other arrows.

## Results

* For a positive P and a negative N of a sufficiently late stage S,

      dim Ext¹_B(P,N) = dim Ext¹_S(P,N) ≤ 1.

  If this space is nonzero then Hom_B(N,P) embeds in the
  self-extension space of **each** of P and N with the same trace
  form in both. In particular its dimension is bounded by the
  cocenter excess of B.
* Fix a double derivation d:B→F⊗ₖF for the outer actions. Take
  such a pair at a sufficiently late stage S, and any linear map
  Z:P→N. The extension with cocycle

      b ↦ Σ u_i Z v_i           for d(b)=Σ u_i⊗v_i

  uses coefficients in S. If it is nonsplit then Hom_B(N,P)=0
  and the arrow P→N over S is free.
* For **any** free arrow of a stage, whether or not detected this
  way, pRq=0. The map

      a : pF → qF

  is either a split injection or a split surjection, and not both.
  Thus all projective states give the same strict comparison between
  p and q. The projective class of the complement is their positive
  difference.

Here and below an assertion about sufficiently late stages can use
any exhaustion. The two actions in u_i Z v_i use N on the left and
P on the right.

## The extension and trace tests

Use [Claim 97](2026-12-12-222204-double-derivations-zero-cyclic-contractions-and-extension-of-actions.md)
for the equality of Ext spaces and the trace test on self-extensions.
Every nonsplit extension of P by N over S has only one nonzero
proper submodule, N. Its torsion decomposition therefore puts it on
one of the two sides and it is a relative simple there. This
restricts to the corresponding B-label. The stage is late enough
that all such modules restrict into the functorially finite class
of the minimum model. Distinct lines of extensions give distinct
isomorphism classes even on restriction, by uniqueness of the
actions on the labels. There are only finitely many labels of a
fixed vector on each side inside that class, proving the bound.

Let ξ be a nonzero extension with middle E. For a B-map h:N→P the
self-extensions h_*ξ and h*ξ have equal trace by cycling matrices.
Here lower star denotes pushout and upper star pullback. If the
trace is zero then both self-extensions split by Claim 97. If
E belongs to t the splitting by pushout gives a map E→P extending
h, automatically S-linear by the source test on E. It must kill
N. If E belongs to f the splitting by pullback gives a lift N→E
of h, S-linear by the target test, again forcing h=0. This proves
the assertions on both maps. The trace forms vanish on commutators
and on the ordinary primitive idempotents of B by the derivation
identity, giving the dimension bound.

For d as in the statement take a fixed stage A containing its
coefficients on B. Each h as above is A-linear for sufficiently
late S by the map tests for long labels. Thus the common trace
in the evaluation case is zero since

    tr(h Σ u_i Z v_i) = tr((Σ v_i u_i) h Z) = 0

by the cyclic contraction of Claim 97. This proves orthogonality
whenever the evaluation does not split.

## A lifting criterion for a free arrow

Here is the finite algebra argument. Suppose a double derivation on S
with coefficients in S⊗ₖS gives a nonsplit extension of a simple
P by a simple N upon evaluation by some linear Z:P→N. No signs are
needed. Then some arrow from P to N is free.

Subtract an inner double derivation to make the given one zero on
a lifted semisimple subalgebra of S. This uses separability of the
matrix blocks. On an element of the radical the evaluated cocycle
is unaffected by the subtraction. It is nonzero there since a
cocycle zero on the radical gives a split extension. By taking
matrix corners using the semisimple subalgebra we can choose
a∈q(rad R)p with image under the double derivation nonzero after
projecting the tensor factors to the N and P matrix blocks,
respectively. Indeed the evaluation tests exactly these blocks
and the radical is spanned by semisimple matrix multiples of its
basic corners. The derivation takes (rad R)² to zero in these
blocks.

Restrict to R. Multiply the first output on the right by a fixed
element of S q, and the second on the left by a fixed element of
p S. Choose matrix units picking a nonzero entry of the indicated
tensor. This gives a derivation

    ∂ : R → Rq ⊗ₖ pR

zero on the primitive idempotents, with ∂a equal to q⊗p modulo
the radical of this bimodule after rescaling. We may arrange
∂a=q⊗p exactly. The bimodule endomorphism sending q⊗p to ∂a
is invertible by the top test, so postcompose with its inverse.

First pRq=0. Filter R by its radical powers, using total degree
on the tensor. The derivation lowers filtration by at most one
and induces a degree −1 derivation on the associated graded.
If pRq were nonzero, choose a homogeneous nonzero x of least
degree d in p(gr R)q. Its graded derivative has degree d−1 in
the tensor of two copies of that same corner, hence is zero.
Write a also for the graded arrow. Differentiating (xa)^m x
gives, for m≥1,

    Σ_{i=0}^{m−1} (xa)^i x ⊗ (xa)^{m−1−i} x.

The summands have distinct bidegrees. Inductively the term with
i=0 is nonzero, so (xa)^m x survives for all m. This is impossible
in finite dimension and proves pRq=0, including exclusion of a loop.

Return to R. The ideal L=RaR has square zero. Multiplication

    Rq ⊗ₖ pR → L,      x⊗y ↦ x a y

is an isomorphism with inverse ∂ on L. Indeed the other two terms
when differentiating x a y vanish by pRq=0. Composing ∂ with this
multiplication gives a derivation v:R→L restricting to the identity
on L. The map 1−v is multiplicative since L²=0 and gives a section
of R→R/L. The section contains the vertex idempotents, and L is
the free bimodule on the arrow between the two corners over that
section. This gives precisely the required presentation.

In the evaluation test of the statement, Claim 97 extends d to S
with coefficients still in S⊗ₖS. The evaluation is nonsplit over S
since its restriction is nonsplit. This proves the free arrow claim.

## Splitting over the simple target

For any free arrow take its path derivative as above, so ∂a=q⊗p.
This extends from R to S with values in S q⊗ₖp S by using the
same derivative entry by entry in the matrix enlargement of the
basic algebra. Explicitly use primitive idempotents in the lifted
matrix blocks and matrix units from and to the chosen representative
of each block. For each corner entry move it to the basic corner
by these units, differentiate, and move the two outer indices back.
The product rule follows by matrix multiplication. The extended
derivation has the same value on a, and extends further to F by
Claim 97. By the
[commutator formula](2026-12-12-231709-linear-maps-on-commutators-and-perturbations-from-top-to-socle.md),
for every x∈F,

    [a,x]=0  implies  p x q=0.

If az=0 and ya=0 for nonzero z∈pF and y∈Fq, then some x=zfy
with f∈F is nonzero by simplicity. This contradicts the implication.
So either a has zero kernel on pF or the analogous statement holds
on Fq. In the first case Fp=Fa. Otherwise the nonzero finitely
presented module Fp/Fa has a nonzero map to F by Claim 95, giving
such a z. Thus a has a left inverse in the rectangular corner.
The other case gives a right inverse. Invertibility on both sides
would contradict independence on projective K₀. The strict state
assertion follows since a nonzero projective over F is full.

## A consequence for chains on opposite sides

Use any exhaustion S_i of F. Suppose G and H are flat left and
right F-modules, respectively, with increasing exhaustive subspaces

    U_i ⊂ G,          D T_i ⊂ H

that are, respectively, a negative S_i-simple and the dual of a
positive S_i-simple for the restricted actions. Subsequences of
stages are allowed. Then H⊗_F G=0, since each D T_i⊗_{S_i}U_i
is zero. Also the space

    Derₖ(B,G⊗ₖH) / inner

has dimension at most one. If it is nonzero, at all sufficiently
late indices U_i,T_i are Hom-orthogonal over B and there is a
free arrow from T_i to U_i in basic S_i.

Indeed the displayed space is the filtered colimit of
Ext¹_B(T_i,U_i), by finite dimensionality of B and the extension
description using derivations. For the last assertion use flatness.
The space is also obtained from double derivations modulo inner
ones with coefficients F⊗ₖF by tensoring the first factor on the
right with G and the second on the left with H. To check this,
compute derivations modulo inner ones as the first cohomology
of the Hochschild cochains of B. Tensor in the two unused F-actions.
The functors are exact by flatness and give the desired cochain
spaces because B is finite dimensional. Thus if the colimit is
nonzero some single double derivation evaluated at vectors u∈G,
v∈H represents a nonzero class. At every late stage the vectors
are in U_i and D T_i, and the coefficients belong to S_i. Evaluate
there using Z=u⊗v:T_i→U_i. The class is nonzero since it stays
nonzero in the colimit. This proves the assertion.

There is a further restriction in this case. Write a:T_i→U_i
for the arrow, with p,q its source and target vertex idempotents.
If it is the only arrow out of T_i, then a:pF→qF must be a split
injection. Indeed a split surjection would make a:pG→qG onto.
In basic coordinates an extension of T_i by G would then always
split, by changing the lift of the source vector to kill its
image under a. This applies after Morita reduction and also to
infinite G. The extension at i would vanish already after pushing
to G, hence vanish in the colimit. Dually if a is the only arrow
into U_i it must give a split surjection on the projectives.
In particular it cannot have both uniqueness properties.

## Canonical implications

The evaluation test and the comparison of states apply to Claim 97.
The result about the chains assumes that the two sequences consist
of simples of the same stages and that the actions on their unions
are flat. It gives no assertion that the derivation space in that
test is nonzero.
