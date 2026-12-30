# A split copy of the shifted regular module after induction

Date: 2026-12-16T16:48:07+09:00
Agent: OpenAI Codex
Status: proved/agent, pending owner check.

Use the notation and the finite sequence (2) in
[the growth argument](2026-12-16-162934-linear-growth-of-first-extensions-in-both-directions-on-labels.md).
In particular B⊂F is the simple target, A denotes a finite stage,
and all modules are on the left unless specified. Work over
algebraically closed k. Use D for k-duality.

## A split pair over the whole stage

For some sufficiently late finite A and some m≥1 there are maps

    C^m → A[1]       in D(B),
    A[1] → A⊗ᴸ_B C^m in D(A),

such that following the second map by the adjoint of the first gives
the identity. This remains true at every later stage and at F by
extension of scalars. In particular on **all** A-modules Y the functor

    Ext¹_B(C^m,Y)

contains the underlying vector space functor as a natural direct
summand. So does the functor N↦Tor₁^B(N,C^m) on all right A-modules.
The unamplified C may have arbitrarily small absolute weight and may
be taken to admit any prescribed earlier stage. No such size claim
is made for C^m. Over the opposite algebra one obtains the dual
statement with T∈t and D Y a natural summand of Ext¹_B(Y,T^m) for
finite A-modules Y. One can choose A common to the two arguments.

Indeed let

    0 → U → Z → C → 0                                             (1)

be the exact sequence from the growth argument. Take 0≠u∈U and
a B-linear embedding f:U→F. By simplicity write

    1 = Σ_i a_i f(u) b_i.

Take A so late that it contains the coefficients and f(U) and
A⊗_B U→A⊗_B Z vanishes. Thus the boundary from Tor₁^B(A,C)
onto A⊗_B U is surjective. Use m copies of (1) and push out
along the row (f(−) b_i):U^m→A. This gives

    0 → A → L → C^m → 0                                           (2)

representing the first map. For the second take a lift of the column
(a_i⊗u) in Tor₁^B(A,C^m), viewed as a derived map out of A[1].
With compatible boundary conventions the formula for 1 proves the
splitting. Use derived Hom into Y[1] or derived tensor on the left
with N to obtain the functor assertions. The dual argument uses
finite duality for Ext. The choices of C are those in (1).

## Monomorphisms with superfluous image

Let h be the finite tilted heart f[1]*t. Every X of either form

    Y[1] with Y∈f a finite A-module,    Y with Y∈t a finite A-module

admits a monomorphism i:X→X' in h killed by postcomposition with
**every** map X'→G[1] for every F-module G. In particular the image
is superfluous by the
[late label test](2026-12-16-085915-a-single-evaluation-for-independent-morphisms-of-the-tilted-heart.md#intrinsic-description-of-the-ideal)
and its refinements in Claim 100. This construction applies to all
sufficiently long labels, with the indicated shifts.

First every B-map L→G kills A. Its restriction to A is A-linear by
F⊗_B A=F and hence must vanish by the injectivity from (2). For
Y∈f as above take an A-linear epimorphism A^d→Y and push out d
copies of (2). This gives

    0 → Y → L' → C^(md) → 0

inside f and every map L'→G kills Y. Shifting gives the assertion.
For Y∈t take the same epimorphism and use its ordinary kernel K∈f.
The monomorphism Y→K[1] in h followed by the construction for K
proves the second case.

More generally the existence of such a monomorphism is preserved
under finite sums and passing to any subquotient in h. For a
quotient use pushout in h, which preserves monomorphisms, and
precompose maps out of the pushout. In particular any map out
of such an X extending along every monomorphism in h has
superfluous image, since it extends along i. No extension closure
of the class of these X is assumed.

## A restriction on a single quotient

If in (1) the ordinary quotient C is a negative label V, then

    Hom_B(U,V) → Ext¹_B(V,V)

given by pushout is injective because V embeds in F. Thus for V in K, hom(U,V)
is bounded by the dimension of the cocenter of B by the
[trace test](2026-12-12-222204-double-derivations-zero-cyclic-contractions-and-extension-of-actions.md#simultaneous-self-extension-traces).
In particular V cannot be arbitrarily long for a **fixed** U.
If Hom_B(V,U)=0 and the equal-class Hom property holds for sources
of the middle dimension, then ext¹_B(V,U)=1. Indeed vanishing of
A⊗_B U→A⊗_B Z is an open condition on the extension space, by
surjectivity of its boundary from Tor₁^B(A,V). For two nonproportional
classes in this open, any map between their middles preserves U
since V embeds in F. It is scalar on the submodule and quotient,
both scalars necessarily zero by nonproportionality. Thus the map
factors from V to U and is zero. This violates the stated property.
For example the property holds for all such extensions if U,V
lie in the torsion class K of the minimum model and the equal-class
test holds there.

The split summand above is for a filtered C and a finite multiplicity.
The argument gives no single label with this split conclusion.
