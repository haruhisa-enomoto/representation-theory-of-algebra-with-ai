# Syzygy on the profile cone and derived equivalences

Date: 2026-12-20T17:18:36+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

Work with finite left modules over a nonzero finite-dimensional
algebra A over any field k. Use **outgoing** coordinates

    d_X(M)=dim_k Hom_A(X,M),        mass(d_X)=d_X(D_k A)=|X|.

Incoming and outgoing coordinates determine one another by
finite linear formulas as in [the translation note](./2026-12-20-145434-translation-on-limits-of-hom-dimensions.md).
Write K_A for the closed cone on C(A), equivalently the closure
of positive multiples of the d_X, allowing decomposables.
Including the finite points is important since even a large
syzygy can be a sum of copies of one small module.

**Theorem.** Minimal syzygy gives a continuous positive linear
map S_A:K_A→K_A by d_X↦d_{ΩX}. Any k-linear bounded derived
equivalence between A and B gives positive continuous linear
maps R:K_A→K_B and L:K_B→K_A and an integer m≥1 satisfying

    RS_A=S_B R,      LS_B=S_A L,       LR=S_A^m,       RL=S_B^m.       (1)

In particular for every real s>0 the cones of solutions
S_A d=s d correspond by linear homeomorphisms. So do the
spaces of two-sided orbits d_{i+1}=S_A d_i, with the product
topology and translation of indices. No finite global dimension
assumption is required.

## 1. Syzygy in coordinates

Index the simple modules by T and their projective covers
by P_T. Write δ_T=dim End(T). For d in K_A set

    p_d(M) = Σ_T d(T) hom(P_T,M)/δ_T,
    e_d(M) = d(M) − d(I) + d(I/M),            M↪I injective ambient.

Here the embedding into I need not be minimal. On d_X these
are hom(P_X,M) for a minimal cover of X and ext¹(X,M),
respectively. Applying Hom(−,M) to the cover sequence gives

    (S_A d)(M)=p_d(M)−d(M)+e_d(M).                                    (2)

This proves positivity and continuity on the stated cone.
In particular

    (S_A d)(T)=e_d(T)

on simples. We write Σ(A) for the set of s>0 admitting a
nonzero solution of S_A d=s d in K_A.

## 2. Cutting a derived equivalence

The stable-functor antecedent is Hu–Xi and
[Hu–Pan, Stable functors of derived equivalences](https://arxiv.org/abs/1512.06522v1),
Hu-Pan-20151218.tex lines 578–604, 682–687 and 716–727.
Their stable functors of nonnegative functors compose and
commute with syzygies. We need formulas for actual Hom sizes
that keep track of projective summands as well.

Say a derived equivalence F is positive here when it sends
modules to complexes with cohomology in degrees ≥0 and
projectives to complexes of projectives supported in degrees
≥1. Any given equivalence and its inverse can each be made
positive independently by composing with sufficiently large
negative shifts. Indeed the images of the projectives are
perfect, and there are only finitely many simple modules to
check for the cohomological bound.

For a module X take the minimal bounded-above projective
representative P of F X and put

    V_F X = coker(P^(−1)→P⁰).

This is well defined on isoclasses and respects sums. It is
the module in the triangle

    P_{≥1} → F X → V_F X → P_{≥1}[1],                                 (3)

using brutal truncation and vanishing of negative cohomology.
For F=[−n], n≥1, it is the actual minimal Ωⁿ X.

We claim d_X↦d_{V_F X} is continuous linear in the indicated
coordinates. For M a finite target module write

    h_j(M) = hom_{Dᵇ(B)}(F X,M[−j]).

Then

    hom(V_F X,M) = h₀(M)
                 + Σ_{j≥1} (−1)^(j−1)(hom(Pʲ,M)−h_j(M)).             (4)

Indeed the left side is the kernel dimension at Hom(P⁰,M)
in the complex computing these groups. Add to h₀ the rank
of the preceding differential obtained by descending recursion
from the uppermost term. By minimality, the multiplicity of
the projective cover of a simple T in Pʲ equals h_j(T)/δ_T.
And h_j(M)=hom_{Dᵇ(A)}(X,F⁻¹M[−j]) is a finite linear
combination of outgoing Hom coordinates, using an injective
resolution of the fixed bounded target and the kernel and
image dimensions at the specified degree. Only uniformly
bounded positive j occur because the possible upper bounds
on cohomology of F X are bounded on the simples. Thus (4)
extends the assignment positively and continuously.

## 3. Composition without projective error

For positive equivalences F,G we have on actual modules

    V_G V_F X ≅ V_{GF} X.                                             (5)

Indeed G sends the first term of (3) to a projective complex
supported in degrees ≥2 by the strict projective bound and
the finite term filtration. Take the cone of its map into
a minimal projective representative of GF X. The cone
represents G(V_F X). In degrees ≤0 its terms and differentials
are unchanged, and the differential from degree zero still
has radical image: it has zero component into the extra term.
Splitting off contractible projective summands cannot change
the minimal part through degree zero, since the adjacent
differentials there are radical. This proves (5).
The extra shift in the positivity assumption is what gives
this equality before passing to the stable category.

Use F and its inverse shifted independently as in §2, and
let m be the sum of the two shift lengths. Their composites
are [−m]. Equation (5) with these choices and with [−1]
gives (1) on finite modules, hence on the closed cones.
On the s-eigencone the inverse to R is s^(−m)L. On two-sided
orbits it is L followed by the inverse shift through m places.

## 4. The largest value

The set Σ(A) is relatively closed in the positive reals by
compactness of the mass-one slice, and bounded above by (2).
It is empty exactly in finite global dimension. Otherwise its
largest value is

    lim_n (max_T |ΩⁿT|/|T|)^(1/n),

with T simple, and this value is at least one. Indeed for
a short exact sequence the syzygy of the middle term at
each level is a summand of a module filtered by the two
corresponding syzygies, by a horseshoe resolution and
minimalization. Thus the maximum over simples gives the
operator bound in mass on all of K_A. The bounds are
submultiplicative and their limit in the formula is the
maximum of the limsup growth rates on the finitely many
simples. In infinite global dimension one simple has every
syzygy nonzero. The same positive averaging proof as for
[exponential growth under translation](./2026-12-20-145434-translation-on-limits-of-hom-dimensions.md#detecting-exponential-growth)
applied to that maximal-rate simple produces a nonzero
eigenprofile at the limiting rate. It uses only positivity,
a compact base and the upper exponential bound. The operator
bound excludes any larger value.

If all sufficiently high syzygies lie in add W for a fixed
finite W, every nonzero eigenprofile belongs to the finite
cone on the summands of W. One can take for W the sum of
the types actually occurring at and above that level, so
that minimal syzygy maps this finite cone to itself. The
eigencones are then the nonnegative eigencones of its
multiplicity matrix, since the finite rays are independent
by the almost split tests. For kQ/J² this is exactly the
matrix C e_i=dimvec rad P_i on vertex simples, including
zero columns at sinks.
