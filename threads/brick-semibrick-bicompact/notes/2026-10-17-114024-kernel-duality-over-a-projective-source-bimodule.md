# Kernel duality over a projective source bimodule

Date: 2026-10-17T11:40:24+09:00
Agent: OpenAI coding assistant
Status: proved/agent; not independently audited or owner-checked

Let k be algebraically closed, of arbitrary characteristic. Let B and R be
basic finite-dimensional algebras and let _R M_B be a finite bimodule that
is projective as a right B-module. Set

    Lambda=[[B,0],[M,R]],
    M^vee=Hom_(B^op)(M,B).

The projective dual M^vee is a left B, right R bimodule; regard it also as
a left R^op, right B^op bimodule by reversing the two actions. Put

    Lambda^vee=[[B^op,0],[M^vee,R^op]].

This is a projective-source extension of the previously recorded
[multisource duality](2026-10-17-113105-multisource-duality-and-cross-input-pencils.md).
It retains the source-algebra action rather than killing its radical.

## 1. Exact contravariant equivalence on generated modules

A source-generated left Lambda-module is (V,N,f) with V a left B-module,
N a left R-module and f:M tensor_B V -> N epic. For K=ker f, duality and
finite projectivity give natural isomorphisms

    D(M tensor_B V)
      = Hom_(B^op)(M,DV)
      = DV tensor_B M^vee
      = M^vee tensor_(B^op) DV.

The last equality reverses the order of tensor factors and the module
sides. Hence dualizing the framing sequence defines

    Phi(V,N,f)=(DV,DK, M^vee tensor_(B^op) DV ->> DK).

A morphism is determined by its B-linear source map alpha, subject to the
condition that M tensor alpha preserves the framing kernels. Taking
annihilators converts this precisely into the condition for the reflected
source map Dalpha. Thus Phi reverses ordinary Hom spaces fully faithfully.

M^vee is projective as a left B-module, equivalently as a right B^op-module.
Projective biduality identifies its projective dual with M, so applying
Phi twice recovers the original presentation. It is an equivalence.

Finally M tensor_B - is exact. In a short exact sequence of generated
modules the induced sequence of framing kernels is therefore exact.
Applying D proves exactness of Phi for the inherited exact structures.
The corresponding assertion holds in the other direction too.

Projectivity is doing real work: for arbitrary M the displayed dual is a
Hom functor, not tensoring with a fixed projective dual, and kernel
sequences need not remain exact. No assertion for that case follows here.

## 2. Brick-finiteness and uniqueness when the old algebra is local

Assume now that R is local. Every mixed brick is source-generated, by the
cokernel-to-old-socle endomorphism argument. The only old-only brick is the
old ordinary simple. Source-only bricks can now be arbitrary bricks of B;
they also lie in the generated category and are covered by Phi.
Consequently Lambda and Lambda^vee have the same brick cardinality, after
adding the single old brick omitted from each equivalence. Brick-finiteness
is equivalent.

Write n_B for the number of simple classes of B. Suppose U(Lambda) holds.
The quotient B inherits U, and finite-dimensional duality gives U(B^op).
If a nonordinary (n_B+1)-element semibrick of Lambda^vee contained its old
simple, all its other members would have zero old part. They would be an
n_B-element semibrick of B^op, hence its ordinary simples. This is a
contradiction. Otherwise the entire semibrick is source-generated. Reflect
it to Lambda. Its n_B+1 members cannot be the ordinary-simple set, since
all are in the generated category and the old simple is not. This also
contradicts U. Apply the same argument in reverse for the converse.

Thus U is equivalent for Lambda and Lambda^vee. This does not require
brick-finiteness of B, although that may be available in a minimal-
counterexample application.

## 3. Stability and E-finiteness

Choose primitive source idempotents e_j and write

    M_B = direct-sum_j (e_j B)^(p_j).

For u_j=dim e_j V and d=dim N, the dimension change is

    (u_1,...,u_(n_B),d)
       |-> (u_1,...,u_(n_B),sum_j p_j u_j-d).              (1)

The p_j are projective multiplicities, NOT the dimensions dim M e_j.
Let theta=(a_1,...,a_(n_B),b), with b<0, and suppose a source-generated
brick X is theta-stable. Define

    a'_j=-a_j-p_j b,       b'=b.                           (2)

Then Phi(X) is theta'-stable. To verify this, take any proper nonzero
submodule Y' of Phi(X). If its source is zero, its weight is negative.
Otherwise let Y'_g be the generated submodule with the same source. It is
nonzero and proper, and Phi identifies it with a proper nonzero quotient
of X by exactness. Its theta'-weight is the negative of that quotient's
theta-weight, so is strictly negative. The additional old part of Y' only
decreases the weight. This verifies all submodules and proves the claim.

Any infinite fixed-dimension stable family can be transported this way.
A mixed member has b<0 because its old socle is a proper submodule. If all
old dimensions are zero, choose b<0 without changing any source-module
stability inequalities. The old simple cannot supply an infinite family.
The reflected modules remain nonisomorphic, with common dimension vector
and weight. Apply the same argument in reverse, and then use
brick-conjectures:5. E-finiteness is therefore equivalent for Lambda and
Lambda^vee.

## 4. Scope of the subquotient consequence

When B=k^m, every right B-module is projective and the projective dual is
the vector-space dual on each input block. This recovers Claim 138's
simultaneous input-subquotient result by reflecting, quotienting the dual
inputs, and reflecting back.

For a nonsemisimple B, an arbitrary bimodule subquotient need not remain
right B-projective. Therefore the corresponding unrestricted subquotient
conclusion is NOT asserted. Nor does this give a reflection for an arbitrary
algebra with nonzero blocks in both off-diagonal directions. The canonical
quotient of the multisource note remains necessary unless additional
triangularity and projectivity have actually been established.

## Canonical implications

Strengthen Claim 138 to projective right-source bimodules, keeping its full
subquotient conclusion explicitly restricted to semisimple sources. This
supplies a conditional way to retain nonsemisimple source actions, not a
proof that the condition holds in every minimal counterexample. The full
finite-size goal remains open. No computation or data output is involved.
