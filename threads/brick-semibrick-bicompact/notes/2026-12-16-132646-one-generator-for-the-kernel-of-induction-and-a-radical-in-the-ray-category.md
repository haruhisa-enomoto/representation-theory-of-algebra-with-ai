# One generator for the kernel of induction and a radical in the ray category

Date: 2026-12-16T13:26:46+09:00
Agent: OpenAI Codex
Status: proved/agent, pending owner check.

Use the [single-negative stage calculation](2026-12-16-131821-the-ray-and-the-nonlifting-extensions-at-a-single-negative-simple.md).
In particular U is the negative S-simple, the T_j are the
positive ones, D=Tors_B(T_j), W=Filt_B(T_j), g is the negative
of the dual row of U, and X is the indecomposable tilting module
of class g. Use the two-term conventions there. We have an
embedding U⊂Q⊆N, where Q is an S-module and a positive label,
L=Q/U is supported on the T_j and N[1] is the unique shifted
simple of H_D. We write A for the quotient of S deleting U.
No bound on the dimensions of the basic forms of S is needed.

## Statements

The kernel of induction on ordinary modules is a torsion class
with just one generator up to sums and quotients,

    {V : S⊗_B V=0} = Fac X =: J.                                (1)

Inside D the pair (J,W) gives the ordinary torsion decomposition.
In particular for a positive label P at the original cut,

    P is lost at S  iff  P is a proper quotient of some T_j.     (2)

Thus every lost positive label has dimension strictly smaller
than the largest positive simple of S.

There is also a description internal to W. Write B_X for the
positive simple at the smaller completion of X. In the unique
nonsplit extension W₀ of B_X by N one has W-submodules

    0 ≠ Z_U ⊊ Z_Q ⊆ W₀,         Z_Q/Z_U ≅ L,
    Z_U = ker(Z_Q → S⊗_B Z_Q) ⊆ rad_W Z_Q.                       (3)

Here rad_W denotes the intersection of the kernels of the
maps to the simples of W. The restrictions of the projection
W₀→B_X to Z_U and Z_Q are onto with ordinary kernels U and Q.
Hence the projection onto B_X is surjective already on the
W-radical of Z_Q.

## Induction and the two torsion classes

By adjunction induction kills V iff there are no maps from V to
any S-simple. This uses the existence of a simple quotient for
a nonzero finite module. In particular the kernel contains Fac X.

Suppose V is killed. Then Hom_B(V,N)=0 since N is filtered by U
and the T_j. If V has a nonzero D-torsion-free quotient Z, the
object Z[1] in H_D admits a simple quotient. It cannot map to any
T_j, so we get a nonzero map Z→N, impossible. Thus V∈D. In H_D
the only possible top of V consists of copies of N[1], as the
other simples are T_j. Its projective cover there is a sum of
copies of X. Ordinary cohomology in degree zero preserves the
epimorphism, proving (1).

For Y∈D take the quotient by its J-radical. It still belongs to
D and has no maps from X, so in H_D it is filtered by the T_j.
Conversely W receives no maps from X. This gives the torsion
decomposition.

For a positive label use the [unit criterion](2026-12-15-235429-the-largest-stage-acting-on-one-label-and-a-quadratic-bound.md).
Loss is equivalent to membership in J and thus implies membership
in D. Any positive label in D receives a nonzero map from some T_j
by the description of the right perpendicular of D. This map is
onto by relative simplicity. In the case of loss it is proper.
Conversely **every** proper ordinary quotient of T_j is killed.
Otherwise the composite from T_j to its induction would give a
nonzero map to an S-simple killing a nonzero kernel. Here one
composes the quotient and its unit with a simple quotient of the
induction, and uses that all maps from T_j to S-modules are
S-linear. This proves (2).

## The subobjects of the middle

We give the two-heart argument explicitly, using the method of
the [two bricks of a ray](2026-11-28-190530-almost-split-sequences-and-the-two-bricks-of-a-silting-ray.md)
and the [submodule description](2026-11-28-192401-submodules-of-the-semistable-middle-and-kronecker-families-in-degree-two.md).
The class J is functorially finite since X is τ-rigid. It contains
the dual regular module for sufficiently late S by (1), since that
module belongs to t and cannot map to any sufficiently long label.
Thus H_J=J^⊥[1]*J is again a classical tilting heart. The module X
is projective there. Indeed on J use Ext-projectivity and on
J^⊥[1] use projective dimension at most one.

The T_j[1] are simple in H_J. For a nonzero quotient, ordinary
cohomology gives a map T_j→V with V∈J^⊥ and cokernel in J, with
quotient object V[1]. This map is injective since every proper
quotient of T_j lies in J. Some map from V to an S-simple is
nonzero by (1), and is nonzero on T_j by the cokernel condition.
Hence it splits the inclusion by S-linearity on T_j. The cokernel
belongs to both halves and vanishes. The remaining simple B_X
belongs to J since J≠0 and a nonzero object of J has a simple
subobject in H_J, necessarily unshifted. It is the simple top
of X since Ext¹_B(X,T_j)=0. It follows that

    Hom_B(B_X,W)=0=Ext¹_B(B_X,W)           for W∈W.             (4)

Use (1) for Hom and the distinct simples B_X,T_j[1] for Ext.

For V equal to U,Q or N, V belongs to D^⊥ by the preceding
stage calculation. In H_J the object V[1] has B_X multiplicity
one by the projective X and −g[V]=1. It receives no maps from
any T_j[1]. Hence its socle is B_X, and its quotient by that
socle is Z_V[1] for an object Z_V of W. This gives ordinary
nonsplit sequences

    0 → V → Z_V → B_X → 0.

In particular Z_N=W₀, and Ext¹_B(B_X,N) is one dimensional by
the socle calculation. The inclusions of U,Q,N induce inclusions
of their shifts in H_J since the successive ordinary quotients
belong to W⊂J^⊥. They identify the socles and thus identify
Z_U⊂Z_Q⊆W₀ with the asserted consecutive quotients.

Finally for any A-module V the sequences, (4) and the source
test at Q give natural identifications

    Hom_B(Z_Q,V) = Hom_B(Q,V) ≅ Hom_A(L,V).

They are induced by the quotient Z_Q→Z_Q/Z_U≅L. Induction of
every member of W belongs to mod A by right exactness and the
unit isomorphism on T_j. Adjunction therefore identifies this
quotient with the unit Z_Q→S⊗_B Z_Q. In particular all maps to
the T_j kill Z_U. This proves (3).

## Canonical implications

This strengthens the one-negative case of Claim 107. Use the
opposite assertion for a sole positive simple over a base with
the dual hypotheses. The opposite sign of loss at the same stage
is not covered by (2).
