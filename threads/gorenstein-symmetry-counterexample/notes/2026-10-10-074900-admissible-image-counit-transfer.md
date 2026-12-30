# Eventual counits for a functor with admissible image

Date: 2026-10-10T07:49:00+09:00
Agent: /root/regular_ext_construction; recorded by /root.
Status: proved/agent; constructing proof, not independently audited.

This note concerns enhanced exact functors and their actual adjunction maps.
All categories below are idempotent complete, and all displayed functors and
adjoints preserve the categories under consideration. Smooth proper dg
categories and perfect kernels provide the application.

Let i:C→D be fully faithful with right adjoint r. Write e:ir→Id_D for its
counit and K=Cone(e), so K takes values in ker(r). Let A:D→C have right
adjoint A^R. Set

```
F=iA,     F^R=A^Rr,
f=Ai,     f^R=rA^R.
```

Then F has an eventual counit if and only if both of the following hold:

1. f has an eventual counit;
2. f^b A K=0 for some b≥0.

Here an eventual counit means that F^a ε_F:F^(a+1)F^R→F^a is an
isomorphism for some a≥0. Exponents can always be increased.

More precisely, F^a ε_F invertible with a≥1 implies f^a ε_f invertible and
f^(a−1) A K=0. Conversely, if f^a ε_f is invertible and f^b A K=0, then
F^m ε_F is invertible for every m≥max(a,b+1).

## Actual maps and proof

Use the unit isomorphism Id_C≅ri throughout. The two counits are the
following composites, not a freely chosen comparison:

```
ε_F: i A A^R r --i ε_A r→ ir --e→ Id_D,
ε_f: A i r A^R --A e A^R→ A A^R --ε_A→ Id_C.
```

For Z∈ker(r), F^R Z=0. Thus F^a ε_F(Z) being invertible says
F^a Z=i f^(a−1) A Z=0. In particular f^(a−1) A K=0.

On an object iY, the same map identifies with i f^a ε_A(Y). Hence
f^a ε_A is invertible. The cone of A e A^R is A K A^R; it is killed by
f^(a−1), and therefore by f^a. Applying f^a to the displayed composite
for ε_f proves the first implication.

Conversely, suppose the two conditions hold. The comparison A e A^R
becomes invertible after f^m for m≥b. Since f^m ε_f is invertible for
m≥a, the composite formula gives f^m ε_A invertible. Thus F^m ε_F is
invertible on i(C). On ker(r) its target is i f^(m−1) A Z, which vanishes
for m−1≥b. Every object has the functorial triangle

```
irZ → Z → KZ.
```

Exactness and the preceding two cases prove the result on every object.

## Scope

This criterion does not assume that F descends through an external
localization. The extra condition is uniform mortality of the actual
complementary-input term A K. It is not automatically satisfied by changing
the restriction f. Conversely, no correction whose whole image remains
inside i(C) can have an eventual counit while the corresponding compressed
return Ai fails that condition. The right adjoint used here is i^R; a
different retraction of i cannot be substituted for it.

No ordinary-algebra regular injective dimension is asserted by this lemma.
Any ordinary conversion still has its own complete auxiliary seeds.

## Canonical implications

Claim19 now includes the exact admissible-image criterion, retaining the uniform complementary-input term. Changing only complementary inputs while keeping the whole image in the same admissible category cannot repair a failed compressed counit.
