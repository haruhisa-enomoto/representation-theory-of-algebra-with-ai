# Rigid objects filtered by four exceptional modules of projective dimension at most one

Date: 2026-12-20T03:57:15+09:00
Agent: OpenAI Codex.
Status: proved/agent, pending independent audit and owner check.

## Statement

Let Λ be a finite-dimensional E-finite algebra over an algebraically closed field. Fix an exceptional sequence L₁,…,Lₙ of ordinary modules of projective dimension at most one, with n≤4. Each Lᵢ is a rigid brick and Hom and Ext¹ from later terms to earlier ones vanish. There are only finitely many isomorphism classes of indecomposable rigid modules filtered by this list.

Consequently if gl.dim Λ≤2 and Λ has at most four simples, there are only finitely many indecomposable rigid modules of projective dimension at most one and dually of injective dimension at most one. Indeed the [finite homological intervals and exceptional filtrations](2026-12-07-065731-finite-homological-intervals-and-exceptional-filtrations.md) give a fixed finite list of possible exceptional subsequences for these modules, of length at most the rank. In particular Λ cannot be quotient-minimal brick-infinite under these hypotheses, by [Mousavand–Paquette, §4](https://arxiv.org/abs/2103.12700v2) on faithfulness of almost all indecomposable τ-rigids and the τ-tilting characterization of brick-finiteness. The homological bound on Λ need not pass to arbitrary quotients, so this consequence alone does not exclude a brick-infinite quotient.

## The matrix problem

Use the [three-term argument](2026-12-07-064407-three-exceptional-modules-of-projective-dimension-one.md) and the [chain-map description](2026-12-07-065731-finite-homological-intervals-and-exceptional-filtrations.md#directed-projective-resolutions-of-a-filtered-exceptional-list). At fixed multiplicities the parameters are matrices for the Ext¹ arrows i→j, i<j, with at most one arrow per pair. They are coefficients in triangular horseshoe resolutions. There is a dense open set giving one rigid object. Conversely every rigid object with those multiplicities gives this same isomorphism class, by openness of the orbit in the space of projective differentials. Thus we can work throughout with general matrices, also when a particular multiplicity is zero. Duality of the *matrix problem* below means reversing the order and transposing all matrices. All the hypotheses on the parameters, including the open-orbit hypothesis, are symmetric under this operation.

Our reductions end with ordinary quivers of Dynkin or affine type, including the four-cycle. Only finitely many different reconstructions occur. Each replaces vertex spaces by fixed sums of spaces, and matrices by blocks of zeros, identities and arrow matrices, before applying the horseshoe construction. We can use the reconstructions on arbitrary quiver data, including summands. They preserve isomorphisms and direct sums. Indecomposability of a nonzero output permits keeping a single indecomposable input. Thus the [affine component argument](2026-12-07-065731-exceptional-star-extensions.md#affine-components) applies verbatim. In detail, each affine root belongs to one of finitely many rational planes through the origin. The g-vector of the output is a fixed linear image of that root, because the dimensions of the old multiplicity spaces are fixed sums of new dimensions. Claim 6 gives only finitely many presilting rays on those planes and the rigid indecomposable outputs have distinct such rays. Dynkin inputs are already finite.

By a pivot on a general matrix we mean taking it to an identity on a common space and zero on the excess at one end. In every pivot we retain simultaneous bases on the common space and independent bases on the excess. Subsequent pivots are made on free matrices or their free blocks. For example if a translation removes part of a later matrix depending on earlier ones, its complementary blocks are still general. Equivalently one can take rational choices of bases and eliminations on nonempty open charts. These changes occur *before* reconstruction and need not respect direct sums.

Write the six possible matrices as

    A:1→2,   B:2→3,   C:3→4,   D:1→3,   E:2→4,   F:1→4.

Here a number also denotes its multiplicity space. The following are available changes with identity diagonal. The three rows use respectively a map in Hom(L₁,L₂), Hom(L₂,L₃), Hom(L₃,L₄) tensored with an arbitrary multiplicity matrix X,Y,Z of the corresponding shape. Lower-case letters are scalar linear functionals evaluated at the chosen map. A nonzero functional in a condition means that the map can be chosen with nonzero coefficient.

                   ΔD        ΔE             ΔF
    X              f BX      0              e EX + p CBX
    Y              g YA      k CY           w CYA
    Z              0         h ZB           x ZD + q ZBA

There are also changes ΔF=r CK and ΔF=s MA from the 13 and 24 Hom spaces respectively. Omit terms involving an absent arrow, including changes to an absent arrow, and take their coefficients zero.

Indeed solve the triangular chain-map equations in increasing gaps using fixed linear splittings. With just one of the indicated off-diagonal Hom components the contributions use one Hom and the other steps are Ext matrices. The only possible paths are displayed. In the X row the later matrices E,B,C are unchanged, in the Z row A,B,D are unchanged, and the Y row uses only A,C. There are no other paths involving the changed entries in those rows. A change of representatives at the last gap is a boundary, removable by a chain map with identity diagonal. This proves availability of the translations. They and the vertex bases generate isomorphisms on the data in the sense needed here. After matching the diagonal bases of an isomorphism, factor off its gap-one Hom components by these successive changes, using homotopies to remove boundary components. The remaining gap-two changes are the indicated K,M operations, followed by a gap-three map that cannot change the data. In particular a nonconstant rational invariant under all the displayed operations and vertex bases contradicts the open orbit.

The two-step coefficients are Yoneda actions, with common sign within a row. We use the following consequences.

* For each full triangle at least one of the two corresponding coefficients is nonzero, by the three-term argument. The pairs are (f,g), (h,k), (e,s), (x,r).
* Up to the harmless sign choices, f x=e h as forms on the 12 and 34 Hom spaces, by associativity on B. In particular the two products vanish together. Also e k≠0 forces r≠0 and x g≠0 forces s≠0 by composing Hom maps.

We repeatedly use a small reduction. In a triangle with one further edge to a fourth vertex, suppose one can translate the long edge by arbitrary multiples of either adjacent map, with the other triangle entries fixed. For example if it changes by VX where V:j→k is in the triangle i→j→k, pivot V and remove the part landing in im V. There are now maps from i to the common space and to at most one excess space. The tail adds either one edge or one edge to each of the common and excess spaces. The result is a tree on at most four vertices or a four-cycle. The transpose handles the other translation. A change to the unprescribed tail itself is harmless. We call this the triangle reduction. For an original graph consisting of a triangle and a tail, no additional three-step term can interfere on the triangle, since the other vertex has only one incident edge (a path using a Hom step can use the tail, but the available two-step change uses a Hom between triangle vertices). Thus this case is covered. So are all graphs with at most four edges, since the remaining ones have only Dynkin or affine components.

## Five edges

By reversal the missing edge can be taken to be D, F, B or A.

**D missing.** If s≠0 pivot A. If it is injective remove F. Otherwise F only starts at the excess ker A and becomes a tail on the triangle B,C,E. In either case use h or k on this triangle, restoring the normalization of F if necessary. If s=0 then e≠0, so h=0 by f x=e h, hence k,r≠0. Pivot C and reduce E,F modulo its image, first E and then F. If there is an excess at 4 the remaining triangle A,E,F has the change EX on F and B is a tail. If there is no excess only A,B remain after splitting C (a kernel of C may split the target of B).

**F missing.** If f,h≠0 pivot B, reducing D modulo im B and E to ker B. There are at most the four edges from 1 and to 4 at the two spaces of that pivot. If f=h=0 the forms g,k must be independent. Otherwise at scalar multiplicities, with A,B,C nonzero, a nonzero linear combination of D/(BA) and E/(CB) is invariant. Pivot A,C. The maps B and D restricted to ker A together give at most one edge for each pair of a left and a right space of these pivots. E reduced modulo C can add edges only to the excess at 4, where there is no B or D. This is a subgraph of a square. The remaining case up to reversal has f,k≠0 and h=0. Pivot C, reducing E modulo C, then D modulo B. If C is injective, the triangle A,B,D has tail E. If C is surjective one may simply kill E and leave C as an unprescribed tail of A,B,D. The X change on D preserves E.

**B missing.** At least one of g,k is nonzero, since otherwise the scalar ratio CD/(EA) would be invariant. Take g≠0 by reversal. If A is injective kill D. The remaining triangle A,E,F has tail C and admits its triangle reduction by e or s. For surjective A write 1=U⊕V, 2=U with V=ker A. Reduce D to V by Y, allowing a change in E. If s≠0 reduce F to V as well, giving the triangle D,C,F with tail E and changes by r or x. Otherwise e≠0 and x=0 since x g would force s≠0. Thus r≠0. Reduce F modulo C. For surjective C keep the tree D,C,E. For injective C write 4=3⊕W. There are arrows from U,V to 3 (the first component of E and the remaining D), one arrow E_W:U→W and the two parts of F from U,V to W, adjustable by E_W X. If E_W is surjective remove both parts of F. Otherwise identify W=U⊕R and keep only the parts of F to R. The resulting graph is contained in a square.

**A missing.** Suppose first k≠0. Use C to reduce E. If r≠0, reduce F the same way. When C is injective we have a square from 1,2 to 3 and the excess at 4. When C is surjective just keep B,C,D. If r=0 we have x≠0 and can reduce F to ker D, restoring E afterwards by k without affecting F. For injective D, remove F and use the triangle B,C,E with tail D. For surjective D write 1=3⊕V. If C is surjective eliminate E and keep B,C and the tail from V to 4. If C is injective split 4=3⊕W. The edges are B:2→3, E:2→W and the two parts of F from V to 3,W.

Now let k=0, so h≠0. For r≠0 reduce E to ker B and F modulo C. For surjective B keep D,C,F with tail B. For injective B write 3=2⊕V. If C is surjective we have at most a square after eliminating F. If it is injective we have the star of D and F from 1 to 2,V,coker C.

Finally let k=r=0, so h,x≠0. If h,x are independent we can remove F for injective D and apply the triangle reduction to B,C,E with tail D. For surjective D split off ker D, leaving B,C,E with a tail to 4 from ker D. If h,x are dependent we must have f≠0. Indeed otherwise e=0, and a nonzero linear combination of E/(CB) and F/(CD) is invariant at scalar multiplicities. Reduce D modulo B and E to ker B. If B is surjective this leaves at most B,C,F. If B is injective write 3=2⊕V, so D lands in V and E=0. The remaining triangle D,C|_V,F has tail C|₂ and the change ZD with Z zero on 2.

## Six edges with f,h nonzero

By reversal take B injective, and write 2=I, 3=I⊕V. Kill E by Z, then the component of D in I by X. The remaining matrices form a square together with F,

    A:1→I,   D:1→V,   C_I:I→4,   C_V:V→4,   F:1→4.

Here and below the notation for a remaining block replaces that for the whole matrix when the other blocks have been removed.

We first establish the options for changing F alone. If r or s is nonzero we can add arbitrary C_I K or MA respectively. Suppose r=s=0. Then e,x≠0 and g=k=0. Nonzero p on ker f or nonzero q on ker h permits arbitrary C_I K or MA respectively, since B identifies 2 with I. Otherwise w must be nonzero. Indeed at scalar multiplicities A=B=C=1, after setting D=E=0 the remaining scalar F cannot be invariant. If also w=0, any isomorphism between such normalized tuples has equal diagonal scalars and, after removing these, has 12 and 34 components in ker f and ker h. Factoring these off keeps D=E=0 and does not change F. The other components cannot change it either, a contradiction. The final option thus gives all CYA. In every option with r=0 we also have arbitrary additions ZD by taking Z zero on I, because x≠0.

1. Suppose we can add C_I K. For surjective C_I kill F and keep the square. For injective C_I write 4=I⊕W. Use the shear V→I at vertex 3 to kill the I part of C_V. This may reintroduce a component of D in I. Remove it by X, then reduce F modulo I. This leaves a triangle from 1 through V to W with tail A. Its long edge can be changed by C_V K if r≠0, and otherwise by ZD with Z zero on I.
2. Suppose we can add MA and r=0. For injective A keep the square. Otherwise write 1=I⊕U with U=ker A. Keep F only from U. If D|_U is injective remove F by ZD and MA and keep the original square. Otherwise split U=V⊕R by D|_U, and by a shear I→U at 1 arrange D|_I=0. Reduce F to R by both changes. Only the maps from I,V,R to 4 remain.
3. In the remaining case we can add CYA and ZD. If A is injective or C is surjective use the preceding options. Otherwise split 4=I⊕V⊕W by C. The general pair A,D has A surjective. If D is injective remove F and keep the original square. When both are surjective put

       1=T⊕S⊕U⊕R,    I=T⊕S,    V=T⊕U

   with A,D the projections. This is the ordinary simultaneous splitting of two kernels, and either T or R is zero by general position. Remove F on T,U by ZD and its components from S to I,V by CYA. When R=0 there is only S→W. Otherwise T=0 and we have I→W and the maps from R to I,V,W. The shear W→I at 4 permits changing R→I by R→W, since the unwanted component from I to I can be removed by CYA. This is a triangle reduction with tail R→V.

## Six edges with f=h=0

As when F was missing, g,k are independent. At least one of r,s is nonzero, since otherwise x g≠0 forces s≠0. Take r≠0. If C is surjective eliminate E,F, keeping the triangle A,B,D with tail C. For injective C split 4=3⊕W and reduce E,F to W by k,r. We can still translate D by YA independently, restoring F if necessary.

Pivot A and reduce D to ker A. Thus 1,2 give a common space U and a single excess V, and B,D together give one edge from each of U,V to 3. If s≠0, after reducing F to ker A we have at most the square from U,V to 3,W. Otherwise e≠0, and F may be changed by E X. If E|_U is surjective eliminate F. If it is injective split W=U⊕R. When V is at 1, remove the components of F to U by E X. When V is at 2, remove the component of E from V to U by a shear V→U at 2, then remove the component of F to U. Either way we have only the edges from U,V to 3,R.

## Six edges with f,k nonzero and h=0

This covers the remaining case by reversal. Now x=0 by associativity, so r≠0. If C is surjective remove E by Y and F by K, leaving A,B,D with tail C and the change BX on D. Otherwise write 4=3⊕W and remove the components of E,F into 3 by the same operations in that order. There remain A,B,D and

    E:2→W,    F:1→W.

If s≠0 we can reduce D modulo B and F to ker A, in that order. If B is surjective or A is injective this leaves a triangle with a tail (A,E,F with tail B or A,B,D with tail E), with the corresponding translation available. More explicitly when B is surjective and changing F by MA we keep D zero, and when A is injective we can restore F to zero after changing D. Otherwise 2=I, 1=I⊕U, 3=I⊕V via A,B. The maps are D from I,U to V, E from I to W and F from U to W.

Suppose s=0. Then e≠0. Choose one X direction with both f,e nonzero, rescaling F so the two coefficients agree. We can add (BX,EX) to (D,F), with the component of F in 3 always disposable. We also have at least one of the following further freedoms.

* If f,e are independent we can add BX to D alone.
* If q≠0 we can add ZBA to F alone, since h=x=0.
* If g≠0 we can add arbitrary H E A to D alone. Indeed first shear W into 3 at vertex 4 and then restore the discarded part of E by Y with k≠0. Choose the Y direction also with g≠0. Its effect on F lands in 3.

If all three failed, take scalar 1,2,3,W with C the inclusion and A,B,E nonzero. The difference D/(BA)−F/(EA) in the rescaled coordinates is invariant. Intrinsically E,F here are projected to coker C. The displayed translations and arbitrary changes of bases preserve this difference, contrary to the open orbit.

Put the general pair B,E into the simultaneous form

    2=T⊕U⊕V⊕N,     3=T⊕U⊕P,     W=T⊕V⊕Q,

where B,E are identity on the indicated common blocks and zero elsewhere. This uses the two kernels in 2 and complements to the two images. At most one of T,N occurs, and U,Q cannot both occur, nor V,P, since the maps and the joint map have maximal rank. Modulo (BX,EX), the data from 1 are now

    A_T, A_U, A_V, A_N,    J:1→T,    D_P, F_Q,

where J is the difference of the T components of D,F. If T is absent we have at most a star with three leaves. Suppose T occurs. The additional freedom above allows J to be changed by arbitrary multiples of A_T on the left, leaving the other entries fixed. For the second or third freedom take the new map supported only on the common T. Two other operations will be useful.

* The components A_U,A_V can be changed by arbitrary left multiples of A_T using shears T→U,V at 2 and the corresponding shears at 3,W. They do not affect J, D_P or F_Q after reducing modulo the pair.
* J can be changed by arbitrary left multiples of D_P,F_Q by shears P→T and Q→T at 3 and W.

There are at most two single arrows among A_U,A_V,D_P,F_Q. If A_T is injective remove J. Otherwise split 1=T⊕R by A_T and keep J only from R. Remove the T parts of A_U,A_V by the first operation. Let L denote the joint map from R to P⊕Q. If L is injective remove J by the second operation and restore its zero part on T. The remaining graph is contained in the square from T,R to the at most two other spaces. If L is surjective split R=P⊕Q⊕S by L. Use a shear T→R at 1 to kill the T parts of D_P,F_Q, then restore the T parts of A_U,A_V and J. Reduce J to S. The remaining edges are S→T and those from P,Q,S to U,V. If both U,V occur then P=Q=0. If just one occurs, at most one of P,Q occurs. In every case the graph is Dynkin.

This completes the reductions and proves the statement.
