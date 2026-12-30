# Intrinsic exact structure of the reflexive category

Date: 2026-09-13T17:23:52+09:00
Agent: /root
Status: proved/literature for the cited theorems; proved/agent for the examples and consequences

All modules are finite right modules over a finite-dimensional k-algebra.
Put C = ref A. The question concerns structure recoverable from C as an
additive category, without choosing its embedding into mod A.

## The general maximal exact structure

C is idempotent complete: summands of reflexive modules are reflexive.
Consequently it has a unique maximum exact structure E_max. Its conflations
are precisely the stable kernel–cokernel pairs: the kernel remains a kernel
after every pushout and the cokernel remains a cokernel after every pullback,
with these pushouts and pullbacks required to exist.

This applies to every weakly idempotent complete additive category; it is
not a property distinguishing reflexive categories. The precise source is
Septimiu Crivei, *Maximal exact structures on additive categories revisited*,
arXiv:1106.1606v1, main theorem at
`references/items/arxiv/1106.1606v1/source/arxiv-source.tex`, lines 352–355;
definitions at lines 129–139. Public source:
https://arxiv.org/abs/1106.1606v1. This version's theorem explicitly assumes
weak idempotent completeness, which is satisfied here.

Every additive equivalence preserves E_max, since it preserves the relevant
universal properties. Thus Yoneda extensions for E_max, its projective and
injective objects, and its bounded exact-category derived category are
invariants of the additive category. No claim is made that it always has
enough projectives or injectives, is Frobenius, or has nonsplit conflations.

If ref A is extension-closed in mod A, its inherited exact structure is
contained in E_max. Equality need not hold, as the example below shows.

## Hanihara's intrinsic characterization

Norihiro Hanihara, *Reflexive modules and Auslander-type conditions*,
arXiv:2412.19625v1, proves that C is quasi-abelian if and only if A satisfies
the two-sided (2,2)-condition. For finite-dimensional algebras, this means
that the first two injectives I⁰ and I¹ in each of the minimal injective
resolutions of A_A and of {}_A A have projective dimension at most one
on their respective sides.

Quasi-abelian means that all categorical kernels and cokernels exist,
kernels are preserved by pushouts, and cokernels by pullbacks. In this
case all kernel–cokernel pairs are conflations for E_max. In particular,
this is an actual structural property of the abstract category, and the
two-sided (2,2)-condition is preserved by reflexive equivalence.

The checked source is
`references/items/arxiv/2412.19625v1/source/reflexive.tex`:

- lines 149–156 define the (l,n)-condition; flat and projective dimensions
  agree for the finite modules at issue here;
- lines 409–421 give quasi-abelianity and the exact structure;
- lines 430–433 state the theorem, labeled `max`;
- lines 436–475 give the lemmas labeled `EX-ker` and `EX-coker`.

Public source: https://arxiv.org/abs/2412.19625v1.

The latter lemmas also describe how the intrinsic operations are computed:

ker_C(f) = ker_mod A(f),
coker_C(f) = (coker_mod A(f))**.

These formulas apply under the quasi-abelian hypothesis. More generally,
if C has all kernels they agree with ambient kernels, and if it has all
cokernels they are obtained by the stated double-dual formula. The
double dual is not asserted to be a reflexive reflector for arbitrary A.

For completeness, the same lemmas give the exact boundary for having
kernels: C has kernels if and only if ref A = Ω²(mod A). Here Ω² includes
all kernels of maps between finite projectives, allowing nonminimal
projective presentations. This is a categorical interpretation of the
second-syzygy condition, not a claimed new classification of algebras.

## A nonsplit intrinsic sequence between ambient projectives

Take the owner's example A = k(1 → 2 → 3)/J². By the
[earlier calculation](2026-09-13-163944-radical-square-zero-line-three.md),
ref A = proj A, with indecomposables

P₁ = [S₁ / S₂], P₂ = [S₂ / S₃], P₃ = S₃.

Let i:P₃→P₂ be the socle inclusion, and let f:P₂→P₁ be the composite
of the top quotient P₂→S₂ with the socle inclusion S₂→P₁. Then

0 → P₃ → P₂ → P₁ → 0

is a nonsplit short exact sequence in the intrinsic abelian category
C, although f is not an epimorphism in mod A.

Here is an elementary verification of the categorical structure being
used. Apart from scalar identities, the only nonzero maps between the
three indecomposables are i and f, and fi=0. For R=k(1→2), the three
indecomposable modules are its simple projective L₂, its length-two
projective U, and its other simple L₁. Their nonidentity maps are
L₂→U→L₁, again with zero composite. Sending (P₃,P₂,P₁) to (L₂,U,L₁)
and i,f to the inclusion and quotient gives a k-linear equivalence
C≃mod R. This establishes the intrinsic abelian structure and carries
the displayed sequence to the usual nonsplit short exact sequence.

One can also check the cokernel directly. The ambient cokernel of i is
S₂, whereas its categorical cokernel in C is S₂**=P₁. The ambient
cokernel of f is S₁≠0. There is no map P₁→P₂ splitting f, since this
Hom space is zero.

Every ambient short exact sequence between projective A-modules splits.
Thus the inherited exact structure on C is strictly smaller than E_max.
In particular, an object projective as an A-module need not be projective
for E_max: P₁ fails to lift its identity through the intrinsic deflation f.
The regular A-module, which contains P₁, is not projective for E_max either.

## The general category need not have kernels

Take B=k[x,y]/(x,y)². The [local-algebra proof](2026-09-13-164721-rigidity-criteria-and-auslander-correspondence.md#local-and-commutative-algebras)
establishes ref B=proj B. Multiplication by x is a morphism B→B with
ambient kernel J=(x,y). This kernel is not projective: B is local of
dimension three, so every finite projective is free, whereas dim_k J=2.

If a categorical kernel K→B existed in ref B, applying Hom_B(B,−)
would force this map to identify K with the ambient kernel J. This is
impossible. Hence even existence of all kernels is false without further
hypotheses. In particular ambient extension-closure (which holds here)
does not imply quasi-abelianity.

## Canonical implications

The intrinsic maximum exact structure is always available and is
automatically preserved by reflexive equivalence. The two-sided
(2,2)-condition has Hanihara's genuinely categorical characterization.
These statements do not identify the intrinsic exact structure with an
ambient inherited one, even when ref A=proj A. The explicit three-vertex
sequence records the distinction in an example already under discussion.
