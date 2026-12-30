# Connections on stage quotients and the direction of free arrows

Date: 2026-12-16T17:56:41+09:00
Agent: OpenAI Codex
Status: proved/agent, pending owner check.

Keep the stage A⊆F, M=F/A and double derivation d with
d(A)⊆A⊗ₖA from the
[one-sided multiplication theorem](2026-12-16-174942-double-derivations-are-inner-after-one-sided-multiplication.md).
Write d(a)=Σ a'⊗a'' for a∈A. Tensor products without subscripts
are over k.

## A connection

The formula

    ∇(x+A) = (π⊗1)d(x),       π:F→M

defines a left A-linear map M→M⊗F with

    ∇(m a) = ∇(m) a + Σ m a'⊗a''.                               (1)

In fact it intertwines all right A-endomorphisms c of M with
c⊗1. The difference is right A-linear by (1), so is zero by
Hom_{Aᵒᵖ}(M,F)=0. Here M is a union of finite right modules of
the negative dual sign and F a union of right modules of the
positive dual sign by [Claim 95](2026-12-12-213539-an-injective-epimorphism-to-a-simple-algebra-from-operators-on-long-labels.md).
The same formula shows that the connection on powers of M
preserves every finite right submodule of the negative dual
sign, by composing on the first tensor factor with the
projection modulo that submodule. These restrictions intertwine
all right A-maps among the submodules.

## Evaluating a double derivation

Suppose D U embeds in a finite power of the right module M,
with U a finite left A-module. For every z∈U there is w∈U⊗F
such that

    Σ a' z⊗a'' = a w − w a                (a∈A).                 (2)

Indeed apply the connection componentwise on the ambient power
of M. On its first output factor apply a linear functional
extending evaluation at z on D U. The resulting map D U→F
is w, by (1). This argument does not need a sign on U.

Suppose also that U embeds in a left F-module G on restriction
to A. Evaluating the first leg of d at z on G now gives a
derivation on all of F implemented by this same w∈U⊗F. In fact
the difference is a derivation zero on A, hence zero by ring
epimorphy. This also gives a short proof of the first-side
annihilator result, using G=F^m and projecting coordinates
whenever there is a joint embedding. For individual maps to F
one can instead just push (2) along the given A-map.

Use the analogous conditions on the other side, namely P
embeds in a power of the left module M and D P in a right
F-module H. For any linear map Z:P→U the extension of P by U
over A with cocycle

    a ↦ Σ a' Z a''                                              (3)

is split. Indeed take Z=z⊗λ for λ∈D P. On F the resulting
derivation evaluated in G⊗H has an implementer in U⊗H as
just proved, and one in G⊗D P by the opposite statement.
The implementer is unique since an invariant tensor in G⊗H
has first coefficients spanning a finite-dimensional left
F-submodule when the second coefficients are independent.
Thus the implementer is in the intersection U⊗D P. Now sum
over rank-one maps.

In particular (3) applies to each elementary pair P,U of
[Claim 92](2026-12-12-215101-elementary-extensions-and-the-loss-of-labels-in-the-simple-target.md)
at A by joint injectivity into powers of M and the embeddings
of the labels into F on the indicated sides. It even applies
when D U and P are finite submodules of powers of M generated
by copies of F on the respective sides. For instance a right
surjection F^m→D U dualizes to the required embedding of U
in a left F-module. Every element of the finite-rank image
sums of [Claim 122](2026-12-16-123618-finite-rank-operators-on-opposite-sides-have-zero-product.md)
lies in such a finite submodule, by taking finite sums of images.

## Free arrows

Let a=qap represent a free arrow from p to q in basic
coordinates of A. Use the extended path derivative d of
[Claim 97](2026-12-13-072229-free-arrows-detected-by-double-derivations-at-finite-stages.md#splitting-over-the-simple-target),
so d(a)=q⊗p. There are two cases.

* If a:pF→qF is split epic, then right multiplication by a
  is injective Mq→Mp. Indeed xa∈A for x∈Fq implies
  d(x)a+x⊗p∈A⊗A. Project the first factor modulo A and the
  second modulo Fa. Since p∉Fa by the strict comparison of
  Claim 97, x∈A. Thus a:pU→qU is epic for every U with
  D U embedded in a finite power of M. It is also epic on
  every quotient of every left F-module on restriction to A.
* If a:pF→qF is split monic, then left multiplication by a
  is injective pM→qM, by the opposite proof. Thus it is monic
  on every P embedded in a finite power of M, and on every
  A-submodule of a left F-module.

Consequently if the source simple embeds in M on the left,
the arrow must be split epic on F. If the dual of the target
simple embeds in M on the right, it must be split monic there.
The two embeddings cannot coexist at a free arrow. This
conclusion uses only the single indicated embedding at a time.
