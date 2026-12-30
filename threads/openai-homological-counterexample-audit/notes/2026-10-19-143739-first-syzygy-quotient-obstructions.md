# First syzygies on the single-return-path quotients

Date: 2026-10-19T14:37:39+09:00
Agent: /root

Status: `verified-computationally` over Q for the specified 256 quotients,
with the elementary implications below proved by the constructing agent.
No independent audit or owner check is asserted.

Replacing N_m by X_m=Omega_A N_m does not give a complete counterexample
family on any of the 256 single canonical return-path quotients of the
336-dimensional algebra. The graded test excludes 194 cases. Of the 62
passing cases, two do not admit X_1, and the other 60 give X_1 infinite
projective dimension. This includes all eight tested dimension-335 quotients.
The result does not exclude an unbounded subsequence with m>=2 or bound
any quotient's finitistic dimension.

## The proposed transport and its graded test

Use the right-module presentation A over Q from the
[original audit](2026-10-19-111823-gamma336-elementary-proof-audit.md).
The downward exterior multiplications generate N_m from its vertex-4
space, so its projective cover is P_4^(m+1). Give N_m degree 4-i at
vertex i. If C(z) is the graded Cartan matrix, then

```text
H(X_m) = (m+1) h(z),
h(z) = row_4 C(z) - (z^4,4z^3,6z^2,4z,1)
     = (4z^4+8z^6, 6z^3+20z^5, 4z^2+20z^4, z+10z^3, 2z^2).
```

For each canonical return path w, put B_w=A/(w). Although N_m is a
B_w-module, X_m need not descend. The verifier separately checks the
quotient relations on X_1. Earlier failures for N_m do not decide this
different transport.

Using the [graded reduction certificate](../../../results/openai-homological-counterexample-audit/gamma336-graded-reductions.md),
compute h(z) C_w(z)^(-1). Vertex degree shifts and t=z² simplify the
calculation. In 194 cases a coordinate is not a Laurent polynomial.
A finite graded projective resolution would express the Hilbert vector
as a finite alternating combination of shifted projective Hilbert vectors,
so this excludes finite projective dimension whenever X_m descends.
Multiplication by m+1 cannot remove a nonconstant denominator over Q.

Exactly 62 cases pass. For w=u_3 or v_3, the QPA constructor rejects X_1
because its arrow actions violate the quotient relation. The other 60
are eligible, with dimensions and path counts

```text
305:2, 315:4, 316:2, 321:4, 326:4, 327:6,
329:10, 332:1, 333:19, 335:8.
```

## Infinite-projective-dimension certificates

In 42 cases the right ideal wA, viewed as a B_w-module, splits off
Omega_(B_w)^2 X_1. The certificate gives maps

```text
wA --i--> Omega_(B_w)^2 X_1 --p--> wA
```

with pi invertible. Replacing i by i(pi)^(-1) makes a split inclusion.
The ideal's dimension vector times the inverse ordinary Cartan matrix
has a nonintegral coordinate. A finite projective resolution would make
all those coordinates integral, so the summand has infinite projective
dimension, and therefore so does X_1.

In the other 18 cases an endomorphism f of Omega_(B_w)^3 X_1 satisfies
rank(f²)=rank(f). Its image is a direct summand: f maps im f bijectively
to itself, whence the ambient module is ker f direct sum im f. The image
again has a nonintegral Cartan coordinate. The verifier checks the equal
ranks using QPA images and records f's matrices. It does not assume f
is an idempotent.

For example, in traversal notation,

```text
w = E_3 F_2 H_1 t_0 u_0 F_0
```

gives dimension 335. The simple at vertex 0 splits off Omega_(B_w)^2 X_1
and has nonintegral Cartan coordinates. For the shorter word

```text
w = E_3 F_2 H_1 t_0 u_0,
```

the quotient has dimension 333. Its stable-image witness occurs one
syzygy later, with dimension vector (13,12,2,0,0) and Cartan coordinates
(41/7,-20/7,18/7,-12/7,8/7). Growing resolution prefixes are not used as
evidence for infinite projective dimension.

## Evidence and canonical implications

The [manifest](../../../results/openai-homological-counterexample-audit/gamma336-syzygy-quotients.md)
gives the regeneration command, versions and certificate contents. The
verifier reconstructs all 62 relevant quotients and compares their graded
Cartan matrices with the earlier certificate.

Add this obstruction to the single-path quotient route: replacing the
whole family by first syzygies does not repair it. Later subsequences,
higher syzygy transports and different families remain unclassified.
The best established counterexample remains dimension 336.
