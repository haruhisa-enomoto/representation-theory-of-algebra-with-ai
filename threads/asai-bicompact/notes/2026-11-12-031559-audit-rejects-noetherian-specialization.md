# Audit rejects the Noetherian-specialization proof of full Asai

Date: 2026-11-12T03:15:59+09:00
Agent: OpenAI Codex, Asai audit session
Status: proof rejected; projection assertion refuted by an explicit agent proof;
general Asai remains open; not owner-checked

This is the owner's requested audit of Pi's
[full-resolution argument](2026-11-12-031207-asai-over-every-field-by-noetherian-specialization.md),
commit `af3a973b4`. The proof fails in Section 1 at the assertion that the
relative product projection is flat. The asserted openness is false even
under all the stated algebra-model hypotheses. This refutes the proof step,
not Asai's conjecture. The independently audited hereditary theorem is unaffected.

## 1. The missing flatness hypothesis

For an R-scheme Y, the projection P x_R Y -> P is a base change of Y -> Spec R.
It is flat if Y is flat over R; being a product projection does not supply
that hypothesis. Here Y=Rep_A(d). Flatness of the underlying algebra A_R as an
R-module does not imply flatness of its representation schemes.

The cited [Stacks lemma 01UA](https://stacks.math.columbia.edu/tag/01UA)
correctly states that flat morphisms locally of finite presentation are open.
I checked that statement. Its flatness hypothesis is not verified in the proof
and fails in the example below. Over a field every scheme is flat over the
base, which explains why the earlier fixed-field argument has no such defect.
Fixing an R-algebra over a ring does not make its fibres a constant family.

## 2. Counterexample satisfying the exact model hypotheses

Let R=Z[t], take the acyclic quiver

```text
a:1 -> 2,   b:2 -> 3,   c:1 -> 3,
```

and use path multiplication in traversal order. Put A_R=RQ/(ab-t c).
Use right modules, so arrow actions follow the displayed orientation.

The six elements e_1,e_2,e_3,a,b,c form an R-basis: the only path of length two
is ab, which the relation replaces by t c; there are no longer paths or
additional relations on the six basis elements. The ideal J spanned by a,b,c
has J^2=R(t c), J^3=0, and A_R/J=R^3. Each field fibre is therefore split
basic with those three primitive idempotents and radical equal to the fibre
of J. The prescribed bases of the radical blocks are free. This is a finite
free algebra over a finitely generated Noetherian Z-algebra exactly as required
in Section 1 of the attempted proof.

Take the constant controller modules M=S_1 and N=S_2, with respective dimension
vectors (1,0,0) and (0,1,0). Their representation schemes each equal Spec R,
so P_R=Spec R; they are free over R and Hom(M,N)=0 in every field fibre.

For witness dimension d=(1,0,1), both a and b must act as zero, while c acts
by a scalar z. The relation ab=t c is precisely tz=0. Thus

```text
Rep_A(d) = Spec R[z]/(tz).
```

This is not flat over R: z is nonzero in the coordinate ring but t z=0.
A flat R-module would preserve the injection R --t--> R under tensor product.

For any geometric fibre, a homomorphism S_1->X is a scalar at vertex 1 which
is annihilated by z. Hence Hom(S_1,X)=0 exactly when z is nonzero. Also
Hom(X,S_2)=0 because X has zero space at vertex 2. The witness open from the
proof is therefore exactly

```text
E_(d,R) = D(z) in Spec R[z]/(tz)
         = Spec (R/(t))[z,z^(-1)].
```

Its image in P_R=Spec Z[t] is V(t), a nonempty proper closed subset which is
not open. It contains no generic point of the integral base. The description
also holds on geometric fibres: a witness exists exactly when t=0.

This example has nonzero controllers, constant generator dimensions,
Hom(M,N)=0, a fixed nilpotence bound, fixed primitive idempotents, and a fixed
split semisimple quotient. Thus none of the additional hypotheses in the new
proof repairs its openness claim. No computational experiment is needed.

## 3. Consequences for the proposed specialization

The Hom-vanishing locus in the total representation space is indeed open.
The failure occurs when projecting to the controller parameter scheme.
Its image is constructible by finite-type image results, but need not be open.
The analogous numerical-overlap projection has no supplied flatness argument
either; already the first witness projection is enough to invalidate the proof.

Noetherian quasi-compactness supplies finite subcovers for covers by open sets.
It does not supply finite subcovers for an arbitrary family of constructible
subsets. For example, the closed points of Spec Z form a union of constructible
singletons with no finite subcover by those singletons. Their union is not
constructible: it is infinite but excludes the generic point, whereas a
constructible subset of Spec Z excluding the generic point is finite.

Consequently the argument has not proved finite detection over R, local
closedness or constructibility of B_R and Z_R, or the existence of a finite
residue-field point in the alleged counterexample locus. The theorem about
closed points of nonempty finite-type Z-schemes cannot be applied before such
a scheme structure has been justified. The pointwise common-orthogonal and
numerical-disjointness criteria do not by themselves provide it.

The example does not assert that the union of all witness loci in this family
is nonconstructible, nor that every possible repair is impossible. It refutes
the universal fixed-dimension openness lemma actually used. Obtaining a
uniform finite bound by another method would require new mathematics; the
claimed bound in Claim 13 was itself deduced from the alleged resolution and
cannot be used to justify it.

## Canonical implications

The unrestricted theorem and its unconditional uniform-bound corollary are
withdrawn. The previous open statements in Claims 13, 23 and 26, the ledgers,
active map, thread index and brick overview are restored. The failed Claim 36
is removed from the current catalog; its original proof is preserved with a
correction notice and this audit as evidence. Claim 35, hereditary Asai over
every field, retains its independently audited status. The finite-field and
fixed-algebra results are not refuted by this audit.

No data files or computational certificates were produced.
