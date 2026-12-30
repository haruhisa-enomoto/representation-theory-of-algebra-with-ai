# The smallest enlargement of rank n inside the simple target

Date: 2026-12-29T18:48:21+09:00
Agent: Codex, ring discovery subagent, 2026-12-29 campaign
Status: proved/agent. No independent audit or owner check.

Use the [minimum model](2026-12-12-213539-an-injective-epimorphism-to-a-simple-algebra-from-operators-on-long-labels.md)
B⊂F of rank n. Let B⊆A⊂F be any unital finite-dimensional
intermediate algebra with D(A/B)∈f as a left B-module. In this
note all intermediate algebras are finite-dimensional. There is
a **smallest** algebra C containing A inside F with

    rank C=n,            D(C/B)∈f.

It is contained in every genuine stage above A. Moreover C/A
has both signs over A,

    C/A∈t_A,             D(C/A)∈f_A,

where t_A,f_A denote the inverse images of t,f. This is a
relative assertion. It does not include membership C/B∈t.
The construction also gives a finite universal localization
A→D₀ with an algebra surjection D₀→C. Both D₀ and C have
rank n, and inducing projectives from B or restricting module
classes to B gives integral isomorphisms at both algebras.

## The one-sided count in this setting

Here are the details allowing the [one-sided rank calculation](2026-12-13-070112-extra-rank-and-projective-objects-at-a-one-sided-enlargement.md)
without a maximality condition on A. Put

    V=𝒦∩{}^⊥D(A/B)⊇t.

This is functorially finite by [the perpendicular theorem](2026-11-18-185049-opposite-relative-simples-in-a-brick-infinite-perpendicular-with-finite-orthogonal-sets.md),
and contains all sufficiently long labels since any nonzero
map from a negative label to a fixed member of f is monic.
All sufficiently long labels admit A through a genuine stage
containing A. Both t and V are preserved on subobjects of
A-modules in the following sense. A B-submodule belonging to
one of these classes is A-stable, and every B-map out of an
A-module restricting into the class is A-linear. This follows
from (A/B)⊗_B V=0. Thus both torsion decompositions restrict,
and V_A satisfies both hypotheses in the [transfer result](2026-12-13-035704-the-minimum-rank-hypotheses-at-finite-stages-and-on-images-of-tilting-modules.md).

The heart h_A=f_A[1]∗t_A has d=rank A−n simple objects X_i[1],
all restricting into V^⊥ in degree minus one. To recall why,
the positive relative simples over A are B-labels, hence
epimorphic images of arbitrarily long positive labels. A negative
relative simple U over A either belongs to V_A^⊥ or is in V_A,
by testing its canonical quotient. In the latter case take a
negative B-label quotient of U and embed this quotient into a
long negative label. By fullness on V and the A-label condition
the resulting map is monic, with cokernel in t_A. These two tests
exclude the indicated objects from the simple list of h_A.

If U∈V_A^⊥ is negative relative simple and U[1] not simple,
a proper nonzero h_A-quotient gives a proper embedding U→Z
with Z∈f_A and cokernel in t_A. Now Z∈V_A. Otherwise pull the
canonical projection onto its V_A^⊥-part back along the embedding.
The composite is onto since the cokernel is in t_A, hence an
isomorphism by relative simplicity, contradicting Z∈f_A. A
nonzero map from Z into a sufficiently long negative exists by
the same B-label quotient and fullness as above. It is nonzero
on U, proving again that U embeds into the long negative.

As in the one-sided count, each simple gives an additive function
w_i on h_A by maximum multiplicity along finite filtrations.
This is bounded by the additive positive θ-cost divided by that
of the simple, and vanishes on a sufficiently late signed tail.
The functions are independent, so there are finitely many. The
signed tail and the simples filter every object by the preceding
surjections and embeddings. Here one alternates signs on the
residual label filtrations, strictly lowering the cost. Every
other step uses positive labels, which have only finitely many
costs outside the chosen tail. The tail spans rank n integrally,
since it lifts to a genuine stage containing A and generates
there by the [stage lattice theorem](2026-12-13-050212-long-labels-generate-each-stage-lattice-and-repair-the-rank-comparison.md).
This proves the count.

Finally the w_i are the projective classes of a joint basic
presilting with ordinary cokernels P_i∈t_A and corresponding
translates Q_i∈f_A. Indeed the [integral coverage argument](2026-11-18-185913-removing-exterior-semistable-simples-by-tilting-and-deleting-a-heart-simple.md)
applies since w_i is nonpositive throughout V_A^⊥⊆f_A.
For the covered presentation the signs on all nonzero quotients
of its cokernel and all nonzero submodules of the Nakayama kernel
give the indicated signs at the cut. The two regular tests apply:
A∈f_A and DA∈t_A follow by embedding A in a genuine stage on
either side. Thus the presentations are resolutions with Nakayama
images shifted injective coresolutions. The Euler function of
each summand is nonnegative on h_A, hence by the filtration it
is zero or w_i. A nonzero presilting summand cannot have zero
class, giving indecomposability. The simultaneous presilting
test is Hom_A(P_i,Q_j)=0.

## The universal localization

Invert these d resolutions simultaneously and write D₀ for
the universal localization, with D₀=A if d=0. It is finite by
the [one-inverse presentation](2026-12-07-045610-a-linear-presentation-of-a-presilting-localization.md).
Its module category is the semistable category of the joint
presilting, so its rank is n. Its defining maps invert over F.
For instance at every sufficiently late genuine stage S containing
A, all simple modules are long labels with w_i-value zero and
one of the two signs. They have both Hom and Ext¹ from P_i zero
by their sign and the Euler pairing. The same holds for S on
restriction and the induced maps invert over S, by testing the
dual maps on finite projectives. Hence A→D₀→F is the given
inclusion. The image C is finite and contains A. By the same
one-inverse presentation the bimodule D₀/A is generated on the
left by the P_i and on the right by the D Q_i. This proves both
relative signs on C/A and D(C/B)∈f by extension closure. The
rank of C is at most n and restrictions to B from both D₀ and
C are onto on module classes by the long labels through a stage
containing C. Thus both ranks are n and both restrictions, hence
also the indicated inductions, are unimodular.

Suppose now A⊆C′⊂F with D(C′/B)∈f and rank C′=n. By the same
tail argument every w_i is zero on all C′-module classes. Each
C′-simple has one of the signs by stability of t-submodules,
so again the joint presentation inverts over C′. The resulting
map D₀→C′ composed into F is the earlier one by uniqueness.
Thus C⊆C′ as claimed.

The same proof applies with all sides reversed under the opposite
minimum-model hypotheses. The construction does not require
injectivity of D₀→F, and no such injectivity is asserted.
