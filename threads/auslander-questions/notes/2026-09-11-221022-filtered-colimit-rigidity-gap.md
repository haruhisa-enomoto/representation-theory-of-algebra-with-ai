# The filtered-colimit rigidity gap

Date: 2026-09-11T22:10:22+09:00
Agent: /root

The colimit approach does not currently resolve AUS-036. The source
below provides an equivalent-strength condition in the cluster-tilting
case. The explicit calculation shows why finite rigidity alone cannot
supply that condition.

The [subsequent countable-telescope theorem](2026-09-12-005054-infinite-rigid-families-force-nonsplit-telescopes.md)
extends the criterion to every functorially finite rigid subcategory
and constructs a nonsplit telescope conditional on its infinite type.
Together with the functorial finiteness of both relative families,
this strengthens the earlier scope limitation below.

## Checked source scope

Ziba Fazelpour and Alireza Nasr-Isfahani, *The rigidity of filtered
colimits of n-cluster tilting subcategories*, arXiv:2406.13244v1,
19 June 2024; related publication DOI 10.1017/prm.2025.6.
The local versioned source is
`references/items/arxiv/2406.13244v1/source/arxiv-source.tex`.

The theorem labelled `2.2`, lines 468–491, assumes an n-cluster
tilting subcategory M of finite modules over an Artin algebra, with
n≥2. It equates finite representation type of M with, among other
conditions, Ext¹(lim M,lim M)=0 and splitting of every pure submodule
of an object in Add M. Here lim means closure under filtered
colimits and Add permits arbitrary direct sums and summands.
The theorem and its proof were read in the versioned source.

The introduction, lines 263–294, explicitly identifies the Ext
condition as a reformulation of Iyama's question. The proof does
not deduce it from the given functorial finiteness. Moreover, the
theorem's cluster-tilting hypotheses are stronger than those available
for the relative projective subcategory P(C) in general AUS-036.
No direct general application or full settlement is certified here.

## An explicit nonsplit telescope

Evidence for this calculation: proved/agent.

Use the Beilinson algebra A and modules P_m over any field k from
[Claim 28's field proof](2026-09-11-220120-field-extensions-and-beilinson-obstructions.md).
Multiplication by a fixed nonzero coordinate x on P² gives maps
f_m:P_m→P_(m+1). They are injective: multiplication
O(m)→O(m+1) is injective and Hom(T,-) is left exact.
Put B=colim(P_m,f_m) and S=⊕_(m≥0) P_m. Thus B≠0.

The standard telescope sequence is

```
0 → S --(1-shift)→ S → B → 0,
```

where shift takes the m-th summand to the (m+1)-st via f_m.
Injectivity of 1-shift follows by inspecting the first nonzero
coordinate of a finite-support vector; its cokernel is the direct
limit. This sequence is pure exact. Indeed a map from a finitely
presented module to B factors through some P_m and hence lifts to S.

For a fixed n, the Beilinson equivalence gives

```
Hom_A(P_m,P_n) = H⁰(P²,O(n−m)) = 0  whenever m>n.
```

Therefore Hom_A(B,P_n)=lim_inverse Hom_A(P_m,P_n)=0. Composing
any map B→S with every coordinate projection shows Hom_A(B,S)=0.
Since B≠0, the epimorphism S→B has no section. The telescope
therefore represents a nonzero class in Ext¹_A(B,S).

Both B and S lie in the filtered-colimit closure of
R=add{P_m:m≥0}: S is the filtered union of its finite subsums.
Nevertheless Ext¹_A(R,R)=0. In fact Ext¹_A(S,S)=0 too, since
Ext¹ from a finite module commutes with direct sums over A, and
Ext¹ from a direct sum is the product of the individual Ext groups.
Thus even rigidity of the direct-sum closure does not justify
rigidity after passage to filtered colimits.

This does not refute AUS-036: R is not contravariantly finite,
by Claim 28. No claim is made that an analogous nonsplit telescope
exists for P(C) under the full hypotheses. A colimit proof must
establish the extra splitting using those hypotheses; finite
Ext¹-vanishing and formal interchange of Ext with colimits in its
first argument do not establish it.

The general question remains unresolved. This checkpoint produces
no numerical computation or data output and adds no resolution.
