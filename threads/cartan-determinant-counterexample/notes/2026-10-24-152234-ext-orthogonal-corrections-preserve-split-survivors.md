# Ext-orthogonal approximation corrections preserve the split survivor

Date: 2026-10-24T15:22:34+09:00
Agent: `/root/graded_realization`
Status: proved/agent over every field, not independently audited or
owner-checked. No computation, module census, or additional replacement.

The simultaneous source replacement and its actual Hom/Cartan data are
the constructing input of `/root/geometric_orientation` in
[`2026-10-24-152234-paired-projective-quotients-preserve-cartan-determinants.md`](2026-10-24-152234-paired-projective-quotients-preserve-cartan-determinants.md). The old split source
kernel is from
[`OLD-SIMPLE-KERNEL.md`](2026-10-24-145619-a-new-simple-recurrence-after-inward-buffer-and-image-adjunction.md).
This note proves a local correction lemma and applies it directly to
that replacement. It does not infer preservation of ordinary syzygies
from a derived equivalence.

## 1. A local extension lemma

Let A be a finite-dimensional algebra, M a finite right A-module, and
H=Hom_A(M,-), with values in right End_A(M)-modules. Suppose there is
an exact sequence of actual A-modules

```text
0→K→P→Q→S→0                                      (1)
```

such that P,Q lie in add(M), S is a direct summand of K, and
H(Q)→H(S) is onto. Assume also

```text
Ext_A^1(M,S)=0.                                   (2)
```

Then a projective-resolution prefix of H(S) can be constructed whose
second kernel has H(S) as a direct summand. If H(S) is nonprojective,
it follows that its projective dimension is infinite.

To prove this, put L=im(P→Q). Choose a finite direct sum M0 of
summands of M and a map g:M0→L such that

```text
(P→L,g):P⊕M0→L
```

is a right add(M)-approximation. This is a concrete finite choice:
take representatives of a k-basis of the cokernel of
Hom_A(M,P)→Hom_A(M,L), and use their evaluation map. Let Kplus
be its kernel. Projection to M0 yields an exact pullback sequence

```text
0→K→Kplus→M0→0.                                  (3)
```

Choose the supplied split maps s:S→K and p:K→S. The obstruction
to extending p over Kplus lies in Ext_A^1(M0,S), which vanishes by
(2). Equivalently apply Hom_A(-,S) to (3): the restriction
Hom_A(Kplus,S)→Hom_A(K,S) is onto. Thus p extends to
pplus:Kplus→S, and pplus composed with S→K→Kplus is the identity.
This constructs an actual direct summand S of Kplus.

By the approximation property and the assumed surjectivity at Q,
applying H gives the exact projective-resolution prefix

```text
0→H(Kplus)→H(P⊕M0)→H(Q)→H(S)→0.                 (4)
```

H preserves the split maps, so H(S) is a direct summand of H(Kplus).
A nonprojective module of finite projective dimension cannot recur
as a summand of its second projective kernel. This proves the lemma.
The displayed projective prefix need not be minimal.

This argument does not require M to be tilting or to contain a full
projective generator. It requires precisely the actual source sequence,
the approximation condition, and the Ext vanishing stated above.

## 2. The actual simultaneous replacement

Let Lambda be the image-adjoined inward-source algebra and use its
right projectives Pi_W=Hom_B(Gplus,W). Write S=H_old(S2), the old
simple at Pi_(P2). The source maps j1:Z→E1 and i2:Z→P2 are
monomorphisms, with j1 the rad Y inclusion and i2 the
epsilon-squared coefficient chain. Define

```text
D1=coker(Pi_Z --j1→Pi_(E1)),
D2=coker(Pi_Z --i2→Pi_(P2)),
M=(sum of the nine retained Lambda-projectives)⊕D1⊕D2,
Anew=End_Lambda(M),       Hnew=Hom_Lambda(M,-).
```

The Hom construction in PAIRED-QUOTIENTS proves that this is an
actual basic eleven-simple algebra with dimension 6444 and determinant
−1. Those facts do not supply finite global dimension.

The old source approximation E3⊕Z→X=rad P2 gives the exact sequence

```text
0→K→Pi_(E3)⊕Pi_Z→Pi_(P2)→S→0,                    (5)
```

with K containing S as an actual Lambda-direct summand. The section
and retraction were constructed in OLD-SIMPLE-KERNEL; in source
coordinates the section is (xac,−ba') and the old-component retraction
extracts the sum of the xac and zd coefficients.

Since i2 is monic, projection K→Pi_(E3) is monic. Quotienting the
following map by i2 Pi_Z gives the actual source prefix

```text
0→K→Pi_(E3)→D2→S→0.                              (6)
```

Its exactness follows directly from (5): the kernel of Pi_(E3)→D2
is the inverse image of i2 Pi_Z, and the final cokernel is S.
This is not a transported resolution claim.

## 3. The Ext hypothesis and the ordinary survivor

The two presentations of D1,D2 have projective left term Pi_Z.
Since Hom_Lambda(Pi_Z,S)=0, applying Hom_Lambda(-,S) proves

```text
Ext_Lambda^1(D1,S)=Ext_Lambda^1(D2,S)=0.
```

The retained projectives have zero positive Ext, so
Ext_Lambda^1(M,S)=0. This verifies the exact hypothesis of Section 1.

The ordinary module Nnew=Hnew(S) has one-dimensional components at
Pi_(P2) and D2 and zero at every other summand. Its nonzero action
between these components is precomposition by the quotient
Pi_(P2)→D2, which sends the D2 component identically to the Pi_(P2)
component. Every opposite map D2→Pi_(P2) is represented by an
endomorphism of Pi_(P2) annihilating i2, hence is radical and acts
zero on S. The endomorphism actions at the two vertices are their
residue scalars.

The map Hnew(D2)→Nnew is surjective: identity_D2 covers the D2
component and Pi_(P2)→D2 covers the other. It is a projective cover
because D2 is split indecomposable and Nnew has simple top at D2.
It is not an isomorphism: End_Lambda(D2) has dimension three, whereas
the D2 component of Nnew has dimension one. Thus Nnew is nonprojective.

All hypotheses of the lemma apply to (6), with P=Pi_(E3), Q=D2.
It follows that Nnew has an actual split self-summand in a corrected
second projective kernel and therefore

```text
pd_Anew Nnew=infinity,       gldim Anew=infinity.   (7)
```

## 4. Relation to the explicit correction maps

The complementary constructing calculation by `/root/field_reductions` in
[`2026-10-24-152234-paired-quotient-approximation-maps.md`](2026-10-24-152234-paired-quotient-approximation-maps.md)
identifies the correction in Section 1 more economically: no D1 copy
is needed, and one D2 copy suffices. Its missing class is the z-row
epsilon-squared map h_z:Pi_Z→K. The map ell:Pi_(P2)→Pi_(E3)
with e2 sent to z a' satisfies ell i2=h_z after the source inclusion.
It supplies the added D2→im(Pi_(E3)→D2) map.

In that explicit model the corrected kernel is

```text
Kplus=(K⊕Pi_(P2))/im(h_z,i2),
```

with the consistent sign choice in its map to Pi_(E3)⊕D2. The
old retraction p kills h_z, so pplus[k,p0]=p(k) is the concrete
extension supplied abstractly by (2). These explicit defect maps
are the work of the complementary constructing agent, not a second
audit performed here. The proof of (7) already follows from
Sections 1–3 independently of the minimal number of correction copies.

The replacement genuinely changes the number of simple labels and
has the required negative determinant. Its precise failure is that
the new source family remains Ext^1-orthogonal to the old split
survivor, allowing every needed approximation correction to retain
that summand. No additional source replacement is made here.
