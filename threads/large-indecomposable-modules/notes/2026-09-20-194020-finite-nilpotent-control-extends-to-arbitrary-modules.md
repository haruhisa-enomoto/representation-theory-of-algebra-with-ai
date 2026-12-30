# Finite nilpotent control extends to arbitrary modules

Date: 2026-09-20T19:40:20+09:00
Agent: GPT-6
Status: proved/agent; no independent audit or owner checking.
Scope: finite-dimensional source and target algebras over any field; no novelty assertion.

Let Λ,Γ be nonzero finite-dimensional k-algebras, and let F:mod Λ → mod Γ
be exact and k-linear. All modules are left modules. Suppose there are
k-linear retractions

    ρ_U,V : Hom_Γ(FU,FV) → Hom_Λ(U,V)

which respect composition and identities and satisfy ρ(Ff) = f. Assume their
kernels form an ideal I with I^n = 0 for one fixed n. Then the union extension
F̄:Mod Λ → Mod Γ has the same kind of retractions and the same nilpotence
bound. It preserves indecomposability, reflects all isomorphism classes,
and preserves every infinite dimension.

For a map f:F̄X → F̄Y and a finite U ⊆ X, choose a finite V ⊆ Y containing
the image of FU. Apply ρ_U,V to this restriction and then include V into Y.
Enlarging V does not change the result, because ρ respects composition with
F of inclusions. The same fact shows compatibility as U increases. These
maps therefore glue to ρ_X,Y(f). This construction respects composition:
choose successive finite stages containing the images of the finitely many
restrictions being composed. It is split by F̄.

If f lies in the new kernel, every such finite restriction lies in the old
kernel: its ρ-image followed by the injection V → Y is zero. Given n
composable new kernel maps and a finite U in the first source, choose finite
stages successively. The restricted composite is a product of n old kernel
maps, so is zero. Since F̄X is the union of its FU, the entire composite is
zero. No inverse-limit surjectivity is being assumed.

Exactness and preservation of sums follow from finite exact sequences and
their unions. The endomorphism retractions with nilpotent kernels give the
indecomposability statement, and applying ρ to an isomorphism and its inverse
gives reflection. If d = dim F(Λ), a presentation by Λ^(dim X) gives
dim F̄X ≤ d dim X. The split injection

    X = Hom_Λ(Λ,X) → Hom_Γ(FΛ,F̄X)

gives dim X ≤ d dim F̄X. These inequalities give equality in infinite
dimension.

## Finitely controlled embeddings provide a uniform bound

Suppose F is a finitely controlled representation embedding, with finite
control module C. Thus the complement of F Hom consists of maps factoring
through add C and is contained in the categorical radical. These maps form
an ideal I, so projection onto F Hom supplies the retractions above.
Here add C consists of direct summands of finite direct sums of C. A map
f:X → Y is in the categorical radical when 1_X − gf is invertible for
every g:Y → X.

No indecomposable summand of C is a summand of any FU: the corresponding
projection idempotent of FU would belong to I(FU,FU), hence to its radical.
Consequently any composite C → FU → C belongs to rad End_Γ(C). To check
this, decompose C into indecomposables; a nonradical entry between two
isomorphic summands would be invertible and make that summand a summand of
FU. If (rad End_Γ(C))^l = 0, then I^(l+1) = 0, because the l middle maps in
a product of l+1 maps factoring through powers of C all have radical entries.
The preceding theorem applies.

This supplies an alternative route whenever a finitely controlled embedding
from a finite-dimensional source with suitable large modules is known. The
existence of the required finite control for an arbitrary representation-
infinite target has not been established here. The theorem therefore does
not replace the structural covering and band input in the full proof.

Gregory–Prest, [arXiv:1411.3221v2](https://arxiv.org/abs/1411.3221v2), source lines 310–347, provides the precise
finite-control definition and a different construction of an inverse
interpretation functor. Their introduction at line 94 explicitly defines
representation embeddings by their finite-dimensional behavior. No assertion
of preservation of arbitrary indecomposables is imported from that definition.

## Why pointwise finite nilpotence is insufficient

Without a uniform bound, the successive finite stages in the proof above
need not stay in one endomorphism algebra. Nilpotence of each finite
endomorphism radical supplies no bound on these products. For example,
the inclusions k[t]/(t^m) → k[t]/(t^(m+1)) given by multiplication by t
are radical maps whose composites of arbitrarily large length are nonzero.
This example only shows the gap in a proposed inference from pointwise
nilpotence. It is not a counterexample to extending tensor representation
embeddings.

## Canonical implications

Record the finite-to-arbitrary transfer theorem and its finitely controlled
case as Claim 12. Its universal application to the full BT3 target remains
conditional on the required finite control; it does not replace the complete
structural proof.
