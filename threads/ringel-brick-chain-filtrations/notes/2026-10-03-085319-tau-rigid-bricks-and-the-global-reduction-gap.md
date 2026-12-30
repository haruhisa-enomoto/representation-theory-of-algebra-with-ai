# Tau-rigid bricks: the existing obstruction and the global reduction gap

Date: 2026-10-03T08:53:19+09:00
Agent: Codex, Windows/WSL bounded structural investigation
Status: known-theorem comparison and symbolic proved/agent checks, not independently reviewed. The two detection questions below remain unresolved in this investigation; no novelty or published-open-problem claim is made.

## Outcome and terminology

The proposed question in the [reviewed boundary note](2026-10-03-084252-arbitrary-field-image-condition-repair-and-reviewed-boundary.md) meant a brick D which is ITSELF tau-rigid. It did not mean an arbitrary brick associated to an indecomposable tau-rigid module. The distinction is material.

Work with finite-dimensional right modules over a finite-dimensional unital algebra A over any field k. A brick has division endomorphism algebra. The two questions are:

- **Self-tau-rigid version:** if D is a brick and Hom_A(D,tau D)=0, is there a surjective complete lattice map q:tors A -> tors B, with B finite-dimensional over a field and tors B finite, which retains the D-labelled cover?
- **Associated-brick version:** ask the same for D=b(M):=M/(rad End_A(M))M, where M is an indecomposable tau-rigid module.

Demonet--Iyama--Jasso Theorem 4.1 and Lemma 4.3 identify the second class exactly with bricks D for which T(D) is functorially finite, and give T(b(M))=Fac M. A self-tau-rigid brick belongs to that class, since its endomorphism radical is zero and b(D)=D. The associated-brick assertion is therefore the stronger universal assertion; no converse identification of the classes is made.

**Bounded outcome:** the existing E is in neither class. Its self-Ext dimension is five, and a direct Euler inequality rules out functorial finiteness of T(E). Jasso reduction gives an interval, not a global quotient. Even for the one-arrow A2 algebra, a two-element reduction interval retaining a tau-rigid projective brick has NO extension to a whole-lattice map to that two-element target retaining its cover. This is an elementary obstruction to the proposed proof route, not a counterexample to either detection question, and not promoted as a new theorem.

## 1. The existing E settles neither version

Keep the three-arrow Kronecker algebra A=k(x,y,z:a->b) and the brick

    E=(k^2,k^2;
       X=diag(1,0), Y=diag(0,1), Z=[[0,1],[0,0]])

from Claim 32. The established computation End_A(E)=k is unchanged.

For this hereditary path algebra the standard projective resolution yields the exact sequence

    0 -> Hom_A(M,N)
      -> Hom_k(M_a,N_a) + Hom_k(M_b,N_b)
      -> Hom_k(M_a,N_b)^3
      -> Ext^1_A(M,N) -> 0.

The middle map sends vertex maps to their three failures to commute with the arrows. There are no higher Ext groups. Thus, over every field,

    dim Hom_A(M,N) - dim Ext^1_A(M,N)
      = m_a n_a + m_b n_b - 3 m_a n_b.

For M=N=E the right side is 4+4-12=-4. Since dim End_A(E)=1,

    dim Ext^1_A(E,E)=5.

Tau-rigidity implies Ext^1_A(E,Fac E)=0, so E itself is not tau-rigid.

Self-Ext nonvanishing ALONE would not exclude being an associated brick. For that, use the weight argument already available in the corrected proof. Every submodule U of E has U_a contained in U_b because X+Y=I; hence every quotient V of E has dim V_a >= dim V_b. This inequality persists under finite extensions. Consequently, if 0!=M belongs to T(E) and dim M=(u,v), then u>=v>=0 and u>0.

The Euler formula with N=E gives

    dim Hom_A(M,E) - dim Ext^1_A(M,E)
      = 2u+2v-6u = 2v-4u <= -2u < 0.

In particular Ext^1_A(M,E) is nonzero for EVERY nonzero M in T(E). If E=b(M) for an indecomposable tau-rigid M, DIJ gives T(E)=Fac M. Then M belongs to T(E), E belongs to Fac M, and tau-rigidity would give Ext^1_A(M,E)=0, a contradiction. By the same DIJ correspondence, T(E) is not functorially finite.

Therefore Claim 32 does not already refute either version. No hereditary classification of all indecomposables, assumption that rigid indecomposables are Schur, or algebraic closure was needed.

## 2. Exactly what tau-tilting reduction provides

Jasso, Reduction of tau-tilting modules and torsion pairs, arXiv:1302.2709v4, works over any field with right modules. Fix a basic tau-rigid U and its Bongartz completion T_U. Put

    C=End_A(T_U)/<e_U>,
    W=U^perp intersect left-perp(tau U).

Theorem 3.8 gives an exact equivalence W -> mod C. Theorem 3.12 gives an order isomorphism

    [Fac U, left-perp(tau U)] -> tors C,

by intersecting a torsion class in THIS INTERVAL with U^perp and applying the equivalence. DIRRT Theorem 4.12 gives the formulation for tau-rigid pairs and its following brick-compatibility proposition, source label 'bcomptred', records compatibility of labels.

An order isomorphism between these complete lattices preserves their intrinsic arbitrary joins and meets. However:
- its domain is an interval, not tors A;
- an interval's bottom and top are generally not the ambient bottom and top;
- a finite-dimensional reduction algebra C need not have finite tors C;
- even when tors C is finite, there need not be a whole-lattice homomorphism onto tors C retaining the indicated cover.

The next section proves the last obstruction directly, without assuming anything about arbitrary infinite reduction algebras.

## 3. A known pentagon obstructs globalizing the reduction

Let H=k(a->b), with right-module arrows a->b. Its indecomposables are

    Sa=(k,0), Sb=(0,k), P=(k,k; arrow=1).

This list is immediate over every field by decomposing one linear map into its kernel, rank and cokernel. P is projective and a brick, hence itself tau-rigid. The almost split sequence 0 -> Sb -> P -> Sa -> 0 gives tau Sa=Sb; Sa is tau-rigid since Hom(Sa,Sb)=0.

Write

    0 = zero torsion class,
    a = add Sa,
    b = add Sb,
    c = add(Sa+P),
    1 = mod H.

These are all torsion classes: the only nontrivial indecomposable extension is the displayed sequence, and P has quotient Sa. Their order is the pentagon

    0 < a < c < 1,
    0 < b < 1,

with b incomparable to a and c. In particular a join b = c join b = 1 and a meet b = c meet b = 0. The cover a<c is labelled by P.

Take the tau-rigid module U=Sa in Jasso reduction. Then

    Fac U = a,
    left-perp(tau U) = left-perp(Sb) = c,
    W = Sa^perp intersect left-perp(Sb) = add P.

The reduced algebra is k (the Bongartz completion is Sa+P), so reduction gives the two-element interval [a,c] isomorphic to tors k, retaining the P-labelled cover.

Nevertheless, no bounded lattice homomorphism q:tors H -> {0,1} can retain a<c. If it did, q(a)=0 and q(c)=1. From a join b=1 we get q(b)=1. But c meet b=0 would then imply

    0=q(c meet b)=q(c) meet q(b)=1,

a contradiction. In particular there is no surjective complete map from the whole tors H to the reduction target extending the interval isomorphism.

The usual clamping proposal also visibly fails: rho(T)=(T join a) meet c maps b and c to c, while rho(b meet c)=rho(0)=a. Thus it does not preserve meets. Direct intersection with W is not a substitute: it maps a and b to zero but a join b=1 to W, so it does not preserve joins.

This is a concrete obstruction to turning a tau-tilting reduction interval into a global detecting quotient, even for a self-tau-rigid projective brick and a finite reduction target. It does NOT refute categorical detection of P: tors H itself is finite, and the identity map detects P. More generally, when A is tau-tilting finite, both detection questions are trivially positive by the identity map. The substantive unresolved case concerns tau-tilting-infinite sources.

## 4. Primary sources and evidence boundary

- Demonet--Iyama--Jasso, [arXiv:1503.00285v6](https://arxiv.org/abs/1503.00285v6), Theorem 4.1 and Lemma 4.3. The arbitrary-field and right-module conventions are in source content.tex:243--245; the brick correspondence and T(b(M))=Fac M are at 1014--1080 (source labels 'brick-rigid' and 'well-defined'). [HTML statement](https://arxiv.org/html/1503.00285v6).
- Jasso, [arXiv:1302.2709v4](https://arxiv.org/abs/1302.2709v4), Setting 3.1, Theorems 3.8 and 3.12. Local source sections/introduction.tex:185--200 gives conventions; sections/main-results.tex:7--24 gives the algebra C, and :367--380 gives the restricted domain and inverse. The introduction states the same torsion-class result as Theorem 1.5. [HTML statement](https://arxiv.org/html/1302.2709v4).
- DIRRT, [arXiv:1711.01785v4](https://arxiv.org/abs/1711.01785v4), Section 4.1, source label 'characanntau', arxiv-source.tex:1684--1686: Hom(X,tau Y)=0 iff Ext^1(Y,Fac X)=0. Source :1750--1780 describes the tau-rigid/brick connections; :1795--1833 gives the reduction interval and label compatibility. Apply the left-module statements to the opposite algebra as needed.
- The exact Hom/Ext sequence and A2 rank decomposition above provide self-contained symbolic checks. No QPA run, numerical enumeration or machine certificate was used. These new checks have constructing-agent evidence only.

The local catalog was checked before source reading. Focused public search did not identify a theorem answering either global detection question; its results were noisy and it was not a priority audit. The precise known DIJ and Jasso theorems were read in primary sources. No statement that this is a new open problem is justified.

## 5. Remaining question and stopping point

Retain the self-tau-rigid question as the intended bounded question:

    For arbitrary finite-dimensional A and a brick D satisfying
    Hom_A(D,tau D)=0, can the D-labelled cover always survive a
    surjective complete lattice map onto finite tors B, with B
    finite-dimensional (possibly over another field)?

The associated-brick version instead assumes T(D) functorially finite and is stronger. Neither is settled here, and E does not settle them. The direct reduction-to-global-quotient route is abandoned: it is already false at the level of the fixed reduced target. No larger-target construction, generic interval projection, classification campaign or further list of examples is being claimed.

A future attempt would have to construct a genuinely global quotient, possibly with a target larger than the reduction interval, and prove its categorical realization. Merely obtaining a finite interval or detecting the cover by an arbitrary finite lattice quotient does not meet the question. The present cycle stops at this exact distinction and obstruction.

## Canonical implications

Clarify the proposed question in the existing ledger and record that E lies outside both relevant classes and that the reduction globalization route fails. Leave Claims 26--32 and the corrected independently checked Claim 32 proof unchanged. The familiar pentagon obstruction and the proof-internal Euler checks belong in this note, not a new claim-catalog entry.
