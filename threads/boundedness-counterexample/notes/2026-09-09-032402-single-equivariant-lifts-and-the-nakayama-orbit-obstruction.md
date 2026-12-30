# Single equivariant lifts: the Schulz stabilizer and the Nakayama-orbit obstruction

Date: 2026-09-09T03:24:02+09:00
Agent: /root and /root/gsc_n2; independently audited by /root/gsc_n2/tau_orbit_transport_audit and /root/boundedness_construction
Status: proved/agent. No Tachikawa or ARC counterexample.

The single-lift criterion is valid: nonmodular equivariantization can
in principle remove a nontrivial group representation in positive
self-Ext. It cannot do so for the standard nonzero-parameter Schulz
module. Every automorphism stabilizing that module acts trivially on
its one-dimensional first self-Ext, for every choice of implementing
isomorphism. In fact its nonsplit parameter extension lifts equivariantly
in every characteristic.

A separate general necessary condition is useful: a rigid equivariant
lift over a finite skew group algebra of a Frobenius algebra requires
the underlying module to have finite Nakayama orbit after extension
to an algebraic closure. This excludes every module with an infinite
geometric Nakayama orbit, without assuming Ext-finiteness.

## 1. The exact criterion for one lift

Let a finite group F act by k-algebra automorphisms on a finite-dimensional
algebra A. Write B=A skew F with elements a u_g and multiplication

```text
(a u_g)(b u_h)=a g(b) u_(gh).
```

An honest right B-module structure on a right A-module M is equivalent
to semilinear bijections theta_g satisfying

```text
theta_g(ma)=theta_g(m) g(a),
theta_g theta_h=theta_(gh),       theta_1=identity.
```

The right B-action is m u_g=theta_(g^-1)(m). Thus invariance of the
A-isomorphism class alone is not an equivariant structure: compatible
implementers satisfying the second line are required.

Suppose |F| is invertible in k. A B-projective resolution P of M
restricts to an A-projective resolution, since B is free as an
A-module. On Hom_A(P,M) put

```text
g.f=theta_g^M f (theta_g^P)^-1.
```

Its invariants are exactly Hom_B(P,M). Taking invariants is exact,
by averaging, so for every n>=0 there are natural isomorphisms

```text
Ext_B^n(M,M)=Ext_A^n(M,M)^F.                              (1)
```

They respect Yoneda products. Consequently, if A is self-injective,
M is nonprojective, Ext_A^{>=2}(M,M)=0, and the specified lift has
Ext_A^1(M,M)^F=0, that lift is a nonprojective self-orthogonal B-module.

Here B is self-injective, even without the nonmodular hypothesis.
The coefficient-of-identity map E:B->A gives the Frobenius-extension
isomorphism

```text
B -> Hom_A(B_A,A_A),       b |-> [x |-> E(bx)].
```

It is right B-linear for (f c)(x)=f(cx), and it is bijective by
the homogeneous unit basis. Coinduction sends the injective right
module A_A to an injective right B-module, proving right
self-injectivity; the left argument is identical. If the lifted
module were B-projective, restriction would make M A-projective.
Thus nonprojectivity also survives.

This would be a genuine Tachikawa II counterexample, and hence an
ARC counterexample, since Ext_B^{>0}(M,B)=0 for self-injective B.
No such invariant-free lift is constructed here. Scalar character
changes of an existing lift do not alter the conjugation action on
self-Ext: their scalar factors cancel between source and target.
For general modules, non-scalar changes of implementers need not
have this property. The calculation below includes all implementers.

## 2. The standard module and its exact self-Ext

Let q have infinite multiplicative order in k and set

```text
A_q=k<x,y>/(x^2,y^2,xy+q yx).
```

Write z=xy. The basis is 1,x,y,z, with yx=-q^-1 z and radical cube
zero. The functional ell(z)=1, ell(1)=ell(x)=ell(y)=0 is Frobenius,
so A_q is self-injective. Let lambda!=0 and let M(lambda) have basis
u,v with right action

```text
u x=v,       u y=lambda v,       v x=v y=0.               (2)
```

This module is nonprojective: A_q is local with four-dimensional
indecomposable projective, whereas M(lambda) has dimension two.
Its cover has kernel spanned by y-lambda x and z, isomorphic to
M(q lambda). Therefore

```text
Omega M(lambda)=M(q lambda).
```

A homomorphism M(alpha)->M(beta) sends u to a u+b v and must satisfy
a(beta-alpha)=0. Hence the Hom dimension is two for alpha=beta and
one otherwise. Restricting a map A_q->M(beta) to the kernel generator
y-alpha x multiplies its top-to-socle map by beta-alpha. The resulting
Ext table is

```text
dim Ext^n(M(alpha),M(beta))
  =delta_(beta,q^(n-1) alpha)+delta_(beta,q^n alpha), n>=1.
```

In particular

```text
Ext^1(M(lambda),M(lambda))=k,
Ext^n(M(lambda),M(lambda))=0                    (n>=2).  (3)
```

This is the classical Schulz example. The local source checked first
was Karin Erdmann, *Ext-finite modules for weakly symmetric algebras
with radical cube zero*, arXiv:1511.01418v1, source
`references/items/arxiv/1511.01418v1/source/arxiv-source.tex`,
lines 759–820. The source uses left modules, whose displayed syzygy
parameter is q^-1 lambda. The right convention and (3) are proved
above, consistently with the existing September 8 framing note.
The source's line-795 “or” is a typo: the proof assumes the parameter
lies outside the two-element exceptional set. The exact two-delta
formula here removes that ambiguity. No novelty claim is made.

## 3. Every automorphism and every stabilizer implementer

Any k-algebra automorphism preserves the radical and has the form

```text
phi(x)=a x+b y+c z,
phi(y)=d x+e y+f z,
```

where the linear matrix on the radical modulo its square is invertible.
The square-zero relations give ab=de=0, because
xy+yx=(1-q^-1)z and q!=1. Invertibility therefore leaves only
a diagonal or anti-diagonal linear part. The anti-diagonal part would
turn xy+qyx into bd(q-q^-1)z and would require q^2=1. Infinite order
excludes this. Hence every automorphism is exactly

```text
phi(x)=a x+c z,       phi(y)=e y+f z,
a,e!=0,              c,f arbitrary.                     (4)
```

Conversely each such formula preserves all relations and induces an
invertible map on the radical modulo its square, so is an automorphism.
No omitted higher radical terms exist since rad^2 A_q=kz.

On M(lambda), z acts as zero. A twist by (4) has normalized parameter
(e/a)lambda. Since the modules in (2) have distinct parameters up to
isomorphism, phi stabilizes M(lambda) exactly when e=a=t. Moreover
every invertible semilinear implementer for such phi has the form

```text
h(u)=alpha u+beta v,       h(v)=alpha t v,
alpha!=0,                beta arbitrary.                (5)
```

Indeed h preserves the radical kv; the x relation forces its displayed
coefficient on v, and the y relation forces a=e because lambda!=0.
These arguments classify all automorphisms and all implementers,
including non-scalar choices from End_A(M(lambda))=k[epsilon]/epsilon^2.

Every group action through this stabilizer does admit a coherent lift:
the linear scaling t_g is a character of the group, and the choice
theta_g(u)=u, theta_g(v)=t_g v satisfies the group law. The following
obstruction, however, applies to every coherent lift, not only this one.

## 4. A nonzero equivariant extension survives every stabilizer

Over R=k[epsilon]/epsilon^2 form the free rank-two R-module with action

```text
u x=v,       u y=(lambda+epsilon)v,       v x=v y=0.       (6)
```

Restrict scalars to k. Its epsilon filtration is an A_q-extension

```text
0 -> M(lambda) -> M(lambda+epsilon) -> M(lambda) -> 0.     (7)
```

It is nonsplit. Under the usual projective-cover description of Ext,
its class sends y-lambda x to v in the submodule. This is the
nonzero generator in the one-dimensional Hom from Omega M(lambda)
to M(lambda), and restrictions of maps A_q->M(lambda) to this
kernel are zero. Equivalently, an A-linear section would have to
send u to u+epsilon(a u+b v), v to v+epsilon(c u+d v); the x
equation gives c=0,d=a and the y equation then requires 1=0.

For any stabilizer (4) and any implementing matrix (5), the SAME
formula (5), now R-linear, implements phi on (6). The socle terms
c z,f z vanish, and equality of the two linear scalings t is exactly
what preserves lambda+epsilon. This gives a morphism from (7) to its
phi twist with the prescribed h on both end terms. Therefore every
stabilizer action on Ext_A^1(M(lambda),M(lambda)) fixes its generator.

If the chosen implementers form a coherent group action on M(lambda),
their constant matrices form a coherent action on (6) as well: the
same matrix identities hold over R. Thus (7) is an actual B-extension
of the chosen lift by itself. It cannot split over B, because it
does not split after restriction to A_q. We conclude

```text
Ext_B^1(M(lambda),M(lambda))!=0                           (8)
```

for EVERY coherent lift and EVERY finite group action stabilizing
the module. This conclusion does not require |F| to be invertible.
In the nonmodular case, (1)–(3) give more exactly
Ext_B^1=k and Ext_B^{>=2}=0. In modular characteristic we assert only
the nonzero first extension; additional group cohomology can occur.

## 5. A broader obstruction from the Nakayama orbit

Let A now be any finite-dimensional Frobenius algebra, with Frobenius
functional ell and convention

```text
ell(ab)=ell(b nu_A(a)).
```

For B=A skew F define

```text
ell_B(sum_g a_g u_g)=ell(a_1).
```

This is Frobenius in every characteristic. If a homogeneous coefficient
a_g is nonzero, multiplication by a suitable element in the inverse
group component detects it under ell_B, using nondegeneracy of ell.
Thus the associative pairing is nondegenerate on both sides.

The resulting Nakayama automorphism satisfies

```text
nu_B restricted to A = nu_A.                            (9)
```

For a in A and b u_g, both ell_B(a b u_g) and
ell_B(b u_g nu_A(a)) vanish unless g=1. In that component their
equality is exactly the Nakayama identity for ell. Uniqueness in the
nondegenerate pairing proves (9). The group need not preserve ell,
and no formula for nu_B(u_g) is needed.

Over an algebraically closed field, every rigid B-module X is fixed
up to isomorphism by Aut(B)^0. Its twists are rigid and hence have
open orbits in the module variety of fixed dimension. The inverse image of the open module orbit under the algebraic
twisting map Aut(B)→Rep_dim(X)(B) is an open subgroup. It therefore
contains Aut(B)^0, which fixes the isomorphism class of X. Since Aut(B) has finitely many components,
every automorphism sigma has a positive power fixing X. This is the
open-orbit ingredient already checked in BC claim 85 and its evidence
note [Rigid heads and twisted tails](2026-09-09-002438-rigid-heads-twisted-tails-and-terminal-tor.md),
Section 3.

Apply it to sigma=nu_B and restrict to A, using (9). A rigid lift
therefore requires

```text
M_(nu_A^s) ~= M for some s>0.                            (10)
```

Over an arbitrary field, the same necessary condition holds after
extension to an algebraic closure: rigidity and all the displayed
algebra structures base change. This geometric finite-orbit statement
is sufficient to exclude the parameter families below; no descent
of a chosen isomorphism is needed. There is no characteristic
restriction on (9) or on this rigidity obstruction.

For A_q and ell(z)=1, direct comparison gives

```text
nu_A(x)=-q x,       nu_A(y)=-q^-1 y,
M(lambda)_(nu_A)=M(q^-2 lambda).                         (11)
```

Thus every nonzero-parameter Schulz module has an infinite Nakayama
orbit, even after extension of scalars. This separately excludes a
rigid lift for every finite group. Tensor products of such modules
over tensor products of the corresponding Frobenius algebras are
also excluded: the product Nakayama automorphism shifts each nonzero
parameter lambda_i to q_i^-2 lambda_i. The parameters are detected
by the separate relations y_i-lambda_i x_i on the module, so an
infinite-order q_i produces infinitely many distinct module types.
This argument does not require a finite group action to preserve
the individual tensor factors.

The general statement here is made for Frobenius A. Arbitrary
finite-dimensional self-injective algebras are covered by the skew
self-injectivity argument in Section 1, but a specified Nakayama
automorphism and the functional calculation in this section require
the stated Frobenius scope. No equivariant Morita reduction is assumed.

## 6. What remains available

Equation (1) remains a valid construction criterion for a different
honest equivariant lift. Taking one lift is materially different from
taking all character twists together in the earlier free-cyclic
Boundedness note: that larger collection recovers the whole original
Ext representation. But neither character choices nor arbitrary
stabilizer automorphisms suppress the Schulz extension, and the
Nakayama-orbit test excludes the broader infinite-orbit family.

A remaining candidate must therefore have finite geometric Nakayama
orbit and a coherent group action with genuinely invariant-free
remaining self-Ext. No existence, nonexistence, or reflexivity claim
is made for that remaining class.


## Canonical implications

The exact invariant criterion remains available, but every rigid lift
requires a finite geometric Nakayama orbit. All nonzero-parameter
Schulz modules and their stated tensor products are excluded for every
finite group action. The symmetric Liu–Schulz family is tested in the
[companion stabilizer note](2026-09-09-032402-liu-schulz-stabilizers-preserve-the-first-self-extension.md). No classical conjecture is resolved.
