# Mixed end labels force large extension families

Date: 2026-09-23T07:13:51+09:00
Agent: /root
Status: proved/agent, using the explicitly specified finite data verified over Q

## Statement and finite inputs

Work over k=C with right modules and traversal-order path products. Let
A be either A^+ or A^± from the
[localization construction](2026-09-23-050442-localization-encodings-and-short-boundary-completions.md).
There are four vertices and four arrows e_i,x_i,y_i,v_i:i->i+1 for
i=1,2,3. The quadratic relations, for i=1,2, are

    e_i a_(i+1)=a_i e_(i+1),                       a=x,y,v,
    v_i e_(i+1)-y_i e_(i+1)-y_i v_(i+1)=0.

The algebra A^± additionally imposes v_i y_(i+1)=y_i v_(i+1).
Both algebras have the cubic relations

    y_1 y_2 x_3+x_1 y_2 y_3+3y_1 x_2 y_3+2x_1 x_2 x_3=0,
    x_1 x_2 y_3+y_1 x_2 x_3+3x_1 y_2 x_3+2y_1 y_2 y_3=0.

Let B have dimension vector (1,1,1,1), with e_i=1 and x_i=y_i=v_i=0.
Let P_L be the source projective of the four-arrow Kronecker quiver
on vertices 1,2, inflated to A. Let I_R be its right-end counterpart:
the sink injective for the four-arrow Kronecker quiver on vertices 3,4,
inflated to A. Thus

    dimvec P_L=(1,4,0,0),       dimvec I_R=(0,0,4,1).

The four nonzero maps of P_L are the coordinate injections, while
those of I_R are the coordinate projections, ordered e,x,y,v.
The set {B,P_L,I_R} is a semibrick over either algebra.

**Proposition.** No bicompact torsion class over either A has all three
of B,P_L,I_R among its canonical lower labels. This also excludes every
completion obtained by adding further lower labels to this triple.
There is no bound on the number or dimensions of those further labels.

The proof describes every module U satisfying

    Hom_A(D,U)=Ext_A^1(D,U)=0        for D=B,P_L,I_R.          (1)

Every nonzero such U has a non-open orbit in its reduced representation
variety. Thus none can be a canonical upper label of a bicompact pair.

Here are the finite inputs. Write I_j for the ordinary indecomposable
A-injective at vertex j. Choose a basis f_1,...,f_4 of Hom_A(I_4,I_3),
and let

    pi:I_4^4 -> I_3,       pi=(f_1,...,f_4),       R=ker pi.

The choice of basis does not affect R up to isomorphism. Exact QPA
operations over Q give the following values; the
[reproduction manifest](../../../results/brick-semibrick-bicompact/localized-mixed-boundary.md)
records the finite scope, program and output.

| Invariant | A^+ | A^± |
| --- | --- | --- |
| dim A | 71 | 64 |
| dimvec I_3 | (12,4,1,0) | (11,4,1,0) |
| dimvec I_4 | (31,12,4,1) | (26,11,4,1) |
| dim Hom(I_4,I_3) | 4 | 4 |
| coker pi | 0 | 0 |
| dimvec R | (112,44,15,4) | (93,40,15,4) |
| top R | S_1^112 | S_1^93 |
| dim Hom(B,R) | 3 | 3 |
| dim Hom(B,I_3), dim Hom(B,I_4) | 1,1 | 1,1 |
| dim Hom(B,S_2), dim Hom(S_2,R) | 0,0 | 0,0 |
| dim Ext^1(B,S_2) | 3 | 3 |

The verification also checks that the Hom matrix of B,P_L,I_R is the
3-by-3 identity. Extension of scalars Q->C preserves these dimensions,
the exact kernel sequence and the top: all are finite-dimensional
linear-algebra constructions over Q. This note does not claim the same
ranks in positive characteristic.

Put r=dim R_1 and h=dim R_2. The proof below gives

    dim Ext_A^1(R,S_2)=c=4r-h,
    c=404 for A^+,       c=332 for A^±.                     (2)

These Ext dimensions are derived from the checked data; they are not
independent large Ext computations.

## The perpendicular at the right end

Let C be the hereditary four-arrow Kronecker corner on vertices 3,4.
Write I=(4,1) for its sink injective. We first justify the elementary
description

    {M : Hom_C(I,M)=Ext_C^1(I,M)=0}=add J,                  (3)

where J is the kernel of I^4->S_3 given by a full basis of
Hom_C(I,S_3). It has dimension vector (15,4) and End_C(J)=k.

Here is a direct reflection argument for (3). Represent M by four maps
a_i:V->W and put theta:V->W^4, theta=(a_1,...,a_4). If theta has a
nonzero kernel, M contains S_3 and therefore receives a nonzero map
from I. Thus Hom_C(I,M)=0 makes theta injective. Source reflection
replaces V by Z=coker theta, with four maps W->Z induced by coordinate
inclusions into W^4. On modules with injective theta this is an exact
equivalence to representations of the reversed quiver whose combined
incoming map W^4->Z is surjective. The inverse uses that incoming
map's kernel. Exactness follows from the kernel-cokernel sequence;
both subcategories are extension closed, so Hom and Ext^1 are preserved.

Reflection sends I to the source simple at vertex 4 of the reversed
quiver. Its simultaneous Hom--Ext perpendicular consists precisely of
representations for which the combined map W->Z^4 is an isomorphism:
the usual projective resolution of that source simple identifies its
Hom and Ext with the kernel and cokernel of this combined map.
Such representations are sums of the reversed sink injective, of
dimension vector (1,4) at vertices 3,4. Applying inverse reflection
gives sums of one brick of dimension vector (15,4).

To identify this brick with J, the map I^4->S_3 is surjective and
induces an isomorphism Hom_C(I,I^4)->Hom_C(I,S_3). Its kernel therefore
satisfies both vanishings in (3). It has dimension vector (15,4), so
it is exactly one copy of the reflected brick. In particular J is
the translate tau_C S_3; it is not tau_C I.

Let e be the sum of the idempotents at 3 and 4. Restriction E(X)=Xe
has the fully faithful right adjoint

    Rcal(Y)=Hom_C(Ae,Y).

Restriction is exact, so Rcal sends the C-injectives at 3 and 4 to
I_3 and I_4. It preserves kernels and identifies the relevant Hom
bases. Consequently Rcal(J)=R and

    End_A(R)=k,       Hom_A(S_2,R)=0.                       (4)

The second equality also follows directly from adjunction, since E(S_2)=0.

## Both end labels force one extension shape

Suppose U satisfies (1) for P_L and I_R. A projective resolution of
I_R is supported on vertices 3,4; it is unchanged by inflation from C.
Thus its Hom and Ext^1 to U are the corresponding groups over C with
target EU. Equation (3) gives EU=J^t for some t>=0.

Let P_1 be the ordinary A-projective at vertex 1, and put K=P_1 e A.
There is an exact sequence

    0 -> K -> P_1 -> P_L -> 0.

The vanishing of Hom(P_L,U) and Ext^1(P_L,U) says that restriction

    U_1=Hom_A(P_1,U) -> Hom_A(K,U)=Hom_C(P_1 e,EU)

is an isomorphism. This is precisely the vertex-1 component of the
adjunction unit eta:U->Rcal(EU)=R^t. Its components at 3 and 4 are
also isomorphisms. The computed top of R says that its vertex-2 space
is spanned by images of its four arrows from vertex 1. Naturality and
surjectivity of eta_1 therefore make eta_2 surjective. Hence

    0 -> S_2^s -> U -> R^t -> 0                            (5)

for some s>=0. No dimension or indecomposability assumption on U was used.

Conversely, both R and S_2 are Hom--Ext perpendicular to P_L and I_R,
so all extensions (5) have these two perpendicularities. For R this
follows from (3) and its adjunction unit being an isomorphism; for S_2
it follows from the same projective resolutions, whose nontrivial
kernels are supported on vertices 3,4. The long exact sequence then
gives the assertion for every extension.

The finite data give Ext^1(B,R)=0. Indeed, apply Hom(B,-) to the
injective copresentation 0->R->I_4^4->I_3->0. The map from a
4-dimensional Hom space to a 1-dimensional Hom space has kernel
Hom(B,R) of dimension 3, so it is surjective. Applying Hom(B,-)
to (5) now gives the exact sequence

    0 -> Hom(B,U) -> k^(3t) --delta--> k^(3s)
      -> Ext^1(B,U) -> 0.

If (1) also holds for B, delta is an isomorphism and s=t. A nonzero
U has t>=1. The only possible dimension vectors for (1) are therefore

    t(112,45,15,4) for A^+,       t(93,41,15,4) for A^±.     (6)

## Every such extension has a non-open orbit

We compute E_0=Ext_A^1(R,S_2) explicitly. Split the spaces of an
extension of R by S_2, so that its vertex-2 space is k plus R_2.
Only the four maps from vertex 1 can change. They have the form

    u |-> (phi_a(u), R_a(u)),       a=e,x,y,v,

where the phi_a are arbitrary linear forms on R_1. Every relation
continues to hold, because all arrows from vertex 2 kill the new
S_2 component. Changing the splitting by q:R_2->k changes phi_a
by q R_a. The four images of the R_a span R_2, so this coboundary
space has dimension h. This proves (2).

The top computation also gives Hom_A(R,S_2)=0. Together with (4),
this means that in every extension (5) the displayed S_2^s is
intrinsically determined: it is the trace of S_2 in U. Every
isomorphism of middle terms preserves it. Since End_A(R)=k, the
isomorphism types among extensions with s=t are exactly the orbits of

    GL_t(k) x GL_t(k) on E_0 tensor Mat_t(k).

This affine extension space has dimension c t^2. A group orbit has
dimension at most 2t^2-1, since simultaneous scalar base changes act
trivially. Choose linear cocycle representatives for E_0 to realize
the entire extension space as a regular family in rep_A(dimvec U).
The inverse image of any one A-module orbit is exactly the corresponding
endpoint-change orbit in the extension space.

If any nonzero middle term U had an open A-orbit, that inverse image
would be a nonempty open subset of affine space of dimension c t^2.
This is impossible because c=404 or 332 and

    c t^2 > 2t^2-1                 for t>=1.

This argument applies to every extension of R^t by S_2^t, hence in
particular to every nonzero solution of (1). It concerns actual
families in the reduced representation variety, not just first-order
self-extensions.

## The necessary upper candidates are nonempty

The exclusion is not caused by emptiness of (1). For t=1 the connecting
map is induced by a surjective linear map

    kappa:E_0 -> Hom_k(Hom_A(B,R),Ext_A^1(B,S_2))=Mat_3(k).

To see surjectivity, evaluate a basis of Hom(B,R) at the generating
vertex 1 of B. It gives three independent vectors z_1,z_2,z_3 in R_1.
They are killed by the x,y,v arrows from vertex 1. Under the extension
coordinates above, the entries of kappa are phi_x(z_j), phi_y(z_j),
phi_v(z_j). These can be prescribed arbitrarily. The e coordinate
is a coboundary after pullback to B, and coboundaries on R vanish
on the displayed x,y,v evaluations.

The fiber kappa^(-1)(Id_3) is consequently an affine space of dimension
c-9, namely 395 or 323. Every point supplies a solution of (1).
These middle terms are pairwise Hom-orthogonal bricks. Indeed, a map
between two of them induces scalars on the intrinsic S_2 submodule
and the R quotient, and has no further component because
Hom(R,S_2)=0. Its scalars must intertwine their extension classes.
Every extension in this fiber is nonzero, so its endomorphisms are
scalars; distinct classes in this fiber cannot be proportional, so
all maps between their middle terms are zero. None has an open orbit.

## Excluding the canonical completion

Assume that a bicompact torsion pair (T,F) has B,P_L,I_R among its
canonical lower labels. Every canonical upper label satisfies (1)
by the cross Hom--Ext vanishing in
[Claim 4](../CLAIMS.md#4-asais-conjecture-is-a-canonical-semibrick-pair-thick-generation-problem).
It must also have an open orbit by
[Claim 99](../CLAIMS.md#99-canonical-and-finite-wide-categories-have-open-loci-and-their-simples-have-open-orbits).
The extension argument rules out every nonzero upper label.

But F is nonzero: the proper submodule S_4 of B belongs to F.
Explicitly, every other lower label has zero Hom to S_4 since it has
zero Hom to B, and Hom(B,S_4)=0. Canonical lower generation then puts
S_4 in F. Cocompactness requires F to be generated as a torsion-free
class by its finite upper semibrick, which cannot be empty. This is
the contradiction. The proof never restricts any additional lower label.

## Canonical implications

The mixed end triple covers both interior vertices and survives the
earlier support-only test. It is now excluded, along with every
completion retaining it. This strengthens the obstruction for the two
localized encodings; it does not exclude arbitrary other partners of B.
No full campaign node is settled. The result is recorded as a closed
construction analysis, without adding a catalog entry for this route.
