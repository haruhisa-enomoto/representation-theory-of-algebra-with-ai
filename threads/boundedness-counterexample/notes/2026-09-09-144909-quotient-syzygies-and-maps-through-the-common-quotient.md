# Quotient syzygies and maps through the common quotient

Date: 2026-09-09T14:49:09+09:00
Agent: /root/quotient_middle/epi_audit, /root/quotient_middle, /root/parity_final_audit and /root
Status: proved/agent; independently audited, finalized by /root

All modules are finite right modules. Put p=m−2, q=p+1 and
B=k[x,y]/(xy,x^p−y^q), A=B^⊗m, Y=B/(x−y).
Let m≥5 and use the enlarged common quotient Q=Y^⊗m/(rad(Y^⊗m))²,
the modules U_i=B_i⊗Y_else, and E'_i=ker(U_i→Q). Write
D=2m−3 and c=D·2^(m−2). Every field is allowed.

No common-arrow diagram with these E'_i and the prescribed C_i can have
middle

```
M=P ⊕ (⊕_a Ω_A^(2d_a+1)Q) ⊕ (⊕_b Ω_A^(2e_b+1)U_{h_b}),
```

where P is projective, d_a,e_b≥0, and both sums are arbitrary finite sums.
There is no restriction on the colour maps M→E'_i, their epimorphy, or the
total cokernel.

## Restriction and the local action

Fix a colour j. Put N=B/(x−y²), and use the coinduced target
T_j=N_j⊗B_else. Restriction to B_j is exact and preserves projectives. Since

```
Res_j Q=Y⊕k^(m−1),
Res_j U_h is projective if h=j, and a sum of Y if h≠j,
```

the stable restriction of M is a sum of positive odd syzygies of k and
copies of Ω_B Y. Here Ω_B²Y≅Y.

For i≠j the restriction of E'_i is

```
Res_j E'_i=k^(m−1)⊕Y^(c−m).
```

For completeness, U_i restricts to Y^c. The natural epimorphism to
Res_j Q=Y⊕k^(m−1) has projective cover Y^m in the category of Y-modules.
Its kernel is k^(m−1)⊕Y^(c−m), which proves the decomposition. At i=j,
U_j is B_j-projective, so

```
Res_j E'_j=Ω_B Y⊕(Ω_B k)^(m−1)⊕projectives.
```

The necessary local facts are proved in Section 1 of
[the local-parity theorem](2026-09-09-143742-odd-syzygy-exclusion-and-colourwise-multiplicity.md):

* Ext_B^n(k,N) and Ext_B^n(Y,N) have dimension one in every degree.
* Every Ω_B^(2d+1)k→Y map acts zero on Ext_B^n(Y,N), for every n≥1.
* Every Ω_B^(2d+1)k→k map acts zero on Ext_B^n(k,N) when n is odd.
* Every Ω_B Y→Y and Ω_B Y→k map acts zero in every positive input degree.

The first odd-syzygy assertion uses the factorization through the socle
k→Y and the parity of its induced Ext map; the second follows because
this socle-induced map is onto in odd input degree. These are assertions
about all actual maps, not a chosen family of extension representatives.

## The whole-matrix rank bound

Let h_i(n) be the rank induced by any colour map f_i:M→E'_i on
Ext_A^n(-,T_j). By adjunction this is the rank of the restricted map on
Ext_B^n(-,N). When n is odd, every block vanishes for i≠j, so h_i(n)=0.
When n is positive and even, all Y-input blocks still vanish. Therefore
the entire map factors through the same (m−1)-dimensional k-input space:

```
h_i(n)≤m−1 if n is even and positive;
h_i(n)=0   if n is odd and positive.                 (1)
```

In particular the bound is independent of the number or orders of the odd
syzygies. Summing ranks source by source would give a weaker and unnecessary
multiplicity bound.

The probe dimensions are

```
e_j(n)=dim Ext_A^n(E'_j,T_j)=m,
e_i(n)=dim Ext_A^n(E'_i,T_j)=c−1  (i≠j),
```

for all n≥1. Since Ext_A^{>0}(C_i,T_j)=0, the necessary common-arrow identity
requires h_i(n−1)+h_i(n)−e_i(n) to be independent of i for n≥3. Its j-th
row is at least −m. By (1), every other row is at most

```
(m−1)−(c−1)=m−c.
```

But c=(2m−3)2^(m−2)>2m for m≥5. Thus m−c<−m, a contradiction.

The result excludes Ω_AQ in particular. It also explains why changing the
epimorphism J=Ω_AQ→E'_i cannot repair this middle, even though the separate
[epimorphism classification](2026-09-09-144909-deformed-epimorphism-kernels-for-the-enlarged-quotient.md) constructs
epimorphisms with nonisomorphic kernels.

## Odd-Q stabilization of the earlier odd-E' bound

The same proof allows arbitrary finite positive odd Q syzygies to be added
to the earlier middle made from positive odd E'_h syzygies, positive odd
U_h syzygies, and projectives. Let r_j count only the odd E'_j summands.
Under restriction to B_j, every added odd Q syzygy contributes only odd
k-syzygy outputs and copies of ΩY. These are exactly the output types
already supplied by off-colour odd E'_h summands. They vanish on every Y
input; in odd degree they also vanish on k inputs. In even degree their
combined contribution factors through the same (m−1)-dimensional k-input
space already counted in the whole-matrix estimate. Thus both prior bounds
remain unchanged:

```
h_i(n)≤m−1+r_j  for positive even n and i≠j,
h_i(n)≤m r_j    for positive odd n and i≠j.
```

Consequently the necessary inequality

```
(m+1)r_j ≥ (2m−3)2^(m−2)−2m
```

still holds separately for every j, regardless of the number or orders of
the added odd Q syzygies. At m=5 it still requires at least eight odd E'_j
summands of each colour.

## Every colour map must avoid factorization through add(Q)

Work over any field with m>=5, p=m-2, q=p+1, D=2m-3, and

    B=k[x,y]/(xy,x^p-y^q), A=B^(tensor m), Y=B/(x-y),
    U_i=B_i tensor Y_else, R=Y^(tensor m), Q=R/rad^2 R,
    E'_i=ker(U_i->Q), C_i=(B/xB)_i tensor (B/yB)_else.

Suppose a common-arrow diagram has omitted kernels C_i and cokernels E'_i,
and write f_i:M->E'_i for its colour maps. Then NO SINGLE f_i can factor
stably through add(Q). There is no restriction on M, on the other colour
maps, on the total cokernel, or on a transgression basis.

In particular, the obstruction applies whenever the i-th map is a finite
tuple of composites

    Omega^d Q -> Q -> E'_i,

using arbitrary end classes and degrees, together with maps through
projectives. It does not require natural operators or a common degree.
More generally it applies to arbitrary sources with such a stable
factorization. It does not assert that every map from a syzygy of Q has
this factorization.

### All maps Q->E'_i and their images

Put s_i=x_i^p=y_i^q and v_i=x_i^(p-1)+y_i^(q-1). In the symmetric
local algebra U_i, the ideal E'_i has quotient Q. Its annihilator has
dimension dim Q=m+1 by the nondegenerate associative Frobenius pairing.

The following m+1 linearly independent elements belong to this annihilator
and also to E'_i:

    a_0=s_i product_(l!=i)y_l,
    a_i=v_i product_(l!=i)y_l,
    a_l=s_i product_(h!=i,l)y_h, l!=i.

Indeed x_r and y_r both take a_r to a_0, while all other radical actions
on these elements vanish. The differences x_r-y_r and every radical
quadratic therefore annihilate their span, which is exactly what is
required by Q=R/rad^2 R. Their membership in E'_i follows from their
positive degree at least two, and their independence follows from the
tensor monomial basis. Consequently this span is the full annihilator.

Since Q is cyclic, every map g:Q->E'_i is uniquely determined by

    g(1)=t=lambda_0 a_0+sum_(s=1)^m lambda_s a_s.

There are no other maps to consider.

### A fixed free summand detects every such map

Fix j!=i, set c=D*2^(m-2), and write

    U_i=V tensor Y_j,
    V=B_i tensor (tensor_(l!=i,j)Y_l), dim V=c.

As a B_j-module, Q is the direct sum of its Y_j block on 1,y_j and
m-1 trivial blocks on y_s, s!=j. The coefficient space V has a
decomposition

    V=k*1 direct-sum k*x_i
       direct-sum sum_(l!=i,j) k*y_l direct-sum W,

where W contains x_i-y_i and all coefficient monomials of degree at
least two. Equivalently W is the kernel of the map retaining only the
constant coefficient and the linear coefficients after identifying
x_i with y_i. Thus dim W=c-m. The quotient U_i->Q is an isomorphism
on the 1*Y_j block, the top map on the displayed m-1 other Y_j blocks,
and zero on W tensor Y_j. Its kernel decomposes as

    Res_j E'_i = k^(m-1) direct-sum (W tensor Y_j).       (1)

Define coefficient vectors in V by

    sigma=s_i product_(l!=i,j)y_l,
    tau_i=v_i product_(l!=i,j)y_l,
    tau_s=s_i product_(l!=i,j,s)y_l, s!=i,j.

All these vectors lie in W: for m>=5 they have degree at least two.
They are linearly independent, so choose a basis of W containing them.
In particular sigma*Y_j is a FIXED free summand of (1), independent of g.
The annihilator basis takes the form

    a_j=sigma, a_0=sigma*y_j, a_s=tau_s*y_j, s!=j.

Thus every g has image entirely in the free part of (1), and

    g(1)=lambda_j sigma+lambda_0 sigma*y_j
                         +sum_(s!=j)lambda_s tau_s*y_j,
    g(y_j)=lambda_j sigma*y_j,
    g(y_s)=lambda_s sigma*y_j, s!=j.                   (2)

The Y_j source block therefore maps to sigma*Y_j by multiplication
with lambda_j+lambda_0*y_j, and to tau_s*Y_j by multiplication with
lambda_s*y_j. Each trivial source block maps only into soc(sigma*Y_j).
No source block maps into the k^(m-1) target summands in (1).

### The shared kernel and the contradiction

Use N=B/(x-y^2) and the coinduced probe T_j=N_j tensor B_else.
The local calculations in canonical note
[the local-parity theorem](2026-09-09-143742-odd-syzygy-exclusion-and-colourwise-multiplicity.md)
give dim Ext_B^n(Y,N)=1, and multiplication by y acts zero on this
Ext group in every degree. Coinduction identifies Ext_A(-,T_j) with
Ext_B(Res_j(-),N), compatibly with actual maps.

It follows from (2) that every induced map

    Ext_A^n(E'_i,T_j) -> Ext_A^n(Q,T_j)

depends ONLY on the projection to Ext_B^n(sigma*Y_j,N), a one-dimensional
space. The inputs from the k summands of (1) have zero pullback because
g has image in the free part. The inputs from tau_s*Y_j pull back by
multiplication with y_j, hence are zero. All remaining free summands
receive no map. Only the sigma*Y_j input can survive, either to the
Y_j source block or to its trivial source blocks by the socle inclusion.

In particular, all maps g:Q->E'_i have the SAME kernel subspace of
codimension one contained in their Ext kernels. This is a bound for
every finite tuple simultaneously, not a separate bound per component.
It holds in every positive degree and every characteristic.

If f_i factors stably through Q^r, its positive Ext action first applies
such a tuple and then the map induced by M->Q^r. Maps through projectives
have zero positive Ext action. Hence

    h_i(n)=rank Ext_A^n(f_i,T_j) <= 1, n>0.             (3)

The same canonical note gives, in positive degrees,

    e_i(n)=dim Ext_A^n(E'_i,T_j)=c-1,
    e_j(n)=dim Ext_A^n(E'_j,T_j)=m,
    Ext_A^(>0)(C_h,T_j)=0 for every h.

The common-arrow identity therefore requires, for every n>=3,

    c-m-1 = h_i(n-1)+h_i(n)-h_j(n-1)-h_j(n) <= 2.

This is impossible for m>=5. At m=5 the left side is 50, and it
strictly increases thereafter. This proves the statement for a single
factoring colour, with all other data unrestricted.

No common-arrow realization or Boundedness resolution is established.
No algebra computation or data output is used.

## Canonical implications

The odd-Q stabilization and the prohibition on maps through add(Q)
strengthen `boundedness-counterexample:104`. The odd stabilization was
independently proved by /root/quotient_middle and its child, /root,
and /root/parity_final_audit. Root proposed the common-input argument
for maps through add(Q); /root/parity_final_audit verified the fixed
restriction decomposition, and root checked the completed proof.
No common-arrow construction or Boundedness resolution follows. A remaining
syzygy construction must use extension classes whose colour maps do not
factor through add(Q); other quotients and other constructions remain open.
All evidence is mathematical proof. No algebra computation or data output
is used.
