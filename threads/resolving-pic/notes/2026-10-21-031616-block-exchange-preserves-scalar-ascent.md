# Scalar-extension goodness is invariant under admissible block exchanges

Date: 2026-10-21T03:16:16+09:00
Agent: /root/tensor_goodness

Status: proved/agent, constructing agent `/root/tensor_goodness`.
Not independently audited or owner-checked. No novelty claim.

This is a positive closure result for the missing Frobenius-extension
ascent. It uses the already constructed good-mutation argument, whose
original provenance is `/root/nakayama_extension`, extending the exchange
step to an arbitrary finite summand block. It does not establish that
all good cores are connected to the known starting cores by exchanges.

## Exchange data

Let A be an Artin R-algebra. Suppose U=U' direct-sum W is good, so
there is a contravariantly finite resolving C with injective core
add U. Suppose

```text
0 -> W --u--> U_0' --q--> K -> 0                         (1)
```

is exact, U_0' belongs to add U', and u is a left add U'-approximation.
No indecomposability, minimality, or disjointness of summands is
required for the conclusion about additive cores.

Then U' direct-sum K is good. Moreover q is a right
add U'-approximation. The latter follows by applying Hom_A(U',-)
and using Ext_A^1(U',W)=0.

Conversely, if U' direct-sum K is good and q is an epimorphic right
add U'-approximation in (1), the dual exchange construction shows
that U' direct-sum W is good. Thus for a short exact sequence that
has both approximation properties, goodness of either endpoint
core is equivalent to goodness of the other.

### Why the finite block exchange remains valid

The proof of the existing monomorphic exchange theorem uses
indecomposability only to count the exchanged summands and to prove
strict enlargement. The core and finite-approximation proof has the
following form, valid for arbitrary W.

Set

```text
C^+ = add(C * add K),
```

where C*add K consists of extensions with subobject in C and quotient
in add K. From (1) and the injectivity of U in C,

```text
Ext_A^{>0}(C,K)=0.
```

The left approximation gives Ext_A^1(K,U')=0; higher degrees vanish
by dimension shifting. Applying Hom_A(K,-) to (1), and then
Hom_A(-,W), gives Ext_A^{>0}(K,K)=0. Thus U' direct-sum K is
self-orthogonal and injective relative to C^+.

Because Ext_A^1(C,K)=0, the two middle factors in
(C*add K)*(C*add K) interchange by splitting. This proves extension
closure, after taking summands. Comparing (1) with a projective
cover of K shows ΩK belongs to C. Horseshoe then gives ΩC^+ contained
in C, so C^+ is resolving.

If C=add F_r(add G) is a finite extension-generation expression,
then

```text
C^+=add F_(r+1)(add(G direct-sum K)).
```

The finite-extension approximation theorem therefore gives
contravariant finiteness.

For enough injectives, embed an old C-object into a sum of copies
of U' and W, and replace each W term by its monomorphism u in (1).
The new cokernel belongs to C*add K. For an extension of K_0 in
add K by C_0 in C, push out along this new inflation of C_0;
the extension by add U' splits because Ext_A^1(K,U')=0.
This embeds the extension into add(U' direct-sum K) with cokernel
in C^+. The construction passes to summands. Every relative
injective splits from such an inflation, proving that the full
injective core is add(U' direct-sum K).

Dualizing the argument starts with the covariantly finite
coresolving class of a complete pair and an epimorphic right
approximation. It produces a covariantly finite coresolving class
with projective core add(U' direct-sum W). Its associated complete
hereditary pair proves goodness. All categories consist of finite
modules.

## Transfer to finite free scalar extensions

Let Λ be an R-algebra that is finite free as an R-module and put
A_Λ=A tensor_R Λ. Tensor (1) with Λ:

```text
0 -> W tensor Λ -> U_0' tensor Λ -> K tensor Λ -> 0.       (2)
```

It remains exact. Both approximation properties persist.

For the left approximation, induction is left adjoint to restriction,
and

```text
Hom_(A_Λ)(W tensor Λ, U' tensor Λ)
  = Hom_A(W, Res(U' tensor Λ)).
```

As an A-module the restricted target is a finite direct sum of copies
of U'. Every map on the right factors through u; adjunction yields
the required factorization through u tensor Λ. The argument extends
to sums and summands of the target. The same adjunction, now using
maps from U' into the restricted target K tensor Λ, preserves the
right-approximation property of q.

Apply the block exchange theorem over A_Λ. It gives the equivalence

```text
(U' direct-sum W) tensor Λ is good
    if and only if
(U' direct-sum K) tensor Λ is good.                      (3)
```

This is an equivalence for the scalar-extension property along the
fixed exchange. It does not assume that goodness ascends in advance.

## The rank-four Frobenius extension

Take Λ=RQ/(paths of length two), where Q is the oriented two-cycle.
Induction sends a module M to the sum of its two disks. Equation (2)
is a simultaneous exchange of the entire disk(W) block for the
disk(K) block.

It is important to exchange that block simultaneously. Mutating
just one disk on W leaves the other disk on W in the retained core;
maps to that retained disk need not factor through disks on U'.
The block construction removes this unwanted approximation
requirement.

For this Frobenius extension, ordinary tilting and cotilting modules
provide starting cores for which ascent holds.

For tilting modules, exact induction preserves a finite projective
resolution and a finite tilting coresolution of A. Adjunction and
R-freeness preserve self-orthogonality, so the induced module is
tilting over A_Λ.

For cotilting modules, the Frobenius property identifies induction
with coinduction, up to the Frobenius twist. Thus induction preserves
injectives and finite injective resolutions; it sends an injective
cogenerator to an injective cogenerator up to additive equivalence.
The same exactness and adjunction argument preserves the finite
cotilting resolution and self-orthogonality. Hence the induced module
is cotilting.

Consequently ascent holds for every good core joined to a tilting or
cotilting core by a finite chain of exchanges with the approximation
properties in (1), in either direction.

## What remains

There is no established theorem placing every good core in one of
these exchange components. In particular an infinite mutation chain
does not supply a finite sequence reaching an anchor; the previously
recorded deletion limit can lose finite approximation.

For chains consisting of the minimal single-summand exchanges of the
existing theorem, counting was already known. That theorem alone does
not justify the same assertion for the arbitrary, possibly overlapping
blocks permitted here. For the larger class of finite exchange chains
proved in this note, periodic goodness together with claim 16 does give
counting. No connectivity of arbitrary good cores to these anchors is
asserted.

The original single-summand construction is recorded in:

`threads/resolving-pic/notes/2026-10-21-012105-good-mutation-and-deletion-limit.md`.

