# Cluster-tilting tensor units: preserved independent audits

Date: 2026-09-11T18:40:03+09:00
Agent: /root, preserving /root/last_layer_audit

The three reports below are preserved from the independently written scratch
reports by /root/last_layer_audit. Their original timestamps and provenance
remain in each report. Root checked their load-bearing steps against the
[integrated proof](2026-09-11-184003-cluster-tilting-tensor-units-and-summand-counts.md). A subsequent bounded integration
review returned PASS: the local/global hypotheses, residue-field scope,
Hopf signs, all-field source conversions and quotient duality match these
reports. No owner verification or publication-novelty certification is claimed.

---

# Cluster-tilting tensor units: independent categorical proof audit

Date: 2026-09-11T18:22:13+09:00
Agent: /root/last_layer_audit

Provenance: bounded independent audit of /root's categorical theorem, its two subsequently proposed all-field strengthenings, and the connected graded cocommutative Hopf application. Scratch only; no canonical files or Git state changed.

**Verdict: PASS.** The internal-endomorphism separability section is genuinely bimodule-linear. Both all-field strengthenings also pass. The Hopf application passes with cocommutativity and the Hopf structure understood in the dg/graded symmetric category, including Koszul signs. This distinction is automatic for the previous even-degree hosts, but an arbitrary grading on an ordinary cocommutative Hopf algebra need not give a dg Hopf algebra.

## 1. Exact abstract theorem

Let C be a nonzero k-linear Hom-finite Krull–Schmidt rigid symmetric monoidal triangulated category, with tensor exact and with the usual compatibility of suspension and tensor. Every object is therefore dualizable. Suppose End_C(1) = k and that the tensor unit is d-cluster-tilting, for d >= 2, using degrees 1 through d-1.

Over every field k:

1. Every nonzero d-rigid object X is d-cluster-tilting.
2. End_C(X) is a finite-dimensional simple separable k-algebra.
3. Every such X is isotypic: it is a finite positive direct sum of copies of one indecomposable object. In particular every basic d-cluster-tilting object has exactly one indecomposable summand.

If k is algebraically closed, the indecomposable d-rigid objects are precisely the tensor-invertible objects. Equivalently the basic d-cluster-tilting objects are precisely the Picard objects. All nonzero d-rigid objects are then finite positive sums of copies of one Picard object.

The algebraic-closure hypothesis is not required for the count assertion. It is required in the given argument for identifying the endomorphism division algebra of an indecomposable with k, and hence for the Picard classification.

## 2. The internal end object is a sum of units

Choose duality maps

    coev: 1 -> X tensor X*,
    ev: X* tensor X -> 1.

The duality adjunction identifies

    Hom_C(1,(X tensor X*)[i]) = Hom_C(X,X[i]).

Therefore, if X is d-rigid, the unit's cluster-tilting orthogonality puts A = X tensor X* in add(1). Symmetry puts B = X* tensor X in add(1) as well. Pulling the shift through an exact tensor functor introduces no change in the vanishing assertion; every structural map used below has degree zero.

Since End(1) = k and C is Krull–Schmidt, add(1) is equivalent to finite-dimensional vector spaces. For objects U,V in add(1), the canonical map

    Hom(1,U) tensor_k Hom(1,V) -> Hom(1,U tensor V)

is an isomorphism. Thus this equivalence identifies their tensor products with ordinary vector-space tensor products; Hom(1,-) need not be strongly monoidal outside this subcategory.

## 3. Evaluation splits without a dimension hypothesis

The evaluation ev is nonzero whenever X is nonzero. Otherwise the triangle identity

    (id_X tensor ev)(coev tensor id_X) = id_X

would make id_X zero. As B is a finite sum of copies of 1, the nonzero map ev:B to 1 is a nonzero row over k and has a section e:1 to B with ev e = id_1.

The section e need not be the symmetric image of coev. In particular the proof does not assume that the categorical dimension of X is nonzero or invertible.

## 4. The proposed section is an A-bimodule section

The internal end object A = X tensor X* has unit coev and multiplication

    mu = id_X tensor ev tensor id_(X*): A tensor A -> A.

Define

    s = id_X tensor e tensor id_(X*): A -> A tensor A.

The equation mu s = id_A follows directly from ev e = id_1. Both bimodule equations hold:

    s mu = (mu tensor id_A)(id_A tensor s),
    s mu = (id_A tensor mu)(s tensor id_A).

For the first, both sides contract the middle X* tensor X pair from the original two inputs and insert e between the surviving outer factors. For the second, the contraction is on the other side of the inserted pair. Associativity and the interchange law give precisely these equalities. No crossing of the inserted factors, no condition on e beyond ev e = 1, and no division by a categorical trace are needed.

All objects in these equations lie in add(1). Applying Hom(1,-) therefore gives an ordinary bimodule section of multiplication in

    R = Hom_C(1,A) = End_C(X),

with the internal composition convention displayed above. Thus R is a separable finite-dimensional k-algebra.

For completeness, separability implies semisimplicity here without another categorical theorem. If s(1) = sum_i x_i tensor y_i, then sum_i x_i y_i = 1 and the bimodule identity gives

    sum_i a x_i tensor y_i = sum_i x_i tensor y_i a.

For any surjection of finite R-modules and any k-linear section sigma, the formula sum_i x_i sigma(y_i w) supplies an R-linear section. Hence every finite module short exact sequence splits and R is semisimple.

## 5. There is only one simple block, over any field

Suppose End(X) had two different simple blocks. Krull–Schmidt splitting gives nonzero summands M,N of X selected from different blocks, with Hom_C(M,N) = 0.

The object M* tensor N is a direct summand of X* tensor X, so belongs to add(1). Its multiplicity there is

    dim_k Hom_C(1,M* tensor N) = dim_k Hom_C(M,N) = 0,

where symmetry provides the indicated duality convention. Therefore M* tensor N = 0.

Because M is a nonzero rigid summand, the evaluation M* tensor M to 1 is nonzero and splits by the same argument as above. Tensor that splitting with N. It makes N a retract of

    M* tensor M tensor N
      = M tensor (M* tensor N)
      = 0,

using symmetry. This contradicts N being nonzero. Hence End(X) is a single matrix block over a finite-dimensional division algebra. Together with separability, it is simple separable, and X is isotypic. Every basic nonzero d-rigid object consequently has one summand.

Symmetry is load-bearing in this step, as it is in placing both dual tensor orders inside add(1). The result is not being asserted for arbitrary nonsymmetric monoidal categories.

## 6. Every nonzero rigid object is already cluster-tilting

Let X be nonzero and d-rigid. Suppose first that Hom_C(X,Y[i]) = 0 for 1 <= i < d. Duality and unit orthogonality imply

    X* tensor Y in add(1).

By symmetry the evaluation X tensor X* to 1 is nonzero and split. Tensor its section and retraction with Y. It follows that Y is a retract of

    X tensor X* tensor Y,

which is a finite sum of copies of X. Hence Y belongs to add(X).

For the other orthogonal, Hom_C(Y,X[i]) = 0 gives Y* tensor X in add(1). Taking its dual gives X* tensor Y in add(1), since a rigid symmetric category identifies the double dual with the original object and the dual of a finite sum of units is the same sum. The preceding retraction again puts Y in add(X).

The reverse containments follow from d-rigidity. Hom-finiteness supplies both left and right add(X)-approximations by taking bases of Hom spaces. Thus X is d-cluster-tilting. Conversely every d-cluster-tilting object is d-rigid by definition, and in a nonzero category it cannot be zero.

## 7. Picard classification over an algebraically closed field

If X is indecomposable, End(X) is local. Semisimplicity therefore makes it a finite-dimensional division algebra. Over an algebraically closed field it equals k. Since A lies in add(1), its multiplicity is

    dim_k Hom(1,A) = dim_k End(X) = 1.

Thus X tensor X* is isomorphic to 1; symmetry also gives X* tensor X isomorphic to 1. This proves tensor invertibility.

Conversely tensoring with an invertible object is an exact autoequivalence and takes the cluster-tilting unit to that object. It is indecomposable because its endomorphism ring equals End(1) = k. This proves the claimed Picard classification.

An equivalent direct compatibility check also passes: if two invertible indecomposable rigid objects M,N are compatible, then M* tensor N lies in add(1) by unit orthogonality. Being invertible it has endomorphism ring k, so it is one copy of the unit and M is isomorphic to N.

## 8. Application to the full dg singular category of E

Let E be a finite-dimensional nonnegative strictly graded-symmetric cocommutative dg Hopf algebra with zero differential, E_0 = k, E_1 = 0, and DE = E[L] for L >= 3. The Hopf algebra and cocommutativity are understood in the symmetric category of graded complexes, with Koszul signs. The even-degree hosts, and the characteristic-two example already studied, meet this convention automatically.

The diagonal tensor product makes dg E-modules symmetric monoidal, with unit the augmentation module k. Tensor over k preserves quasi-isomorphisms and is exact. The following argument handles every pvd object, not only modules with finite-dimensional underlying vector spaces.

If X belongs to pvd E, its underlying k-complex is perfect: it is quasi-isomorphic over k to its finite-dimensional total cohomology with zero differential. The usual Hopf action on D X = Hom_k(X,k) defines the dual object, which again has finite total cohomology. The natural comparison

    D X tensor Y -> Hom_k(X,Y)

is a quasi-isomorphism on underlying k-complexes for every Y, because X is perfect over k. With the Hopf internal-Hom action and the symmetric conventions it is E-linear. This identifies tensoring by D X with the internal-Hom adjoint to tensoring by X. The adjunction unit and counit yield evaluation, coevaluation and the triangle identities in the derived category. Thus all pvd objects are dualizable even when no strictly finite underlying dg-module representative has been chosen.

Perfect E-objects form a tensor ideal inside pvd E. For the generator E, diagonal tensor E tensor X untwists by the Hopf antipode to the free E-module on the underlying k-complex of X. Finite total cohomology over k makes this a finite direct sum of free shifts in the derived category. Exactness and summands then establish the assertion for every perfect object. It follows that the Verdier quotient S(E) inherits the symmetric exact tensor and its duality. The unit is the image of k.

The strict-symmetry cobar theorem and positive Koszul duality give the generalized cluster realization used previously, now with socle degree L. The relevant checked sources are Han–Liu–Wang, arXiv:1810.05969v1, `source/arxiv-source.tex:1426–1438,1650–1719`, and Fushimi, arXiv:2409.08842v2, `source/main.tex:856–860,904–929,1191–1201`. The hypotheses apply over the base k: E is finite with nilpotent positive augmentation ideal, and E_1 = 0 supplies positive-side pvd-finiteness. The cobar generators are strictly negative, so H^0 of the smooth L-CY model is k. Under the derived/singular identification, k corresponds to the canonical cluster-tilting object.

Consequently S(E) is nonzero, Hom-finite and Krull–Schmidt, its unit has endomorphism ring k, and that unit is (L-1)-cluster-tilting. All hypotheses of the abstract theorem hold. Over every field, every basic (L-1)-cluster-tilting object in this entire category has exactly one summand. This includes objects with no finite graded zero-differential representative and therefore goes beyond the previously audited graded-module induction obstruction. Over algebraically closed k, its basic cluster-tilting objects are exactly its tensor-invertible objects.

The Hopf and symmetry hypotheses are substantive. No assertion is made that an arbitrary smooth connective CY dg algebra yields such a symmetric monoidal singular category, nor that an arbitrary ordinary Hopf grading is compatible with the dg Koszul signs. The constant-summand conjecture at its full stated scope remains unresolved.

No computations or new data files were produced. The source reuse supports the categorical realization; the new separability and rigidity proof is recorded as proved/agent, without a publication-novelty claim.

---

# A local endomorphism ring of the tensor unit: independent audit

Date: 2026-09-11T18:27:52+09:00
Agent: /root/last_layer_audit

Provenance: independent bounded audit of /root's extension of the tensor-unit cluster-tilting theorem from a field to a finite-dimensional commutative local algebra. Scratch only; no canonical edits or Git operations.

**Verdict: PASS.** Evaluation splits, the separable algebra has the claimed radical, the cross-corner Nakayama argument is valid, and the rank-one deduction is correct. No centrality of the entire endomorphism algebra over its center is being assumed.

## Exact scope

Let C be a nonzero k-linear Hom-finite Krull–Schmidt rigid symmetric monoidal triangulated category, with exact k-bilinear tensor and the usual tensor/suspension compatibility. Suppose its tensor unit is d-cluster-tilting, d >= 2. Let

    R = End_C(1),  J = rad R,  kappa = R/J,

and assume R is a finite-dimensional commutative local k-algebra.

Then every nonzero d-rigid object is d-cluster-tilting and isotypic. Every basic d-cluster-tilting object therefore has one indecomposable summand, over any field k and any residue field kappa.

If kappa is algebraically closed, every indecomposable d-rigid object is tensor-invertible. Conversely every tensor-invertible object is indecomposable and d-cluster-tilting. Thus in that case the basic cluster-tilting objects are exactly the Picard objects.

## 1. The central action and sums of units

The ring R acts naturally on every object via the tensor unit constraints. Naturality makes its action central in End_C(X) for every X. Consequently J End_C(X) is a two-sided nilpotent ideal: if J^s = 0, then (J End_C(X))^s = 0. This is the precise centrality needed below.

Because R is local, every finitely generated projective R-module is free. The functor Hom_C(1,-) identifies add(1) with finite free R-modules. In particular an object in add(1) is a finite direct sum of copies of 1, and the canonical map

    Hom(1,U) tensor_R Hom(1,V) -> Hom(1,U tensor V)

is an isomorphism for U,V in add(1).

For a d-rigid X, duality and the unit's orthogonality put A = X tensor X* in add(1); symmetry does the same for B = X* tensor X. Under the above equivalence,

    Hom(1,A) = End_C(X)

is a finite free R-module, with the central R-action just described.

## 2. Evaluation splits over the local base

Take evaluation ev:B to 1 and coevaluation coev:1 to A satisfying the triangle identities. Choose an isomorphism B = 1^n and write evaluation as a row (r_1,...,r_n) over R.

If every r_i belonged to J, then the triangle identity

    (id_X tensor ev)(coev tensor id_X) = id_X

would express id_X as sum_i r_i f_i for endomorphisms f_i of X. Thus id_X would belong to J End_C(X), a nilpotent ideal. This is impossible for nonzero X.

Hence some r_i lies outside the maximal ideal J and is a unit in R. The row therefore has a section e:1 to B with ev e = id_1. Locality is important: nonzero evaluation alone would not suffice over a general ring, and the proof explicitly establishes that the row is unimodular.

## 3. Separability and the radical equality

The internal algebra A = X tensor X* has multiplication mu = id_X tensor ev tensor id_(X*) and unit coev. The map

    s = id_X tensor e tensor id_(X*): A -> A tensor A

is an A-bimodule section of mu, exactly as in the preceding field-base audit. Both bimodule identities follow by inserting e between the surviving outer factors and contracting the original adjacent dual pair.

Applying Hom(1,-) on add(1), and using its tensor identification over R, makes

    E = End_C(X)

a finite free separable R-algebra. Its scalar action is central; E itself need not be commutative or central over R in the stronger sense of having center exactly R.

Base change of the bimodule section to kappa shows that E/JE is a finite-dimensional separable kappa-algebra and hence semisimple. On the other hand JE is nilpotent, because J is central and nilpotent. Thus

    JE is contained in rad E,
    rad E / JE = rad(E/JE) = 0,

and therefore rad E = JE. This uses only elementary finite-dimensional radical theory, not a claim that separable algebras over nonfields are semisimple rings.

## 4. Distinct indecomposable summand types cannot occur

Suppose M,N are nonisomorphic indecomposable summands of a nonzero d-rigid X. Their primitive idempotents select different simple blocks of E/rad E: in a Hom-finite Krull–Schmidt category the semisimple quotient of the endomorphism algebra has one matrix block for each indecomposable isomorphism type.

Equivalently, every morphism between these two nonisomorphic indecomposables is radical. Indeed a composite back to M cannot be invertible without splitting M off the indecomposable N and making them isomorphic; locality of End(M) gives the radical criterion. Thus the cross corner H = Hom_C(M,N) satisfies

    H = e_N (rad E) e_M = e_N (JE) e_M = J H,

where centrality of J justifies the last equality. The finite R-module H is zero by Nakayama's lemma.

The object M* tensor N belongs to add(1), as a summand of X* tensor X. Duality identifies its Hom from 1 with Hom_C(M,N) = 0. Faithfulness of Hom(1,-) on add(1) gives M* tensor N = 0.

The split evaluation M* tensor M to 1 from Section 2, tensored with N, makes N a retract of M* tensor M tensor N. Symmetry identifies this object with M tensor (M* tensor N) = 0. This contradicts N being nonzero.

Therefore X is isotypic. No algebraic-closure assumption is used here.

## 5. Rigidity already implies cluster-tilting

Suppose Hom_C(X,Y[i]) = 0 for 1 <= i < d. Duality and the unit's cluster-tilting property imply X* tensor Y belongs to add(1). The evaluation X tensor X* to 1 also splits, by symmetry and Section 2. Tensoring that splitting with Y makes Y a retract of

    X tensor (X* tensor Y),

a finite sum of copies of X. Hence Y belongs to add(X).

For the other orthogonal, Hom_C(Y,X[i]) = 0 puts Y* tensor X in add(1). Taking duals gives X* tensor Y in add(1), so the same argument applies. The reverse containments follow from d-rigidity, and Hom-finiteness gives both add(X)-approximations. Every nonzero d-rigid object is therefore d-cluster-tilting.

## 6. Algebraically closed residue field and rank one

If X is indecomposable, E = End_C(X) is local. By Section 3 its quotient E/JE is consequently a finite-dimensional division algebra over kappa. If kappa is algebraically closed, it equals kappa. Since E is finite free over R,

    rank_R E = dim_kappa(E/JE) = 1.

The internal end object A belongs to add(1), where its multiplicity equals that free rank. Thus X tensor X* is isomorphic to 1. Symmetry supplies X* tensor X isomorphic to 1 as well, proving tensor invertibility. In fact the unital map R to E is then an isomorphism, though that stronger algebra assertion is not needed for the tensor conclusion.

Conversely tensoring with an invertible object is an exact autoequivalence taking the cluster-tilting unit to that object. Its endomorphism ring is R, which is local, so it is indecomposable. This establishes the precise Picard classification over algebraically closed residue field.

## Scope limits

The commutative local finite-dimensional premise on R, the symmetric rigid tensor structure, and the unit's full cluster-tilting orthogonality are all used. The argument does not construct such a tensor structure on an arbitrary generalized cluster category. Over a general residue field the count remains one, but the indecomposable endomorphism division algebra need not equal that residue field; tensor invertibility is not asserted in that case.

No computation, source-discovery claim, or publication-novelty claim is involved. No data files were produced.

---

# Strictly commutative CY dg algebras: independent cluster-count audit

Date: 2026-09-11T18:33:52+09:00
Agent: /root/last_layer_audit

Provenance: independent bounded audit of /root's corollary of the local-base tensor-unit theorem. Scratch only; no canonical files or Git state changed.

**Verdict: PASS.** The quotient is rigid symmetric monoidal, the canonical unit and its endomorphism ring match the exact all-field generalized-cluster theorem, and its central idempotents give the stated product decomposition. No extra properness, perfection of the ground field, formality, completed-model, or cyclic-homology hypothesis is required.

## Exact statement

Let k be a field, d >= 2, and let Pi be a strictly graded-commutative homologically smooth connective dg k-algebra such that

    RHom_(Pi^e)(Pi,Pi^e) = Pi[-d-1]

in the bimodule derived category and H^0(Pi) is finite-dimensional. Strict graded commutativity is with the dg Koszul signs. A nonzero differential is allowed here; this proof does not use the previous zero-differential graded-stable orbit argument.

Write R = H^0(Pi), and let r be the number of nonzero local factors of this finite-dimensional commutative algebra. Then every basic d-cluster-tilting object in

    C(Pi) = per Pi / pvd Pi

has exactly r indecomposable summands. If k is algebraically closed, these basic cluster-tilting objects are precisely the tensor-invertible objects for the descended derived tensor over Pi.

If R = 0, connectivity makes Pi acyclic, the category is zero, and the assertion is the zero-summand degenerate case. In the rest of the proof assume R is nonzero.

## 1. Exact generalized-cluster source and conventions

The directly matching all-field primary source is Lingyan Guo, *Cluster tilting objects in generalized higher cluster categories*, arXiv:1005.3564v2, `source/arxiv-source.tex`:

- Lines 182–206 begin with an arbitrary field and impose exactly homological smoothness, vanishing H^p for p > 0, finite-dimensional H^0, and bimodule (m+2)-Calabi–Yau duality.
- Lines 242–246 place the finite-total-cohomology category inside per and define the Verdier quotient.
- The theorem at lines 249–269 states that the quotient is Hom-finite and (m+1)-CY, that the image of the regular module is cluster-tilting for vanishing degrees 1 through m, and that its endomorphism algebra is H^0.
- The fundamental domain is the intersection of per with two orthogonality/truncation conditions at lines 433–435. It is therefore closed under direct summands. The additive equivalence of this domain with the quotient is at lines 1011–1015.
- The proof of the endomorphism and vanishing statements is at lines 1063–1089.

Set m = d-1. Guo's terminology calls this an m-cluster-tilting object; its displayed vanishing range is precisely the d-cluster-tilting convention used here. Hom-finiteness and the summand-closed fundamental domain make the quotient idempotent-complete and Krull–Schmidt, since per has split idempotents. The unit is nonzero because its endomorphism algebra is the nonzero R.

Hanihara–Iyama, arXiv:2508.12836v2, `source/correspondence.tex:159–164,1642–1654`, uses the present d convention and the same canonical object/fundamental-domain facts. These locators were read as a consistency check.

The later Guo paper arXiv:1201.1822v1 has a blanket algebraically closed characteristic-zero convention at `source/arxiv-source.tex:281`. It is not being used to certify the arbitrary-field scope of this corollary.

## 2. The tensor structure and the finite-valued ideal

Strict graded commutativity makes derived tensor over Pi symmetric monoidal on its derived module category, with unit Pi. For every perfect P, the object

    P^vee = RHom_Pi(P,Pi)

is its tensor dual. For example the natural map P^vee tensor_Pi^L Y to RHom_Pi(P,Y) is an isomorphism for P = Pi, and the class of P for which this holds is closed under shifts, finite triangles and retracts. Hence all of per Pi is rigid. Tensor is exact.

Smoothness implies pvd Pi is contained in per Pi. One can also see this directly from a finite bimodule-cell construction of the diagonal: tensoring such a construction with a finite-total-cohomology module replaces a free bimodule by a free Pi-module on a perfect k-complex, which is perfect over Pi.

If X is in pvd Pi and P is perfect, then X tensor_Pi^L P belongs to the thick subcategory generated by X, since P belongs to thick(Pi). It has finite total cohomology. Thus pvd Pi is a thick tensor ideal of per Pi, not merely a thick subcategory.

This ideal is closed under duality. In a rigid category X^vee is a retract of X^vee tensor X tensor X^vee by the triangle identities; if X lies in the ideal, the latter tensor lies there. Equivalently the relative CY duality in the source identifies the cohomology of RHom_Pi(X,Pi) with shifted k-duals of the finite cohomology of X.

Therefore the Verdier quotient inherits an exact symmetric monoidal structure and all the duality maps. Its unit is pi(Pi). The usual quotient construction suffices; no extra idempotent completion is inserted. The cluster theorem from Section 1 gives

    End_(C(Pi))(pi(Pi)) = H^0(Pi) = R

and makes that unit d-cluster-tilting.

## 3. Splitting central unit idempotents

Write the finite-dimensional commutative algebra as

    R = R_1 times ... times R_r,

where each R_i is nonzero and local, and let e_i be the corresponding orthogonal central idempotents. Since C(Pi) has split idempotents, they split its tensor unit as

    1 = U_1 direct_sum ... direct_sum U_r,
    End(U_i) = R_i.

There is no need to lift e_i to a strict chain-level idempotent in Pi. The canonical action of End(1) on every object is central and commutes with suspension. Tensoring with U_i is the exact projector corresponding to e_i. The tensor of U_i with U_j is the image of e_i e_j on the unit, hence zero for i unequal to j and U_i for i equal to j.

Every object X consequently decomposes as

    X = direct_sum_i (U_i tensor X).

Let C_i be the image of the i-th projector. It is a full thick triangulated subcategory, with tensor unit U_i, inherited symmetric tensor and duality. Cross-component morphisms vanish by naturality of the central idempotents. Thus C(Pi) is the finite product of the C_i as both a triangulated and a symmetric monoidal category, with componentwise tensor.

Each C_i is nonzero, Hom-finite and Krull–Schmidt. Its unit has endomorphism algebra R_i. Unit orthogonality also restricts: for Y in C_i, all Homs from U_j for j unequal to i vanish, so the global unit's d-cluster-tilting conditions are exactly those of U_i inside C_i. Thus every local component satisfies the audited local-base theorem.

## 4. Counting and tensor invertibility

A global d-cluster-tilting object T decomposes as direct_sum_i T_i, with T_i in C_i. Each T_i is d-cluster-tilting in its own component: test the global orthogonality condition against objects supported in that component. In particular no T_i is zero, because C_i is nonzero. Conversely componentwise cluster-tilting objects assemble to a global one.

The local-base theorem says that the basic representative of each T_i is indecomposable, over every field. Distinct components have no common nonzero isomorphism types. Hence a global basic T has exactly r summands.

If k is algebraically closed, each residue field of R_i is k, because R_i is finite-dimensional over k. The local theorem makes each basic T_i tensor-invertible relative to the unit U_i. Let its inverse be V_i. Then

    (direct_sum_i T_i) tensor (direct_sum_i V_i)
      = direct_sum_i U_i = 1,

since cross-component tensors vanish. The reverse product is identical. Thus every global basic cluster-tilting object is tensor-invertible, even though it has r summands when r > 1.

Conversely an invertible object is the image of the unit under an exact tensor autoequivalence, hence cluster-tilting. The unit is basic: its r summands have local endomorphism rings and lie in pairwise orthogonal components. Its image under an equivalence is therefore basic. This proves the exact Picard characterization in the algebraically closed case.

## 5. A nonempty example

For any field and any positive even integer d, take Pi = k[t] with degree(t) = -d and zero differential. It is strictly graded-commutative, connective, and H^0(Pi) = k.

Its enveloping algebra is k[t_left,t_right]. The regular homogeneous element t_left - t_right gives a finite semifree bimodule resolution of Pi with two generators: one in degree zero and one in degree -d-1, whose differential is t_left - t_right. Thus Pi is homologically smooth. Applying Hom over Pi^e to that resolution gives

    RHom_(Pi^e)(Pi,Pi^e) = Pi[-d-1],

so it has the required (d+1)-CY property. In particular k[t] with degree(t) = -2 is a strictly commutative 3-CY example. The theorem gives one summand for every basic d-cluster-tilting object of its nonzero cluster category.

## Scope

The corollary establishes the full constant count inside the class of strictly graded-commutative smooth connective CY dg algebras with finite H^0. It does not supply the required symmetric tensor structure for arbitrary noncommutative CY dg algebras and therefore does not resolve the unrestricted fixed-pool conjecture.

No computations or data files were produced. Source hypotheses and locators were checked locally; no publication-novelty claim is made.
