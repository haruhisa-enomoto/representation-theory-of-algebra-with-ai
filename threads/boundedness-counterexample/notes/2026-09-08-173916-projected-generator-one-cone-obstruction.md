# The projected standard generator: a one-cone boundary

Date: 2026-09-08T17:39:16+09:00
Updated: 2026-09-08T18:03:57+09:00
Agent: codex; generator calculation by /root/phantom_presilting, cone lemma and mixed-sum/summand arguments proposed by /root and independently proved or audited by /root/phantom_presilting; independently audited by /root
Status: proved/agent; publication novelty not checked.

Work over C on the blowup of P^2 at ten very general points. Use
Mattoo's phantom, arXiv:2510.26107v1, with F=-19H+6 sum E_i and
D_s=-6H+2 sum E_i-E_s. We strengthen his finite generality assumptions
to very general points so that the extra linear-system vanishings below
hold simultaneously. The same conclusion holds on a suitable nonempty
open locus satisfying those finitely many conditions.

The point-generated proper-subcategory theorem is recorded separately in
[the highest-Hom note](2026-09-08-173026-highest-hom-obstructs-presilting.md).
This note analyzes the standard strong generator outside that subcategory.
Write i:A->D^b(coh X) for the inclusion of the phantom and i^* for its
left adjoint.

## Exact conclusion

Let Q be the sum of the twelve projected generators below. For every
integer p, every X,Y in add(Q), and every morphism f:X->Y[p], no nonzero
direct summand of cone(f) is presilting. Here X and Y are unshifted sums
of the generators; internally different shifts in either object are not
allowed in this statement. The whole phantom is not excluded.

## Convenient representatives of Q's twelve surviving summands

Work on Mattoo's surface and write pi:X->P^2 for the blowdown. His full strong
exceptional collection is O, O(E_1),...,O(E_10), O(H), O(2H); see source
Arxiv-10.29.25-Submission.tex lines 321--338. Projection kills O. Mutating
through O first allows the other twelve representatives to be taken as

    F_i = O_{E_i}(-1), i=1,...,10;
    F_h = pi^* Omega^1_{P^2}(1)[1];
    F_t = M[1],  0->M->O^6->O(2H)->0.

The first identity uses 0->O->O(E_i)->O_{E_i}(-1)->0; the other two use
the evaluation sequences. Their projections Q_j=i^* F_j equal the
corresponding summands of Mattoo's Q.

The F_j are again a strong exceptional collection, ordered with the ten
curves first and then h,t. The degree-zero Hom dimensions between distinct
ones are

    Hom(F_i,F_h)=C^2;
    Hom(F_i,F_t)=C^5;
    Hom(F_h,F_t)=C^3;

with every reverse Hom zero and Hom(F_i,F_j)=0 for distinct exceptional
curves. This follows equally by the equivalence of left/right O-orthogonals
under mutation: these are h^0(H-E_i)=2, h^0(2H-E_i)=5, h^0(H)=3 in the
original collection. Every End(F_j)=C and there are no Hom in nonzero degrees.

## Hom to the bad exceptional collection

Write B_{2F}=O(-2F), B_F=O(-F), B_s=O(-D_s), s=1,...,10, for the twelve
remaining members of Mattoo's defining exceptional collection. In all the
following pairs, Hom is concentrated in degree one. Let

    a_{j,alpha}=dim Hom(F_j,B_alpha[1]);
    b_{alpha,j}=dim Hom(B_alpha,F_j[1]).

Then

                   B_{2F}   B_F      B_s
    a_{i,alpha}      13       7      3-delta_is
    a_{h,alpha}      39      20      7
    a_{t,alpha}      77      39      13

                   F_i                  F_h     F_t
    b_{2F,j}        12                   48     101
    b_{F,j}          6                   23      48
    b_{s,j}          2-delta_si            6      12

For the F_i this is elementary restriction to E_i=P^1. The degrees of
B_alpha|E_i are 12,6,2-delta_si. Grothendieck duality for the Cartier
immersion gives

    Ext_X^q(O_E(-1), B_alpha)=H^{q-1}(E,B_alpha|E),
    Ext_X^q(B_alpha, O_E(-1))=H^q(E,O_E(-1) tensor B_alpha^dual|E).

These supply the first row/column profiles.

For h and t apply Hom to the evaluation sequences. The needed ordinary
line-bundle cohomology is:

    H^*(B_alpha)=0;
    H^*(B_alpha-rH) lies in degree1, r=1,2;
    H^*(rH-B_alpha) lies in degree1, r=1,2;
    H^*(B_alpha^dual) lies in degree2.

The first and last assertions are the defining exceptional collection and
its forward Ext computation (Mattoo source lines113--156 and354--362).
For B_alpha-rH, H^0 vanishes since it injects into H^0(B_alpha), and H^2
vanishes by the negative plane degree of K-B_alpha+rH. For rH-B_alpha,
H^0 vanishes by negative plane degree. Its Serre-dual H^0 has divisor:

    K-rH-2F = (35-r)H-11 sum E_i;
    K-rH-F  = (16-r)H-5 sum E_i;
    K-rH-D_s = (3-r)H-sum_{i!=s} E_i.

The first two systems are empty using Ivan Petrakiev, *Homogeneous Interpolation and Some Continued
Fractions*, arXiv:1211.6380v1, source `palindromes.tex`, Main Theorem
and n=10 value at lines70--78: d/m<2280/721; r=1,2 gives ratios34/11,33/11,15/5,14/5.
The last is a conic or line through nine general points, hence empty.
Thus H^2=0 as claimed. Riemann--Roch determines H^1. Applying the evaluation
sequences now gives exactly the displayed a,b tables. This supplement
therefore uses the explicitly strengthened generality assumption above.
Petrakiev's versioned TeX source was fetched and its exact inequality
checked against the four degree/multiplicity pairs.

## Projected degree-zero algebra and highest Hom matrix

The projection bar spectral sequence has all terms away from the original
Hom(F_j,F_l) in positive total degree: its two endpoint Homs are in degree1
and each internal bad-exceptional Hom in degree2. The longest internal
chain is B_{2F} -> B_F -> B_s. Hence

    Hom(Q_j,Q_l[q])=0 for q<0 or q>3;
    Hom(Q_j,Q_l)=Hom(F_j,F_l).

In particular every Q_j is a brick, but their sum has the nontrivial
directed degree-zero maps listed above. The degree-zero algebra is the
endomorphism algebra of the strong exceptional F-collection. It is not
semisimple, so the top-Hom theorem for a semibrick cannot be applied to
these twelve objects as a family.

The top degree3 term survives all spectral-sequence differentials. Since
dim Hom(B_{2F},B_F[2])=3 and dim Hom(B_F,B_s[2])=2, its dimension matrix is

    dim Hom(Q_j,Q_l[3]) = 6 u_j v_l,

where

    u_i=13, u_h=39, u_t=77;
    v_i=19, v_h=60, v_t=120.

Indeed, u_j=a_{j,2F} and v_l=sum_s b_{s,l}. Thus top Hom is nonzero for
every ordered pair, even though H^0 is not semisimple.

As a check, the subfamily of ten Q_i is a semibrick. Its self profiles are
dimensions1,254,1735,1482 in degrees0,1,2,3; distinct i,j have dimensions
253,1735,1482 in degrees1,2,3. Their Euler characteristics are zero.
This check is theoretical, not a durable computation.

## Positive-degree one-cones: an elementary general lemma

Let X,Y be objects of a triangulated category, let D>0, and assume

    Hom(X,X[q])=Hom(Y,Y[q])=Hom(X,Y[q])=0 for q>D,
    Hom(Y,X[D]) != 0.

For every p>=1 and every morphism f:X->Y[p], let C=cone(f) and put
N=D+p-1. Then the natural map

    Hom(C,C[N]) -> Hom(Y,X[D])

obtained by restriction and projection through the cone triangle is
surjective. In particular C has a positive self-Hom in degree N and is
nonzero. Neither X!=Y nor a brick hypothesis is required.

Proof: put A=Y[p] and B=X[1], so the cone triangle is

    A -> C -> B -> A[1].

The restriction map Hom(C,B[N])->Hom(A,B[N]) is surjective, since the next
term in the long exact sequence is

    Hom(B[-1],B[N]) = Hom(X,X[N+1]) = Hom(X,X[D+p]) = 0.

Also Hom(C,A[N+1])=0: applying Hom(-,A[N+1]) to the same triangle reduces
this to its two outer groups

    Hom(A,A[N+1]) = Hom(Y,Y[D+p]) = 0,
    Hom(B,A[N+1]) = Hom(X,Y[N+p])
                  = Hom(X,Y[D+2p-1]) = 0.

It follows that Hom(C,C[N])->Hom(C,B[N]) is surjective. Composing the two
surjections gives the required surjection onto

    Hom(A,B[N]) = Hom(Y[p],X[1+N]) = Hom(Y,X[D]).

This also handles arbitrary multiplicities: take X=Q_i^a, Y=Q_j^b with
a,b>0. In the projected-generator setting D=3, so the cone has self-Hom
in degree p+2 of dimension at least

    a*b*dim Hom(Q_j,Q_i[3]) = 6*a*b*u_j*v_i.

If p>=2, the displayed surjection is in fact an isomorphism: its possible
kernels vanish because N>D. If all ordered pairwise Hom groups of X,Y
vanish above D, there is no self-Hom of C above N, by the two triangle
filtrations. Hence N is its exact highest self-Hom degree in this case.

## Structural closure of all mixed degree-zero cones

Let f:X->Y be any degree-zero map with X,Y in add(F_1,...,F_10,F_h,F_t).
First cancel every invertible same-vertex block of f. This is ordinary
Gaussian cancellation in the additive category: an invertible block can
be turned by automorphisms of X,Y into an identity block with zero other
entries in its row and column, and its two-term complex is contractible.
The procedure terminates after finitely many cancellations. Because
End(F_j)=C, the remaining diagonal blocks are zero. Every remaining entry
is a radical morphism, so its only possible directions are

    F_i -> F_h,   F_i -> F_t,   F_h -> F_t.

All source F_t summands therefore have zero outgoing differential and
split off as stalks F_t[1]. All target F_i summands have zero incoming
differential and split off as stalks F_i. The remaining map has the form

    source = (direct-sum_i F_i^{a_i}) direct-sum F_h^a,
    target = F_h^b direct-sum F_t^c,

    f = [ A  0 ]
        [ C  B ].

The three-dimensional Hom(F_h,F_t) has a basis beta_1,beta_2,beta_3, so
write B=sum_{l=1}^3 beta_l tensor B_l, where B_l:C^a->C^c are ordinary
linear maps. Set K=intersection_l ker(B_l). Choose a vector-space
complement C^a=K direct-sum K'. The F_h tensor K summand has zero
differential to the whole target (the middle diagonal block is already
zero), so it splits off as a stalk F_h[1]. After this splitting, the
residual B has trivial common kernel.

Let C_0 be the residual two-term cone. Since the F_j form a strong
exceptional collection, its negative self-Hom is computed by the ordinary
two-term chain complex. A map of degree minus one consists only of a map
from the target back to the source. The displayed Hom directions imply
that its only possibly nonzero block is a scalar matrix

    H:F_h^b -> F_h^a.

The chain-map equations are fH=0 and Hf=0. Depending on conventions a minus
sign appears in one equation, without changing either zero condition.
In particular fH=0 gives B_l H=0 for every l. Hence the image of H is
contained in the common kernel of the B_l, which is zero. Thus H=0.
There are no possible degree-minus-two maps for a two-term complex, and
there are no negative Hom spaces between the individual F_j. Therefore

    Hom(C_0,C_0[n])=0 for all n<0.

The long exact sequences of its defining triangle give
RHom(C_0,B_alpha) is supported in degrees1,2 and
RHom(B_alpha,C_0) in degrees0,1. In the projection spectral sequence all
bar terms consequently have nonnegative total degree: with l+1 bad
exceptional objects, the minimum is 1+2l+0-(l+1)=l>=0. The original
self-Hom column is also nonnegative. It follows that

    Hom(i^*C_0,i^*C_0[n])=0 for all n<0.

Every nonzero indecomposable summand Z of i^*C_0 is therefore coconnective.
It lies in the phantom, so chi(Z,Z)=0. Its nonzero identity and absence of
negative self-Hom force some positive self-Hom. Thus Z is not presilting.
The previously split stalks project to shifts of the Q_j; each is a
coconnective brick with positive self-Hom. Krull--Schmidt uniqueness now
shows that EVERY nonzero indecomposable summand of i^*cone(f) is
coconnective and has positive self-Hom.

Consequently no nonzero presilting object occurs even as a direct summand
of the projection of an arbitrary two-term complex in add(F_j). Equivalently,
no nonzero presilting object occurs as a direct summand of the cone of a
degree-zero map between arbitrary mixed sums of the standard Q_j.

The whole cone can have negative cross-Hom between its split-off stalks
and residual part; that is not asserted to vanish. The statement is about
the residual part and each indecomposable direct summand, which is enough
to exclude presilting.

## Direct summands of positive-degree cones

Let X,Y be arbitrary unshifted mixed sums of
the Q_j, let p>=1, and let C be the cone of any map X->Y[p]. Every nonzero
indecomposable direct summand of C fails to be presilting.

For p=1, the shifted cone belongs to a triangle

    Y -> C[-1] -> X -> Y[1].

The extension closure of add(Q) has pairwise negative Hom vanishing:
this follows by induction from the long exact Hom sequences in each
variable, since add(Q) itself has that vanishing. Hence C[-1], C, and all
their summands are coconnective. Each nonzero summand has Euler
characteristic zero and a nonzero identity, forcing positive self-Hom.

For p>=2, put A=Y[p], B=X[1], and write the cone triangle as

    A --i--> C --pi--> B --delta--> A[1].

Coconnectivity of add(Q) gives

    Hom(A,B)=Hom(Y,X[1-p])=0,
    Hom(A[1],B)=Hom(Y,X[-p])=0.

The two long exact sequences consequently give isomorphisms

    End(B) -> Hom(C,B),  a |-> a*pi,
    End(A) -> Hom(A,C),  b |-> i*b.

Thus every endomorphism e of C induces unique endomorphisms a of B and
b of A, characterized by pi*e=a*pi and e*i=i*b. Uniqueness makes these
assignments ring homomorphisms. The first-square relation extends to a
morphism of triangles by TR3; uniqueness of a then ensures
delta*a=b[1]*delta. An idempotent e therefore gives an idempotent
endomorphism (b,e,a) of the whole triangle.

Splitting this idempotent triangle in our idempotent-complete category
gives a distinguished summand triangle

    Y_b[p] -> C_e -> X_a[1] -> Y_b[p+1],

where X_a,Y_b are direct summands of X,Y and hence still belong to add(Q).
If both are nonzero, the positive-degree cone lemma gives positive self-Hom
of C_e in degree p+2. If exactly one is nonzero, C_e is a shift of a
nonzero add(Q) object, which already has positive self-Hom. If both vanish,
C_e=0. This excludes every nonzero summand.

An elementary justification of the idempotent-triangle splitting here is
available without a general splitting theorem. Split a,b on the endpoints;
their compatibility makes the original map X->Y[p] block diagonal.
The direct sum of its two cones is isomorphic to C by a triangle isomorphism
that is the identity on the endpoints. Its canonical projection gives an
idempotent e_0 of C inducing the same a,b. The ideal I of endomorphisms
h of C with pi*h=0 and h*i=0 satisfies I^2=0: write h=i*s using pi*h=0;
then i*s*i=0 implies s*i=0 by the injectivity of End(A)->Hom(A,C).
Hence products of two such h vanish. The idempotents e,e_0 differ by I.
The element u=e*e_0+(1-e)*(1-e_0) is congruent to1 modulo I, so is invertible,
and satisfies e*u=u*e_0. Their images are therefore isomorphic. The image
of e_0 is the appropriate ordinary cone of one diagonal block, proving
the asserted summand-triangle description in this case.

## Final exact scope

For every integer p, every map X->Y[p] with X,Y arbitrary unshifted mixed
sums of the standard Q_j has no nonzero presilting direct summand in its
cone. Degree zero is covered by the three-level structural argument;
degree one by extension-closure coconnectivity; p>=2 by the summand-triangle
argument; negative p maps are zero and their cones are split stalk sums.

The term "unshifted" is essential: X and Y may use arbitrary multiplicities
and generator types but have no internally different shifts. Only the one
common shift p on Y is allowed. No claim is made about arbitrary cones
whose source or target already contains internally different shifts, or
about further iterated cones. The full phantom remains open.

## Canonical implications

No increase of multiplicities, change of generator types, choice of one
common shift, or extraction of direct summands can produce a presilting
object from these cones. A further attack must allow internally mixed
shifts or further cones, or change the construction altogether.
This remains a restriction on possible phantom objects, not a proof of
Boundedness or of presilting absence in the full phantom.

The lead independently checked the exceptional mutation representatives,
the endpoint cohomology tables by restriction and Riemann--Roch, the primary
empty-linear-system bound, the projection degree bounds, the two positive-
degree surjections, the middle-vertex kernel splitting, and the induced
idempotents on the cone triangle. No computation is a proof dependency.
