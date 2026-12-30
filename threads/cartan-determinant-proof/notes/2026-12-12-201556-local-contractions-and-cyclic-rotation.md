# Local contractions, cyclic rotation and the bar Laplacian

Date: 2026-12-12T20:15:56+09:00
Agent: Codex
Status: proved/agent. No independent audit or owner check.

Use [the two reductions of the bar resolution](2026-12-12-193748-the-cartan-sign-from-the-two-ends-of-the-bar-resolution.md).
Let A be split basic of finite global dimension g, with vertex algebra
S and radical J. Juxtaposition of S-bimodules means tensor product over S.
Write Vₙ for n copies of J, Dₙ for the sum of diagonal corners of Vₙ,
m for radical multiplication and d for the open bar differential, starting
with +m on the first pair. On Dₙ take tₙ to be (−1)^{n−1} times right
rotation and b to be d with the additional signed last face
(−1)^{n−1}(aₙ·a₁)⊗a₂⊗...⊗a_{n−1}. Take b=d=0 at n=1.
Write Bₙ=im d_{n+1} in Vₙ. We use the same letters for restrictions
to the diagonal corners when working on Dₙ.

## A contraction on a fixed number of letters

Take r≥max(g+1,2). Choose an S-bimodule complement X_{r−1} of B_{r−1}
in V_{r−1}. Use

    Xᵣ = J X_{r−1},            Xₙ = Xᵣ V_{n−r}  (n≥r).

Each Xₙ complements Bₙ. Indeed, once Xⱼ complements Bⱼ with j≥g and
j≥1, d_{j+1} maps both J Xⱼ and Xⱼ J isomorphically onto Bⱼ by the
two reductions. Its kernel is B_{j+1} by the vanishing of Tor above g.

Define h on Vᵣ by

    h|Xᵣ = 0,        h d_{r+1}(x⊗a) = x⊗a    (x in Xᵣ, a in J).

It commutes with the ordinary left A-action on the first letter, since
Xᵣ is stable and d commutes with this action by associativity. Extend
h to Vₙ, n≥r, by leaving the last n−r letters alone. Then

    h|Xₙ = 0,        h d_{n+1}|X_{n+1} = 1,
    pₙ = d_{n+1} h  projects onto Bₙ along Xₙ,
    d h + h d = 1   on Vₙ for n>r.                            (1)

For the second identity only the merges within the initial r+1 letters
contribute after applying h. The others leave an initial word in Xᵣ.
The projection and contraction statements follow on the two summands.

In particular, for real or complex tensor product metrics coming from the
individual corners of J, each nonzero singular value of dₙ for n>r is
at least 1/||h|| when h is nonzero. Indeed, h supplies a right inverse
on the image of norm at most ||h||. If h=0 then Vₙ=0 for n>r.

Set

    P = (m ⊗ 1)(1 ⊗ h) : V_{r+1} → V_{r+1},

with m always merging the first two letters here. Extend by identities
at the right. Left A-linearity gives P=h m on V_{r+1}. Its image
is contained in X_{r+1}. It raises the radical power of the first
letter, so it is nilpotent. In sufficiently high lengths,

    d (1−P) = (1−P)(d−m).                                      (2)

Indeed d m=m(1⊗d) by associativity, and d−m=−1⊗d. Apply (1) on
the image of m in length at least r+1. In particular (2) holds in
lengths at least r+2.

## A factorization over the ground field

Compress rotation to Bₙ by Mₙ=pₙ tₙ|Bₙ for n≥r, on diagonal corners.
With z an indeterminate put Fₙ(z)=det(1−z Mₙ). For n>r one has

    det(1−[z·1+(1−z)P] tₙ) = Fₙ(z) F_{n−1}(z).                  (3)

Also, writing wⱼ for the fixed dimension of signed rotation on the
tensor basis over the rationals,

    det(−Mₙ) = (−1)^{w₁+...+wₙ} det C(A)                       (4)

as an identity in the ground field for n≥r.

For (3) put Kₙ=(b−d)h. Its image is contained in Xₙ. In fact its
only operation after h is the last face, which multiplies the first
letter of a word of Xₙ on the left. It kills Xₙ, so Kₙ²=0, and

    Kₙ=−P tₙ    (n>r),
    im b_{n+1}=(1+Kₙ) Bₙ   (n≥r).

The first equality uses the untouched last letter. For the second,
b h=pₙ+Kₙ maps onto the displayed graph. At length n+1 that graph
complements X_{n+1} and is killed by b since b²=0. Since h maps onto
X_{n+1}, this proves equality.

Write t=tₙ, K=Kₙ. The map (1−K)(1−t) sends Bₙ to Bₙ by
b(1−t)=(1−t)d. Consequently

    (1−K)t = [ Mₙ   E ]
             [ −K   G ]

in the decomposition Bₙ ⊕ Xₙ. For n>r, d:Xₙ→B_{n−1} identifies G
with M_{n−1}. In detail, b annihilates (1+K) Bₙ and on Xₙ agrees
with (1+K_{n−1})d by (1). Apply p_{n−1} to b(1−t)x=(1−t_{n−1})d x
for x in Xₙ. This gives d(1−G)x=(1−M_{n−1})d x. Finally multiply

    1−z t+(1−z)K

on the left by 1−K. The result is upper block triangular with diagonal
1−z Mₙ and 1−z G, proving (3).

For (4), let L(a,x)=d(a⊗x), R(a,x)=(−1)^{n−1}d(x⊗a) be the two
isomorphisms to Bₙ with x in Xₙ. Filter the first letter by radical
powers. The maps L and −t R have the same leading term −1⊗d.
That term is injective on the associated graded by exactness above g.
The projection pₙ respects the filtration by left linearity, so L and
−pₙ t R also have that same leading term. Thus (−pₙ t R)L⁻¹ is
unipotent. Now apply the sign formula of the linked note.

## An obstruction from translation-invariant states

Use real or complex tensor product metrics as above. Set
Δₙ=dₙ* dₙ+d_{n+1} d_{n+1}*. Suppose there are arbitrarily large
lengths with a unit vector of bounded Δₙ-energy, meaning that
⟨v,Δₙv⟩ stays bounded along that sequence. It would even suffice to
have energy o(n).

There are then positive linear functionals φₛ on the S-bimodule
endomorphisms of Vₛ with φₛ(1)=1 and

    φ_{s+1}(1⊗T)=φₛ(T)=φ_{s+1}(T⊗1).

For each S-bimodule map f:Vₛ→V_{s+1}, s≥1, these functionals satisfy

    φ_{s+1}( d_{s+2}(f⊗1) + f d_{s+1} − (m⊗1)(1⊗f) ) = 0.      (5)

In particular φ_{r+1}(P)=1 for every h as above, by (1). Thus a single
choice of h for which the largest eigenvalue of (P+P*)/2 is less than
one rules out bounded energy. Nilpotence alone does not imply this
eigenvalue bound.

Here are the estimates. With tensor powers of identity maps implicit,
sum the translates of f with alternating signs to get

    Hₙ = ∑_{i=0}^{n−s} (−1)^i 1^{⊗i} ⊗ f ⊗ 1^{⊗(n−s−i)}.

Then ||Hₙ||=O(√n). Indeed, expand Hₙ*Hₙ+H_{n−1}H_{n−1}*.
Pairs of disjoint operations cancel, since moving the operation on
the left past the one on the right changes the latter's position by
one. Overlapping operations have at most 2s+2 choices of relative
position in each product, and each term has norm at most ||f||².
Both products are positive semidefinite. Write T for the argument
of φ in (5). On Vₙ, for n>s,

    d Hₙ + H_{n−1} d
      = ∑_{i=0}^{n−s−1} 1^{⊗i} ⊗ T ⊗ 1^{⊗(n−s−1−i)}
        + 1^{⊗(n−s)} ⊗ (d_{s+1} f).

In fact merges strictly to the left of f cancel. A merge into the
first output of f from the preceding letter gives the negative term.
The other terms are the prefix commutator d(f⊗1)+f d at each position,
except at the last position where only d f remains. Taking expectations
against the given vectors bounds the left side in absolute value by
O(√n) times the square root of the energy. Divide by n. The averages
of the expectations of translates of any fixed local operator have
simultaneous subsequential limits by finite dimensionality at each
length and a diagonal argument. These limits give the required φ.
The two translation identities follow since end terms have vanishing
weight.

In the split real case det C=−1 would force such functionals for every
choice of metrics, by the bar Laplacian bound of the linked note. These
conditions use positive functionals, with no tracial condition assumed.
The lower bound in (1) is independent of length but need not reach the
threshold in the sign criterion by this argument.

## Canonical implications

Finite global dimension supplies a uniformly bounded contraction and a
local nilpotent correction to cyclic rotation. The conditional obstruction
(5) would have to hold in any split real counterexample. The factorization
(3) holds also over fields of positive characteristic.
