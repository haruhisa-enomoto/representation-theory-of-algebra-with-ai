# Canonical wide loci are open and the cubic completion is excluded

Date: 2026-09-08T23:04:39+09:00
Agent: codex
Status: proved/agent

## Theorem and consequence

Let A be a finite-dimensional algebra over an algebraically closed field.
For a bicompact torsion pair (T,F), let D(T) and U(T) be its finite
canonical lower and upper semibricks. For every subset S of D(T),
and separately for every subset S of U(T), the wide category Filt_A(S)
has open membership locus in each fixed-dimension reduced representation
variety.

This strengthens the open-orbit conclusion for the individual labels.
In particular, if B is a canonical label on either side of a bicompact
pair, then Filt_A(B) has open membership loci in all dimensions.

The 38-dimensional cubic example of Claim 117 violates this condition
in dimension vector (3,3,3,3), at B^3 itself. Thus its B can be neither
a lower nor an upper canonical label of any bicompact torsion pair.
Every completion retaining B is excluded, including all additional
labels and all dimensions. The earlier two explicit completion tests
are subsumed as completion exclusions.

This does not prove functorial finiteness of the canonical wide
categories: Claim 108's one-simple open wide category still refutes
openness as a sufficient condition. None of the four full campaign
conjectures is resolved by the present theorem.

## Finite Hom detection near a canonical wide category

Write D(T)={D_1,...,D_r}, and fix S subset D(T) and W=Filt_A(S).
The empty subset is immediate, so assume S is nonempty. Cocompactness
gives a finite module N with T=^perp N, while compactness and the
canonical generation theorem give T=T(D_1 direct-sum ... direct-sum D_r).
These are the inputs audited in Claim 4 and in
[the original open-orbit proof](2026-09-08-110730-bicompact-labels-have-open-orbits.md).

For a fixed dimension vector d, set

    O_d={M in rep_A(d) : Hom(M,N)=0,
                         Hom(D_j,M)=0 for every D_j outside S}.

This is open by upper semicontinuity. It contains W intersect rep_A(d):
Hom(D_j,-) vanishes on every S-filtered module when D_j is outside S,
by the semibrick property and induction on its filtration.

Every nonzero M in O_d receives a nonzero map from some B in S.
Indeed M belongs to T. If it received no map from any D_j, it would
also belong to T^perp=F, which is impossible. The conditions defining
O_d remove the D_j outside S from this detection statement.

The rest of the proof converts this finite Hom detection into openness
of W. It uses the fact that S consists of the simple objects of the
wide length category W, not an Ext-projectivity assumption.

## A proper incidence space of nonzero maps

Fix B in S and the dimension vector d. Let

    L_B(d)=direct-sum_i Hom_k(B_i,k^(d_i)).

The space H_B(d) of pairs (M,[f]), where M is an A-representation
of dimension d and f:B -> M is a nonzero A-map up to scalar, is
closed in rep_A(d) times P(L_B(d)). The module-map equations are
homogeneous in f and polynomial in M. Therefore the projection

    H_B(d) -> rep_A(d)                                  (1)

is projective, hence closed.

Inside H_B(d), failure of f to be monic is closed: it is the union
of the vertexwise rank-deficiency loci. Its image under (1) is closed.
Consequently the condition

    every nonzero map B -> M is monic                   (2)

is open in M. It holds at every E in W, since B is simple in the
wide category W and its exact embedding into mod A preserves kernels.
If B has no nonzero map to E, the assertion is vacuous and the same
incidence argument still applies. If the dimension vector of B is
not componentwise bounded by d, condition (2) simply excludes all
nonzero maps from B.

On the open set where (2) holds and dim B<=d, the universal cokernel
of f is a family of A-modules of dimension d-dim B. More explicitly,
the universal source is B tensored with the tautological line bundle
on the projective space. Its vertex maps have full source rank, so
their cokernels are vector bundles of the prescribed ranks. After
locally choosing bases, their A-actions give ordinary regular maps
to rep_A(d-dim B). Membership in an isomorphism-invariant open locus
therefore pulls back to an open condition on H_B(d).

## Induction on ambient dimension

We prove openness of W in rep_A(d) by induction on sum_i d_i.
The zero dimension is immediate. Assume the conclusion in all lower
dimensions and take E in W of dimension d.

For each B in S, first use (2) to restrict to an open neighborhood
of E on which every nonzero B-map is monic. On the incidence space
over that neighborhood, the condition

    coker f belongs to W                              (3)

is open by the induction hypothesis and the cokernel-family description.
Its complement is closed there, and projection remains projective.
The image of this complement is therefore closed in the chosen
neighborhood. Every map B -> E has cokernel in W, so this image
does not contain E.

Remove it. This gives an open neighborhood V_B of E such that every
nonzero map B -> M, for M in V_B, is monic and has cokernel in W.
For dim B not componentwise bounded by d, use the open neighborhood
where no nonzero B-map exists; no negative-dimension cokernel is used.

Now intersect O_d with the finitely many V_B. Every nonzero M in
this intersection receives a nonzero map from some B in S. That
map is monic and its cokernel lies in W. Since W is extension-closed,
M itself lies in W. The intersection is an open neighborhood of E
contained in W, completing the induction.

The upper-label assertion follows by k-duality. A bicompact pair
becomes a bicompact pair for A^op, its upper labels become lower
labels, and the duality and transpose maps identify the corresponding
fixed-dimension reduced varieties. Extension closure is preserved.

The proof actually needs only a finite semibrick and the open
neighborhoods with Hom detection described above. Bicompactness is
one source of those hypotheses. No finite generator or approximation
inside W was used.

## A direct deformation obstruction

For the application it is useful to isolate an even shorter consequence.
Suppose B is a lower canonical label and a family M_t has

    M_0 in Filt(B),
    Hom(B,M_t)=0 for every t!=0.                       (4)

At t=0, Hom(D_j,M_0)=0 for all other lower labels. On an open
neighborhood of zero in the parameter line, these vanishings persist
and M_t belongs to T because T has open membership. Finite canonical
Hom detection then contradicts (4). Dually, for an upper label the
condition Hom(M_t,B)=0 away from zero is impossible.

This argument alone excludes the cubic B below. The incidence proof
establishes the stronger theorem for all canonical subsets and all
their filtered modules, without assuming a particular deformation.

## The cubic family at B cubed

Use the algebra and matrices from
[the cubic construction](2026-09-08-222411-a-cubic-augmentation-example-and-its-first-completion.md):

         [ 0  1  0 ]             [ 0  0  0 ]
    X =  [ 0  0  1 ],       Y =  [ 1  0  0 ].
         [ 0  0  0 ]             [ 0 -1  0 ]

For t in k, let M_t have k^3 at all four vertices, all e-arrows
identities, all x-arrows tX, and all y-arrows tY. The identity
(aX+bY)^3=0 over k[a,b], checked in the construction note, verifies
the four homogeneous cubic relations. The e-commutations hold too.
Thus M_t is a regular family in rep_A(3,3,3,3), with M_0=B^3.

For t!=0 one has

    Hom_A(B,M_t)=ker X intersect ker Y=0,
    Hom_A(M_t,B)=D(k^3/(image X+image Y))=0.            (5)

Indeed ker X=k(1,0,0), ker Y=k(0,0,1), and the two images together
span k^3. These statements hold in all characteristics, including two
and three. Every nonzero B-filtered module has a B-subobject and a
B-quotient. Consequently M_t belongs to Filt(B) exactly when t=0.
The inverse image of its membership locus in A^1 is the non-open
singleton {0}.

The theorem, or directly (4) and (5), therefore excludes B from
both boundaries of every bicompact pair. This closes all completions
of the cubic example. In particular the two previously tested
controller sets need not be analyzed further as possible repairs.

## A guard for further graded encodings

More generally, let S be a connected, finitely generated graded algebra
presented by finitely many homogeneous relations in degree-one generators.
Choose a finite Beilinson encoding of S[e], with e central, long enough
to impose all these relations, and let B be its augmentation brick.
If S has a nonaugmentation finite-dimensional simple module V, scale
all its generator matrices by t and use identity e-arrows.

At t=0 this gives B^(dim V). For t!=0, scaling is twisting by a
graded algebra automorphism, so the resulting S-module is still
simple and nonaugmentation. Both Hom directions with the augmentation
simple vanish. The same argument excludes B as a bicompact canonical
label on either side of the finite encoding.

Thus any further example of this graded kind must have the augmentation
module as its only finite-dimensional simple S-module. Nilpotence of
every linear form alone does not establish this condition; the cubic
example shows the distinction explicitly. This necessary condition is
not sufficient: the Sklyanin example satisfies it, but is excluded by
the independent quadratic theorem of Claim 116.

## Canonical implications

Claim 100 now includes open membership for every canonical subset's
wide category. Claim 116 combines the new finite-simple obstruction
for homogeneous presentations with its independent quadratic criterion.
The cubic example of Claim 117 is fully excluded for
bicompact completions retaining B, and the earlier quadratic example
of Claim 101 has a second exclusion via its non-open homogeneous wide
locus. The all-dimension openness requirement still does not supply a
finite wide-category generator, as Claim 108 demonstrates.

The [two-controller calculation](2026-09-08-224859-two-rigid-cubic-controllers-force-a-negative-dimension-form.md)
retains an independent homological consequence. Its equations (3)--(12)
use only Hom(D direct-sum J,U)=Ext^1(D direct-sum J,U)=0 to prove
(dim U_2,dim U_3,dim U_4)=s(31,16,6) and surjectivity of the cubic
relation map, equivalently Ext^2(B,U)=0. The B-perpendicular assumptions
enter only to determine U_1 in (13). Claim 118 records this stronger
standalone scope; the closed three-label completion is no longer its
purpose.

The campaign remains active on the four exact conjectures. No data
artifact or computational evidence was produced for this proof.
