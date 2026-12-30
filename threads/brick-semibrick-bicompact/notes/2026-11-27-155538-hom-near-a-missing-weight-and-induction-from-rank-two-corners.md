# Hom at the missing direction and induction from each two-vertex corner

Date: 2026-11-27T15:55:38+09:00
Agent: OpenAI Codex, boundary discovery agent and lead
Status: proved/agent, pending independent audit and owner check.

Let A be basic and E-finite of rank three over an algebraically closed field. For each fixed nonzero M, all but finitely many bricks B have wide(M,B)=mod A, by the November 27 note. In particular, the bricks Hom-orthogonal in both directions to any fixed brick F form a finite set, since the extension closure of a two-member semibrick is a proper wide subcategory. Write theta for a missing weight, W_theta=0, with strict numerical torsion pair (t,f). The sign is positive on all nonzero t-objects and negative on all nonzero f-objects. No assumption on the rational rank of theta is made.

## Both Hom directions

For any finite list of finite modules M, there exists an open neighborhood of theta such that for every weight phi in this neighborhood and every nonzero phi-semistable module X one has simultaneously
```
Hom(M,X)=0  iff  M is in t,
Hom(X,M)=0  iff  M is in f.
```
If F is f-relative simple, meaning F is nonzero in f with all its nonzero proper quotients in t, then X admits a monomorphism F to X and every nonzero such map is monic. Dually, every t-relative simple D on the list is an epimorphic image of X and every nonzero X to D is epic.

For F, its finitely many subobject dimension vectors have strictly negative theta-values whenever nonzero, and its proper nonzero quotient vectors have strictly positive theta-values. Preserve these signs. A phi-semistable X then has Hom(X,F)=0, and a proper nonzero quotient of F cannot be a submodule of X. Choose any stable subobject B of X in the semistable category. Its ordinary A-module is a brick. The walls of the finitely many bricks orthogonal to F, and the wall of F itself, are closed and all miss theta. Thus Hom(F,B) is nonzero. Composition with B into X gives the embedding. Use a stable quotient for the dual assertion. For fixed M in t, preserve strict positivity on all its nonzero quotients, giving Hom(M,X)=0; for M outside t take a least-length nonzero f-quotient of M, which is f-relative simple. Duality gives the other direction. In particular every composition X to M to X' through a fixed M vanishes for X and X' anywhere in a sufficiently small neighborhood: the first map lands in tM and the second kills tM.

There is also a bounded version, though without a rate for the neighborhood radius. For each length bound b the two Hom tests hold for all M of length at most b, including all families in these sizes. This follows since the relative simples needed for these M are bricks of length at most b, hence form a finite list by E-finiteness, while the subobject and quotient vectors of modules in this size range all lie in a finite set. As a consequence a nonprincipal ultraproduct of nonzero semistables along weights converging to theta has precisely t and f as its finite left and right Hom-annihilators. For the right annihilator use Hom(X,M)=D(DM tensor_A X) over k and the coherent tensor test for the finite module DM.

## Vertex deletion and a finite list of ordinary brick epimorphisms

Fix a vertex i with theta_i<0 and put S=S_i and e=1-e_i. For an eAe-module Y write
```
j_!Y=Ae tensor_(eAe) Y,   j_*Y=Hom_(eAe)(eA,Y),
j_!*Y=im(j_!Y to j_*Y).
```
The natural map corresponds to multiplication, and restricts to the identity under e(-). The A-modules with neither a submodule nor a quotient S are exactly the j_!*Y. Indeed the canonical maps j_!(eZ) to Z to j_*(eZ) have cokernel, respectively kernel, supported at i, so under these hypotheses the first is surjective and the second injective. Conversely j_!Y has no quotient S and j_*Y has no submodule S by adjunction. The naturality and the surjection and injection give full faithfulness of j_!*, with inverse e on its image. The rank-two corner is brick-finite by the rank-two corner theorem. Equivalently, its brick list is finite by the bijection with the finite list of bricks two-sided orthogonal to S.

For every phi sufficiently close to theta and every nonzero phi-semistable X there exists an eAe-brick Y for which
```
j_!Y belongs to f,          j_!*Y belongs to t.
```
More precisely, for *every* brick which is the image of an endomorphism of eX these conclusions hold; at least one exists by the minimum-rank argument. The positive-vertex version is
```
j_!*Y belongs to f,         j_*Y belongs to t.
```
All three modules in these displays are bricks, by the full faithfulness of j_!, j_!* and j_*. The epimorphism in the first statement, and the monomorphism in the second, are proper. These are tests involving finitely many fixed brick pairs for each deleted vertex.

Here is the negative-vertex proof. We can exclude from the neighborhood all nonzero semistables of length at most any fixed b. Indeed the possible submodule dimension profiles of modules of length at most b are finite and each associated closed semistability cone misses theta. Let U be the largest submodule of X supported at i. No nonzero i-supported module is semistable at phi close to theta, so C=X/U is nonzero. It has no i-socle by maximality and no i-top because X has none. Thus C=j_!*(eX). The image of an endomorphism of C again has no i-top or i-socle, being both quotient and submodule. Hence, if Y is the brick image of any endomorphism of eX, full faithfulness and exact restriction identify the corresponding A-image with Z=j_!*Y. Such an image exists: the image of a nonzero endomorphism of eX of minimum positive rank is a brick, since a nonzero noninvertible endomorphism of that image would yield a smaller nonzero endomorphism by composition.

Since Z is a quotient of X of uniformly bounded dimension (the finite corner-brick list), all its nonzero quotients have positive theta-weight. Indeed after shrinking the neighborhood phi-semistability of X gives nonnegative theta-weight for all their finitely many possible vectors, because the signs of all the strictly negative vectors in the bounded region persist. If some quotient of Z has theta-weight zero it is then theta-semistable, contradicting W_theta=0. Thus Z belongs to t.

Now pull back Z as a submodule of C to a submodule T of X. Its quotient T to Z induces an isomorphism on e-parts. By adjunction the inverse map on e-parts gives j_!Y to T lifting j_!Y to Z. Its kernel is supported at i, and its image H is a bounded submodule of X. Just as for bounded quotients above, all nonzero submodules of H have strictly negative theta-weight. The bound can be chosen uniformly, namely the largest length of j_!Y in the finite brick list. The kernel of j_!Y to H is i-supported, hence in f. Closure of f under extensions shows j_!Y in f. The positive-vertex case is the vector-space dual proof.

For an ambient projective cover P_Z to Z the module j_!Y equals P_Z/Ae Omega Z. The projective top of Z, hence P_Z, is supported away from i. The largest quotient of P_Z over Z with kernel supported only at i is P_Z/Ae Omega Z. Its presentation uses only projectives away from i, since its projective kernel is generated by its e-part. Inducing a presentation of its restriction therefore recovers it, and that restriction is Y. Its kernel over Z has length m_i(Z)=dim_k(Omega Z/Ae Omega Z). Thus the preceding test implies the finite strict inequality
```
0 < theta(Z) < -m_i(Z) theta_i.
```
For theta_i>0 take n_i(Z) to be the length of the largest i-supported submodule of the cosyzygy I_Z/Z of Z; for some corner brick with Z=j_!*Y we have 0< -theta(Z)<n_i(Z)theta_i. The membership tests are more restrictive than the displayed weight inequalities because they also test every submodule or quotient respectively.

## Syzygies, with no hypothesis on loops

For all but finitely many bricks B, every ordinary simple is in exactly one of top B and soc B. At every socle label i one has Ext^1(B,S_i) nonzero; at every top label j one has Ext^1(S_j,B) nonzero. Thus each socle label occurs in the top of the first syzygy, and each top label in the socle of the first cosyzygy. Moreover the same conclusions hold for every stable brick in a sufficiently small neighborhood of theta, and these have top precisely the positive labels and socle precisely the negative labels.

Indeed require wide(S_i,B)=mod A simultaneously for the three labels and B nonsimple. Orthogonality is impossible, and if a simple were a quotient and submodule of B their composition would contradict brickness. Suppose i is a socle label. Let U be the largest i-supported submodule of B, and C=B/U. Both are nonzero; C is orthogonal to S_i. If Ext^1(B,S_i)=0 then also Ext^1(B,U)=0 by filtration. Consequently Hom(B,B) to Hom(B,C) is surjective, and End(C) embeds into Hom(B,C). It follows that C is a brick. But B belongs to the proper two-simple wide category Filt(S_i,C), contradiction. The other conclusion is dual. For nearby stable bricks the finitely many exceptions have walls avoiding theta.

For the canonical tau-rigid module M attached to a sufficiently large B=M/(rad End(M))M, all three coordinates of g(M) are nonzero. The positive labels are precisely the top of B and the negative ones precisely its socle. To see this, at each vertex the top component of B is the quotient of the top component of M by the radical action of End(M), so their top labels are identical by nilpotence. The kernel K of M to B is generated by M, as a sum of images of copies of M. At a socle label Hom(K,S_i)=0, so Ext^1(B,S_i) injects into Ext^1(M,S_i). These are the multiplicities in the top of the first syzygy of M. Tau-rigidity makes the projective cover and the first projective of the minimal presentation disjoint. The analogous statement holds for the tau-inverse-rigid module attached to B.

These tests allow a candidate weight to be excluded using only the finite brick lists of the three two-vertex corners and the fixed induction, coinduction and middle extensions. The argument does not show their simultaneous requirements are always inconsistent.

The proof of the corner test alone uses no rank or global E-finiteness once the complementary corner is brick-finite and W_theta=0. The semistable approach to theta makes its conclusion nonvacuous. The two Hom tests and the first syzygy statement use the rank-three finiteness properties separately.

There is a simple barrier to turning the simultaneous corner tests into a contradiction. Take the Dynkin quiver 1 to 2 and 1 to 3, over any field, and theta=(x,-y,-z) with y,z positive and max(y,z)<x<y+z. At deletion of vertex 2 choose the corner interval Y on 1 to 3. Then j_!*Y is that interval, in t since its nonzero quotients are itself and the top S_1; j_!Y is the full indecomposable with dimension (1,1,1), in f since every proper submodule lives on the two negative vertices. At vertex 3 interchange the leaves. Deleting the positive vertex 1, choose Y=S_2; j_!*Y=S_2 lies in f and j_*Y is the interval on 1 to 2, in t. Thus all corner tests hold simultaneously on an open cone strictly inside the complete Dynkin fan. Their hypotheses cannot alone force any gap.

## Evaluation of ordinary presentations throughout the neighborhood

For every finite list of nonzero M in t and N in f, all nonzero semistables X at weights sufficiently near theta satisfy, strictly and simultaneously,
```
g(M) dot [X] < 0,              cog(N) dot [X] < 0.
```
Here g is the multiplicity vector of P_0 minus that of P_1 in a minimal projective presentation. Its injective analogue cog is that of I^0 minus that of I^1 in a minimal injective copresentation. In particular all the finite sets of strict inequalities have a common sincere, positive integral solution [X]. Arbitrarily close rank-one rays have pairs of such solutions linearly independent over the rationals, coming from their two stable bricks. This last input is the arc of alternating rank-one rays in the November 18 note on cofinal relative simples. Sincerity is automatic sufficiently near theta because each of the three vertex-deletion quotients is brick-finite and a fixed brick has closed wall missing theta.

For a map d:Q to P of finite projectives write M=coker(d), N=ker(nu d). The usual Hom formula reads
```
([P]-[Q]) dot [X] = dim Hom(M,X) - dim Hom(X,N).
```
If M is in t and N is in f then [P]=[Q]. Indeed both terms vanish near theta, so the rational vector [P]-[Q] is perpendicular to each stable pair at the approaching rank-one rays. Each pair is independent and spans the perpendicular plane to its ray. Distinct rays approaching the same limit cannot all lie on one line.

This forces d to be invertible. Identify P=Q and apply Hom(-,X) at a nearby sincere stable X. The map is invertible because its kernel and cokernel vanish. The functor Hom(P,-) is exact. Filter X by its radical powers. The determinant of Hom(d,X) is the product, over all simple labels, of the determinants of the corresponding residue matrices of d, raised to their ordinary composition multiplicities in X. They are all nonzero by sincerity. Invertibility modulo the radical of End(P) gives invertibility of d. The same conclusion has an earlier route: if M is in t and N in f then Hom(M,N)=0, making d two-term presilting. Its closed Asai interval contains theta and is contained in the finite union of cones of its silting completions when d is nonzero in the homotopy category, by finite rank-two reduction. Compare the November 27 note on uniform submodules of escaping cogenerators. In particular t has no nonzero Ext-projective: an Ext-projective M in a torsion class has tau M in its right Hom-perpendicular by the usual torsion-class Auslander--Reiten criterion. Dually f has no nonzero Ext-injective. The strict evaluations above additionally follow from the uniform Hom tests: for nonzero M in t we must have tau M outside f, and general N follows by duality.

Apply this to the finite list at a negative vertex i. Z=j_!*Y lies in t and its proper extension L=j_!Y has nonzero i-supported kernel K. Since L has no quotient S_i, the connecting map embeds nonzero Hom(K,S_i) in Ext^1(Z,S_i). In particular the i-coordinate of g(Z) is negative. For every witness its translate tau Z has a nonzero torsion submodule, and g(Z) evaluates strictly negatively on the approaching stable dimensions. At a positive vertex the dual conclusions hold for tau-inverse Z and cog(Z). Thus the finite crossing tests can be supplemented by the translates or by simultaneous strict linear feasibility on dimension vectors. In the Dynkin fork example tau of the arm module Z is the omitted simple leaf, by its length-one projective resolution. It belongs to f, so the strengthened negative-vertex test excludes that chamber.

## A bound for all torsion modules from one sincere object

Let A be any basic finite-dimensional split algebra, L its Loewy length, and X any fixed sincere module. If a nonzero module M has Hom(M,X)=0, then
```
beta^0(M) dot [X] <= (L-1) g(M)_- dot [X].
```
Here beta^0 is the multiplicity column of the top and g_- is the coordinatewise negative-part magnitude. Pad the minimal radical presentation P_1 to P_0 by zero rows and columns until one obtains a square radical matrix on the coordinatewise maximum R of the two projective multiplicity vectors. On Hom(R,X) it induces an operator which raises the radical filtration of X by one. Its L-th power vanishes, so its nullity is at least the total dimension divided by L. The original Hom(P_0,X) to Hom(P_1,X) is injective by the given vanishing. Hence this nullity is exactly g_- dot [X], consisting of the extra coordinates adjoining Hom(P_0,X). The full dimension is (beta^0+g_-) dot [X], proving the inequality.

In particular length(M) <= C_X ||g(M)_-||_1 for every such M, with C_X=(L-1) (max_j dim P_j) (max_j dim e_j X)/(min_j dim e_j X). This controls all of t simultaneously when X is any sincere member of f. There are such members by the sincere tails of the f-relative simples; at a quotient-minimal gap one may take X=A. Dualizing gives the corresponding estimate for ordinary cosyzygies on all of f, with a sincere object of t. If g(M)=0, the original square radical presentation directly gives dim Hom(M,X)=dim Hom(X,tau M)>=dim Hom(P_0,X)/L for every X, sincere or otherwise. The estimate and its dual do not require E-finiteness.
