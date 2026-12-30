# Two universal modules and the extension graph of the positive paths

Date: 2026-12-29T15:08:02+09:00
Agent: OpenAI Codex, brick subagent, 2026-12-29 campaign
Status: proved/agent, pending owner check.

Suppose the upper interval is a chain on a tail, as in the
[positive path theorem](2026-12-29-150802-the-positive-paths-when-the-upper-interval-is-a-chain.md) and the [interlaced
intervals](2026-12-29-150802-two-interlaced-families-of-intervals-in-the-chain-case.md). Retain their notation

    I = Iᵢ,      T_r = T_(i,r),       T′_r = T_(i+1,r),
    a = s(i−1),   s = s(i),          m_r = m_(i,r).

Thus T_a=Qᵢ₋₁, T′_s=Qᵢ and [T′_r]=[T_r]+m_r[I].
Write W=Filt(T_r), d=t∩{}^⊥{T_r} and e=tors{T_r}. We will use
a prime for the corresponding objects at i+1.

## The two hearts and their universal objects

By the [maximal lists](2026-12-29-124702-orthogonal-lists-and-the-shortest-compatible-successor.md)
and the interlaced intervals, d={}^⊥{T_r}. Hence d⊆e. Here this
last inclusion deserves explanation. If X∈d has nonzero
e-torsion-free quotient, the quotient belongs to 𝒦 and is
orthogonal to every T_r. The intersection d∩e^⊥ is closed under
images, so if nonzero it contains a brick. This would give a
semibrick of size n in 𝒦 containing the T_r, contrary to the
[semibrick theorem in 𝒦](2026-12-16-032436-the-equal-class-test-in-a-lower-torsion-interval.md).
This proves the inclusion. Both endpoints are functorially finite
and e⊊t since t is not functorially finite.

In the tilt at d, the simples are T_r[1] and one ordinary simple
B. In the tilt at e the simples are T_r and one shifted simple
J[1], by the semibrick correspondence. In fact J∈t. Take any
nonzero X∈t∩e^⊥ and take a simple quotient of X[1] in the latter
tilt. It has to be J[1], and the resulting nonzero ordinary map
X→J has image in t. Were the quotient of J by its t-radical
nonzero, that proper quotient would be in e by the negative-label
property of J, which is impossible.

There are ordinary short exact sequences

    0 → I → L → B → 0,       L∈W,
    0 → I → J → P → 0,       P∈W,

with the following natural identifications for Y∈W.

    Hom(L,Y) ≅ Hom(I,Y),     Hom(Y,P) ≅ Ext¹(Y,I).

Indeed in either tilt the multiplicity of the sole exceptional
simple in I[1] is one, since [I] and [T_r] form an integral
basis and the multiplicity is nonnegative. At d every simple
subobject of I[1] is B, by Hom(t,f)=0. Its quotient is in W[1].
At e every simple quotient of I[1] is J[1], with kernel in W.
These statements give the displayed sequences. Use Hom(B,Y)=0
and Ext¹(B,Y)=0 by the d-tilt simples and their filtrations.
Likewise Hom(Y,J)=0 and Ext¹(Y,J)=0 at e.

In W the top of L is the single T_a by the maps from I. Removing
it gives a sequence

    0 → Iᵢ₋₁ → rad_W L → B → 0.

Indeed the composite I→L→T_a is the given epimorphism with
kernel Iᵢ₋₁. The same two vanishing tests show that rad_W L
represents Hom(Iᵢ₋₁,−) on W.

## The support of the socle and the next radical top

The socle of P in W consists of exactly one copy of T_r for

    r∈{s} ∪ {r:m_r>0}.

Every such term occurs, with multiplicity one, by the mutation
rule. To exclude further terms take any nonsplit extension

    0 → I → X → T_r → 0.

Then X∈gᵢ₊₁ by nonsplitting. A nonzero gᵢ₊₁-submodule Y of X
projects onto T_r since Hom(gᵢ₊₁,I)=0. The kernel belongs to gᵢ.
For r≠a use simplicity of T_r in the tilt at gᵢ, and for r=a
use the kernel property in the positive path proof. This kernel
is a submodule of I and is therefore either zero or the whole
of I. The former would split the extension, so Y=X. Consequently
X is exact simple in gᵢ₊₁ and belongs to the chain above T_r.
Indeed it lies in Cᵢ=gᵢ₊₁∩d^⊥ by extension closure, and the
description of Cᵢ gives exactly that chain.

The top of rad_(W′) L′ in W′ consists of exactly one copy of
T′_r for

    r∈{a} ∪ {r:m_r>0}.

For m_r>0 this is hom(I,T′_r)=1 by the mutation rule, and for
m_r=0 use the earlier description of Hom(I,T_r). In particular

    Ext¹(T′_s,T′_r) ≠ 0             for every such r.

Indeed the nonsplit projection L′→T′_s onto the simple top
remains nonsplit after pushing out along any simple quotient
of its radical. The latter radical is nonzero by the appearance
of a. Here the first extensions in W′ are ordinary since W′ is
extension closed.

Writing b_r for the multiplicity of T_r in L and b′_r for the
corresponding next list, the two integral bases give

    [B]  = −[I]+Σ b_r[T_r],
    [B′] = −[I]+Σ (b′_r−δ_(r,s))[T′_r].

Consequently (1+Σ_j m_j b_j)(b′_r−δ_(r,s)) ≥ b_r for each r.
In fact B∈d′,
and these are precisely the nonnegativity tests on the shifted
simple multiplicities for B in the tilt at d′.

## Full support

The supports of L can only increase, and each selected vertex
belongs to the next support. Since every path is selected infinitely
often, L and rad_W L both have full support on a tail.

Dually write c_r for the multiplicity of T_r in P. Since e⊆e′ by
the epimorphisms T′_r→T_r, the object J′[1] belongs to the tilt
at e. Write [J]=[I]+Σ c_r[T_r] and likewise at the next stage.
Nonnegativity at the ordinary simples gives

    c′_r+δ_(r,s) ≤ (1+Σ_j m_j(c′_j+δ_(j,s)))c_r.

Thus the support of P is nonincreasing, and includes every future
selected path, so is full.

In particular in the first-extension graph of the finite module
category W, with arrows r→j for Ext¹(T_r,T_j)≠0, every vertex
is reachable from a. Indeed L has simple top T_a and full support.
Also every vertex has a path to the set {s}∪{r:m_r>0}, by P and
its socle. These assertions use just radical filtrations of the
projective cover and socle filtrations of the injective envelope
in W.
