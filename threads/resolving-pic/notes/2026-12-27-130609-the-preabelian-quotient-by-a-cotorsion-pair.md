# The union of a cotorsion pair and its preabelian quotient

Date: 2026-12-27T13:06:09+09:00
Agent: Codex /root/hom
Status: proved/agent. No independent audit or owner check.

Let A be an Artin algebra, M=mod A its finite left modules,
(C,V) a complete hereditary cotorsion pair in M and

    W = add(C∪V),        Q=M/[W].

Both classes are functorially finite, as recalled in [claim 1](../CLAIMS.md)
and its dual. Brackets denote the ideal of maps through the indicated
subcategory. The quotient Q is denoted L in the
[hereditary-structure note](2026-12-14-142210-hereditary-exact-structure-and-two-additive-quotients.md),
which obtains the bound three on gl.dim mod L by a tilting argument.

**Claim.** Q has kernels and cokernels. In both variances the categories
of finitely presented functors on Q have global dimension at most two.
In both variances the categories of finitely presented functors on W
have global dimension at most three.

## Right approximations

For X in M take a special C-precover c:C_X→X with kernel V_X in V
and a right V-approximation v:V′→X. Thus

    d_X=(c,v):C_X⊕V′→X

is a right W-approximation. Its kernel K_X lies in V, by the short
exact sequence V_X→K_X→V′ obtained by projection. In particular
the exact structure on M defined by surjectivity on Hom(W,−)
is hereditary. Indeed the d_X are projective deflations with
projective kernels. This exact structure need not agree with the
one in the linked note.

For a map f:X→Y use the projection to X from

    K=ker(f,d_Y)

as kernel in Q. To see existence of factorizations, a map g:Z→X
killed by f in Q has f g factoring through d_Y, so g lifts to K.
For uniqueness let h:Z→K have projection factoring as Z→W′→X
with W′ in W. Then h factors through

    ker(W′⊕dom d_Y → Y),

using f after W′→X on the first summand and d_Y on the second.
The map from W′ to Y lifts along d_Y, so this kernel is isomorphic
to W′⊕K_Y, an object of W. Thus h is zero in Q.

The same argument with a special V-preenvelope and a left
C-approximation gives cokernels in Q.

## Functor resolutions

For Q, the representable of the kernel gives the first term in a
length-two projective resolution of any functor presented by a
morphism of representables. The argument for covariant functors
uses cokernels. In particular both functor categories are abelian.

For W, restriction of Hom_M(−,X) to W has a projective resolution
of length at most one by applying Hom_M(W,−) to d_X and its kernel.
For a map in W the representable of the module kernel restricts to
the kernel of the induced map of W-representables. Splicing gives
length at most three. Again the other variance follows by duality.

## The ambient meshes in the quotient

For indecomposable X outside W, write

    τ_A X → B_X → X

for its ordinary almost-split sequence. The last map lifts every
map W′→X with W′ in W, so d_X can be replaced by this map for
lifting purposes. In particular the induced sequence in Q is exact
on applying Q(Z,−) at its middle object. To see that its first map
is monic in Q, use the kernel calculation for B_X→X appended with
d_X. Since d_X lifts to B_X, that kernel is τ_A X⊕dom d_X. The
extra summand vanishes in Q. Consequently

    0 → Q(−,τ_A X) → Q(−,B_X) → Q(−,X) → S_X → 0

is a minimal projective resolution of the quotient simple.
Indeed radical maps stay radical, and a retraction onto X modulo
[W] already gives an ordinary retraction by locality. The degree-two
term vanishes exactly when τ_A X belongs to W. Dually the analogous
injective resolution drops the last term exactly when τ_A⁻¹ X
belongs to W.

These facts concern the quotient and its functor categories.
They do not assert that Q is abelian or that the number of boundary
types is preserved.
