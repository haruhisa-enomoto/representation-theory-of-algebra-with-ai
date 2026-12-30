# One socle arrow makes all third Yoneda groups between nonzero objects infinite

Date: 2026-12-16T17:38:43+09:00
Agent: Codex
Status: proved/agent. No independent audit or owner check.

In the [five-level construction](2026-12-12-gorenstein-symmetry-simplified-proof.md)
let the two outer intermediate vertices be o,q, with p the source
and t the sink. Add one arrow x:o→q annihilated on both sides by
the radical. Keep the same encoding of ordinary arrows, including x,
in the line. On the outside take F(x)=0, i.e. x acts by zero on
every image, though the old action is read inside the line. The
precise changes are in §2.

**Theorem.** Over every field, with sufficiently large parameter
this gives again the fully faithful lift through degree three and
a counterexample to Gorenstein symmetry. It uses the same 17
vertices for A, the same multiplicity matrix T and exactly the
same recognition tests as without this arrow. In its union heart
𝓗=colim_F A-mod,

    dimₖ Ext³_𝓗(X,Y) = ℵ₀            for every nonzero X,Y∈𝓗.          (1)

All lower Yoneda groups are finite-dimensional. For fixed nonzero
finite X,Y in a common stage, the dimensions in (1) contributed
through stage m are of order λ^{2m}, where λ is the Perron
eigenvalue. Even the spaces of **new** classes at individual stages
grow at that rate. Thus the comparison to the proper triangulated
union has infinite kernel on every such third extension group.

The ordinary predecessor ring E is of type FP₃ and fails FP₄ over
its enveloping algebra. Its first nonzero negative-direction Novikov
homology occurs in degree four and has at least continuum dimension.
These assertions concern the variant. For the unmodified five levels
finiteness of third extensions remains a separate question.

The reason is a persistence property of identities among relations.
An identity used to control second extensions also detects **survival**
of third extensions. The arrow x makes such an identity visible on
a three-edge chain every time objects are substituted, while no
previous class is visible on that chain.

## 1. A general test for surviving third extensions

Use the hypotheses and notation of the [single reduced diagonal](2026-12-12-182446-a-single-reduced-diagonal-proves-the-transfer.md).
In particular let Q be the three projective terms of the presentation
of the diagonal, with Q₂ the relation projective, and put

    V=ker(Q₂→Q₁),       V′=ker(ΓQ₂→ΓQ₁),       M:ΓQ→Q.

The comparison M induces the isomorphism in degree zero, both
complexes have zero H₁, and m:V′→V is surjective, with kernel U.
Use Γ₀ on modules for the ordinary tensor on the two sides, so
Γ₀ is right exact. Suppose J⊂V is a subbimodule with

    im(Γ₀ J→V′) = m⁻¹(J).                                              (2)

Such a submodule containing the specified list of identities is the
conclusion of the closing argument there. Define μ:Γ₀ V→V by the
map to V′ followed by m. Let J_max be the eventual image in V
of the iterated μ on Γ₀^h V. The images decrease and stabilize
in at most dimₖ V steps, since the next one is obtained by applying
Γ₀ to the current submodule and taking the image under μ. They
contain J by (2). In particular J_max satisfies (2) as well:
its image in V′ contains U and projects onto J_max.

For X,Y finite write N=Homₖ(X,Y) with the natural bimodule actions.
There is the dimension shift formula

    Ext³_A(X,Y)=Hom_{Aᵉ}(V,N) / res Hom_{Aᵉ}(Q₂,N).                    (3)

Indeed the three projectives are exact through degree one and
resolve A up to the kernel V. Use tensor-Hom adjunction with X,Y.
An extension in (3) represented by u:V→N that **does not extend
on J**, meaning u|_J has no extension to Q₂, has nonzero image
at every later stage. More precisely,

    the class dies eventually  ⇔  u|_{J_max} extends to Q₂.           (4)

To prove this, applying F to (3) sends u to uμ on Γ₀ V, using
the identification of the new coefficient Hom with the old N
by matrix adjunction, i.e.

    Hom_{Aᵉ}(V,Homₖ(FX,FY)) ≃ Hom_{Aᵉ}(Γ₀ V,N).

For the comparison of extensions one may extend Q by projectives
on the left and extend M to a chain map of the resulting resolutions.
At the next term lift the map to cycles, which is μ on the indicated
quotient of that projective. This computes the counit on diagonals,
since the target resolves A and the map at H₀ is the ordinary
counit. The adjoint map on the Hom complexes is exactly application
of F. This proves the formula including for representatives.

If uμ extends on Γ₀ J to a map g on ΓQ₂, (2) gives
g=u m on m⁻¹(J). But M has a chain section up to homotopy. Its
fibre is U[2], and Hom(Q,U[3])=0 by projectivity and the length
of Q. A chain representative of the section thus sends V to V′
and splits m on cycles, since there are no boundaries in degree
two. Composing g with the section extends u on J. This proves
persistence, including by iteration for J_max. Conversely if u
extends on J_max subtract the restriction of this extension in
(3). The new u is zero on J_max, so the iterated μ kills the
class after the stated number of steps. This proves (4).

In particular the dimensions of the spaces contributed to Ext³
in the heart through any given stage are computable by restriction
on the **one fixed submodule** J_max in (3), using the two objects
as presented at that stage. Equality of two representatives can be
tested by the same formula at a common stage.

## 2. Including the socle arrow

Use Part 1 of the simplified proof, with the following changes.
The ordinary quiver has the additional arrow x. For all the scalar
unit arrows a:p→o and b:q→t put in the structural equations

    x a=0,              b x=0.                                        (5)

They say exactly that x is annihilated by the radical on each
side, because there are no other arrows into o or out of q. The
matrix category K remains the one on the five levels. In a K matrix
diagram the column images of all a span the space at o, so (5)
already forces x=0. This also works in arbitrary dimensions.

On the line put in one scalar letter for the **old** x as for
the old arrows d between outside vertices, with endpoint support
Z_q on the left, Z_o on the right and commutations with uniform
constants. Test both families (5) using the products of the
corresponding scalar letters. They are long laws, just like the
products in K. Include x among the old arrows read out by the
paths for Part 3. Form all line coefficient tables with these
additions included. The ordinary arrow x itself does not occur
as a factor in any equation on the line. Thus it stays a genuine
arrow, independent modulo the square of the radical. For instance
a module supported on o,q with all maps zero except x exists.

Here are the verifications required by the proof.

* The structural substitution takes x to zero. The old arrow
  represented by the new scalar letter is arbitrary until the
  tests are imposed, and its intertwinings are exactly those of
  that old arrow. This proves the free-quiver description and
  extension closure by the same K calculation. The tests retain
  precisely the modules satisfying the old equations including
  (5). Each new equation has its own entry on the assigned
  relation symbols, so the raw injectivity is retained.
* Add to the list of identities the two evaluations of b x a
  using (5). After the K product values have been removed, the
  assigned values u_a on x a and v_b on b x satisfy

       (FY)(b) u_a = v_b (FX)(a).

  Thus they are all the variation of the single arrow x. Indeed
  the row of the (FX)(a) is surjective and the column of the
  (FY)(b) injective. The row of the u_a consequently factors
  through the former, and the resulting map gives the v_b as
  well. Varying x affects no other structural value. Include
  all internal line dependencies as before. The new scalar
  letter uses exactly the support and commutation normalizations
  of d. The values of the two new product tests recover one
  old value each by scalar support. Comparing the two products
  of three scalar letters reads the new identity. This uses
  the same length allowance as the old K triples, with no
  additional matrix index. Thus the pullback on assignments
  holds for the enlarged list and (2) holds with J containing
  the new identities.
* The new arrow and equations add a bounded number of scalar
  entries, with the same commutations and row readouts as d.
  The counts remain O(m) names before padding and at most
  c m²+c_b(m+1) rows per interval in the notation for table
  size in Part 1. They have the same separation of c and b.
  The choice of a common sufficiently large parameter for the
  two variants is therefore possible. The path prescriptions
  include x via its scalar letter as for any d. All scalar
  units required by the elimination are unchanged.
* The reduced diagonal comparison and the two extra degrees
  now apply with this enlarged J and the new projective
  counts, using [Parts 2 and 3](2026-12-12-gorenstein-symmetry-simplified-proof.md#part-2-comparison-after-reduction-to-degree-zero).
  The ordinary image is still recognized just by K, since
  x vanishes on those diagrams by (5). Hence the same compact
  tests and unimodularity give the ordinary counterexample,
  also by [the periodic partial diagonal criterion, §5](2026-12-16-172423-a-fully-faithful-lift-through-degree-three-is-a-periodic-partial-diagonal.md#5-applying-the-criterion-at-an-arbitrary-period).

In particular in the actual A we have all the identities

    b r_{x a} − r_{b x} a   ∈ J,                                      (6)

where r denotes the indicated relation symbol.

## 3. New classes at one stage

For finite modules M,N put

    L_M: ⊕_a M_p → M_o,              R_N: N_q → ⊕_b N_t,

the row and column of the indicated arrows. There is a surjection

    Ext³_A(M,N) → Homₖ(ker L_M, coker R_N).                            (7)

Moreover, every element with nonzero image survives in the heart,
and every class coming by F from the preceding stage has zero image.

Use the normalized bar cochain complex over the vertex fields.
Restrict a cochain of degree three to the triples (b,x,a) and
arrange the values as a matrix from ⊕_a M_p to ⊕_b N_t. A boundary
restricts to

    N(b) h(x,a) − h(b,x) M(a)

because of (5). Thus the restriction descends to the stated target.
Arbitrary values on these triples extended by zero on a complementary
path basis give a cocycle: a longer string cannot extend the triple
at p or t, and radical products have zero component in each of
a,x,b. Here one can choose any basis of radical spaces consisting
of the arrow representatives in these corners and a basis of
their remaining subspaces containing the radical squares. At the
two outer corners all the arrows a,b are independent because K
acts by the individual units and there is no intervening vertex.
Every map of kernel to cokernel is obtained by a choice of matrix.

The restriction is precisely evaluation of (3) on (6) followed by
passage to kernel and cokernel, up to a common sign. Indeed compare
the projective presentation resolution with the normalized bar
resolution, using the chosen arrows in degree one. For (5) choose
the two adjacent tensors x|a and b|x in degree two, whose inner
products vanish. For a generator mapping to (6) choose b|x|a
in degree three, whose boundary has exactly those two outer terms.
One may include all these generators and complete by a projective
resolution. Choose common signs according to the boundary convention.
If u|_J extends to Q₂, the values on (6) come from assignments to
the two families of relations and hence have zero image in (7).
Section 1 proves the survival assertion.

All the terms of a Yoneda sequence obtained by F have x acting by
zero, so the sequence is the restriction of one over A/(x). The
quotient map induces restriction on cochains by projecting radical
entries in the bar complex, and kills the indicated triple. This
proves the last assertion about (7).

## 4. Growth and the ordinary diagonal

Take now M=F^m X, N=F^m Y for m≥1 with X,Y nonzero at a common
stage. Write d=dim F^{m−1}X, e=dim F^{m−1}Y. With n vertices there
are n+1 arrows a and n+2 arrows b, by the extra coordinates at o,q,t.
Thus

    dim ker L_M ≥ (n−1)d,               dim coker R_N ≥ n e.

Indeed dim M_p=d, dim M_o≤2d, dim N_t≥e and dim N_q≤2e.
Choose any vector space section of (7). By its two properties
the resulting new subspace injects into the Yoneda group of the
union and meets the image of the preceding stage only in zero.
To see this last statement subtract the older class at the new
stage. The difference still has nonzero image in (7), so cannot
vanish later. The same argument gives a direct sum of these new
subspaces over all stages.

Perron growth gives the lower bound of order λ^{2m} for each
increment. The degree-three term of the finite bar complex gives
the matching upper bound even on the whole contribution at stage
m. Finite diagrams compute Yoneda extensions in the union, so
the countable dimension statement follows. The lower groups are
finite by the lift and the injectivity of ordinary second extensions
into the second maps in a heart. Now [the partial resolution
criterion](2026-12-16-170833-yoneda-finiteness-partial-diagonals-and-the-two-novikov-directions.md) and [the first Novikov degree](2026-12-16-173631-the-first-infinite-yoneda-degree-and-the-first-novikov-homology.md)
give the remaining consequences.

This operation separates the existence of the periodic partial
diagonal from finiteness at the next step of a full resolution.
The same numerical dynamics and the same tests accommodate the
infinite Yoneda groups. The extra dg maps can be essential even
for obtaining finite-dimensional Hom in a bounded triangulated
category with this heart.
