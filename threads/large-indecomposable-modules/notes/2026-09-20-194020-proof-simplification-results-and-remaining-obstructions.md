# Simplification of the prescribed-dimension theorem

Date: 2026-09-20T19:40:20+09:00
Agent: GPT-6
Status: program handoff at diminishing expected simplification gain.
Mathematical evidence: the linked new proofs and the generic-field bound below are proved/agent; no independent audit or novelty certification.

The starting background is the representation theory of finite-dimensional
algebras. The field remains algebraically closed for the full theorem, and
modules are left modules. The target is the existence of an indecomposable
of every prescribed infinite k-dimension. Preservation of all Kronecker
indecomposables and reflection of all isomorphism classes are unnecessary
for this target.

## The complete shorter route

The [shorter proof](2026-09-20-194020-prescribed-dimensions-by-permutation-covers.md) realizes every infinite dimension and retains residue
endomorphism algebra k with a uniform nilpotent-radical bound. Its finite
structural inputs are unchanged: the socle-pair quotient, a finite concealed
subcategory of a torsion-free cover, or a monomial algebra with a band.

Both distributive cases now use the same descent lemma for a brick with finite
support and no isomorphic nonidentity translate. The band is placed in a
finite permutation cover. One source carries the two noninvertible Kronecker
arrows; all other chosen cycle arrows are identities. This makes the source
intrinsically distinguished and rules out nonidentity translate isomorphisms.
The regular cover is built directly from permutations completing the arrow
labels. No intermediate nonregular cover or normal-core argument is needed.
Monomial relations allow unused arrows to act by zero, so the embedded cycle
does not need to be full.

Relative to the 21-page r25 manuscript, the mathematical obligations removed
are the arbitrary endomorphism-ring version of the transport lemma, the
construction and use of retractions on all rectangular Hom spaces, the
separate treatment of simple-projective summands, and cancellation of their
arbitrary multiplicities. The matching-quiver argument, primitivity, and
rotation/reflection analysis are also absent. The finite strict concealed
embedding extends by the ordinary Hom limit formula, so an explicit proof
of the two-extension formula on arbitrary modules is unnecessary here.

This is a simplification of the full dimension proof. It does not prove the
stronger embedding theorem of r25, which remains supported by its existing
proof. It also does not give a covering-free proof: it chooses the common
covering argument because that argument is shorter for the present target.
The descent lemma and the basic finite-cover idea already occur in the
September 6 proof. The substantive changes are the simpler construction of
the finite cover and the elimination of work required only by the stronger
theorem. No novelty claim is made for the descent lemma.

The proof note is about 2,000 words, including the stated external inputs and
source/provenance discussion. This is a mathematical length comparison, not
a claim about the page count of a revised manuscript. A new readable paper
would still need an introduction and appropriate explanations of the finite
structural inputs. The live manuscript has not been edited.

## What the finite-information route achieved

The [finite-control theorem](2026-09-20-194020-finite-nilpotent-control-extends-to-arbitrary-modules.md) shows that a uniform nilpotent ideal can be transported from finite modules to arbitrary
modules without repeating the matrix calculations in infinite dimension.
More precisely, compatible split Hom retractions with kernel ideal I and
I^n = 0 extend by finite restrictions, with the same bound. Finitely controlled
representation embeddings between finite-dimensional algebras satisfy this
criterion: if their finite control module is C and
(rad End(C))^l = 0, the control ideal has (l+1)-st power zero.

This provides a valid alternative when the finite control is available. It
does not make bare finite-dimensional preservation of indecomposability
sufficient. Nor has the required control for every representation-infinite
target been established here. Obtaining it directly would be a meaningful
new advance; establishing it through the same covering and word calculations
does not currently shorten the proof further.

The definition and inverse-interpretation result of Gregory–Prest were
checked in [arXiv:1411.3221v2](https://arxiv.org/abs/1411.3221v2), source lines 94 and 310–347. Their definition
of representation embedding only requires preservation on finite-dimensional
modules. The extension theorem recorded here is an agent proof, not a claim
that this stronger assertion was stated in that source or is new.

## A precise obstruction to elementary socle reductions

The outward-oriented affine E₆ tree, with three arms c → u_i → v_i, is
representation-infinite, as shown by the explicit one-parameter family of
bricks in the [obstruction proof](2026-09-20-194020-socle-reductions-miss-the-outward-affine-e6-algebra.md). Nevertheless all socle quivers
of all corner quotients are disjoint unions of Dynkin stars with at most
three edges. This remains true after forest contractions and iteration of
these operations. All radical-square-zero algebras obtained this way are
representation-finite as well.

Thus extending the socle-pair construction to the whole two-sided socle
quiver, or adding corners and forest contractions, cannot be a universal
replacement. This strengthens the practical obstruction beyond an example
where a particular pair of socle elements cannot be found. It does not rule
out other constructions in the same algebra.

## Why generic modules and matrix reduction are not a shorter proof yet

There is an elementary cardinal bound on the most direct generic-field
construction. Let L/k be a field extension and let M be a nonzero A-module
which is a finite-dimensional L-vector space with L-linear A-action. Choose
an L-basis of M and a finite k-basis of A. Let F be the subfield of L
generated over k by the finitely many entries of the action matrices.
If M₀ is the corresponding representation over F, then, as A-modules,

    M = L ⊗_F M₀ ≅ M₀^(B),

where B is any F-basis of L. Indecomposability forces |B| = 1, so L = F.
Since F is a finitely generated field extension of k,

    dim_k M ≤ max(|k|, ℵ₀).

Consequently varying a coefficient field in finite-rank generic modules
cannot by itself produce unbounded dimensions. This is a proved obstruction
to that construction, not to all uses of generic modules.

Bautista–Pérez–Salmerón, [arXiv:2406.03370v2](https://arxiv.org/abs/2406.03370v2), source lines 247–284, supplies
finite representation embeddings from minimal algebras and bounded principal
ideal domains over perfect fields. Over an algebraically closed field the
infinite minimal algebra in their stated alternatives is k[t]: the other
type has two coefficient fields k and one arrow, hence is representation-finite.
The displayed theorem concerns finite-dimensional modules. Their triangular
ditalgebra discussion at lines 486–508 does supply a nilpotent endomorphism
mechanism, but obtaining a shorter BT3 proof would additionally require the
appropriate large k[t]-modules and verified transport through all the
reduction and cokernel steps. Finite-dimensional k[t]-modules do not generate
all k[t]-modules by unions; for example k[t] itself has no nonzero finite-
dimensional submodule. The finite-source extension lemma alone does not
close this route.

The radical-filtration route also retains its separate realization problem:
a suitable graded module over gr A must be realized over the prescribed A.
The [higher-radical-layer note](2026-09-11-083921-transport-through-higher-radical-layers.md) already isolates this distinction.
One-relator group methods could replace the elementary permutation cover,
but would add group-theoretic input to a step now proved directly with finite
permutations. None of these alternatives currently gives a complete shorter
proof.

## Stopping assessment

The credible next steps now either recover a mechanism already present in the
short proof, prove a new universal control or realization theorem, or check
substantially more external machinery. Their expected simplification gain is
small relative to the complete proof now available. This is the reason for
returning under the owner's requested condition; it is not a theorem that
no shorter proof or different route exists.

The new arguments have been checked by the developing agent, including the
order of permutation multiplication, repeated words, parallel-edge cycles,
unused arrows between support vertices, the monomial relations, arbitrary
vertex dimensions, the finite-stage construction of Hom retractions, the
uniform finite-control bound, and the flag-family obstruction. No independent
mathematical audit or owner checking is asserted. The program remains owner-
authorized in this thread; no thread park or closure is inferred from this
handoff.

## Canonical implications

The current mathematical route is the prescribed-dimension proof by the
common descent lemma and permutation covers. The finite-control theorem is
independently reusable, and the socle and generic-field obstructions delimit
the alternative routes. The theorem remains proved/agent. The owner-authorized
program remains in the existing thread, with this investigation returning at
diminishing expected gain. No manuscript revision, thread park, or closure
is implied.
