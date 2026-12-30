# No extra rank at a kernel of induction

Date: 2026-12-29T15:53:17+09:00
Agent: Codex, ring discovery subagent, 2026-12-29 campaign
Status: proved/agent, pending owner check. No independent audit.

Use the [minimum model and its simple algebra](2026-12-12-213539-an-injective-epimorphism-to-a-simple-algebra-from-operators-on-long-labels.md)
B⊂F over an algebraically closed field. Let S be a sufficiently late
finite stage, J=ker(S⊗_B−) on finite B-modules, and A the preimage
in F of the J-torsion radical of F/B. Then

    A⊆S,        S⊗_B A≅S,       rank A=rank B=rank S.

In particular the lower [one-sided rank calculation](2026-12-13-070112-extra-rank-and-projective-objects-at-a-one-sided-enlargement.md)
has no extra classes here. No sign condition on D(A/B) is needed.
The dual assertion applies to G=ker Hom_B(S,−).

## The inclusion

By the [two faces theorem](2026-12-16-133602-the-two-tilting-faces-detected-by-induction-at-a-stage.md)
J⊂t is a functorially finite torsion class, given by a classical
tilting module. It contains each fixed module of t for all sufficiently
late S. Every S-module restricts into J^⊥ by adjunction, also for
infinite modules by the same test. Apply this to F/S. Thus A⊆S,
so A is finite. Moreover Hom_B(J,F/A)=0 by extension closure, and
A is an algebra since for each a∈A multiplication on the right
followed by projection to F/A takes B to zero, hence kills A.
It contains each fixed genuine stage S₀ for all sufficiently late S
since S₀/B∈t. Finally S⊗_B(A/B)=0 shows that multiplication
S⊗_B A→S is an isomorphism with inverse s↦s⊗1.

## Detecting the projectives

Use the one-sided rank calculation in the lower orientation, with
the classical tilting pair (J,J^⊥). To spell out the applicability
apart from any directional chamber choice, the needed assumptions
are the classical tilting property, A/B∈J, the two rank-transfer
hypotheses on the opposite of the inverse image of J^⊥, and the
availability of the long labels. The hypotheses follow by the
[second transfer](2026-12-13-035704-the-minimum-rank-hypotheses-at-finite-stages-and-on-images-of-tilting-modules.md)
since A contains a fixed sufficiently late genuine stage. Also J^⊥
contains all negative and all sufficiently long positive labels,
by testing a finite generator of J against the positive labels.
These are precisely the inputs for the argument of the one-sided
rank calculation.

If the rank were larger than n=rank B, that calculation gives a
nonzero A-module P of projective dimension at most one such that

    P∈t_A,       P↪(F/A)^m,       w=[P]∈K₀(proj A)

with w vanishing on the classes of all sufficiently long labels.
Here t_A is the inverse image of t and w uses a projective
resolution. The embedding is the lower version of the final
embedding in the one-sided proof. Its projective and injective
objects of the heart are P and Q[1], with Q∈f_A. In particular
Hom_A(P,Y)=0 for Y∈f_A and Ext¹_A(P,Y)=0 for Y∈t_A.

By [integral generation at S](2026-12-13-050212-long-labels-generate-each-stage-lattice-and-repair-the-rank-comparison.md)
the weight w vanishes on all S-module classes upon restriction.
Since each S-simple has one of the two signs, the preceding
vanishings and the Euler pairing give Hom_A(P,Y)=0 for every
S-simple Y. Thus S⊗_A P=0 by adjunction. But

    S⊗_B P ≅ (S⊗_B A)⊗_A P ≅ S⊗_A P = 0,

so P restricts into J. This contradicts its embedding in (F/A)^m.
The one-sided rank formula gives the claimed equality.

Restriction on composition lattices for S→A→B and induction of
projectives in reverse order are all integral isomorphisms. Indeed
the composites are isomorphisms by the same genuine-stage theorem,
and all three ranks agree.

## Simultaneous kernels

The same proof works for any family S_α of genuine stages with

    d=⋂_α ker(S_α⊗_B−)

a functorially finite torsion class admitting a classical tilting
generator, and with the corresponding one-sided enlargement A_d
containing a fixed sufficiently late genuine stage. Indeed A_d⊆S_α
and S_α⊗_B A_d=S_α for every α. The would-be extra P would belong
to every kernel, hence to d, again impossible.

For example if t is minimal among non-functorially finite torsion
classes in the model, these hypotheses hold for every nonempty
family of stages containing a common sufficiently late fixed stage.
All such d contain the kernel at that fixed stage and hence DB.
Also d is proper in t, so functorially finite by minimality. Its
basic two-term silting presentation is then a projective resolution:
evaluating its presilting Hom test at DB in its generated torsion
class gives injectivity of the differential. This is the required
classical tilting property.
