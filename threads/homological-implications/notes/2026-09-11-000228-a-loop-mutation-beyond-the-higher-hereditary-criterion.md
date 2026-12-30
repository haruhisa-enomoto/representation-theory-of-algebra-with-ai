Date: 2026-09-11T00:02:28+09:00
Agent: /root/dell_generator_cogenerator; assembled and independently checked by /root
Status: proved/agent bounded example; no resolution of the full conjecture
Type: proof and failed counterexample

# A loop mutation beyond the stated higher-hereditary criterion

## 1. Source and question

Ryu Tomonaga, *On silting mutations preserving global dimension*, arXiv:2510.26206v2, local source/On_silting_mutations_preserving_global_dimension.tex, lines 867–869 conjectures: if A is d-representation infinite and T is d-silting in per A, then T is tilting and its endomorphism algebra is d-representation infinite. Here d-silting means silting with derived endomorphism algebra of global dimension at most d.

The source's one-step criterion says that, for A=P⊕Q and S=top P,

```text
mu_P^-(A) is d-silting  iff  Ext_A^d(S,Q)=0.
```

The stronger sufficient hypothesis pd_A S<d forces the desired tilting and d-representation-infinite conclusions (lines 853–863). It is natural to seek a counterexample where only Ext_A^d(S,P) survives. The example below shows that this exact gap occurs already in the source's weighted-projective example, but the resulting mutation still satisfies the conjecture.

The source's lines 1210–1236 contain a commented-out appendix discussing symmetric orders and this conjecture. Those statements are not part of its published theorem text and are not used here.

## 2. The concrete host and maps

Work over k=C. Put S=k[x,y,z], with degrees 1,1,2, and let X be the smooth weighted projective stack P(1,1,2). Its coherent category is qmod^Z S. Write O(i) for its line bundles. The source proves that

```text
E = coker[O --(x,y,z)--> O(1)^2 ⊕ O(2)],
T = E ⊕ O(1) ⊕ O(2) ⊕ O(3)
```

is tilting and A=End_X(T) is 2-representation infinite; this is its algebra B_0 at lines 874–906. We use ordinary composition and right A-modules through Hom_X(T,-). To avoid reliance on the drawing's arrow conventions, write P_Y=Hom_X(T,Y) for each displayed summand Y.

There are maps

```text
g:O(2)→E,       w↦[(0,0,w)],
f:E→O(2),      [(u,v,w)]↦yu−xv.
```

The formula for f is well-defined and fg=0. The Koszul exactness of the pair x,y gives

```text
0 → O(2) --g--> E --f--> O(2),
im f = F := image[O(1)^2 --(y,−x)--> O(2)].
```

In particular g is monic, ker f=im g, and coker g=F. Explicitly, an element in ker(y,−x) is (xh,yh); after quotienting by (xh,yh,zh), the remaining coordinate lies in O(2). Geometrically F is the ideal sheaf of the residual stack point x=y=0, tensored with O(2).

The needed Hom spaces follow either from graded components or from the defining sequence for E. The intermediate cohomology H^1(X,O(t)) vanishes for every t, since S is a polynomial ring in three variables. Thus

```text
Hom(O(2),E)=kg,     Hom(E,O(2))=kf,
Hom(O(2),O(1))=0,  Hom(O(2),O(3))=kx⊕ky.
```

The two maps E→O(3) induced by rows (-z,0,x) and (0,-z,y) restrict along g to x and y, respectively. The maps O(1)→O(2) factor through f via the two O(1) coordinate maps into E.

## 3. The simple's exact resolution and the strict gap

Let S_2 be the top of P_2=P_{O(2)}. Applying Hom_X(T,-), left exactness and the preceding factorization descriptions give a minimal projective resolution

```text
0 → P_2 --g--> P_E --f--> P_2 → S_2 → 0.       (1)
```

Indeed im f contains every nonisomorphism from a summand of T to O(2): the maps from E are multiples of f, those from O(1) factor through f, there are none from O(3), and End(O(2))=k. Hence im f is rad P_2. Exactness at P_E follows from ker f=im g. Both maps are radical maps between distinct indecomposable summands, so the resolution is minimal.

Consequently Ext_A^2(S_2,P_Y) is the cokernel of restriction along g,

```text
Hom_X(E,Y) → Hom_X(O(2),Y).
```

For Y=E this is onto because of the identity of E; for Y=O(1) the target is zero; and for Y=O(3) it is onto by the two displayed rows. For Y=O(2), it is zero because fg=0, while its target is k. Therefore

```text
Ext_A^2(S_2,Q)=0,    Ext_A^2(S_2,P_2)=k,
pd_A S_2=2,
Q=P_E⊕P_{O(1)}⊕P_{O(3)}.                       (2)
```

Thus the one-step d-silting hypothesis holds, and the stronger pd_A S_2<2 hypothesis fails. Equivalently, the mutation does not meet the source's stronger silting-order bound against nu_2^{-1}A. This is a strict distinction on an actual 2-representation-infinite host, not just on an arbitrary finite-global-dimension algebra.

## 4. Why it still cannot refute the conjecture

The map g is a left add(E⊕O(1)⊕O(3))-approximation: the Hom spaces above and the two row maps give every required factorization. It is minimal. Indeed E is indecomposable by the source's irreducible tilting mutation, its endomorphism ring is local, and its radical acts trivially on the one-dimensional space Hom(O(2),E). Hence an endomorphism h of E with hg=g is a unit.

The mutated object is therefore

```text
T' = F ⊕ E ⊕ O(1) ⊕ O(3).
```

Equation (2) and the source's criterion make it 2-silting. Every summand is a coherent sheaf, so all negative derived Hom groups among its summands vanish. Positive self-Hom vanishes by silting. Thus T' is tilting, and End_X(T') has global dimension at most two.

Finally the canonical bundle of X is O(-4): the determinant of the weighted equivariant cotangent sequence has weight -(1+1+2). Serre duality on the smooth proper stack gives nu=(-⊗O(-4))[2], hence nu_2^{-1}=(-⊗O(4)), which is exact on coherent sheaves. All nu_2^{-n}T' are therefore sheaves. Negative Hom from T' to them vanishes for this reason; positive Hom vanishes because the 2-silting global-dimension bound makes nu_2^{-1} preserve its nonpositive aisle. Under the equivalence induced by T', every nu_2^{-n}T' is consequently a module. This is precisely 2-representation infiniteness of End_X(T').

This calculation rules out the most direct degree-minus-one-loop candidate and proves the conjectured conclusion for this specific mutation outside the source's sufficient criterion. It neither proves the general conjecture nor asserts publication novelty.

/root independently checked the Hom spaces, the projective resolution and Ext cokernels, minimality of the approximation, and the sheaf/Serre-twist argument. This is agent evidence, without a publication-novelty claim. No algebra-engine computation or data/ output was produced.
