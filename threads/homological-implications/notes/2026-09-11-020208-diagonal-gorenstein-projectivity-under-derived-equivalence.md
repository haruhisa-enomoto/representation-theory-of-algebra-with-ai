# Diagonal GP: the one-step core test and transport from gendo-symmetric inputs

Date: 2026-09-11T02:02:08+09:00
Agent: /root/fresh_pool_selection
Status: proved/agent; independent full audit by /root/last_layer_audit and proof check by /root. These are exact conditional and class results; the general derived-invariance conjecture remains open.

## 1. Scope and source

Let k be a field. All ordinary modules are finite LEFT modules. Write A^e=A⊗k A^op and D=Hom_k(−,k). Cruz--Marczinzik arXiv:2508.18398v2, `references/items/arxiv/2508.18398v2/source/Bimodules_and_dominant_dimension.tex:1303--1307`, formally conjectures that diagonal Gorenstein-projectivity is preserved by derived equivalence. Its theorem at 1145--1163 identifies the property with

    domdim A=∞ and Ext_A^i(DA,A)=0 for every i>0.       (DG)

The source and qualified current-citation audit are preserved in `threads/homological-implications/notes/2026-09-10-214031-diagonal-gorenstein-projectivity-and-the-canonical-corner-gap.md`. Section 3 supplies the classical-tilting calculation used here.

The two new conclusions are:

1. If A satisfies (DG), its canonical one-step shifted tilting endomorphism algebra is diagonal GP if and only if A's projective-injective core is stable under the Nakayama functor. Thus failure of that core condition would give an actual counterexample to the formal derived-invariance conjecture by this explicit tilting construction.
2. Every algebra derived equivalent to a gendo-symmetric algebra of infinite dominant dimension is diagonal GP. The target algebra is unrestricted. More generally the same conclusion holds from any diagonal-GP A with RHom_A(DA,A)≅A as a bimodule complex.

Neither statement assumes the canonical corner is selfinjective. No nonselfinjective diagonal-GP algebra is constructed.

## 2. The canonical one-step tilting module

Assume (DG), and take the beginning of the minimal injective resolution

    0→A --j→ I → Z→0,      I=I⁰(A).                    (1)

Then I is projective-injective. Put T=I⊕Z and B=End_A(T)^op; RHom_A(T,−) takes values in LEFT B-modules.

T is a classical tilting module of projective dimension at most one. Indeed pd Z≤1 by (1). Its positive self-Ext vanishes: applying Hom_A(Z,−) to (1), using injectivity of I and pd Z≤1, gives Ext_A^i(Z,Z)=0 for i>0. The mixed positive Ext groups involving I vanish because I is both projective and injective. Sequence (1) is an add(T)-coresolution of A. This proves all tilting conditions, including generation.

Let C=add(I). This is exactly the category of projective-injective A-modules: a projective-injective summand E of a finite sum of A embeds into a finite sum of I, and the embedding splits by injectivity of E.

The functor ν=DA⊗_A− is an equivalence from projectives to injectives, with inverse ν^−1(E)=Hom_A(DA,E). Put

    P0=Hom_A(DA,I),   K=Hom_A(DA,A),   H=Hom_A(DA,Z).

In particular P0 is projective. Applying Hom_A(DA,−) to (1), including Ext_A¹(DA,A)=0, gives an exact sequence of LEFT A-modules

    0→K→P0→H→0.                                      (2)

The left action on Hom_A(DA,−) is induced by the right action on DA; it is not the action on the codomain of the A-linear maps.

## 3. Exact detection of the last Ext obstruction

For every indecomposable projective P, one has

    Ext_A¹(Z,P)=0  iff  P is injective.                (3)

The backward implication is immediate. For the forward implication, the long exact sequence for (1) says that Hom_A(I,P)→Hom_A(A,P) is onto. Choose a split projection π:A→P (or use a finite sum of (1) if P is specified only as a summand of A^m). An extension g:I→P with gj=π, composed with the corresponding inclusion P→A→I, is the identity on P. Thus P is a summand of injective I and is injective. This proves (3), without a minimality assumption beyond the stated construction.

The earlier classical-tilting identity specializes to

    Ext_B^i(DB,B)
      ≅ Hom_D(A)(ν^L T,T[i])
      ≅ Ext_A^i(T,Hom_A(DA,T))
      = Ext_A^i(T,P0⊕H).                              (4)

Here ν^L=DA⊗_A^L−. To justify concentration in the middle term, (DG), injectivity of I, and (1) give Ext_A^{>0}(DA,T)=0; the tensor--Hom adjunction then gives (4). All groups in (4) vanish for i>1.

If P0 has a noninjective indecomposable summand P, (3) gives a nonzero direct summand

    Ext_A¹(Z,P) ⊆ Ext_A¹(T,P0⊕H) ≅ Ext_B¹(DB,B).

Conversely, if P0 is injective, Ext_A¹(Z,P0)=0. Applying Hom_A(Z,−) to (2) and using pd Z≤1 gives Ext_A¹(Z,H)=0. Since I is projective, this proves Ext_A¹(T,P0⊕H)=0. Consequently

    Ext_B^{>0}(DB,B)=0  iff  P0 is injective.          (5)

Thus (5) is an exact criterion, not merely a sufficient condition for one previously uncontrolled group.

## 4. Coupling to dominant dimension

Since ν^−1 identifies indecomposable injective types with distinct indecomposable projective types, the finiteness of the set of projective-injectives gives

    P0 injective
      iff ν^−1(C)=C
      iff ν(C)=C.                                    (6)

Assume these conditions. T has an infinite injective coresolution with all terms in C. For I this is immediate; for Z use the tail of the injective coresolution of A in (1). The coresolution is Hom_A(T,−)-exact because T is selforthogonal and its terms are injective. Under RHom_A(T,−), each E∈C is a projective B-module since E∈add(T). It is also injective: E=ν(P) for some P∈C⊆add(T), so its image belongs to add(DB) by Nakayama compatibility of the derived equivalence. Therefore this coresolution gives a projective-injective coresolution of B, and domdim B=∞.

Combining this with (5) and (DG) proves

    B is diagonal GP
      iff Ext_B^{>0}(DB,B)=0
      iff ν(C)=C.                                    (7)

The middle equivalence is specific to this canonical B under the diagonal-GP input A. If ν(C)≠C, B has finite diagonal Gorenstein-projective dimension at most one and its first diagonal regular Ext is nonzero, so its diagonal Gorenstein-projective dimension is exactly one. The finite-Gpd bound is also the pd(T)=1 specialization of the earlier transport calculation.

The canonical-corner note cited in Section 1 proves that under domdim A=∞, condition ν(C)=C is equivalent to selfinjectivity of the actual corner Γ=eAe. Thus a full proof of the formal derived-invariance conjecture must, in particular, establish this corner conclusion for every diagonal-GP input. This is a necessary consequence, not an assumption used to prove the general conjecture.

## 5. Closed monoidal derived transport without DA perfect

Fix a standard derived equivalence, realized by inverse two-sided tilting complexes

    _B X_A,  _A Y_B,
    X⊗_A^L Y≅B,  Y⊗_B^L X≅A.

These induce inverse equivalences on the UNBOUNDED derived bimodule categories:

    G:D(A^e)→D(B^e),   G(M)=X⊗_A^L M⊗_A^L Y.

G is strong monoidal for the respective derived tensor products and sends the unit A to B. The complexes X,Y are perfect on each ordinary side. No assumption that DA is perfect is made.

First,

    G(DA)≅DB                                          (8)

as bimodule complexes. One explicit verification is as follows. Perfect duality and the inverse tilting identifications give

    DX≅DA⊗_A^L RHom_{A^op}(X,A)≅DA⊗_A^L Y,

and

    DB≅D(X⊗_A^L Y)
      ≅RHom_A(Y,DX)
      ≅RHom_A(Y,A)⊗_A^L DX
      ≅X⊗_A^L DX.

Their combination proves (8), retaining both outside B-actions. All perfectness used here concerns X or Y.

For M,N∈D(A^e), let [M,N]_A=RHom_A(M,N), where Hom is taken over the LEFT A-action and the resulting bimodule uses the right action of M and the right action of N. It is the right adjoint, in D(A^e), to M⊗_A^L−. Consequently the monoidal equivalence and uniqueness of adjoints give

    G([M,N]_A) ≅ [G(M),G(N)]_B.                       (9)

For completeness, for every U∈D(B^e), apply the ordinary derived adjunction and G^−1 to identify

    Hom(U,G([M,N]_A))
      ≅ Hom(G^−1U,[M,N]_A)
      ≅ Hom(M⊗_A^L G^−1U,N)
      ≅ Hom(G(M)⊗_B^L U,G(N)).

Yoneda proves (9). This argument takes place in unbounded categories so it does not require RHom_A(M,N) to be bounded before establishing the identification.

Define K_A^der=RHom_A(DA,A). Taking M=DA,N=A in (9) and using (8) yields

    G(K_A^der)≅RHom_B(DB,B)=K_B^der.                  (10)

In particular,

    K_A^der≅A  implies  K_B^der≅B.                   (11)

This is the needed transport of the degree-zero unit condition. It is stronger than mere boundedness of K_B^der.

## 6. Finite diagonal Gpd and the gendo-symmetric consequence

Use the already established finite-Gpd transport: a standard derived equivalence of finite-dimensional algebras takes an object represented by a bounded complex of finite Gorenstein-projectives to such an object. Applied to the induced equivalence of enveloping algebras, diagonal-GP A implies finite Gpd_{B^e}B. This is exactly the bounded transport used in the earlier root audit, not a claim that arbitrary degree-zero cohomology of a GP complex is GP.

One way to see why the finite-Gpd statement is legitimate is to tensor a complete projective resolution with a bounded two-sided tilting representative. The resulting total complex is acyclic, and its dual is acyclic by adjunction and the fact that the inverse tilting complex is perfect. Far enough beyond the bounded tilting window it supplies a complete resolution of a syzygy. This only gives finite Gpd, which is why an additional Ext argument is necessary.

Now assume A is diagonal GP and K_A^der≅A. By (11), Ext_B^i(DB,B)=0 for all i>0. The diagonal adjunction gives

    Ext_{B^e}^i(B,B^e)≅Ext_B^i(DB,B)=0  (i>0).

A finite-Gpd module of positive Gpd has a nonzero Ext into the regular algebra in its highest Gpd degree. Therefore the finite Gpd of B must be zero: B is diagonal GP.

Finally, suppose A is gendo-symmetric with domdim A=∞. The source corollary at lines 1229--1244 gives diagonal GP, and its proof gives

    A^*=Hom_{A^e}(A,A^e)≅A

as bimodules after the standard opposite-side flip. The elementary diagonal adjunction identifies this A^* with Hom_A(DA,A) with the bimodule actions of Section 5. Since diagonal GP also gives Ext_A^{>0}(DA,A)=0, the derived object K_A^der is concentrated in degree zero and is isomorphic to A. The preceding argument applies to EVERY derived-equivalent finite-dimensional B.

This proves the full-target conclusion for gendo-symmetric inputs of infinite dominant dimension without imposing any gendo-symmetric, ν-stable, or dominant-dimension hypothesis on B and without assuming the Nakayama conjecture. It does not establish K_A^der≅A for every diagonal-GP algebra.

## 7. What remains

The general target is still open here. Its canonical one-step test now has the exact obstruction (7). The positive monoidal argument works if the ordinary inverse-dualizing object is the unit; no argument promotes an arbitrary diagonal-GP input to that unit condition or proves that its projective-injective core is ν-stable.

No publication-novelty claim or computational evidence is asserted. Provenance: the one-step obstruction and its exact iff were developed by this agent; root requested and independently motivated the closed-monoidal coupling and checked both complete arguments before canonical use.

## Canonical implications

Claim 150 records both results. The general derived-invariance conjecture
remains open. The [independent audit](2026-09-11-020208-diagonal-gorenstein-projectivity-independent-audit.md)
checks the unbounded internal-Hom argument, both bimodule actions, finite
Gorenstein-projective-dimension transport, and the canonical tilting criterion.
