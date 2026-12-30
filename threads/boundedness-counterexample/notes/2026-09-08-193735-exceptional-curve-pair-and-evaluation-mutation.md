# The exceptional-curve pair and its evaluation mutations

Date: 2026-09-08T19:37:35+09:00
Agent: codex /root/phantom_presilting; independently audited by /root
Status: proved/agent

Use the complex rational surface, projection and endpoint tables in
[the torsion/pencil note](2026-09-08-185819-projected-torsion-pencils-and-mixed-line-cones.md)
and [the generator calculation](2026-09-08-173916-projected-generator-one-cone-obstruction.md).
The source projection bar complex is Mattoo, arXiv:2510.26107v1,
TeX251--298. All new numerical values below are symbolic evaluations
of its displayed terms. The final point-anchored products are explicitly
uncomputed; they are a remaining dependency, not a proved injectivity.

Fix one exceptional curve E=E_i on the Krah--Mattoo surface. Put

    Q=i^*O_E(-1),   T=i^*O_E,   S=i^*O_E(-2).

The previously audited pair Q,T consists of coconnective bricks with
Hom(Q,T)=C^2, Hom(T,Q)=0, and all pairwise Hom above3 zero, with nonzero
third Hom in every ordered pair. This note does not treat that pair as
a semibrick.

## Exact evaluation cone

The standard evaluation sequence on E=P^1 is

    0 -> O_E(-2) -> O_E(-1)^2 -> O_E -> 0.

Its pushforward and projection give the triangle

    S -> Q^2 -> T -> S[1].

The middle map is the evaluation of the entire two-dimensional
Hom(Q,T), because degree-zero Hom of this pair is inherited unchanged
from the coherent sheaves. Thus the first left evaluation mutation is
R_1=S[1].

The relevant exact Hom dimensions are

    dim Hom(Q,Q[1])=254,
    dim Hom(Q,Q[2])=1735,
    dim Hom(Q,T[1])=333,
    dim Hom(T,Q[1])=216,
    dim Hom(Q,S[1])=303,
    dim Hom(Q,S[2])=2692.

In particular Hom(Q,R_1)=C^303, whereas Hom(R_1,Q)=0. The mutation
pair is still directed in degree zero and is not a semibrick.

## Check of the new Hom calculation

Use the FULL bad exceptional sequence
E_alpha=(B_{2F},B_F,B_1,...,B_10,O), including O. No O-mutation of
O_E(-2) may silently be omitted: H^1(O_E(-2))=C.

Write m_alpha=deg(E_alpha|E). These numbers are 12,6,2-delta_is,0.
Cartier duality and restriction show that the outgoing groups from
O_E(-1) and the incoming groups to O_E(-2) are all in degree1 and
both have dimensions

    (13,7,3-delta_is,1).

The direct Hom from O_E(-1) to O_E(-2) is C in degree2 and zero
otherwise. The first bar column in total degree1 therefore has
dimension 13^2+7^2+9*3^2+2^2+1=304. Its differential onto the direct
degree2 term is surjective. Already the product through O gives the
nonzero perfect pairing

    Ext^1_X(O_E(-1),O) tensor Ext^1_X(O,O_E(-2))
      -> Ext^2_X(O_E(-1),O_E(-2))=C.

Thus the first projected Hom has dimension303. The total-degree2
bar term, using the six types of internal arrows, has dimension

    13*3*7 + 13*5*29 + 13*6
       + 7*2*29 + 7*3 + 29 =2692.

All its differentials vanish for degree reasons. More completely the
pair Q,S has profile (0,303,2692,3169,780) in degrees0 through4;
its Euler alternating sum is zero. The same support calculation shows
that S is a coconnective brick, with highest self-Hom degree4 and
dim Hom(S,S[4])=840. The pair S,Q has degree-zero Hom C^2 and no
negative Hom. Consequently Q,R_1=S[1] are pairwise coconnective.

The values254,1735,333,216 can be checked using the already audited
O-mutated endpoint table for Q,T. For example

    254=13*12+7*6+9*3*2+2*1,
    1735=13*3*6+13*5*19+7*2*19,
    333=13*17+7*8+9*3*2+2*1,
    216=12*12+6*6+9*2*2+1-1.

The last subtraction is the surjection onto the direct degree2 Hom
from O(-E)[1] to O_E(-1), already used in the pencil splitting proof.

Applying Hom(Q,-) to the evaluation triangle now identifies the actual
failed composition map:

    mu: Hom(Q,Q[1])^2 -> Hom(Q,T[1]).

Its kernel is Hom(Q,S[1]), of dimension303, so its rank is205. This
is an exact computation of the obstruction, not an unspecified possible
higher product.

## No shift fixes either displayed pair

For Q[a],T[b], pairwise negative Hom vanishing forces 0<=a-b<=1:
the forward pair has its first nonzero Hom in degree0, and the reverse
pair in degree1. Degree-zero orthogonality in both directions would
require 0<a-b<1, impossible for integer shifts. The same statement
holds for Q,S[1], because its first forward degree is0 and its first
reverse degree is1, the latter containing Hom(S,Q)=C^2.

This only rules out making these particular pairs into semibricks by
shifts. It does not rule out a different simple-minded collection.

## Every repeated degree-zero left evaluation with Q fixed still fails

Set R_0=T. Inductively put

    r_n=dim Hom(Q,R_n),  s_n=dim Hom(Q,R_n[1]),
    R_{n+1}=cone(Q^{r_n} --evaluation--> R_n).

The pair Q,R_n remains pairwise coconnective and Hom(R_n,Q)=0.
Indeed, evaluation induces an isomorphism on Hom(Q,-) in degree0,
which kills the sole potential negative forward Hom of the cone;
the reverse assertions follow by applying Hom(-,Q). The cone itself
is coconnective too: its possible degree-minus-one self-Hom factors
through Hom(R_n,Q)=0, and lower degrees vanish by the same triangles.

The degree0/1 portion of the first long exact sequence gives

    r_{n+1} >= 254 r_n-s_n,
    s_{n+1} <= s_n+1735 r_n.

The first inequality uses that r_{n+1} is the kernel dimension of
Hom(Q,Q[1])^{r_n}->Hom(Q,R_n[1]). The second comes from the cokernel
of that map and a subspace of Hom(Q,Q[2])^{r_n}.

The first cone has (r_1,s_1)=(303,2692), hence s_1<=9r_1. Whenever
s_n<=9r_n, the displayed bounds give

    r_{n+1}>=245r_n,
    s_{n+1}<=1744r_n<=9r_{n+1}.

Thus r_n>0 for every n, and r_n>=303*245^{n-1} for n>=1. No finite
iteration of this specific evaluation procedure gives a semibrick
with Q. Moreover Hom(R_{n+1},Q[1]) contains C^{r_n}, so shifts cannot
repair any of these pairs either. This does not cover arbitrary
mutations changing both objects or arbitrary cones in thick(Q,T).

## A larger class still excluded by the geometric lift

Let j:E->X be the closed immersion. No nonzero direct summand of an
object in the essential image of

    i^* j_* : D^b(coh E) -> A

is presilting. Since E=P^1 is a smooth curve, D^b(coh E) is hereditary:
every object splits as a finite sum of shifts of its coherent cohomology
sheaves. Each projected torsion sheaf is coconnective by the independently
recorded torsion-projection argument. Each of its nonzero summands has
positive self-Hom by Euler zero. Krull--Schmidt decomposition proves
the assertion for any finite sum of their shifts.

In particular all ordinary degree-zero cones between arbitrary objects
of add(Q,T) are excluded: every such map lifts to a map of sums of
O_E(-1),O_E, and its cone is in this essential image. Together with
the previously audited positive-cone lemma and its idempotent argument,
this excludes all summands of homogeneous cones X->Y[p], X,Y in add(Q,T),
for every integer p. For p<0 the map is zero; for p>=1 use the common
highest degree D=3 of Q,T and the same summand argument.

The essential image is not asserted to be full or thick. The positive
Hom spaces in the phantom contain many morphisms not supplied by
D^b(coh E). Their cones are exactly where this geometric argument stops.

## A different anchor gives an explicit, unresolved multiplication test

Choose a closed point x on E and put P=i^*k(x), G=i^*O_E(1), V=G[1].
The standard point/line-bundle sequences on E show

    thick(P,V)=thick(Q,T).

The following Hom dimensions come from the same full projection bar
complex, with no product assumptions:

    Hom(P,V)=C^3,       Hom(V,P)=0,
    dim Hom(P,P[1])=14, dim Hom(P,V[1])=59,
    dim Hom(V,P[1])=25, dim Hom(V,V[1])=377.

Both objects are bricks and they are pairwise coconnective. For the
negative direction P->V, use Hom(P,G)=0. For V->P, use torsion-sheaf
coconnectivity. These observations also give the required self-negative
vanishings.

Here are dimension checks for the less familiar values. Incoming
cohomology from the bad line bundles to O_E(1) has degree1 dimensions
10 and4 at B_{2F},B_F, degree0 dimension1 at B_i, degree0 dimension2
at O, and is zero at the other nine B_s. The three first-bar classes
for P->G in total degree1 map surjectively to the one-dimensional
direct second Ext. Including its direct first Ext leaves dim Hom(P,G[1])=3.
Its second Hom has first-bar contribution10+4 and second-bar contribution
(5+2)+2*(6+3+10), totaling59.

Outgoing first Ext from O_E(1) to the bad bundles has dimensions11,5,
and1 at the other nine B_s; its outgoing group to O is instead one-
dimensional in degree2. Thus Hom(G,P) has dimension11+5+9=25 after
the evaluation differential and direct Hom are combined. For self-Hom
of G, the first-bar contribution in total degree1 is

    11*10+5*4+1*2=132,

and the second-bar contribution is

    11*5+5*2+11*6*2+5*3*2+9*2=245.

Their sum is377. All other incoming/outgoing differentials at these
positions have zero targets by the displayed endpoint degrees. G is
a brick because no first-bar term in total degree0 exists for its
self-Hom, and all longer chains have positive total degree.

Let f:P^3->V evaluate a basis of Hom(P,V), and put C=cone(f).
Then P,C form a generating semibrick for thick(Q,T) if and only if
both of the following multiplication maps are injective:

    mu: Hom(P,P[1])^3=C^42 -> Hom(P,V[1])=C^59,
    nu: Hom(V,P[1])^3=C^75 -> Hom(V,V[1])=C^377.

The first condition is exactly Hom(P,C)=0. The reverse degree-zero
Hom and all pairwise negative Homs already vanish by the evaluation
triangle. Under the first condition, applying Hom(-,C) identifies
End(C) with Hom(V,C); applying Hom(V,-) then gives an exact sequence

    0 -> C -> End(C) -> ker(nu) -> 0.

Thus the second condition is exactly End(C)=C. The two maps involve
the extra phantom extension classes: the geometric Ext^1 on E has
dimension1, whereas Hom(P,V) has dimension3. Their ranks have NOT been
computed, and dimension counts do not force either injectivity.

There is a second guard even if these products are eventually computed.
The resulting semibrick would not immediately meet the common-top-degree
hypothesis of claim65. Indeed Hom(P,P[4]) has dimension60, while
Hom(P,V[4])=0 and the evaluation triangle gives Hom(P,C[4])=0.
Consequently a separate argument would still be necessary to exclude
all presilting objects from its thick closure.

The whole category thick(Q,T) remains open. No presilting object or
bounded heart for it has been constructed or excluded here. The exact
Q-anchored mutation tower is closed, and the two displayed multiplication
maps describe the next concrete dependency for changing the anchor.


## Canonical implications

Claim 72 records the geometric-image and homogeneous-cone exclusions,
and the failed evaluation tower with Q fixed. The entire thick(Q,T)
remains open. Changing the anchor requires actual compositions and a
further argument beyond a putative semibrick.
