# A saturation obstruction for diagrams with one prescribed composite

Date: 2026-12-27T14:39:36+09:00
Agent: Codex /root/hom, using the one-relation diagrams and the
projective-injective factorization of /root/winding.
Status: proved/agent. No independent audit or owner check.

Work with the one-relation diagrams X⇄U in the [construction of
/root/winding](2026-12-27-143936-dualizing-diagrams-with-one-prescribed-composite.md), with a:X→U, b:U→X and ba=q. Put t=ab, so t²=q t.
Use primes for target diagrams. For h:U→U' define

    n(h)=(b'h a, t'h+h t−q h),
    λ(h)=n(h(2t−q))=(q b'h a, t'h t+(q−t')h(q−t)).

Both are diagram morphisms and both images are ideals, since
precomposition and postcomposition transform the parameter by
the auxiliary components. In particular λ(1)=q²·1. The first
formula gives the ideal of maps through the projective-injective
disks L(V) with X=V, U=V⊕V, a=i₂, b=(1,q). In fact a map to
L(V) is given by an arbitrary u:U→V with pair
(u a,(u(t−q),u)ᵗ), and a map from L(V) to the target is given by
w:V→U' with pair (b'w,(w,t'w)). Their composite is n(wu).

The smaller ideal im λ has both finite factorizations required
in the [ideal criterion](2026-12-27-120140-ideal-quotients-of-exact-categories.md).
Indeed λ(h) factors through L(U') using the map with parameter
h(2t−q) into that disk. This map belongs to im λ by taking
the parameter (h,0)ᵗ in the definition of λ. Dually use
λ(h)=n((2t'−q)h), and the map out of L(U) with parameter
(2t'−q)h is λ of the parameter (0,h).

For the original componentwise exact structure the monicity
condition can fail. Take R(V)=(V,V,1,q), S(V)=(0,V,0,0). There
is a conflation

    R(V) → L(V) → S(V)

with first map (1,i₂) and second map (0,pr₁). The composite of
q·1_R with its inflation is λ of (1,0)ᵗ, while λ(h) on End(R(V))
is q² times the endomorphism determined by h. Thus as soon as q
acts nontrivially on V the inflation is no longer monic modulo
im λ, since q·1_V=q²h would give q·1_V=0 by nilpotence.
The deflation also fails to be epic, using q·1_S and the parameter
(0,−1) for λ from L(V) to S(V). This only excludes the original
conflations, since finite additional proper tests can exclude the
displayed conflation.

## The error in a general inflation

Write a componentwise inflation A₁→B in split coordinates on U,
with quotient A₂, so

    t_B = ((t₁,r),(0,t₂)),       r=a₁ b# + a# b₂

when the X-row splits as underlying modules and the off-diagonal
parts of a_B and b_B are a# and b#. Suppose h=(h₁,h₂)ᵗ is the
parameter of a map λ(h) from a diagram D into B. Suppose also

    t₂ h₂ + h₂ t = q h₂,       b₂ h₂ a=0.

These imply that λ(h) factors through A₁. After removing λ(h₁)
the remaining pair there is

    (q g a, r h₂(2t−q)),       g=b# h₂.

This pair factors as a sum of two maps through the R,S labels.
The first is (q g a, a₁g t), factoring via R(U) by (q a,t)
followed by (g,a₁g). For the remainder put s=b₂h₂. Then s a=0,
s t=0, and b₁a#s=−g(q−t) since b₁a#+b#a₂=0. This gives

    r h₂(2t−q)−a₁g t=(t₁−q)a# s.

Thus the remainder factors through S(U₁) by (0,a#s) followed by
(0,t₁−q). This computation does not establish saturation.
In general the X-row need not split, and without the two extra
displayed vanishings the error has further terms.
