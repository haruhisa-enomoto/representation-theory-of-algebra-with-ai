# Independent audit: strict global-dimension range and boundary quiver

Date: 2026-09-11T14:26:45+09:00
Original audit completed: 2026-09-11T14:16:19+09:00
Agent: /root/last_layer_audit
Status: PASS, proved/agent, in the algebraically closed basic-algebra scope of HI154.

## Verdict and scope

The proposed argument proves the hereditary-completion characterization for every finite-dimensional algebra A over an algebraically closed field with gldim A<d, d≥3. No extra no-two-cycle hypothesis is needed in this strict range.

The proposed boundary lemma also passes: for gldim A≤d and finite-dimensional H=H^0Π_(d+1)(A), the quiver of H has no loops. If the completion is F-liftable, its old-arrow quiver additionally has no two-cycles, and its new-arrow quiver is acyclic. These statements do not yet exclude mixed old/new two-cycles when gldim A=d.

Thus this is a complete proof on the strict-inequality stratum and a boundary reduction. It does not by itself resolve the full formal conjecture. The field scope stated here is exactly that of the existing HI154 theorem; no descent of F-liftability to or from an arbitrary field extension is assumed.

## 1. Exact source inputs

Hanihara–Iyama, *Silting correspondences and Calabi-Yau dg algebras*, arXiv:2508.12836v2, `references/items/arxiv/2508.12836v2/source/correspondence.tex`:

- Lines 2225–2228 formally conjecture, for d≥3, gldim A≤d, and ν_d-finite A, that its (d+1)-Calabi–Yau completion is F-liftable exactly when A is hereditary.
- Lines 1859–1883, particularly the corollary at 1876–1883, show that F-liftability descends to derived idempotent quotients.
- Lines 1905–1920 give the local classification: if H^0R=k and R is connective (d+1)-Calabi–Yau, then F-liftability implies R≃k[t], |t|=−d.
- The hereditary-H^0 theorem at lines 2002–2016 gives the negative-cohomology gap used in HI154.

Geiss–Leclerc–Schroer, *Rigid modules over preprojective algebras*, arXiv:math/0503324v3, `references/items/arxiv/math-0503324v3/source/arxiv-source.tex`:

- The relevant subsection begins at line 1224 and concerns an arbitrary bound-quiver algebra A=kΓ/I.
- Lines 1239–1244 state the no-loop theorem for finite global dimension.
- Lines 1253–1257 state Lenzing's theorem that every nilpotent element lies in [A,A] when global dimension is finite.
- Proposition `2cycleresult`, lines 1279–1286, states exactly: finite global dimension and a two-cycle imply Ext_A²(S,S)≠0 for some simple S. Its proof is at 1289–1342.

Despite the title of the GLS paper, this proposition imposes no hypothesis involving a preprojective algebra or a rigid module. It is therefore eligible as a general finite-algebra input. GLS use the opposite path-concatenation convention, but both the existence of a two-cycle and the assertion about second self-extensions are invariant under that convention change.

I independently checked its proof: for opposite arrows a,b, the nilpotent cycle ab is a sum of commutators modulo I. The coefficient of [a,b] forces a nonzero quadratic relation in the corner at one of the two vertices. Such a relation has nonzero image in I/(JI+IJ), and thus forces second self-Ext there. The displayed preliminary GLS lemma suppresses a support convention in its wording, but its application in this proof explicitly has no ab or ba term in the remainder; the proposition's argument is sound.

## 2. Removing the two-cycle hypothesis when gldim A<d

Pass to a basic algebra, which is allowed over the algebraically closed field. Let Π=Π_(d+1)(A), with its undeformed tensor model and augmentation Π→A. When gldim A<d, the shifted inverse dualizing bimodule is strictly connective. Hence positive tensor lengths have no H^0, and

    H^0Π=A.

Finite global dimension implies that A has no loops. Suppose Π is F-liftable. For each primitive vertex i, form the derived quotient

    R_i=Π//(1−e_i).

It remains F-liftable and connective (d+1)-Calabi–Yau. Its degree-zero algebra is

    H^0R_i=A/A(1−e_i)A=k,

because the one-vertex quotient has no loop. The source's local classification therefore gives

    R_i≃k[t], |t|=−d.

The augmentation module over this one-generator associative dg algebra has a two-cell resolution, so its self-Ext is supported exactly in degrees zero and d+1. In particular

    Ext_(R_i)²(k,k)=0

for d≥3.

Restriction along the derived quotient is fully faithful and contains the inflated simple S_i: the deleted projectives act acyclically on S_i. Thus Ext_Π²(S_i,S_i)=0. Inflation from A along Π→A is split by restriction along A→Π, so it is injective on all Ext groups. Consequently

    Ext_A²(S_i,S_i)=0 for every i.

The split CY-completion formula is also available and yields the same conclusion, but only the split injectivity is needed for this step.

GLS now implies that A has no two-cycles. Its quiver therefore has neither loops nor two-cycles, so HI154 applies and forces A to be hereditary. Conversely, the hereditary direction is the source's theorem. This establishes the claimed characterization throughout gldim A<d.

I also checked the load-bearing HI154 argument independently. Deleting all but two vertices produces a degree-zero algebra with no loops and arrows in at most one direction, hence a hereditary algebra. F-liftability gives H^(−a)=0 for 1≤a≤d−2. A lifted length-one projective presentation of a heart module U gives a cone P and a triangle K→P→U with K∈D^≤−(d−1). For 2≤r≤d−1, Hom(K,V[r−1])=0 by t-structure orthogonality and Hom(P,V[r])=0 by the two-term projective construction. Thus Ext_R^r(U,V)=0. Restriction and split inflation yield Ext_A²(S_i,S_j)=0 for every pair, forcing every simple to have projective dimension at most one. There is no hidden use of heredity of the original A in this argument.

## 3. The boundary tensor algebra and its quiver

Now assume gldim A≤d and H=H^0Π is finite-dimensional. Put J=rad A and

    E=Ext_A^d(DA,A).

The shifted inverse dualizing bimodule Θ=A^![d] is connective. The degree-zero cohomology of derived tensor products of connective complexes over the ordinary algebra A is their ordinary tensor product in degree zero. Hence the tensor-length grading gives

    H=T_A E.

This is an actual tensor-algebra identification, not only a vector-space description. The degree-zero summand is A and the positive tensor grading is preserved by multiplication.

The universal property of a tensor algebra gives

    H/(HJH) ≅ T_(A/J)(E/(JE+EJ)).

Indeed a map out of the left-hand side kills J and therefore factors its coefficient algebra through A/J and its generating bimodule through (A/J)⊗_A E⊗_A(A/J). There are no additional tensor relations introduced by this quotient.

Since A is basic over an algebraically closed field, A/J is a product of copies of k. Therefore this quotient is the ordinary path algebra of the quiver whose arrow spaces are the corners of E/(JE+EJ). Finite-dimensionality of H forces this quotient to be finite-dimensional, which forces that new-arrow quiver to be acyclic. In particular it has no loops and no two-cycles consisting entirely of new arrows.

To see that these really are the new arrows in the quiver of H, note that

    rad H = J ⊕ H_(>0).

The right side is a nilpotent ideal with semisimple quotient A/J: H_(>0) is nilpotent since the nonnegative grading has finite total dimension, and its quotient leaves the nilpotent ideal J. Modulo the square of this radical, the weight-zero part is J/J², the weight-one part is E/(JE+EJ), and all weights at least two vanish. Thus the full quiver of H is the union of the old arrows of A and these new arrows, with multiplicities.

The old quiver has no loops by finite global dimension of A. The new quiver has no loops by the finite tensor-algebra quotient. Therefore H itself has no loops. This proves the proposed boundary lemma.

## 4. Additional boundary consequence and remaining obstruction

If Π is F-liftable, the no-loop conclusion for H permits exactly the same one-vertex reduction used in §2. It gives Ext_Π²(S_i,S_i)=0 and then Ext_A²(S_i,S_i)=0 for every simple A-module. The simple A-modules correspond to the same primitive vertices of H because rad H=J⊕H_(>0).

GLS therefore excludes every two-cycle consisting entirely of old arrows. The finite free-path-algebra quotient already excludes every two-cycle consisting entirely of new arrows. A possible two-cycle in H must consequently use one old arrow and one new arrow.

Nothing in this audit excludes such mixed cycles. Applying GLS directly to H would be invalid because finite global dimension of H has not been established. Replacing H by its new-arrow quotient would erase the old half of a mixed cycle. These are the precise limitations at gldim A=d.

No agents were spawned, and no canonical files, source originals, computation outputs, or Git state were changed.
