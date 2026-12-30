# Negative deformation degrees and existence of a fixed filtration profile

Date: 2026-10-24T07:50:58+09:00
Agent: /root/geometric_orientation (construction); /root (integration)
Status: proved/agent; not independently audited or owner-checked.
Fields: the formal and explicit algebra arguments work over every field.
Irreducible-component statements are geometric, over an algebraically
closed field, or after extension to an algebraic closure.

There is a generic existence mechanism beyond open-orbit rigidity. If the
negative-degree radical-valued second deformation cohomology of a graded
algebra vanishes, every irreducible law component through that algebra
admits its graded Cartan profile as a positive multiplicative filtration.
This is enough for determinant-unit filtrations when the original graded
Cartan determinant is one.

The cohomological hypothesis holds for any finite-dimensional quadratic
path-graded algebra with no arrow parallel to a quadratic relation. In
particular it holds for quadratic algebras on bipartite quivers. A concrete
twenty-one-dimensional example below is strongly connected, has global
dimension four, is not quasi-hereditary, and admits a nontrivial
nonhomogeneous deformation. Thus this application is not confined to
rigid or quasi-hereditary sources, or to the previously recorded central
coupling family.

The formal argument is the standard weight-removal method, proved here
in the precise radical-preserving form needed for the law space. No
novelty claim is made for that method. Its hypotheses are a restriction;
finite global dimension alone is not shown to imply them.

## 1. The relevant deformation complex

Fix E=k^n and a finite E-bimodule V. Let B=E direct_sum V be a finite-
dimensional positively graded algebra, with B_0=E and V=rad B. Write

    V=direct_sum_(r>=1) B_r.

Use the normalized E-relative cochain spaces

    C^p=Hom_(E-E)(V tensor_E ... tensor_E V, V),              (1)

with p inputs and the Hochschild differential for the multiplication
mu_0 of B. The coefficient module is V, not all of B. These are exactly
the cochains for associative products on the fixed radical E-bimodule
with fixed semisimple quotient and no constant terms.

For clarity, in the two degrees used below,

    (delta h)(x,y)=x h(y)-h(xy)+h(x)y,

    (delta nu)(x,y,z)=x nu(y,z)-nu(xy,z)
                       +nu(x,yz)-nu(x,y)z.                  (2)

A cochain has internal degree s if it maps inputs of total degree r to
degree r+s. The differential preserves internal degree. Our hypothesis is

    H^2(C^bullet)_s=0 for every s<0.                         (3)

One may identify (1) with the normalized relative complex computing
HH^*(B,V), since E is split semisimple. That identification is not needed
in the proof: condition (3) simply says that every negative-degree
2-cocycle in (1) is a coboundary of a radical-valued 1-cochain.

## 2. Formal removal of negative multiplication terms

Let (R,m) be a complete local k-algebra with residue field k. Suppose
mu is an associative E_R-bilinear multiplication on V_R=V tensor_k R
reducing to mu_0 modulo m. This includes the completed universal law at
the point B in any fixed-radical algebra-law variety.

Under (3), there is an E_R-linear automorphism g of V_R, congruent to
the identity modulo m, such that the transported multiplication g.mu
has no negative internal-degree components. Equivalently, all products
satisfy

    (g.mu)(B_i tensor B_j)
       is contained in direct_sum_(r>=i+j) B_r tensor R.     (4)

Here is the induction, including the compatibility with earlier orders.
Assume negative components have been removed modulo m^q. Modulo
m^(q+1), the remaining negative part is an element of

    C^2_(<0) tensor_k (m^q/m^(q+1)).

The associativity equation at this order says that its differential is
the negative component of a sum of compositions of the earlier
multiplication corrections. Those earlier corrections have nonnegative
internal degrees, so that negative component is zero. Equivalently one
can split off the nonnegative part of the multiplication: its associator
has only nonnegative degrees, while products involving a negative term
and another element of m vanish at this order. Thus the displayed
negative part is a cocycle for delta of mu_0.

Condition (3), tensoring over the field k, gives a cochain

    h_q in C^1_(<0) tensor_k (m^q/m^(q+1))

whose coboundary is that negative part. Choose a lift to m^q and use
g_q=id+h_q. Transporting multiplication changes its order-q term by
-delta h_q. Hence it removes the negative part modulo m^(q+1) and
does not change any earlier order. The sign follows directly from

    (g_q.mu)(x,y)=g_q mu(g_q^(-1)x,g_q^(-1)y).

Start at q=1. The infinite product of these changes converges m-adically,
because g_q is the identity modulo m^q. Its inverse converges as well.
Completeness and separatedness give the automorphism g and (4).
No division by q, integration of derivations, or characteristic-zero
assumption occurs.

It follows that the original formal algebra admits a filtration by free
direct summands whose ranks in every Peirce block are exactly those of
the grading of B. Transport the fixed filtration

    F^p V_R=direct_sum_(r>=p) B_r tensor R

back along g. Equation (4) is its multiplicativity. In particular its
graded Cartan matrix, as a matrix of graded ranks, is exactly C_B(t),
even though the resulting graded multiplication need not be mu_0.

## 3. From formal filtrations to the entire law component

Let X be the reduced affine variety of associative nilpotent radical
products on the fixed E-bimodule V. One may use a fixed nilpotence bound
at least dim(E direct_sum V). Let x_B be its point corresponding to B.
The following argument proves more than a claim just about formal arcs.

Record the finite dimensions of every step of B's grading filtration,
separately in the Peirce blocks. Let Flag_B be the corresponding product
of partial flag varieties. Form the closed incidence space

    I_B subset X times Flag_B

defined by

    mu(F^p,F^q) subset F^(p+q) for all p,q.                  (5)

Only finitely many p,q matter. These inclusions are closed rank conditions
on universal subbundles. Projection pi:I_B->X is proper, so its image
Z_B is closed. By its definition, every geometric point of Z_B admits
a positive multiplicative filtration with precisely the graded Cartan
matrix C_B(t). This step uses only this one profile, not the full union
of weight profiles in the root agent's closedness theorem.

Put R=O_(X,x_B), with maximal ideal m, and let Rhat be its completion.
The universal multiplication over Rhat satisfies the hypotheses of
Section 2. The resulting filtration by free direct summands is an
Rhat-point of Flag_B satisfying (5). Thus the natural morphism

    Spec Rhat -> X

factors through I_B after adjoining this flag. In particular every point
of Spec Rhat maps into the closed set Z_B.

For a Noetherian local ring, completion is faithfully flat; consequently
Spec Rhat->Spec R is surjective. It follows that every point of Spec R
lies in Z_B. Since X is reduced, its local ring R is reduced. The ideal
of Z_B therefore vanishes in R: it lies in every prime ideal of R, whose
intersection is zero. This ideal is finitely generated on an affine
neighbourhood of x_B, so after shrinking that neighbourhood all its
generators vanish. We have proved

    Z_B contains an open neighbourhood of x_B in X.          (6)

Every irreducible component of X through x_B meets this neighbourhood
in a nonempty open subset, hence densely. Because Z_B is closed,

    every irreducible component of X through x_B
    is contained in Z_B.                                   (7)

In particular, if det C_B(t)=1, every algebra on any such component
admits a determinant-unit positive radical filtration. No claim that
every fibre has finite global dimension is needed for this conclusion.

The reducedness assumption avoids any inference from set-theoretic
vanishing to vanishing in a ring with nilpotents. It is harmless for the
geometric existence question. One may equally work with the reduction
of a prescribed finite-type law family through B. The completion need
not itself be assumed reduced; faithful flatness is used only to transfer
the set-theoretic inclusion back to the reduced local ring R.

## 4. A concrete sufficient condition for (3)

Suppose B=kQ/(R_2) is a finite-dimensional quadratic algebra with its
path-length grading. Here R_2 is an E-bimodule of quadratic relations
generating the defining ideal. Assume

    e_i R_2 e_j != 0 implies e_i B_1 e_j=0.                  (8)

In words, no arrow has the same ordered endpoints as a quadratic
relation. A bipartition of the vertices for which every arrow crosses
the partition is a sufficient condition, since a two-step path has its
endpoints in the same part.

Let nu be a homogeneous negative-degree 2-cocycle in (1), of degree -r,
where r>=1. Give B tensor k[epsilon]/(epsilon^2) the multiplication
mu_0+epsilon nu. It is associative by the cocycle equation and retains
the fixed E-actions and radical-valued product.

Evaluate a quadratic relation in the unchanged arrow vectors. Its
epsilon coefficient lies in the same Peirce block, in V-degree 2-r.
For r>=2 this is zero because V has only positive degrees. For r=1 it
is zero by (8). Hence all generating quadratic relations remain zero.
The arrow assignment therefore extends to an algebra homomorphism

    theta:B tensor k[epsilon]/(epsilon^2) -> B_nu.

It reduces to the identity, so it is an invertible linear map and an
algebra isomorphism. Write theta=id+epsilon h. Evaluating paths shows
that h has internal degree -r and maps V into V; each epsilon correction
replaces one product by nu and lowers degree by exactly r. The algebra
homomorphism equation gives

    nu=-delta h.

Thus every such cocycle is a coboundary and (3) holds.

Combining Sections 3--4 yields the usable theorem:

    If B is a finite-dimensional quadratic path-graded algebra
    satisfying (8) and det C_B(t)=1, every irreducible radical-law
    component through B admits the graded Cartan profile C_B(t).

In particular this applies whenever B also has finite global dimension,
using the usual graded projective-resolution identity. It does not assume
that all deformations are isomorphic to B, or that B is quasi-hereditary.

## 5. A nonrigid, non-quasi-hereditary, strongly connected example

Use right modules and traversal-order paths. On vertices 0,1,2,3,4 take

    a,b:0->1,       v:1->0,
    c:0->2,        d:2->3,        e:3->4,        f:4->0.

Let B be the quadratic monomial algebra with relations

    av=0, vb=0, vc=0, fa=0, fb=0, fc=0.                     (9)

The quiver is strongly connected and bipartite, with parts {0,3} and
{1,2,4}. Its normal paths, grouped by length, are

    length 0: the five idempotents;
    length 1: a,b,v,c,d,e,f;
    length 2: bv,va,cd,de,ef;
    length 3: bva,cde,def;
    length 4: cdef.

There are no longer normal paths, so dim B=21.

For a quadratic monomial algebra the cover of an arrow ideal alpha B
is P_(target alpha)->alpha B, with kernel the direct sum of beta B over
arrows beta for which alpha beta is a defining zero relation. This follows
directly from the normal path basis: the paths in the kernel have a
unique first arrow beta, and there are no linear relations between their
normal continuations.

For (9), the only arrows in this dependency graph are

    a->v,       v->b,c,       f->a,b,c.

It is acyclic. The arrow ideals bB,cB,dB,eB are projective, vB has
projective dimension one, aB dimension two, and fB dimension three.
The radical of each vertex projective is the direct sum of its outgoing
arrow ideals. Consequently

    (pd S_0,pd S_1,pd S_2,pd S_3,pd S_4)=(3,2,1,1,4),
    gldim B=4.                                               (10)

All these covers are minimal, so the last nonzero terms establish the
equalities, not just upper bounds.

For reference the graded Cartan matrix is

    [1+t^2+t^4  2t+t^3   t   t^2  t^3]
    [t          1+t^2    0   0    0  ]
    [t^3        0        1   t    t^2]
    [t^2        0        0   1    t  ]
    [t          0        0   0    1  ].                      (11)

Eliminating the last three rows subtracts t^4 from the first diagonal
entry and leaves the two-by-two Happel matrix. Hence the determinant in
(11) is one, independently confirming the unit profile.

## 6. An actual nonhomogeneous deformation in this component

For a scalar lambda define A_lambda by replacing av=0 in (9) with

    av=lambda cdef,                                         (12)

and retaining the other five zero relations. These are not merely
different coordinates in the same algebra.

Rewrite av to lambda cdef and rewrite the other five forbidden pairs to
zero. A nonzero replacement removes the letters a and v and introduces
none of them, so reduction terminates. The only overlap ambiguities
involving the nonzero replacement are

    avb,       avc,       fav.

The two reductions in each case are zero: the alternatives containing
cdef end in fb or fc, or start in fc. Overlaps between zero rules also
give zero. There are no inclusion ambiguities. Thus the normal paths are
exactly the twenty-one paths listed above, over every field and over the
polynomial parameter ring k[lambda]. The family is finite free with the
fixed Cartan matrix.

Assign each normal path its original length. Replacement (12) raises
weight from two to four; the other reductions are zero. These weights
give a finite positive multiplicative filtration with

    gr A_lambda ~= B for every lambda.                      (13)

In particular every A_lambda has finite global dimension at most four,
by the usual lifting of finite graded simple resolutions, and has the
unit filtration (11).

To distinguish lambda=0 from lambda!=0, use the multiplication map

    (e_0 J e_1) tensor (e_1 J e_0) -> e_0 J e_0.              (14)

The first block has basis a,b,bva and the second has basis v. Their
products are respectively lambda cdef,bv,0. The rank of (14) is one at
zero and two at every nonzero parameter. The Gabriel quiver is unchanged:
the normal paths of length at least two span J^2, while the seven arrows
remain a basis modulo J^2. Vertex 0 is its unique vertex of outdegree
three, and vertex 1 is the unique other vertex of indegree two. Every
algebra isomorphism therefore preserves these two vertices up to conjugacy
of idempotent lifts. The rank of (14) is invariant under such an
isomorphism. Hence A_0 and A_lambda are not isomorphic for lambda!=0.
The point B is therefore nonrigid.

No A_lambda is quasi-hereditary. In any quotient obtained by deleting
vertices among 2,3,4, while retaining 0 and 1, the elements bv and va
survive as nonzero radical elements in the two respective diagonal
corners. Deleting other vertices cannot remove them: their paths involve
only 0 and 1, and the normal basis and relation (12) give no expression
for either in the ideal generated by an external vertex. Thus neither
0 nor 1 can be the first of these two vertices removed in a primitive
heredity chain, since that step requires its corner to be k. This makes
such a chain impossible. Primitive idempotents can be replaced by
conjugate lifts without changing the argument.

The family has five simples, so it is not the previously recorded
two-outer-vertex central coupling A_T(C), which has an even number of
simples. It is also strongly connected, rather than a triangular gluing
of a non-quasi-hereditary source to an acyclic component.

By Sections 3--4, the conclusion is stronger than (13) for this displayed
one-parameter family: EVERY irreducible component of the twenty-one-
dimensional fixed-Cartan radical-law variety through B lies in the locus
admitting the exact graded Cartan matrix (11).

## 7. Scope and the next obstruction

The new generic mechanism is the combination of negative-degree
2-cocycle removal with the proper incidence space for one fixed Peirce
flag profile. A finite-dimensional quadratic source with condition (8)
cannot provide a deformation out of the determinant-unit locus when
its own graded determinant is one. This includes nonrigid and non-
quasi-hereditary examples with actual nonhomogeneous deformations.

A proposed counterexample via deformation must therefore escape this
hypothesis: for example by starting with higher-degree defining
relations, or with arrows parallel to quadratic relations and a
nonzero negative radical-valued deformation class. The existence of
such a negative class alone would still not prove that the deformed
algebra has no successful filtration; it only removes the normalization
argument used here.

Nothing above shows that arbitrary finite-global-dimension algebras lie
on components containing a quadratic point satisfying (8), or that
their negative-degree deformation groups vanish for some grading.
This is a generic sufficient theorem, not a universal reduction or a
CDC proof under any field assumption.

The construction uses the root agent's incidence-space strategy but proves
the formal-to-component passage explicitly for a single fixed profile.
It does not require an independent audit of the full U-closedness theorem.
The source graded-resolution implication in (13) is an existing canonical
tool (Claim 81); no independent audit of that result is performed.

No new literature source or computation is used. The proof is due to
/root/geometric_orientation and has not been independently audited.

## Canonical implications

Claim 102 supplies a componentwise sufficient condition for determinant-unit
filtration existence beyond open-orbit rigidity. The relevant obstruction
group uses radical-valued cochains, not unrestricted HH^2(B,B). The formal
argument works over any field, while the componentwise existence statement
is geometric. No universal supply of suitable graded points on components
meeting finite global dimension is established.
