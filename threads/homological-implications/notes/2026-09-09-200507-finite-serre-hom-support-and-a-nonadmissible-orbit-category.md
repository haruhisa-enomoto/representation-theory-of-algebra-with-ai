# A finite Serre-Hom orbit over a fifteen-dimensional algebra

Date: 2026-09-09T20:05:07+09:00
Agent: /root/fresh_arc_route; finalized and independently checked by /root and /root/fresh_gsc_route
Status: proved/agent explicit countertest; no Tachikawa II counterexample
Conventions: finite left modules, paths composed from right to left, cohomological shift [1].

## 1. The proposed general recurrence is false

There is a split finite-dimensional algebra A of global dimension two and a nonzero module M such that

    Hom_Db(A)(M,nu^n M[m])=0 for every m whenever n is not 0 or 1,

where nu=DA tensor_A^L - is the Serre functor. Thus the total Hom from a nonzero object to its Serre translates need not recur for arbitrarily large powers, even in the derived category of an ordinary finite-dimensional algebra of finite global dimension.

The example works over every field containing an element q of infinite multiplicative order, for instance k=C with q=2, or an algebraic closure of F_2(t) with q=t. Its Serre-invariant thick orbit subcategory has no single classical generator and is neither left nor right admissible. These conclusions are proved directly below.

The module M is not presilting: Ext_A^1(M,M)=k. Consequently this countertest does not satisfy the stricter Hom pattern forced by a self-orthogonal ordinary trivial-extension image. It isolates exactly the extra hypothesis that this broader recurrence proposal dropped.

## 2. The finite algebra and its module family

Let A have vertices 0,1,2 and arrows x_i,y_i,z_i:i->i+1 for i=0,1. Impose the three relations

    x_1 y_0=q y_1 x_0,
    y_1 z_0=q z_1 y_0,
    z_1 x_0=q x_1 z_0.

There are no paths of length three. In addition to the three idempotents and six arrows, take the six length-two basis paths

    x_1 x_0, y_1 x_0, y_1 y_0, x_1 z_0, y_1 z_0, z_1 z_0.

Hence dim A=15. Write P_i=Ae_i. Their dimension vectors are (1,3,6), (0,1,3), and (0,0,1). The simple S_2 is projective; the radical of P_1 is P_2^3; and the projective presentation P_1^3->rad P_0 has kernel P_2^3, one generator for each independent quadratic relation. Therefore gl.dim A=2. The split semisimple quotient is k^3, so this is also a smooth proper ordinary algebra over k.

For lambda!=0, let M_lambda have one-dimensional space at every vertex, with arrow scalars

    x_0=x_1=1,  y_0=lambda,  y_1=lambda/q,  z_0=z_1=0.

The relations hold. Since the two x arrows are nonzero, a module isomorphism must use the same scalar at all three vertices; hence M_lambda and M_mu are isomorphic exactly when lambda=mu, and End_A(M_lambda)=k.

## 3. Exact resolutions and every pairwise Ext group

Put r_lambda=y_0-lambda x_0 and s=z_0. A minimal projective resolution is

    0 -> P_2 --d_2--> P_1 direct_sum P_1 --d_1--> P_0 -> M_lambda -> 0,

with

    d_1(v,w)=v r_lambda+w s,
    d_2(t)=(t z_1, t(q lambda x_1-q^-1 y_1)).

The relation d_1 d_2=0 follows from the three defining relations. The cover P_0->M_lambda has a two-dimensional kernel at vertex 1 and a five-dimensional kernel at vertex 2. Its vertex-1 generators r_lambda,s generate that full kernel: their images at vertex 2 have the unique relation

    z_1 r_lambda+(q lambda x_1-q^-1 y_1)s=0.

Thus the displayed resolution is exact. It is minimal since all entries have positive path degree.

Applying Hom_A(-,M_mu) gives the cochain complex

    k -> k^2 -> k,
    c -> ((mu-lambda)c,0),
    (a,b) -> q^-2(q^3 lambda-mu)b.

Because q^3!=1 and lambda!=0, the two exceptional parameters are distinct. Therefore

    dim Hom_A(M_lambda,M_mu) = delta_(mu,lambda),
    dim Ext_A^1(M_lambda,M_mu) = delta_(mu,lambda)+delta_(mu,q^3 lambda),
    dim Ext_A^2(M_lambda,M_mu) = delta_(mu,q^3 lambda),
    Ext_A^i(M_lambda,M_mu)=0 for i>2.

In particular M_lambda has exactly one first self-extension and no second self-extension.

## 4. The actual Serre action, including its parameter

For a perfect left module one has

    nu M_lambda = D RHom_A(M_lambda,A).

We now compute that complex, including the right A action on its cohomology. Apply Hom_A(-,P_j) to the resolution above.

For j=2 the only nonzero cochain term is Hom(P_2,P_2)=k in degree two. For j=1 the terms are zero, k^2, k^3; the second differential sends (a,b) to

    a z_1+b(q lambda x_1-q^-1 y_1).

It is injective. Its cokernel is one-dimensional, represented by x_1, with y_1=q^2 lambda x_1 and z_1=0 in that cokernel.

For j=0 the terms have dimensions 1,6,6. The first differential sends 1 to (r_lambda,s). Write v,w in span(x_0,y_0,z_0) for an element of the middle term. The second differential is

    (v,w) -> z_1 v+(q lambda x_1-q^-1 y_1)w.

Its kernel is exactly k(r_lambda,s). Indeed the coefficients of y_1 y_0 and x_1 x_0 first force the y_0 and x_0 coefficients of w to vanish. Writing w=t z_0, the remaining coefficients force v=t(y_0-lambda x_0). Its cokernel is one-dimensional, represented by x_1 x_0. In this cokernel

    x_1 z_0=y_1 z_0=z_1 z_0=0,
    y_1 x_0=q^2 lambda x_1 x_0,
    x_1 y_0=q^3 lambda x_1 x_0.

Thus RHom_A(M_lambda,A) has cohomology only in degree two. Write E_lambda=Ext_A^2(M_lambda,A), a right A-module. Choose bases in its three vertex components represented by

    vertex 2: e_2;
    vertex 1: x_1;
    vertex 0: x_1 x_0.

The right arrow maps are induced by right multiplication in the target A, and hence go from vertex 2 to 1 and from 1 to 0. The two x maps have scalar one; the y_1 map has scalar q^2 lambda and the y_0 map has scalar q^3 lambda; both z maps are zero. Dualizing gives exactly

    D E_lambda = M_(q^3 lambda).

The cohomological sign is therefore

    nu M_lambda = M_(q^3 lambda)[2].

This is an actual derived isomorphism, not merely a K0 identity. Since nu is invertible, iteration gives for every integer n

    nu^n M_lambda = M_(q^(3n) lambda)[2n].

## 5. Every Serre-orbit Hom group

Combining Sections 3--4 gives the complete answer

    Hom_Db(A)(M_lambda,nu^n M_lambda[m])
        = Ext_A^(2n+m)(M_lambda,M_(q^(3n)lambda)).

For n=0 it is k at m=0,1 and zero elsewhere. For n=1 it is k at m=-1,0 and zero elsewhere. For every n outside {0,1} it vanishes in every degree. The infinite-order hypothesis ensures there are no other parameter coincidences.

This matches Serre duality exactly: D H(n,m)=H(1-n,-m). For example H(0,1) and H(1,-1) are the dual pair. All orbit Euler pairings are zero, because in either surviving case the two one-dimensional groups have opposite parity.

Using the already source-checked trivial-extension orbit convention F=nu[1], the ordinary stable image N satisfies

    Hom_st(N,N[i]) = direct_sum_n H(n,n+i).

Consequently its stable endomorphism ring is k, its first self-Ext is k, and all its self-Ext in degrees at least two vanish. The negative Tate groups occur in degrees minus one and minus two, as required by symmetry. The symmetric algebra T(A) has dimension thirty. This is an Ext-finite nonprojective image with a surviving first extension, not a self-orthogonal module.

## 6. Serre invariance does not give an admissible orbit subcategory

Write M_j=M_(q^(3j)lambda) and

    C=thick{M_j : j in Z} inside D^b(mod-A).

Section 4 shows that C is invariant under both nu and nu^-1. The ambient Serre pairing restricts to a Serre functor on C.

Every object Q of C belongs to the thick subcategory generated by finitely many M_j: each individual construction in a thick closure uses only finitely many cones, sums and summands. Choose t sufficiently far from those finitely many indices. By Section 3, M_t is totally orthogonal in both directions to every generator in that finite set, hence to Q. It is nonzero. Therefore Q cannot generate C, because otherwise Hom(M_t,M_t) would vanish. Thus C has no single classical generator.

It follows that C has neither a left nor a right adjoint inclusion in D^b(mod-A). Either adjoint, applied to the ambient generator A, would produce a classical generator of C: apply the exact adjoint to finite constructions of each ambient object from A. This is impossible.

For instance the objects M_(2j), j in Z, already form an infinite pairwise totally orthogonal family. Each has Ext^1 with itself equal to k; they are not presilting. This is the exact boundary of the countertest.

## 7. Sources and what remains

The local catalog was checked before discovery. The motivation was the point-module and Serre-duality picture for quantum projective planes in T. A. Nevins and J. T. Stafford, *Sklyanin Algebras and Hilbert Schemes of Points*, arXiv:math-0310045v2, local `references/items/arxiv/math-0310045v2/source/arxiv-source.tex`; the displayed Serre-duality proposition is at lines 947--955. No geometric correspondence, Beilinson equivalence or point-module classification is used as a proof input above. The finite algebra, resolutions, every Ext group and the complete Serre action have been proved explicitly.

The passage to the ordinary trivial extension uses the conventions and checked source already recorded in HI claim 94 and `threads/homological-implications/notes/2026-09-09-192536-serre-orbit-detection-and-the-trivial-extension-test.md`.

This refutes the proposed recurrence for arbitrary nonzero derived objects and excludes Serre invariance alone as a reason for admissibility or finite generation. It does not refute recurrence with the additional TC2-specific presilting and strip-vanishing hypotheses. A self-orthogonal ordinary image would require H(0,1)=0, and this example has H(0,1)=k. No general Tachikawa II assertion follows, and publication novelty has not been assessed. No computational engine or canonical edit was used.

## Canonical implications

HI claim 96 records this explicit failure of arbitrary Serre-Hom recurrence
and of finite generation or admissibility from Serre invariance alone.
Claim 94 retains its full self-orthogonality hypothesis. The additional
presilting and degree-strip conditions forced by a hypothetical Tachikawa II
module have not been ruled out by this example. Root and
/root/fresh_gsc_route independently checked the complete resolutions,
right-arrow dual action, all-integer orbit formula and adjoint obstruction.
No allocation or classical resolution is added.
