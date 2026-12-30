# The finite injective generator on the Auslander stratum

Date: 2026-09-09T19:25:36+09:00
Agent: /root/fresh_nakayama_route; the projective cut example and finalization by /root
Status: proved/agent for the reductions and explicit test below. The injective-envelope estimate and canonical tilting construction have matching literature antecedents. No classical conjecture is resolved and no novelty claim is made.

## 1. Scope

Let A be a finite-dimensional algebra over an arbitrary field, and use finite left modules. Assume the Auslander condition: in the minimal injective resolution

```text
0 -> A -> I^0 -> I^1 -> ...,
```

we have pd_A I^i <= i for all i. The full Auslander--Gorenstein conjecture asks that this resolution terminate; left-right symmetry on this stratum then gives both finite self-injective dimensions. The source calls this the Auslander--Reiten conjecture, whereas the project reserves that name for the module conjecture.

Let T be a basic direct sum of the indecomposable injective types that occur among the I^i. There are finitely many types. Thus d=pd_A T is finite, without assuming that all injectives occur.

The first-occurrence argument by itself does not close the problem: saying that every injective occurs is precisely GNC for this regular resolution. The purpose here is to determine exactly how far the fixed finite module T controls other modules, and to test a possible reduction to its individual summands.

## 2. T consists exactly of the finite-pd injectives

For any finite-dimensional algebra, any simple S and its injective envelope I(S),

```text
grade S <= pd I(S),
```

including infinite values. For the only nontrivial case put m=pd I(S)<infinity. If Ext_A^j(S,A)=0 for 0<=j<=m, a finite projective resolution of I(S), viewed in the second variable, would give Hom_A(S,I(S))=0 by successive long exact sequences. This contradicts the socle inclusion.

Under the Auslander condition, if g=grade S is finite then I(S) first occurs in I^g and pd I(S)<=g. Combining the two inequalities gives

```text
pd I(S)=grade S
```

for every S, again including infinite values. In particular, T is exactly the sum of all finite-pd indecomposable injectives, and d is also the maximum of the finite simple grades. This equality is literature-covered by Shen's all-degree criterion; the argument here fixes the finite-pd direction explicitly.

## 3. Every finite-pd module uses the same injective types

**Proposition.** If pd_A M=n<infinity, then every term in its minimal injective resolution satisfies

```text
pd_A I^q(M) <= n+q.
```

Consequently every I^q(M) belongs to add(T).

**Proof.** Choose a finite projective resolution P_n->...->P_0->M. For a short exact sequence 0->K->P->M->0, comparison of injective resolutions and its mapping cone gives an injective resolution of M whose degree-q term is a direct summand of I^q(P) direct-sum I^(q+1)(K). The initial negative-degree injective summand splits off, and further minimalization only removes summands. Induction on pd M therefore gives

```text
I^q(M) is a summand of direct-sum_(j=0)^n I^(q+j)(P_j).
```

Since each P_j is projective, the Auslander condition bounds the projective dimension of I^(q+j)(P_j) by q+j. This proves the estimate. Section 2 then identifies all the occurring injectives with summands of T. QED.

Huang's Corollary 4.10 gives this estimate in greater generality; see the source section.

There is an exact-category formulation that retains every finite-pd module. Let E=P^infinity(A) be the full subcategory of finite-pd modules with its inherited short exact sequences. It is extension-closed. It has enough projectives, exactly add(A), and enough injectives, exactly add(T). Indeed a projective cover has finite-pd kernel, and an injective envelope has finite-pd middle term by the proposition and finite-pd cokernel by the long exact Ext sequence. Relative projectives and injectives split from these covers or envelopes, respectively.

Thus the original finite-type idea yields a fixed finite injective cogenerator for this entire exact category. It gives no uniform bound on the projective dimensions of its objects.

## 4. Actual nontermination supplies rigid finite-pd witnesses

Put C_0=A, C_1=coker(A->I^0), and C_n=coker(I^(n-2)->I^(n-1)) for n>=2, so there are exact sequences

```text
0 -> C_(n-1) -> I^(n-1) -> C_n -> 0.
```

If C_n is nonzero then

```text
pd_A C_n=n,
Ext_A^j(C_n,C_n)=0 for every j>0.
```

For the projective-dimension upper bound, induction and pd I^(n-1)<=n-1 give pd C_n<=n. The displayed extension is nonsplit whenever C_n!=0: C_(n-1) is essential in its injective envelope I^(n-1). Its nonzero class belongs to Ext_A^1(C_n,C_(n-1)), and dimension shifting in the second variable gives

```text
Ext_A^1(C_n,C_(n-1)) isomorphic to Ext_A^n(C_n,A).
```

This proves the lower bound. The same dimension shifting gives, for j>0,

```text
Ext_A^j(C_n,C_n) isomorphic to Ext_A^(j+n)(C_n,A)=0.
```

Moreover

```text
T_n = I^0 direct-sum ... direct-sum I^(n-1) direct-sum C_n
```

is a classical tilting module: the displayed finite coresolution of A supplies generation; all its summands have pd<=n; positive Ext into the injective summands vanishes; and

```text
Ext_A^j(I^r,C_n) isomorphic to Ext_A^(j+n)(I^r,A)=0
```

for 0<=r<n and j>0. This is the known minimum-tilting construction of Iyama--Zhang, not a new resolution of AGC.

For n>d all injective types in T have already appeared, so add(T_n)=add(T direct-sum C_n). A nonterminating regular resolution therefore gives rigid modules of projective dimension exactly n while keeping the injective part T fixed. The rigidity comes from the hypotheses and has not been added as a restriction.

The maps C_n->I^n are left add(T)-approximations because T is injective. For n>=d their cokernel sequences are also Hom_A(T,-)-exact: Ext_A^1(T,C_n)=Ext_A^(n+1)(T,A)=0. Thus the eventual tail has both Hom exactness properties. These facts still do not prove that it terminates.

## 5. Cutting by an injective summand can destroy finite pd even for projective modules

The natural next step would be to split the injective envelope of a finite-pd module into indecomposable summands and reduce to submodules of individual fixed injectives. The following example shows that finite pd is not preserved under an arbitrary such cut, even when the original module is projective and hence self-orthogonal. Root supplied this stronger example; /root/fresh_nakayama_route independently checked the embedding, exact sequence, minimality and periodicity below.

Let R=k[x]/(x^2), over any field, and let A=k(1->2) tensor_k R. Identify left A-modules with arrows f:M_1->M_2 of left R-modules. The indecomposable projectives and injectives are

```text
P_1=(R --1--> R),      P_2=(0 -> R),
I_1=(R -> 0),          I_2=(R --1--> R)=P_1.
```

Here R is symmetric, so these are indeed all projectives and injectives. The regular module is P_1 direct-sum P_2. Its minimal injective resolution is

```text
0 -> P_1 direct-sum P_2 -> I_2 direct-sum I_2 -> I_1 -> 0,
```

where P_2 embeds in the second I_2 at vertex 2. Also

```text
0 -> P_2 -> P_1 -> I_1 -> 0
```

is a projective resolution, so pd I_1=1 and pd I_2=0. Hence A satisfies the Auslander condition and has self-injective dimension one. Its opposite is isomorphic to A by reversing and relabelling the two vertices, so both sides have dimension one.

Take the projective module

```text
M=P_1 direct-sum P_2=(R --(1,0)--> R^2).
```

Its injective envelope is E=I_2^2=(R^2 --1--> R^2), with embedding j_1(r)=(r,0) and j_2=1. Essentiality follows because j identifies soc M and soc E, both consisting of two copies of the simple at vertex 2.

At both vertices decompose R^2 as

```text
R^2 = R(1,x) direct-sum R(0,1).
```

The change-of-basis matrix has determinant one. These graph lines therefore give an injective decomposition E=J direct-sum J', with J and J' both isomorphic to I_2. In the J coordinate the intersection j(M) intersect J is

```text
N=(xR inclusion->R):
```

at vertex 1, (r,0)=(s,xs) requires s=r and xr=0, so r belongs to xR; at vertex 2 all of J occurs. Projection along J onto J' sends (u,v) to v-xu. Its restriction to M has vertex-1 image xR and vertex-2 image R, so the image is again N. Explicitly, the resulting exact sequence is

```text
0 -> N -> M -> N -> 0,

N -> M:  r |-> r at vertex 1,       s |-> (s,xs) at vertex 2;
M -> N:  r |-> -xr at vertex 1,     (u,v) |-> v-xu at vertex 2.
```

The formulas commute with the arrows and identify the kernel with N. The surjection M->N is a minimal projective cover: it induces an isomorphism on tops, one copy of each simple, and its kernel lies in rad M, whose vertex components are xR and R direct-sum xR. Consequently

```text
Omega_A N isomorphic to N.
```

The module N has infinite projective dimension. Restriction to vertex 1 sends A-projectives to free R-modules, whereas N_1=xR is nonprojective and has the infinite periodic R-projective resolution with each differential multiplication by x. A finite A-projective resolution would contradict this fact after restriction.

In fact N is Gorenstein-projective. Since id_A A=1, dimension shifting along its period-one projective resolution gives Ext_A^j(N,A)=0 for all j>0. Repeating the short exact sequence in both directions gives an acyclic projective complex; applying Hom_A(-,A) leaves it exact because Ext_A^1(N,A)=0. This is a complete projective resolution of N.

Thus an arbitrary cut can turn a projective, self-orthogonal module into two isomorphic nonprojective periodic Gorenstein-projective modules. The construction works over every field. It does not exclude choosing a better decomposition of E: the original coordinate copies of I_2 give projective pieces. Moreover J and J' have the same injective isomorphism type, so this particular example does not refute a rigid cutting lemma restricted to distinct isotypic blocks.

For the distinction between individual summands and different types, the earlier nonrigid example still gives a separate test. Put M'=(R --x--> R). It has pd M'=1, as witnessed by

```text
0 -> P_2 -> P_1 direct-sum P_2 -> M' -> 0,
```

where the surjection is identity at vertex 1 and (u,v) |-> xu+v at vertex 2. Its injective envelope is I_1 direct-sum I_2, with embedding r |-> (r,xr) at vertex 1 and identity at vertex 2. Intersecting with I_1 and projecting onto I_2 gives the exact sequence

```text
0 -> (xR -> 0) -> M' -> (xR inclusion->R) -> 0.
```

Both outer modules have infinite pd by restriction at vertex 1. Thus unrestricted cuts between distinct injective types fail as well. Here Ext_A^1(M',M') isomorphic to R/xR isomorphic to k, as follows by applying Hom_A(-,M') to the displayed projective resolution. This second example is not rigid and does not settle the distinct-isotypic-block question under rigidity.

## 6. Source matches and current boundary

The HI ledger, claims 7, 55 and 57, the inactive finite-stage thread, and its August 7 finite-window obstruction were read before selecting this test. That obstruction already records why finite-grade and minimum-tilting reformulations do not close the conjecture.

- Klász--Marczinzik, *A survey on Auslander-Gorenstein algebras*, arXiv:2508.19079v1, exact source `references/items/arxiv/2508.19079v1/source/main.tex`: lines 303--312 give left-right symmetry and GSC on the Auslander stratum; lines 320--327 state the full conjecture and the restricted FDC equivalence; lines 339--356 give the first-occurrence proof under GNC. The official arXiv version page was checked on September 9, 2026, and still lists only v1. This survey explicitly distinguishes its conjecture from SNC and GNC.
- Dawei Shen, *A Serre-type criterion for n-Gorenstein rings and its application to Nakayama algebras*, arXiv:2607.17497v1, source `references/items/arxiv/2607.17497v1/source/a-serre-type-criterion-for-gorenstein-rings.tex`, lines 660--699: grade(S)<=pd I(S), the finite-stage criterion, and the all-degree equality, including infinity.
- Zhaoyong Huang, *On Auslander-Type Conditions of Modules*, arXiv:1012.1703v2, source `references/items/arxiv/1012.1703v2/source/arxiv-source.tex`, lines 545--568 define G_infinity(s); lines 843--847, Corollary 4.10, give the injective-term projective-dimension estimate for finite-flat-dimension modules. Over a finite-dimensional algebra flat dimension equals projective dimension. Lines 805--809 identify Miyachi's earlier injective-envelope antecedent.
- Iyama--Zhang, arXiv:1801.04738v3, source `references/items/arxiv/1801.04738v3/source/arxiv-source.tex`, lines 669--725: the canonical minimum tilting module formed from the first n injective terms and the n-th cosyzygy, with its actual self-Ext calculation.

The all-algebras reduction retains every finite-pd module and exhibits the precise actual rigid witnesses forced by nontermination. Finite injective types alone do not give a dimension bound on their submodules in arbitrary direct sums. The explicit intersection test destroys finite pd even for projective self-orthogonal modules, so rigidity alone does not validate an arbitrary cut. A suitably chosen decomposition or a distinct-isotypic-block argument under rigidity remains unexcluded; neither has been established here. A new argument must force the complements C_n to stop. Neither the full AGC nor a counterexample is obtained.

## Canonical implications

HI claim 95 records the exact finite-pd category and the rigid complements
forced by a nonterminating Auslander resolution, with the arbitrary-cut
countertest. Root checked the reductions against the cited primary locators
and audited all formulas. The projective cut construction was supplied by
root and independently checked by /root/fresh_nakayama_route. Its repeated
injective type is essential to the stated scope: it does not refute an
optimized or distinct-isotypic-block argument under rigidity. No new thread,
finite search, data output, or classical resolution is involved.
