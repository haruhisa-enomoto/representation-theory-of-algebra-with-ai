# Recognition by kernels of diagrams on the canonical finite support

Date: 2026-09-13T23:07:17+09:00
Agent: /root
Status: proved/agent; an exact diagram reformulation of existing recognition,
not a new numerical classification or a finite decision algorithm.

The owner asks for a criterion avoiding the difficult direct examination
of ref_lf E for the canonical maximum E=ref_fp C. This note specializes
the earlier four-term recognition theorem to the intrinsic finite
injective support. It removes locally finite module quantifiers from
the statement and specifies the ordinary categorical kernels needed.
It does not claim that all kernel-existence questions in a large category
are easy to decide.

Throughout, categories are essentially small, Hom-finite, additive,
idempotent complete and k-linear over an arbitrary field k. Right
category-modules use P_X=E(−,X), P^X=E(X,−), and F*=Hom_E(F,E).
Finite presentation is denoted mod₁. Endomorphism multiplication is
composition. On the canonical maximum ref_fp E=proj E is automatic;
it is not an additional recognition condition below.

## Extract the finite subcategory

Assume E has finite injective support: the first two minimal injective
terms of all P_X and P^X, in the large module categories on both sides,
are finite sums of D P^U and D P_U using a common finite label set.
Let Σ be the set of labels that actually occur and put

    P=add Σ ⊆ E.

This is a canonical full subcategory. A larger finite set containing Σ
can also be used in the criterion; the minimal choice will recover the
minimum algebra. No realization object is chosen as extra input.

Consider a complex with all four terms in P:

    U₁ --a→ U₀ --b→ V₀ --c→ V₁.                         (1)

Test the following two sequences for every T∈Σ:

    E(T,U₁)→E(T,U₀)→E(T,V₀)→E(T,V₁),
    E(V₁,T)→E(V₀,T)→E(U₀,T)→E(U₁,T).                  (2)

The requirement is exactness at the two middle terms of each sequence;
no endpoint condition is imposed. Testing on Σ is equivalent to testing
on P. For a specified diagram, (2) consists of finitely many finite-
dimensional linear-algebra checks.

## Exact recognition using selected kernels

**Theorem.** Under finite injective support, the following are equivalent:

1. E≃ref A for some finite-dimensional k-algebra A.
2. Every complex (1) satisfying (2) has a categorical kernel of c in E.
3. Every complex (1) satisfying (2) has a categorical cokernel of a in E.
4. Every such complex has a factorization b=ιπ through some X∈E with
   π a categorical cokernel of a and ι a categorical kernel of c.

In the case E=ref_fp C these conditions are also equivalent to
ref_lf E=ref_fp E. No weak kernels, weak cokernels, or exact structure
are assumed. With the canonical choice of Σ, the resulting minimum
algebra is End_E(⊕Σ).

Thus a one-sided existence statement suffices: the right-end kernels
and the left-end cokernels are alternative tests, not two independent
requirements. A categorical kernel, not merely a weak kernel, is meant.

**Proof.** Put G=⊕Σ and A=End_E(G). The finite-support argument gives
fully faithful functors on both sides and a realization

    H=E(G,−): E→ref A,       proj A⊆H(E)⊆ref A,
    E(X,G)≅H(X)*,

identifying P with proj A. A finite support set containing Σ has the
same property: the unit maps for evaluation are isomorphisms on its
standard injectives and hence on the representables they copresent.

Condition (2) says exactly that the projective A-module complex H(1)
and its A-dual are exact at the middle two terms. Their middle image
M is reflexive. To see this, factor H(b) as U₀→M→V₀. The first
complex gives U₁→U₀→M→0 and 0→M→V₀→V₁. Dual exactness gives
a presentation V₁*→V₀*→M*→0. Dualizing the latter identifies M**
with ker(V₀→V₁)=M, compatibly with evaluation.

Conversely, every M∈ref A occurs in such a complex: splice a finite
projective presentation of M with the dual of a finite projective
presentation of M*. This is the four-projective lemma already proved
in the earlier recognition note.

If c has a kernel X in E, H preserves that kernel, so H(X)=M.
Requiring these kernels for every complex therefore gives essential
surjectivity of H onto ref A. This proves (2)⇒(1). Dually, if a has
a cokernel X, applying E(−,G) gives E(X,G)=M*. Reflexivity and the
two fully faithful realizations identify H(X)=M**=M, proving (3)⇒(1).

For (1)⇒(4), first note that H is then essentially surjective. Indeed
an equivalence ref B→E composed with H extends to an equivalence
ref B→ref A by the algebra-intermediate extension theorem. Its domain
is already all of ref B, so it agrees with H on every object and forces
H to be essentially surjective. Under this identification the ordinary
middle image M∈ref A is simultaneously the cokernel of a and kernel
of c already in mod A, so it has both universal properties in ref A.
The other implications are immediate. The minimum assertion is the
finite-support minimum theorem. ∎

Proof prerequisites:
[finite-support realization](2026-09-13-203841-finite-injective-support-and-realization.md),
[four-term image lemma](2026-09-13-200238-four-term-recognition-and-the-intrinsic-minimum.md),
and [extension of intermediate equivalences](2026-09-13-190728-torsionfree-equivalences-and-extension-detection.md#equivalences-inside-ref-extend-to-ref).

## What becomes easier, and what does not

The test only quantifies over four-term diagrams on a finite full
subcategory extracted from E. Their entries are finite matrices over
End_E(⊕Σ), and admissibility is checked by finite linear algebra. The
remaining question is whether their right-end maps have kernels in E.
It no longer quantifies over arbitrary locally finite reflexive E-modules,
nor requires explicit construction of ref_lf E.

The matrix sizes are unbounded; there is no proved finite list of tests.
Kernel existence is still a universal property in E. Accordingly this
is an equivalent-strength categorical reformulation with more concrete
test data, not a resolution by a numerical invariant. It is a canonical
specialization of the earlier chosen-object recognition theorem, not an
independent new completeness mechanism.

## Useful stronger sufficient conditions

Under finite injective support, it suffices that every map between
objects of P have a kernel in E. Dually it suffices that every such map
have a cokernel. In particular all categorical kernels on E, or all
categorical cokernels on E, suffice. These statements do not need
ref_fp completeness.

For a canonical maximum, the previously proved condition that E has
both weak kernels and weak cokernels is another sufficient condition.
Indeed any locally finite reflexive module is, after finite restriction,
the coinduction of a finite reflexive A-module. Such a module and its
dual are kernels of maps between representables, hence finitely presented
under the two weak properties. Ref_fp completeness then makes it
representable. Dualizing varieties satisfy these two weak properties.

None of these stronger sufficient conditions is necessary in the full
finite-dimensional scope. The six-dimensional Frobenius reflexive
category already recorded lacks both weak properties. Requiring all
kernels even among the finite-support objects is too strong: for
A=k[x,y]/(x,y)² one has ref A=proj A and the canonical support is A,
but multiplication by x:A→A has no categorical kernel in proj A.
Its module kernel is the nonprojective radical J. Since A is a test
object, a categorical kernel would have to represent J and hence make
it projective, a contradiction.

The selected-diagram condition correctly omits that multiplication map:
if c=x ended a complex (1) over add A, right exactness would force
im b=J. Then ker b*=ann_A(J)=J has dimension two, while im c*=kx
has dimension one, contradicting the required dual exactness.

## The recent nonrealizable maximum fails a specific kernel test

Use the notation of the
[Kronecker obstruction](2026-09-13-225050-algebra-representatives-and-finite-injective-support-obstruction.md):
R=k(1⇉2), B₀,B₁ the projectives, Q₀,Q₁ the injectives, and
Z=(k⇉k;1,0). The proper maximum V⊆mod R contains all four objects
but omits Z. The object G=B₀⊕B₁⊕Q₀⊕Q₁ is a finite injective-support
witness for V, via its embedding into ref End_R(G).

Splice the ordinary sequences

    0→B₀→B₁→Z→0,
    0→Z→Q₁→Q₀→0

to obtain B₀→B₁→Q₁→Q₀. Testing Hom(G,−) is exact at the middle
terms: maps from the projectives lift through B₁→Z, while maps from
the injectives into Z are zero. Testing Hom(−,G) is likewise exact:
maps from Z to injectives extend across Z→Q₁, while maps from Z to
projectives vanish. The last map has no kernel in V. A kernel there
would, by evaluation at the projective generator R, have to be the
ordinary module Z, which is absent. Thus the finite-diagram criterion
detects the known obstruction directly.

## Literature check and scope

The targeted search located the surrounding recognition results of
Hanihara and Avery–Leinster, but did not supply an off-the-shelf numerical
replacement for the unrestricted condition here. No literature novelty
claim is inferred from this search.

Norihiro Hanihara, *Reflexive modules and Auslander-type conditions*,
arXiv:2412.19625v1, local `source/reflexive.tex`, lines 435–466,
Lemmas labelled `EX-ker` and `EX-coker`, explains why imposing all
kernels or all cokernels is a genuine extra restriction: for example,
all kernels is equivalent to ref A=Ω²(mod A) and to the condition
grade Ext²_A(X,A)≥1 for every finite right module X. This is not a
criterion covering every reflexive category.
[Public source](https://arxiv.org/abs/2412.19625v1).

Tom Avery and Tom Leinster, *Isbell conjugacy and the reflexive completion*,
arXiv:2102.08290v2, supplies the general conjugacy framework already
checked in earlier notes. Its unenriched recognition and completeness
results are not substituted for the two-sided finitely presented k-linear
construction here. [Published source](https://tac.mta.ca/tac/volumes/36/12/36-12abs.html).

## Canonical implications

The general recognition theorem can be stated without mentioning ref_lf:
finite injective support plus the selected-kernel condition above.
This makes the remaining completeness issue an ordinary categorical
existence problem on finite-support diagrams. A simpler numerical or
uniform homological criterion, without these kernel-existence tests,
remains open in this work.
