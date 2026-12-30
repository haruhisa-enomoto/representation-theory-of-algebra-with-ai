Date: 2026-07-12 10:37 JST
Agent: codex
Type: handoff

# Exact-category OP literature map: usable theorems and sharp boundaries

## Scope and conclusion

This is the focused literature audit for the approved exact-category OP
program.  The project profiles are

\[
 R_D(\mathcal E;q)=\sum_{\mathcal C\in D(\mathcal E)}
 q^{|\operatorname{ind}\mathcal C|},\qquad
 R_I(\mathcal E;q)=\sum_{\mathcal C\in I(\mathcal E)}
 q^{|\operatorname{ind}\mathcal C|},
\]

where deflation-closed means closed under targets of deflations from an
object of the subcategory, and inflation-closed means closed under sources of
inflations into an object of the subcategory.

The audit did not locate a published theorem asserting graded or weak OP for
these two relative closure systems, either for arbitrary finite exact
categories or for torsion(-free) classes of Dynkin module categories.  The
useful literature instead supplies:

1. an exact-opposition and exact-duality mechanism which proves graded OP at
   self-dual exact structures;
2. a Boolean description of deformation spaces of finite exact structures,
   with opposition pairing their vertices;
3. a theorem implying that the projective/injective top-coefficient
   obstruction is automatically balanced in the intended Hom-finite
   finite-type setting;
4. quasi-abelianity of torsion and torsion-free classes with precisely the
   ambient induced exact structure;
5. ambient rejective and quotient/submodule results which do not, as
   published, justify the desired relative rejective bridge.

Thus the higher-Dynkin torsion(-free) case remains a genuine test problem,
not an already settled corollary of rejective-subcategory or
quasi-abelian-category theory.

## 1. Terminology firewall

There is a serious collision with existing exact-category terminology.
Sauter defines a full subcategory \(\mathcal X\) to be
inflation-closed when, for an inflation \(X\hookrightarrow Y\) with both
\(X,Y\in\mathcal X\), its cokernel is again in \(\mathcal X\), and defines
deflation-closed dually:

references/items/arxiv/2208.06381v1/source/Sauter-TiltExact.tex:637-639.

Her resolving/coresolving definitions use that convention at
Sauter-TiltExact.tex:670-680.  This is not the present project's convention:
our deflation-closed condition is admissible-quotient closure, and our
inflation-closed condition is admissible-subobject closure.  In literature
searches and any paper draft, the unambiguous phrases
admissible-quotient-closed and admissible-subobject-closed should accompany
the symbols \(D(\mathcal E)\) and \(I(\mathcal E)\).

## 2. Opposition and exact duality

Bühler's axioms are explicitly self-dual: an exact structure
\(\mathscr E\) on \(\mathscr A\) is exact if and only if
\(\mathscr E^{\mathrm{op}}\) is exact on
\(\mathscr A^{\mathrm{op}}\):

references/items/arxiv/0811.1480v2/source/exact.tex:474-535 and 540-543.

Exact functors are defined at exact.tex:1601-1606, and an exact category with
duality is a contravariant exact endofunctor with the usual biduality datum at
exact.tex:4519-4524.

Consequently, the formal identities in
2026-07-12-1030-codex-relative-op-formalities.md have exact published
foundations:

\[
 R_D(\mathcal E^{\mathrm{op}};q)=R_I(\mathcal E;q),\qquad
 R_I(\mathcal E^{\mathrm{op}};q)=R_D(\mathcal E;q).
\]

An exact anti-equivalence \(\mathcal E\to\mathcal F\) gives the corresponding
cross-profile equalities, and an exact contravariant self-equivalence of
\(\mathcal E\) proves graded OP.  The last statement is a direct formal
corollary, not a theorem explicitly formulated in Bühler.

A useful family comes from canonical duality.  Enomoto records, for an
\(R\)-order \(\Lambda\) over a Cohen--Macaulay local ring with canonical
module \(\omega\), the duality

\[
 \operatorname{Hom}_R(-,\omega):
 \operatorname{CM}\Lambda \simeq
 \operatorname{CM}\Lambda^{\mathrm{op}},
\]

and records that \(\operatorname{CM}\Lambda\) is extension-closed:

references/items/papers/enomoto-classifications-of-exact-structures-and-cm-finite-algebras/source/main.tex:1369-1369.

With the standard exactness of canonical duality on maximal
Cohen--Macaulay modules, this proves graded OP whenever that duality
stabilizes the same exact category; in particular it applies to a
CM-finite commutative Cohen--Macaulay local ring with canonical module.
This OP corollary is best recorded as proved/agent from a
literature-supplied exact duality, not as a theorem stated by Enomoto.

## 3. AR endpoint balance removes the first coefficient obstruction

Enomoto defines an exact category to have AR conflations when every
indecomposable nonprojective is the end of one and every indecomposable
noninjective is the start of one:

references/items/papers/enomoto-classifications-of-exact-structures-and-cm-finite-algebras/source/main.tex:1577-1578 and 1613-1616.

The same source proves that every exact structure on
\(\operatorname{proj}\Lambda\), for \(\Lambda\) semiperfect and noetherian,
has AR conflations:

main.tex:1596-1618.

This yields the following direct corollary in the project's intended scope.

**AR-balance corollary.**  Let \(\mathcal E\) be idempotent-complete,
Krull--Schmidt, Hom-finite over an artinian commutative ring, and have only
finitely many indecomposable isomorphism classes.  For any exact structure
on \(\mathcal E\),

\[
 \#\operatorname{ind}\operatorname{Proj}\mathcal E
 =
 \#\operatorname{ind}\operatorname{Inj}\mathcal E.
\]

Indeed, an additive generator identifies \(\mathcal E\) with
\(\operatorname{proj}\Lambda\) for an artinian, hence semiperfect noetherian,
ring \(\Lambda\).  The cited result supplies AR conflations.  Uniqueness of
almost-split conflations then makes their left/right endpoints a bijection
between noninjective and nonprojective indecomposables.  Subtracting from
the finite total gives the displayed equality.

Therefore the already proved formulas

\[
 [q^{n-1}]R_D=\#\operatorname{ind}\operatorname{Proj}\mathcal E,\qquad
 [q^{n-1}]R_I=\#\operatorname{ind}\operatorname{Inj}\mathcal E
\]

cannot separate the two profiles in the intended finite Dynkin and
representation-finite examples.  This is a useful negative structural
finding: the first possible OP defect must occur below degree \(n-1\).
Enomoto's stronger AR-duality criterion is at main.tex:1702-1710.

## 4. Torsion(-free) classes: what is certified

Tattar states that every torsion class and every torsion-free class in an
abelian category is quasi-abelian and proves the more general twin-torsion
heart theorem:

references/items/arxiv/1907.10025v4/source/tors.tex:148-157.

Crucially, the intrinsic all-short-exact structure on such a heart agrees
with the exact structure inherited from the ambient abelian category:

tors.tex:183-200.

Thus, for Dynkin torsion and torsion-free classes, both the quasi-abelian
claim and the identification of the exact structure used by this project are
source-certified.

The rejective step is different.  Iyama proves, for a subcategory of the
ambient module category, that factor-module closure is equivalent to right
rejectivity and submodule closure is equivalent to left rejectivity:

references/items/papers/iyama-rejective-subcategories/source/CHAIN.tex:519-538.

This theorem does not state that admissible-quotient-closed subcategories
inside a quasi-abelian torsion(-free) class are rejective subcategories of
that quasi-abelian category.  Its proof uses the ambient abelian module
category; in particular, the final monic-plus-epic argument cannot simply be
transported to an arbitrary quasi-abelian category, which need not be
balanced.  Hence relative-program ledger row 18 should be split:
quasi-abelianity and the induced exact structure are proved/literature, while
the relative rejective identification remains unverified.  The
strongly-quasi-hereditary consequences cannot yet be used to infer weak or
graded OP.

## 5. Deformation of exact structures

Enomoto proves that every exact structure on
\(\operatorname{proj}\Gamma\) is admissible when \(\Gamma\) is artinian and
classifies admissible exact structures by sets of suitable simple modules:

references/items/papers/enomoto-classifications-of-exact-structures-and-cm-finite-algebras/source/main.tex:1002-1007 and 1018-1030.

Equivalently, they are classified by sets of dotted AR arrows:

main.tex:1101-1118.

The empty and full selections are the split and maximal exact structures,
and projective/injective objects are read off from sources/targets of chosen
dotted arrows:

main.tex:1122-1127.

Admissibility is left-right symmetric under passage to the opposite ring:

main.tex:1009-1015.

Together with exact opposition, this gives the deformation principle needed
for the program: opposite/dual exact structures occur in paired Boolean-cube
vertices and have opposite OP defect polynomial; a duality-fixed vertex has
graded OP.  A nonfixed two-vertex orbit gives only cross-profile identities,
not OP at either vertex.  The cube classification is proved/literature; the
OP formulation is the formal corollary proved in the companion note.

## 6. Nearby theories which do not answer relative OP

Campanini--Fedele--Yıldırım identify pretorsion classes in
\(\operatorname{mod}A\) with quotient- and finite-direct-sum-closed
subcategories, exactly the ambient \(D(\operatorname{mod}A)\) convention:

references/items/papers/campanini-fedele-yildirim-lattices-of-pretorsion-classes/source/CampaniniFedeleYildirim.tex:408-427.

They identify the dual pretorsion-free classes with submodule- and
finite-direct-sum-closed subcategories at lines 468-479, but explicitly say
that the remaining theory is not obtained by straightforward dualization.
Their Proposition at lines 1247-1256 proves

\[
 L_Q(A)\text{ distributive}
 \quad\Longleftrightarrow\quad
 \text{every indecomposable has a unique maximal submodule}.
\]

For finite-length modules, the last condition is equivalent to simple top.
This completes the exact source audit requested by relative-program ledger
row 30.  It supplies a useful ambient endpoint property, but no equality of
the \(D\)- and \(I\)-rank profiles.

Igusa--Maresca's recent pseudo-torsion theory gives a bijection between
pseudo-torsion and pseudo-torsion-free classes:

references/items/arxiv/2603.27709v1/source/ptor_arXiv_v1b.tex:627-636.

This is a genuine weak-count symmetry in a nearby setting, but not the
project's weak OP.  Their classes must be closed under strict extensions and
strict quotients/subobjects, defined at lines 289-322 and 591-605.  Their
line 391 explicitly distinguishes these strict quotients from the broader
admissible quotients relevant to the induced exact structure.  The theorem
is therefore inspiration for a possible perpendicular-map mechanism, not
evidence that weak OP already holds here.

## 7. Research consequence

The literature supports a clean three-part program:

1. use exact anti-duality to dispose of self-dual categories and
   duality-fixed deformation vertices;
2. compute the first genuinely unconstrained coefficients below degree
   \(n-1\) for torsion and torsion-free classes in types \(A_3,A_4,D_4\),
   keeping dual pairs only once;
3. if weak equality persists without graded equality, test whether a
   perpendicular construction survives after removing the strict-extension
   requirement seen in pseudo-torsion theory.

The smallest type-\(A_2\) induced categories already satisfy graded OP by the
companion formal note.  No literature theorem found in this focused audit
settles the first nontrivial higher-Dynkin cases.

## Proposed ledger changes

- Add the terminology warning: Sauter's inflation-/deflation-closed
  convention is not \(I(\mathcal E)/D(\mathcal E)\); use
  admissible-subobject/admissible-quotient language in literature-facing
  text.
- Add as proved/agent, with Enomoto's AR-existence theorem as source input:
  in the Hom-finite finite-indec intended scope, the numbers of
  indecomposable projectives and injectives are equal.  Consequently the
  \(q^{n-1}\) OP coefficient obstruction is vacuous there.
- Split row 18.  Mark torsion(-free) quasi-abelianity and equality of its
  intrinsic and ambient induced exact structures proved/literature from
  Tattar; leave the relative rejective identification and its
  quasi-hereditary consequences unverified.
- Replace row 30's source-audit-pending wording by the exact CFY locator
  CampaniniFedeleYildirim.tex:1247-1256, together with lines 408-427 for the
  identification with \(L_Q(A)\).  Subject to the repository's treatment of
  the cited public preprint, upgrade its source status accordingly.
- Add the source-backed deformation statement: admissible exact structures
  form the dotted-arrow Boolean family and opposition pairs its vertices.
  Cite Enomoto main.tex:1002-1030, 1009-1015, and 1101-1127.
- Add as proved/agent: an exact self-duality forces graded relative OP; in
  particular, canonical duality gives a CM-finite commutative
  Cohen--Macaulay family.  Keep Frobenius structure without exact
  anti-duality separate.
