# A commuting square adds a Yoneda product to a period

Date: 2026-12-25T12:37:31+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

Here is a direct construction of the functor used in [the ordinary
period argument](2026-12-25-121107-changing-the-period-in-a-join-of-two-circles.md#3-give-the-two-arms-different-periods).
It uses the two short exact sequences themselves. It makes both
the change of period and the calculation on projectives visible.
No presentation of a sum of extension classes needs to be chosen.

## The square

Let V be a finite left B-module over a finite-dimensional k-algebra,
in any characteristic. Take two self-extensions e,f represented by

    0 → V → E → V → 0,               0 → V → F → V → 0.

Write i_E,p_E and i_F,p_F for their inclusions and projections.
Let D be the two-cycle 0→1→0 with all paths of length two zero,
a the arrow 0→1 and b the return. Write P_i=D e_i, S the simple
at 0 and t the period 0→S→P₁→P₀→S→0.

Define a left B⊗D, right D bimodule L by the following square.
The position is indexed by the left vertex and the right vertex,
in the indicated orders. The four drawn arrows are actions of a,
and those of b go backwards.

                        right 1                 right 0

    left 0                 E  ─── i_F p_E ───→    F
                           │                      │
                       i_F p_E                    1
                           ↓                      ↓
    left 1                 F  ────── 1 ──────→    F

All arrows going back into E are i_E p_F and the two other
backwards arrows are zero. Thus between different extensions
one always projects and then includes. Between the repeated
copies of F one uses the identity forward and zero back.

This is a bimodule. The square of forward arrows commutes and
all other commutation checks have both sides zero, by p_E i_E=0
and p_F i_F=0. The same identities give the relations on each
side. Each row, repeated periodically, is exact, so L is projective
on the right. Indeed split the images as vector spaces to see
copies of the right D-projectives. If B includes a commuting
right action of another algebra R and V is projective over R,
these splittings can be made right R-linear. In detail the images
are copies of V, F or zero, and F is also R-projective in this
case. Thus L is then right R⊗D-projective as well.

## The effect on a period

Tensor with L takes S to V⊠S and takes t to

    1⊠t + (e f)⊠1.                                                     (1)

We use chronological splicing with e on the left in the
two-extension. The other product convention exchanges the
notation for the factors. The symbol ⊠ denotes external tensor
product over k.

Indeed the image of the period is

    0 → V⊠S → column 1 → column 0 → V⊠S → 0,

where column i means L e_i. In degree two the external product
formula for Ext gives just two summands,

    Ext²_B(V,V)⊗k,              End_B(V)⊗k t,

since Ext¹_D(S,S)=0. Restrict to the top row, meaning evaluate
at the left vertex 0. It gives

    0 → V → E → F → V → 0,

so the first summand is the product e f. To read the second
summand forget B and split both extensions over k. In column 1
the quotient copy of V in E maps by the identity to the subobject
copy in F, and the quotient in F goes back by the identity to
the subobject in E. Thus column 1 is V⊗P₀ ⊕ V⊗P₁. Column 0
is F⊗P₀. The first summand maps isomorphically onto the
subobject copy of V⊗P₀ there. Removing this split pair leaves
the original period tensored with V. Since End_B(V) embeds in
Endₖ(V), this determines the second summand. This proves (1).

The calculation also describes the columns without forgetting B.

* Column 0 is F⊠P₀.
* If the extension E splits on restriction to a subalgebra, then
  on that restriction column 1 is an extension of V⊠P₁ by V⊠P₀.
  Use a section of p_E at the top and i_F at the bottom for
  the submodule V⊠P₀. The quotient has the return arrow equal
  to the identity.

## Application to the two circles

Take B=R₁⊗R₂⊗R₁ᵒᵖ, V=R₁⊠M₂ with the commuting right R₁
action, E the external product of a bimodule self-extension
of R₁ with M₂, and F=R₁⊠Y for the self-extension Y of M₂.
The two induced classes on M₁⊠M₂ are x and y. Regard L as
a left R₁⊗R₂⊗D, right R₁⊗D bimodule. It is projective on
the right by the row calculation. Its functor takes Z⊠S
to Z⊠M₂⊠S naturally in Z. By (1) it sends the period on
M₁⊠S to t+xy, since tensor with M₁ over R₁ takes the two
top-row extensions to the indicated ones. Exactness here
follows from the right R₁ splittings.

After forgetting the right actions, E splits over R₁⊗R₂
because the bimodule extension of R₁ splits on the left. Thus
the columns give exactly (2) of [the elementary regular
test](2026-12-25-123234-two-syzygies-and-an-elementary-regular-test-for-the-change-of-period.md#1-statement). Those formulas and
(1) suffice for the whole construction. In particular one can
start directly from any two inputs in (1) of that note and
use this square and the unmodified second functor in the
ordinary triangular algebra there.
