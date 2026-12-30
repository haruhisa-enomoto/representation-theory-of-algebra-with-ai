# Magnitude homology, Auslander algebras, and vertex supports

Date: 2026-09-12T18:47:39+09:00
Agent: Codex (GPT-6)

## Scope and outcome

The owner asked whether general magnitude theory offers categorical or
combinatorial directions beyond the conjecture proof, and questioned the
intuition behind the newly introduced coefficients mu. This is a bounded
literature investigation and mathematical construction inside the magnitude
thread. No manuscript, frozen proof, or formalization is revised.

The literature already connects magnitude with Euler forms, augmented bar
homology, Yoneda algebras, and Koszulity. The specialization and support-complex
construction below are `proved/agent`, not independently audited. They give a
categorical interpretation of mu as an Euler characteristic. They do not prove
its positivity, nor claim that this application is new in the literature.

Assume A is basic, finite-dimensional, and representation-finite over an
algebraically closed field k. Modules are finite-dimensional right modules.
Let C=ind A be a skeleton of indecomposables, G their direct sum,
Gamma=End_A(G), and E=Gamma/rad Gamma. Set N=|ind A|, n=n(A), and let a count
AR arrows with multiplicity. Put sigma(A)=chi(mod A)-n.

## 1. What the sources establish

**Euler forms.** Chuang--King--Leinster prove, for a finite-dimensional algebra
Gamma of finite global dimension over an algebraically closed field,

```
chi(proj_ind Gamma) = sum_i (-1)^i dim Ext^i_Gamma(E,E).
```

Here E is a basic direct sum of the simple Gamma-modules. Applying this to an
Auslander algebra is already the starting point of BHK, not a new observation.
For Gamma=End_A(G), global dimension is at most two, and the three dimensions
are N, a, N-n. This recovers chi(mod A)=2N-a-n.

**Magnitude homology.** Leinster--Shulman construct magnitude homology for
semicartesian enrichment. Ordinary Vect_k with its tensor product is not
semicartesian: the unit k is not terminal. Their concluding remark explicitly
discusses the CKL formula as an example requiring an extension of their setup.
Asao--Ivanov use augmented enriched categories, removing precisely this
restriction, and identify magnitude (co)homology with derived (co)invariants.
Over a field their flatness/projectivity hypotheses hold automatically.

**Grading and Koszulity.** Asao--Ivanov identify magnitude homology of finite
quasimetric spaces with bigraded Tor over their distance algebras, and magnitude
cohomology with the corresponding Yoneda algebra. Ivanov--Mukoseev characterize
diagonal digraphs by Koszulity of their distance algebras. This is a genuine
bridge to representation theory. The distance algebra of the underlying AR
digraph is generally different from the Auslander algebra: shortest-path
relations do not encode the module category's linear mesh relations. Thus the
digraph theorem cannot simply be applied to A by forgetting its enrichment.

## 2. The canonical augmentation of ind A

For X,Y in C define a linear map eps_XY:Hom_A(X,Y)->k by zero if X!=Y, and
by the residue map End_A(X)->End_A(X)/rad End_A(X)=k if X=Y. The latter
identification is canonical through scalar multiples of the identity.

These maps define an augmented k-linear category. To check composition, work
modulo the categorical radical: C/rad C is the discrete k-linear category on
its objects. Off-diagonal maps and noninvertible endomorphisms are in the
radical ideal, while each diagonal quotient is k. Equivalently, a composition
X->Y->X through a distinct indecomposable cannot be invertible, since otherwise
X would be a direct summand of Y. Identities have augmentation one.

This uses the skeleton of indecomposables. The same rule is not an augmentation
on the whole additive module category, where split inclusions and projections
between distinct objects occur.

**Proposition.** With Vect_k enrichment, this augmentation, and the identity
size functor to Vect_k, Asao--Ivanov magnitude homology has the model

```
C_0(A) = direct sum_{X in ind A} k[X],
C_r(A) = direct sum_{X_0,...,X_r}
         rad(X_0,X_1) tensor_k ... tensor_k rad(X_(r-1),X_r),  r>=1.
```

The differential composes consecutive radical maps with alternating signs;
the two exterior faces vanish because all factors have augmentation zero.
In particular d:C_1->C_0 is zero. Tuples may repeat objects.

*Proof.* Start with the augmented magnitude nerve in Asao--Ivanov. Normalizing
removes inserted identity maps. At a diagonal Hom space the canonical splitting
End(X)=k id_X direct sum rad End(X) identifies this quotient with the radical;
at an off-diagonal Hom space the whole space is radical. The augmentation kills
every normalized factor, giving the displayed differential.

The resulting complex is the relative normalized bar complex for the split
algebra Gamma over its semisimple subalgebra direct sum_X k e_X, with coefficients
E on both sides. Reverse tensor order when identifying traversal chains with
the function-composition convention for Gamma. Hence

```
H_r(C_*(A)) = Tor_r^Gamma(E,E),
H^r(Hom_k(C_*(A),k)) = Ext^r_Gamma(E,E).
```

These formulas concern k-vector spaces, with the usual matching of endpoint
idempotents under the chosen module convention. The cochain product obtained
by splitting chains agrees with the Yoneda product by the standard bar
resolution construction. It is not ordinary Hochschild homology with regular
Gamma coefficients. The trivial augmented-category module is the sum E of all
simple Gamma-modules, with a one-dimensional value at each indecomposable X.

All tensor spaces in each degree are finite-dimensional. Although the bar
complex can be unbounded, its homology is zero above degree two because Gamma
is an Auslander algebra. Duality over k and the simple resolutions therefore
give the dimension list

```
(dim H_0,dim H_1,dim H_2) = (N,a,N-n).
```

Its homological Euler characteristic is chi(mod A), by CKL. We do not evaluate
an infinite alternating sum of the dimensions of bar chain groups at q=1:
that sum need not converge. Finite homological Euler characteristics suffice.

## 3. Remove the simple objects to obtain excess

Let K(A) be the subcomplex spanned by the n simple A-modules in degree zero
and zero in other degrees. It is a subcomplex since d:C_1->C_0 is zero.
Define

```
R_*(A)=C_*(A)/K(A).
```

This reduction is relative to the simple A-modules; it is not the usual
topological reduction by a single basepoint. Its homology dimensions are

```
(N-n,a,N-n),          chi_hom R_*(A)=sigma(A).
```

**A necessary limitation.** Vanishing excess does not mean this homology
vanishes. For A=k(1->2), let P be its indecomposable of dimension (1,1),
let U be its simple socle and V its simple top. The only radical maps between
indecomposables are scalar multiples of U->P and P->V; their composition is
zero. After removing the two simple degree-zero classes, the complex is

```
degree:       0    1    2
dimension:   1    2    1,
differential: zero.
```

Thus sigma=1-2+1=0 with nonzero homology in all three degrees. Even in type A,
neither acyclicity nor concentration in even degrees characterizes equality.
Merely replacing the number by the unfiltered homology dimensions gives only
the existing AR counts. Products, filtrations, and induced maps are the places
where additional structure can occur.

## 4. Vertex quotients give a support filtration

Fix the primitive vertex set V of A and let A_S retain exactly S subset V.
Inflation identifies ind A_S with a full subcategory of ind A. Radical Hom
spaces between its indecomposables agree with those in ind A: they are all Hom
spaces off the diagonal and the radical of the same endomorphism ring on the
diagonal. Compositions and augmentations agree as well. Thus R_*(A_S) is a
subcomplex of R_*(A), compatible with inclusions of subsets.

For nonempty T subset V define

```
D_*(T) = R_*(A_T) / sum_{U proper subset T} R_*(A_U).
```

It retains the tensor summands indexed by chains of indecomposables whose
combined vertex support is exactly T. In the induced differential a term
vanishes when composing maps removes the last occurrence of a vertex of T.
At degree zero the surviving classes are the nonsimple indecomposables with
support exactly T. Put D_*(empty)=0.

**Theorem.** D_*(T) has finite-dimensional homology, zero in degrees greater
than |T|+1, and

```
chi_hom D_*(T)
 = sum_{U subset T} (-1)^(|T|-|U|) sigma(A_U)
 = mu_A(T).
```

*Proof.* Use the finite cube with terms

```
Q_(p,q) = direct sum_{W subset T, |W|=p} R_q(A_(T\W)),
```

horizontal differential the signed inclusion maps (p decreases by one),
vertical differential the bar differential, and total degree p+q. Include
p=0. Its total complex maps to D_*(T).

For a fixed tuple of indecomposables with combined support L, the horizontal
complex has a copy of that tensor space for each W subset T\L. If L!=T this
is the augmented simplex complex on the nonempty set T\L and is contractible.
If L=T only the p=0 term remains. The same reasoning applies to degree-zero
nonsimple classes. This proves that the total complex is quasi-isomorphic to
D_*(T). Equivalently, the intersections of the support subcomplexes are
R_*(A_U) intersection R_*(A_W)=R_*(A_(U intersection W)), and their finite
inclusion-exclusion resolution is degreewise exact.

Taking vertical homology gives a first-quadrant spectral sequence

```
E^1_(p,q) = direct sum_{W subset T, |W|=p} H_q(R_*(A_(T\W)))
          => H_(p+q)(D_*(T)).
```

The E^1 page is finite-dimensional, q is at most two, and p is at most |T|-1
because R_*(A_empty)=0. This proves bounded finite homology and justifies
taking its Euler characteristic. The alternating sum on the E^1 page is
exactly the claimed inclusion-exclusion formula. No convergence of the Euler
characteristic of the unbounded bar chains is required.

Filtering R_*(A) by the cardinality of combined support gives a second finite
filtration, with associated graded pieces direct sum_{|T|=p} D_*(T). Thus there
is also a support-filtration spectral sequence from the homologies of D_*(T)
to H_*(R_*(A)). This retains more information than their Euler characteristics.

The construction explains mu categorically, but does not make it positive.
For the type-A_2 example in Section 3, the reductions at proper supports are
zero, so D_*(V)=R_*(A) already has homology dimensions (1,2,1) and mu_A(V)=0.
The coefficients are not counts of nonthin modules, nor dimensions of these
homology groups in a single degree. Claim 119 remains open.

## 5. What a graded refinement would and would not add

Suppose the Auslander algebra has a positive Koszul grading with its AR arrows
in degree one and E in degree zero. Standard representation-finite algebras
have the mesh grading with this property: the simple resolutions furnished
by the meshes have shifts zero, one, and two; projective endpoints have only
the first two terms. This also gives a direct proof of Koszulity in this case.

Let Z(q) be the matrix of graded Hom dimensions, and define graded magnitude
as the sum of entries of Z(q)^(-1). Euler characteristics of these graded
projective resolutions give

```
M_A(q)=N-a q+(N-n)q^2,
M_A(1)=chi(mod A).
```

The inverse matrix itself records the identity, AR arrows, and translation in
degrees zero, one, and two. The scalar polynomial therefore contains no
information beyond N,a,n in this setting. A bare q-refinement is unlikely to
be a substantial new direction here. The Yoneda algebra's multiplication,
relative maps, or a support filtration are stronger candidates. For a
nonstandard algebra one would have to study the actual radical filtration and
its associated graded algebra; no Koszulity or collapse is assumed for it.

The graph-magnitude/Koszul connection is consequently useful as a source of
methods, but the underlying AR graph's distance algebra is not a substitute
for Gamma. Likewise, the metric theory's positive-kernel or diversity
arguments do not apply automatically to a generally nonsymmetric Hom matrix.

## 6. Assessment and concrete next questions

The best justified direction from this check is the functorial homology of
vertex-quotient inclusions and its support filtration. It starts from an
existing magnitude-homology theory, has explicit bar models and exact
sequences, and recovers sigma and mu as homological Euler characteristics.
The immediate question is which induced maps and homology groups can be
described from tau-category data, beyond the numerical invariance already
proved in the preceding Hom-reconstruction note.

A concrete first calculation would determine D_*(T) for hereditary D_4 and
D_5, including maps from proper supports, and compare the patterns with the
proved hereditary mu coefficients. Such a calculation has not been done here.
The type-A_2 calculation already excludes the simplest hoped-for vanishing
interpretation, so no general homological concentration conjecture is proposed.

A second direction is the multiplication on Ext^*_Gamma(E,E), and eventually
higher operations if nonhomogeneous relations matter. The groups alone are
fixed by AR counts; a claim that products or higher operations distinguish
specific standard/nonstandard pairs would require an actual computation.
This is an opportunity, not a result established in this note.

The coefficient positivity and quadratic nonthin-count conjectures remain
possible projects. This check does not designate either as owner priority or
start a separate research program. It supplies a more natural categorical
framework in which to assess the former, without making it the only direction.

## Sources and exact checks

- Chuang--King--Leinster, *On the magnitude of a finite dimensional algebra*,
  Theory Appl. Categ. 31 (2016), 63--72, arXiv:1505.04281v2. Existing local
  `references/items/arxiv/1505.04281v2/source/arxiv-source.tex`, lines 203--217
  (`thm:main`) and 480--510 (`thm:inverse`). Although the item directory is
  unversioned, its recorded response headers identify the downloaded v2.
- Børve--Horiatakis--Kalck, arXiv:2607.07555v1, local `magnitude.tex`,
  lines 289--295 (`prop:CKL+Bongartz`) and 385--432 (the simple resolutions and
  AR counts). This part is already in the manuscript's mathematical input.
- Leinster--Shulman, *Magnitude homology of enriched categories and metric
  spaces*, Algebr. Geom. Topol. 21 (2021), 2175--2221, arXiv:1711.00802v4.
  Local `source/maghom_agt.tex`, lines 951--976 (normalized complex),
  1038--1044 (bar interpretation), 1560--1569 (Euler characteristic with its
  convergence hypothesis), and 1694--1703 (the linear-category limitation).
- Asao--Ivanov, *Magnitude homology is a derived functor*, arXiv:2402.14466v3.
  Local `source/main.tex`, lines 484--501 (augmentation and nerve), 831--941
  (derived coinvariants and bar resolution), 974--1032 (augmented magnitude
  homology and cohomology), 1489--1514 (distance-algebra Tor/Ext), and
  1575--1584 (`th:yoneda`). Our use of augmentation is explicit in Section 2.
- Ivanov--Mukoseev, *On diagonal digraphs, Koszul algebras and triangulations
  of homology spheres*, arXiv:2405.04748v5, Advances in Mathematics 502 B
  (2026), 111163. Local `source/main.tex`, lines 611--631 (distance algebra),
  1291--1315 (quadratic and Koszul algebra conventions), and 1393--1406
  (`th:Koszul`). Its conclusion is about distance algebras of finite digraphs.
- The standard Auslander algebra's Koszulity is also explicitly recorded in
  Chan--Iyama--Marczinzik, arXiv:2210.06180v2, local source lines 313--314.
  This check uses only that classical observation and the direct mesh-resolution
  argument above; it does not import the older version's other results.

The three newly downloaded versioned sources were fetched sequentially with
`uv run python tools/fetch_arxiv.py 1711.00802v4 2402.14466v3 2405.04748v5 --source-only`;
the helper updated their catalog entries. No exhaustive novelty or
forward-citation audit was attempted: no paper-stated open problem is claimed
resolved. The concrete homological specialization and support construction
are separate agent deductions with proofs above. No data output was produced.

## Canonical implications

Record the augmented magnitude-homology model and its exact-support quotient
as Claim 120. Keep mu positivity open; its interpretation is now a homological
Euler characteristic with possible cancellation. Add this framework as a
research opportunity in the ledger, alongside the existing numerical questions.
The frozen research proof, manuscript, and Lean development remain unchanged.
