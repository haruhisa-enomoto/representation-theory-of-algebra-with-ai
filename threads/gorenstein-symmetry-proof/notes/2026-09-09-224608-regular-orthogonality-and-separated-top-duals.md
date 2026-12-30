# The full regular orthogonal and the separation of the top dual modules

Date: 2026-09-09T22:46:08+09:00
Agent: /root/fresh_gsc_route
Status: proved/agent categorical identification and top-degree separation; no GSC resolution or finite Strong Nakayama witness
Audit: /root and /root/fresh_arc_route independently checked the full frozen proof, including the unbounded essential-image identification, hyper-Tor edges, dual actions, common-summand exclusion and HI88 overlap. No correction requested.

Let A be finite-dimensional over any field k. Put

    T=DA, n=pd(T_A)=id(_A A)<infinity,
    U=RHom_right-A(T,A), K=U tensor_A^L T.

Take the genuine canonical dg homological epimorphism A->R of GSC claim 104. Its counit triangle and identities are

    K -> A -> R -> K[1],
    T tensor_A^L U=A,
    T tensor_A^L R=0,
    R tensor_A^L R=R.                                (1)

These are identities with the original A-bimodule actions. In particular U uses target-left multiplication and source-right precomposition. If R is nonzero, let c=sup H*(R), so 1<=c<=n-1, and write Q=H^c(R). Cohomology is finite-dimensional in each degree.

## 1. The entire restriction image is the regular left orthogonal

For every possibly unbounded left A-complex X, the following conditions are equivalent:

    X is the restriction of a dg left R-module;
    X -> R tensor_A^L X is an isomorphism;
    K tensor_A^L X=0;
    T tensor_A^L X=0;
    RHom_left-A(X,A)=0.                              (2)

The first two are the essential-image criterion for a homological epimorphism. The second and third follow by tensoring the triangle in (1). If T tensor X=0, then K tensor X=U tensor T tensor X=0. Conversely, T tensor K=T by T tensor U=A, so K tensor X=0 implies T tensor X=0. Finally,

    D(T tensor_A^L X)=RHom_left-A(X,DT)
                      =RHom_left-A(X,A),

and k-duality detects zero. This remains valid for unbounded X; it is derived tensor--Hom adjunction, not an exchange of a product and a sum.

Thus the simultaneous regular orthogonality of R and DR belongs to this same full subcategory. In particular DR is included because it is a genuine dg left R-module. It does not supply an independent standard-truncation closure property.

The finite-dimensional MODULES in this essential image are exactly the finite left modules with Ext_left-A^i(M,A)=0 for every i>=0. A nonzero such module would be a Strong Nakayama witness. The identification (2) proves neither the existence of such a module nor closure of the image under standard cohomological truncation. A bounded complex in the image also need not have been shown to contribute one of its cohomology modules to the image.

## 2. Multiplication separates Q from its opposite-side dual

The canonical multiplication in (1) forces

    Q tensor_A Q=0.                                 (3)

If c>=2, it also forces

    Tor_1^A(Q,Q)=0.                                 (4)

Here the first factor uses Q's right A-action and the second its left A-action. To prove the statements, take the bounded-above Kunneth hyper-Tor spectral sequence

    E2_(p,q)=direct_sum_(i+j=q) Tor_p^A(H^i R,H^j R)
             => H^(q-p)(R tensor_A^L R),
    p>=0,
    d_r:(p,q)->(p-r,q-r+1).                         (5)

The internal index q is at most 2c. Each fixed total degree q-p therefore has only finitely many p, and for fixed q the pairs i+j=q with i,j<=c are also finite. Thus the indicated top edges converge even if R has arbitrarily negative cohomology. A bounded-above projective replacement, or the usual Cartan--Eilenberg construction in this finite-diagonal range, computes the derived tensor.

The entry at (p,q)=(0,2c) is Q tensor Q. It has no outgoing higher differential because p-r<0, and no incoming one because that would have internal degree 2c+r-1>2c. It survives to total degree 2c. This is zero in the abutment R because c>0, proving (3).

The entry at (1,2c) is Tor_1(Q,Q). It likewise has no outgoing or incoming differential for r>=2. Its total degree is 2c-1, which is above c precisely when c>=2. This proves (4). For c=1 this edge can occur in H^1(R); the idempotence argument alone does not make it zero.

There is also a direct truncation proof of both edges. Put Y=R[c],
so Y is in D^(<=0), H^0(Y)=Q and Y tensor_A^L Y=R[2c] is in
D^(<=-c). The fiber of Y->Q is in D^(<=-1). Factoring
Y tensor Y -> Q tensor Y -> Q tensor Q, right t-exactness of
derived tensor puts the fiber of the composite in D^(<=-1).
Consequently H^0(Y tensor Y)->Q tensor Q is an isomorphism and
H^(-1)(Y tensor Y)->Tor_1(Q,Q) is surjective. The bound <=-c
gives exactly (3) and (4). This also verifies the two edge conclusions
without a spectral-sequence convergence argument.

Finite-dimensional tensor duality now gives the module-theoretic separation

    Hom_left-A(Q,DQ)=0,
    Ext_left-A^1(Q,DQ)=0 when c>=2.                 (6)

In these formulas DQ means D(Q_A) as a LEFT A-module: its left action comes from Q's right action. It is not the k-dual of _A Q considered again on the same side. The precise identities are

    Ext_left-A^i(_A Q,D(Q_A))
       =D Tor_i^A(Q_A,_A Q).

In particular

    add(_A Q) intersect add(D(Q_A)) = {0}.          (7)

Indeed a common nonzero summand would give a nonzero map from a finite sum of copies of Q to a finite sum of copies of DQ, contradicting (6).

This is a restriction on the actual canonical top bimodule, not a generic phantom construction.

## 3. Why the two Ext windows do not combine on a common summand

GSC claims 102 and 105 give, for these two left modules,

    Ext_left-A^0(Q,A)=Ext_left-A^1(Q,A)=0,
    Ext_left-A^(n-1)(DQ,A)=Ext_left-A^n(DQ,A)=0.     (8)

All Ext above n vanishes by the finite left injective dimension. If Q and DQ shared a nonzero left direct summand M, then its regular Ext could be supported only in degrees 2,...,n-2. For n=2 or n=3 that interval is empty, so M would be a finite Strong Nakayama witness. However, (7) excludes exactly this attempted extraction under the genuine multiplication. The two windows belong to different modules whose common-summand intersection is already zero.

This does not rule out a different construction of a finite witness. It explains why matching the displayed degree ranges does not itself construct one. No identification between the source and target A-actions, and no isomorphism Q=DQ, has been assumed.

## 4. Relation to existing results and the remaining step

The local catalogs were checked before freezing this note. HI claim 88 and Section 4 of the note

    threads/homological-implications/notes/
    2026-09-09-175548-finite-projective-dimension-and-the-top-evaluation-term.md

already prove ordinary and first self-Tor vanishing for the coefficient obtained from the highest Ext of a finite-pd self-orthogonal module. That proof includes n=2 and, as stated in its final paragraph, the analogous highest-Ext construction for any n>=2. When the canonical GSC top has c=n-1 it is that coefficient, with the appropriate opposite convention. This earlier stronger source construction therefore also supplies Tor_1(Q,Q)=0 at n=2,c=1.

The new scope of Section 2 is the ACTUAL highest cohomology of R at any positive c, including c<n-1. It gives ordinary self-tensor vanishing there and first self-Tor vanishing whenever c>=2. No first self-Tor vanishing is proved here for c=1<n-1. Claims 102--105 did not already record these all-c top-dual separation statements.

The finite-dimensional-module intersection in (2) remains unresolved. Neither an arbitrary bounded object nor a graded module over H*(R) can be substituted for a genuine finite module in that intersection. The bar-unit obstruction in claim 105 remains intact; no finite-support or truncation-closure claim has been added.

No computation-engine runs or data outputs were made.

## Canonical implications

This strengthens GSC105 with the full regular-orthogonal image and
the separation of the actual top coefficient from its opposite-side
dual. GSC102 retains the first truncation window; GSC105 retains the
complementary window and the infinite-bar connecting class. The
separation closes the common-summand extraction, not GSC or Strong
Nakayama.
