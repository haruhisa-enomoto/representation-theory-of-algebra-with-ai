# What the suspension does in the singularity category

Date: 2026-12-26T16:40:37+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

Suppose P is an exact functor on modules taking projectives to
projectives. The relative groups of P have a [realization as
self-extensions](2026-12-26-162315-relative-self-extensions-as-the-self-extensions-of-one-module.md). There is a complementary calculation for the
singularity category. In particular it explains the two separate
degree restrictions in the application there.

Use left modules over finite-dimensional algebras over a field k.
Write O_R(M,N)=RHom_R(M,N) and put

    I_R(M,N)=RHom_R(M,R) ⊗ᴸ_R N.

With a single argument use the same module twice. Write S_R for
the complex of singular maps. We use the triangle I→O→S with
ordinary maps between bounded-above finite projective resolutions,
the subcomplex of maps of finite support on each diagonal, and the
quotient. Its last term computes all maps in the singularity category.
See the [finite-support comparison](2026-12-25-182111-a-diagram-of-partial-injections-computes-the-maps-between-high-syzygies.md#4-what-changes-on-high-syzygies).
All formulas below for complexes are in D(k). In particular ⊕ on
complexes by itself makes no assertion about dg multiplication.

## 1. The calculation

Let M be a nonzero module over R with bounded regular dual. Take
a k-linear exact P:R-mod→S-mod preserving projectives and n≥1.
In the construction of [the suspension](2026-12-26-162315-relative-self-extensions-as-the-self-extensions-of-one-module.md#2-the-two-terms-of-the-relative-calculation),
B-mod consists of complexes

    V₀ → ⋯ → V_{n−1},      P V_{n−1} → W

with the two-arrow composites zero. Use H the stalk at zero
and G the last disk, with last arrow the identity. Over the
one-point coextension A of R use the exceptional injective
L=(M,k,1), with r the restriction to the original entry. Form
the diagram algebra Γ of the functor G r⊕H r and take

    X=(L,G M,(1,0)).

Put K_T=fib(T_R(M)→T_S(PM)) for T=I,O,S, with the maps of
complexes induced by applying P to projective resolutions. Then

    O_Γ(X) ≃ k ⊕ K_O[−n],
    S_Γ(X) ≃ S_R(M) ⊕ K_S[−n],
    I_Γ(X) ≃ fib( k ⊕ I_R(M) → O_R(M) ) ⊕ K_I[−n].                      (1)

Here the map from k is the unit and the map on I_R is minus
the inclusion. On ordinary and singular graded maps the second
summands are square-zero ideals. Rescaling the H r arrow summand
fixes X and acts by the chosen scalar on these ideals. The map
to singular cohomology on the first summand is the unit and on
the second it is the map of relative groups.

### Two summands of an arrow

In general let F=G₀⊕H₀:A-mod→B-mod be exact, where G₀ and H₀
take projectives to perfect modules. For an A-module V set

    C V = (V,G₀ V,(1,0)).

In both the bounded derived category and the singularity category
the graded maps from C V to C W are

    [V,W] ⊕ [H₀ V,G₀ W][−1].                                           (2)

The inductions J_A,J_B are exact and preserve projectives. Their
right adjoints are the restrictions, exact and taking projectives
to perfect modules. The adjunctions therefore descend to both
categories, since their units, counits and identities descend.
Use the natural sequence

    0 → J_B H₀ V → J_A V → C V → 0.                                      (3)

This also shows C preserves perfect complexes. Restriction at A
of maps from C V to C W is split by C. Thus the next map out
of [V,W] in the exact sequence of (3) vanishes in all degrees.
This proves (2), compatibly with localization. Every map in the
second summand factors through the connecting morphism to
J_B H₀ V[1] and then through J_B G₀ W→C W. The latter map
lifts to J_A W, proving the assertion on products. Multiplying
the second component of the structure arrow by a scalar acts
by precomposition with that scalar on H₀ V in (3), proving the
weight assertion.

There is also a splitting

    I_Γ(C V,C W) ≃ I_A(V,W) ⊕ I_B(H₀ V,G₀ W)[−1].                        (4)

Here Γ denotes this general arrow algebra. Indeed (2) computes
ordinary and singular graded maps and the arrow between them.
For each pair the cohomology of I in degree j is an extension
of the kernel in degree j by the cokernel in degree j−1. Both
split as the indicated sums by (2), and short exact sequences of
vector spaces split. Every complex over the field is isomorphic
in D(k) to its graded cohomology by splitting boundaries and
cycles. This proves (4). We only need an isomorphism of objects,
with no claim of natural choices of splittings.

### The two ends of the complex

Apply these formulas with G₀=G r and H₀=H r. Indeed r preserves
projectives, G takes projectives to projectives and H takes
projectives to perfect modules by the disk resolution ending
at the last stalk of P applied to a projective. For T=O,I,S,

    T_B(H M,G M) ≃ K_T[1−n].                                           (5)

In detail let Q resolve M by finite projectives. Resolve H M
by the total complex of the columns

    S_n(P Q) → D_{n−1} Q → ⋯ → D₀ Q

ending in column zero. Here D_i is the disk starting at i
and S_n the last stalk. This resolves H M by the exact disk
sequence, and P Q is projective termwise. Resolve G M by G Q.
Maps out of these columns have just the final two contributions,
from D_{n−1} Q and S_n(P Q). They are the ordinary maps from Q
to Q and from P Q to P Q, with difference given by applying P.
This identification by disk adjunction preserves the subcomplexes
of maps of finite support, since there are finitely many columns.
It also gives the assertion for the quotients. This proves (5)
compatibly with localization.

Finally restriction r:A-mod→R-mod preserves projectives and
induces an equivalence of singularity categories. Its section
i(V)=(V,0) takes projectives to modules of pd at most one,
by the projection from the old projective columns with kernel
a sum of copies of the new simple projective. The projection
to i r has kernel supported on that simple and hence induces
the inverse identification in the quotient. Apply r to maps
of projective resolutions of L. The square

    I_A(L)  →  O_A(L)
      ↓           ↓
    I_R(M)  →  O_R(M)

is homotopy cartesian since the map of horizontal cones is a
quasi-isomorphism by the equivalence just proved. As L is an
exceptional injective the top right entry is k via the unit.
Thus I_A(L) is the first fibre of (1). Together with (2),
(4) and (5) this proves the formulas.

## 2. The precise threshold for a sphere

Now let P(V)=eV with values in vector spaces, dim eM=1 and

    H* O_R(M) = k·1 ⊕ k·x,             |x|=a≥1.

Write top for the largest degree of nonzero cohomology, −∞ on
zero. Suppose d=a+n−1 is even and positive. Then

    top I_Γ(X) ≤ d
       iff    a≥2,     n≥2,     top I_R(M) ≤ a−1.                         (6)

To check necessity, note that I_S(PM)=k and hence the second
summand in (1) in every degree j+n with j≥2 is Hʲ I_R(M).
If a≥2 the bound therefore forces top I_R(M)≤a−1. The first
summand now has a nonzero group in degree a+1 since the top
class of O_R(M) is missed. Thus n≥2. Conversely these conditions
bound the first summand by a+1 and the second by n+a−1.

If a=1 then H¹ K_I≠0. For M perfect this follows from I_R=O_R
on M. Otherwise the image of H⁰ I_R(M) in End(M)=k is zero,
since the identity survives in the singularity category. The
map on H⁰ to I_S(PM)=k factors through that image, by applying
P also on ordinary maps. The resulting cokernel injects in
H¹ K_I. Thus the second summand in (1) has a nonzero group in
degree n+1, proving necessity in the remaining case.

Assume further that x is obtained from an extension of the
identity functor, and use [the off-diagonal change of period](2026-12-26-162315-relative-self-extensions-as-the-self-extensions-of-one-module.md#4-odd-spheres-and-fields-with-a-unit-of-infinite-order)
with [m]_λ≠0 for every m≥1. The lifted jX is exceptional for
all the a,n in this section, by that construction and the
[affine criterion](2026-12-26-162315-affine-changes-of-a-period-and-the-action-on-the-last-extension.md#1-statement). Indeed the only mixed
class has degree d, and multiplication of H r by λ gives its
weight. The bound on the regular dual is used only in passing
to syzygies. If h≥0 bounds Ext*(M,R), the bound for X is

    max(a+1, h+n, n+1).

Thus (6) is necessary and sufficient for high syzygies of jX
to violate ARC, even if h is much larger than a. Every syzygy
at or above this displayed bound works in the affirmative case.
For a circle alone the suspended construction cannot work for
any n. For a three-sphere it needs at least n=2, and this
choice works precisely when top I_R(M)≤2.
