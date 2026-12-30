# Lifting the character ideal and the regular coinduction complex

Date: 2026-12-08T10:51:01+09:00
Agent: Codex subagent arc_grade
Status: proved/agent, without independent audit or owner check.

Fix a split basic finite-dimensional algebra B over k, a right character S at f, the corresponding left character S', and J=ker(B-->k). Let p:I-->J be an epimorphism of left B-modules with nonzero kernel U. Give
    L=k plus I,  (c,i)(d,j)=(cd,cj+di+p(i)j).
The action in the last term is left multiplication by p(i) in B on I. B-linearity of p gives associativity and (1,0) is the unit. The epimorphism L-->B, (c,i) mapsto c+p(i), has square-zero kernel U on which the right action is the character S, and the left action is its original B-action. The left L-module I is inflated from B. This algebra realizes an arbitrary class in Ext^1_B(J,U)=Ext^2_B(S',U) via the given short exact sequence.

Suppose S has infinite right grade and RHom_{B^op}(S,S)=k. Suppose I has finite injective dimension over B. Then
    id(_L L)<infinity iff k --> RHom_B(U,I), 1 mapsto inclusion, is an isomorphism.
When finite its value is exactly id(_B I).

Indeed S derived-tensor_B I=0 since S tensor^L_B DB=0. Also S derived-tensor_B J=0 by exceptionality of the character and homological quotient B-->k. Thus S derived-tensor_B U=0. Every term of the minimal B-projective resolution of U has zero f multiplicity. Lift the other idempotents to L; since U e_i=0 for i≠f, the left L-projectives L e_i are already the inflated B e_i. The same resolution therefore computes over L. The left annihilator-of-the-input condition Hom_L(B,L)=I is immediate: for u in the kernel and x in L one has ux=lambda(x)u. Applying Hom_L(-,L) to this lifted resolution identifies RHom_L(U,L)=RHom_B(U,I) on underlying complexes, since every map from a module annihilated by U lands in I. The sequence 0-->U-->L-->B-->0 now gives
    H^0 K=I,
    H^1 K=coker(k-->Hom_B(U,I)),
    H^{n+1}K=Ext^n_B(U,I) for n>=1,
where K=RHom_L(B,L) has its usual left B-action from precomposition on the quotient's right. The displayed k in degree one is the line of inclusions: restriction of right multiplication by x is multiplication by lambda(x) on U. Every positive H of K is a direct sum of S': the right action of b on B lifts along L using any preimage x, and on the left module U in the short exact sequence that action is right multiplication by x, namely lambda(b). Naturality of the long exact sequence proves the assertion including H^1. All H are finite and K bounded here since id_B I is finite. The positive truncation is a sum of shifts of S' in D(B), because S' is exceptional by k-duality, so the standard truncation triangles split. The triangle I-->K-->tau_{>0}K and finiteness of id_B I imply K has finite injective dimension iff this truncation does. S' has infinite id_B since S has infinite pd on the right. This proves the criterion by testing simple left L-modules, which all inflate from B, and by RHom_L(X,L)=RHom_B(X,K). In the finite case K=I, so testing the same finite simples gives the asserted dimension.

## A nonsplit Frobenius lift and its range

Use ordinary compositions and right modules over a finite-dimensional split basic Frobenius algebra F. Let N denote its Nakayama automorphism functor on finite right modules, N W=D Hom_F(W,F). Let M be a nonprojective brick, let G=F plus M, A=End_F(G), and let j be its M-label. Assume
    Ext^{>0}_F(M,M)=0,   Ext^{>0}_F(NM,M)=0,    RHom_F(M,NM)=0.       (1)
Set V=D Hom_F(M,G), the right injective at j, H=A plus V, B=End_A(H), and write f for the new label. We explain the regular grade and the only possible finite lift in a finite Nakayama orbit.

The module V is not A-projective: restriction to the old F sends it to NM, whereas the old A-projectives restrict to add(F plus M), and NM is indecomposable nonprojective and not M by (1). It is a brick since M is. Restriction to F on right A-modules has the coinduction identity RHom_{A^op}(Y,A)=RHom_F(Y|_F,G): the unit on A is RHom_F(G,G)=A via (1). On left A-modules the opposite identity holds with the dual Frobenius-side generator G*=Hom_F(G,F) and left F-modules; (−)* is an exact duality there and preserves positive self-orthogonality. In particular
    V*=Hom_A(V,A)=Hom_F(NM,G),     Ext_A^{>0}(V,A)=0,
where right-module subscripts in this paragraph use Hom_A by convention. Applying the left coinduction identity with target the old projective A j = D V and using its F-coordinate M* gives
    D(V tensor^L_A V*) = RHom_{A-left}(V*,D V)
                         = RHom_{F-left}((NM)*,M*) = RHom_F(M,NM)=0.
The infinite-grade endomorphism-character theorem and its derived quotient calculation therefore give the new right B-character S_f infinite grade and RHom_{B^op}(S_f,S_f)=k. Equivalently B-->k is homological.

Every old left projective B e_i is injective: I_i^A occurs in add H, since the injectives for F-labels are the corresponding old F-projectives permuted by Nakayama, and the one remaining injective is precisely V. Projective-injective approximation gives B e_i=D Hom_A(H,I_i^A) at that marked summand. Their simple socles cover every B-label except the old j: the F-labels permute and V supplies f. Consequently, if p:I-->J as above gives the finite comparison, the old projectives B e_i split off I since they split off J on the left. Splitting them off compatibly writes
    0-->U-->I_f-->rad(B f)-->0
on the remaining summand. The comparison forces Hom_B(U,B e_i)=0 for every old i. Thus U is supported only at j, and jBj=k implies U is a sum of copies of its simple left character S_j'. The injection End_B(U)-->Hom_B(U,I) from inclusion forces U=S_j'. Write e_0 for the sum of the original F-labels in B. Restricting D I_f to F gives N^2M: the old-F coordinate of rad(B f) is Hom_F(NM,F) and U vanishes there.

Assume the N-orbit of M is finite up to isomorphism (in particular this holds for the two-sheet example below). Any finite projective resolution of D I_f over B restricts exactly to a resolution of N²M by add(F plus M plus NM) on the right over F. In stable mod F let W=M plus NM. It is presilting by (1). The resolution puts N²M in the extension hull of W[t] for t>=0. Thus N preserves thick(W), and by finite orbit its restriction is an autoequivalence there. The same resolution gives Hom(W,NW[i])=0 for i>0, since W is presilting. Both W and NW are silting for thick(W). The silting order W>=NW and the finite orbit give equality of their additive closures by antisymmetry. Hence N²M is isomorphic stably to M or NM. For the indecomposable nonprojectives these are ordinary isomorphisms. Because NM is not M, N²M must be M. This step also proves exclusion for every orbit of length >2. One may cite the silting partial order theorem of Aihara--Iyama or directly use its extension-hull characterization.

Now N²M=M and Hom_F(NM,M)=Hom_F(M,NM)=0. On the old A-labels the radical of B f is V*=Hom_F(NM,G). It has zero j and f coordinates, and its left F-component is DM. The injective D(jB) has zero f coordinate by Hom_A(V,P_j^A)=Hom_F(NM,M)=0. On the old A-labels it is D(jA), with F-coordinate DM and j-coordinate k at the socle. It follows that
    0 --> S_j' --> D(jB) --> rad(B f) --> 0                       (2)
is exact: both sides of the indicated quotient are supported only on F, with the same F-action. Modules supported on that idempotent and annihilated on the complement are determined by the F-action, factoring through the same ordinary quotient. Since j rad(B f)=0, Hom(rad(B f),D(jB))=0, and End(rad(B f))=End_F(DM)=k. Thus (2) spans Ext^1(rad(B f),S_j'). The split extension has infinite injective dimension: the right simple S_j over B restricts to the corresponding old right simple over A, which has infinite grade over A by coinduction. Coinduction for B gives RHom_{B^op}(S_j,B)=RHom_{A^op}(S_j^A,A plus V)=k in degree zero, since V is the injective at j. The right B-simple at j cannot be projective because its projective restricts to M≠0 over F. Vanishing of positive regular Ext thus forces infinite pd. Duality yields infinite left id for S_j'.

The unique viable I_f in the two-sheet case is D(jB), and I is the full left injective cogenerator. Its map p has kernel S_j' and RHom_B(S_j',I)=k, represented by the inclusion. The nonsplit lift therefore has left regular dimension zero and is Frobenius (split basic finite-dimensional selfinjective). This gives a Frobenius cover whose quotient by one socle component has a right exceptional character of infinite grade. For this two-stage construction and a finite N-orbit it also excludes any positive finite dimension by the preceding proof.

For the character test see [the derived-quotient calculation](../../auslander-reiten-counterexample/notes/2026-12-08-093821-a-simple-of-infinite-grade-and-its-koszul-dual-singular-endomorphisms.md).