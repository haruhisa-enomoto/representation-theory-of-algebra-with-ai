# A free three-vertex source and conservative quotient inheritance

Date: 2026-10-10T04:07:31+09:00
Agent: /root and /root/regular_ext_construction
Constructing agent: /root/regular_ext_construction.
Status: proved/agent for the constructions and reductions below. Section 8
closes the triangular interface by the root's stronger quotient argument.
Not independently audited or owner-checked. No computations or data outputs.

This develops the root's request to retain two interacting survivors and
actual cross-compositions. It does not produce a GSC counterexample. In
particular, the first projector below is only a concrete source and map
model; the finite search interface in sections 4--7 is subsequently
excluded in section 8. General nontriangular returns remain outside it.

## 1. The source, including its compositions

Over any field k let B be the free graded path category on

    P0 --U--> P1 --V--> P2,
    U = k^2 in degree 0 plus k^2 in degree 1,
    V = k^2 in degree 0 plus k^2 in degree 1.

Its differential is zero. Retain EVERY composite: Hom(P0,P2)=W=V⊗U,
with composition v,u↦v⊗u. Thus W has dimensions 4,8,4 in degrees 0,1,2,
and B has total dimension 3+4+4+16=27. All other nonidentity Hom spaces
are zero. We use right dg modules, so Pi is the representable B(-,Pi).
Put D=Perf(B).

The free path diagonal has its actual two-term resolution

    B⊗R (U⊕V)⊗R B --> B⊗R B --> B,
    d(a⊗v⊗b)=av⊗b-a⊗vb,
    R=k^3.

Exactness follows by the usual telescoping of a path at each of its cuts:
the kernel of the multiplication on cuts is generated freely by adjacent
differences. All paths have length at most two. This is a finite projective
bimodule resolution, proving smoothness; finite total dimension proves
properness. All functors specified by finite perfect projective images and
closed arrow maps below therefore have compact adjoints.

Let S0,S2 be the right vertex-simple dg modules. Their value at P1 is
zero, so both lie in P1^perp. They are perfect by the diagonal resolution.
The same resolution computing RHom(Si,Sj) has vertex terms only when i=j
and arrow terms only when there is an actual adjacent arrow connecting
the two vertices. There is no such arrow between 0 and 2. Consequently

    RHom(S0,S2)=RHom(S2,S0)=0.

Thus P1^perp contains two nonzero orthogonal objects. This source escapes
the no-orthogonal-pair property proved for the two-object graded Kronecker
categories in canonical claim52. The free composites are essential data,
and are not treated as additional quiver generators in this resolution.

The full subcategory on P0,P1 is the mixed two-plus-two coefficient.
It contains the four-cell indecomposable zero-class object of
[the mixed four-cell construction](2026-10-10-035351-four-cell-zero-class-object-and-local10-coefficient.md). Full faithfulness of the inclusion preserves its derived
endomorphism algebra, indecomposability, and zero class.

## 2. An actual projector retaining two interacting survivors

Let C02=thick(P0,P2), with inclusion j and right adjoint r. Its arrow
space is W, so it is itself a free graded Kronecker category with sixteen
arrows. The right projection F02=jr has projective images

    F02(P0)=P0,    F02(P1)=U⊗P0,    F02(P2)=P2.

For u in U, its image is the coefficient inclusion P0→U⊗P0. For v
in V, its image sends u⊗p to the actual path vu. Hence F02 induces the
identity on every survivor morphism W. It does not kill the interaction
by setting the middle vertex to zero. These data identify the functor
with jr, because applying RHom(P0,-) and RHom(P2,-) gives the restricted
representables and their actual W-action. In particular F02^2=F02.

The evaluation U⊗P0→P1 has a nonzero exceptional cone M. Indeed applying
RHom(P0,-) to this triangle gives an isomorphism on the first map, and
RHom(P2,-) is zero throughout, so M lies in C02^perp. Applying
RHom(-,P1) gives RHom(M,P1)=Cone(k→End_k(U))[-1], whereas a simpler
calculation of End(M) uses the exceptional mutation triangle: the only
remaining scalar endomorphism after the coefficient evaluation is k.
Equivalently, apply RHom(-,M) to the triangle and use RHom(P0,M)=0;
then RHom(M,M)=RHom(P1,M)=k, since RHom(P1,P0)=0.
Its class [P1]-χ(U)[P0]=[P1] is nonzero.

There is a nonsplit, explicit kernel presentation. Write

    K0(X)=P0⊗RHom(P0,X) ⊕ P2⊗RHom(P2,X),
    K1(X)=P0⊗W⊗RHom(P2,X).

The arrow map δ:K1→K0 has the precomposition component to the first
summand and minus path evaluation to the second. Then F02=Cone(δ).
The induced F02→Id is ordinary evaluation on K0; its two compositions
with δ cancel, including the tensor Koszul signs.

The triangle is not split as a kernel triangle. The graded rank-one
kernel Hom formula gives RHom(K0,K1)=0: for each i=0,2 a factor is
RHom(Pi,P0)⊗RHom(P2,Pi), which is zero. But δ is nonzero; for example
on P2 its first component is the identity on P0⊗W. A split cone triangle
would make δ a split monomorphism and provide a retraction in that zero
Hom space. This proves nonsplitting without allocating an endomorphism
algebra.

This is an admissible projector. Its two actual adjunction tests hold
after one step. It is not the sought asymmetric return.

## 3. A boundary of this first projector

If the three projective images in section 2 are retained and the first
arrow identification U→U is invertible, a change of basis normalizes it
to the identity. Changing the second-arrow maps then only changes the
map Ψ:W→W induced on survivor arrows. The resulting functor factors as

    j A_Ψ r,

where A_Ψ fixes the two projectives of C02 and sends its arrow space by
Ψ. Thus this restricted deformation is a return on the sixteen-arrow
two-object source, sandwiched by an admissible inclusion/projection.
Its intrinsic tests reduce to those of A_Ψ; claim52 makes them symmetric.
A new coupling must change more than that arrow matrix.

## 4. A coupled extension with an unchanged quotient

Instead put C=thick(P0,P1), and let A:C→C be a perfect enhanced exact
endofunctor satisfying only

    thick(Im A)=C.                                             (4.1)

No eventual adjunction test or mortality bound for A is assumed.
Choose Q in C and an actual closed degree-zero map

    γ:Q→P2[1].

Set X2=Cone(γ)[-1], with its specified triangle

    P2→X2→Q --γ--> P2[1].                                     (4.2)

Define the proposed return on projectives by

    F(P0)=A(P0),  F(P1)=A(P1),  F(P2)=X2.                       (4.3)

Use the actual arrow maps of A on U. On V one must provide a closed
graded map

    θ:V⊗A(P1)→X2.                                            (4.4)

Here is an exact chain-level interface for (4.4). Specify a closed
graded map ρ:V⊗A(P1)→Q and a nullhomotopy of γρ. These two components
give a map to Cone(γ)[-1] in the usual cone convention. Different lifts
can differ by maps V⊗A(P1)→P2. This is a compatibility REQUIREMENT,
not an assertion that arbitrary ρ lifts. For a genuinely nonsplit
coupling one should require γ nonzero in the derived category and
retain a nonzero ρ, together with its actual chosen homotopy.

Since B is a FREE path category, these are all requirements. Composites
on W are forced by θ and the U-arrow maps; they are not set to zero.
This constructs an actual perfect kernel and its adjoints from finite
data whenever the displayed choices are supplied.

## 5. Exact mortality and image statements

The functor F preserves C and restricts there to A. The quotient D/C
is Perf(k), generated by the image of P2, and (4.2) makes the induced
quotient functor the identity. Therefore for every n≥1,

    ker(F^n)=ker(A^n),                                        (5.1)

where the right side is viewed as a subcategory of D. Indeed a killed
object has zero image in the quotient and hence belongs to C; on C
the powers agree.

Condition (4.1), together with (4.2), also gives thick(Im F)=D: the
images of P0,P1 generate C, so recover Q, and Q together with X2
recovers P2. Let G=F^R. Then

    G is conservative.                                      (5.2)

For GY=0, adjunction makes Y orthogonal to the generating image of F,
so Y=0. All powers of G are likewise conservative.

If A kills a nonzero object, then F is not conservative. Consequently
the reverse eventual test G^b η_F can NEVER be invertible: (5.2) would
make η_F invertible, hence F fully faithful, contradicting its killed
object. Thus a finite forward test in this family would be genuinely
one-sided. This does not establish that such a forward test exists.

## 6. Unbounded coefficient mortality is necessary

The following elementary lemma is useful beyond this source.

**Lemma.** Let F⊣G be an adjunction, with G conservative. Suppose
the F-mortal category K=union_n ker(F^n) is nonzero and has a uniform
bound K=ker(F^N). Then no F^a ε_F is invertible.

**Proof.** An eventual counit gives F^(a+1)GX≅F^aX, hence G(K)⊆K.
For X in K, it follows that G^N X belongs to K. Adjunction also gives
Im(G^N)⊆(ker F^N)^perp=K^perp. Therefore G^N X lies in K∩K^perp
and is zero. Conservativity implies X=0, contradicting K≠0. ∎

Combining the lemma with (5.1) shows that the proposed return requires
unbounded A-lifetimes if it has any mortality at all. Replacing A by a
finite transient projector, or by a functor with uniformly bounded
mortality, cannot supply the desired finite side. This is why the
coefficient A is deliberately not required to satisfy an eventual
test itself. The intrinsic symmetry theorem for C does not alone
exclude such unbounded mortality in the absence of a test.

## 7. The actual adjoint and its three finite evaluation seeds

For ANY projective-image data Xi=F(Pi), the right adjoint is determined
on coefficient complexes by

    RHom(Pi,GY)=RHom(Xi,Y).                                   (7.1)

The arrow action in (7.1) is precomposition with the ACTUAL F-arrow.
Applying F to the one-step free path resolution of GY gives

    FG(Y)=Cone(D1(Y)→D0(Y)),
    D0(Y)=⊕_(i=0,1,2) Xi⊗RHom(Xi,Y),
    D1(Y)=X0⊗U⊗RHom(X1,Y) ⊕ X1⊗V⊗RHom(X2,Y).                (7.2)

For each homogeneous arrow the differential has two components:
precomposition on the Hom factor, and minus the image arrow on Xi,
with the standard graded tensor interchange sign. The counit

    ε_Y:FG(Y)→Y                                             (7.3)

is induced by evaluation on each vertex term of D0. On D1 the two
evaluation composites cancel, so (7.3) is a specified chain map.
The V-components contain θ, and consequently the ρ,γ and chosen
nullhomotopy data from section 4. No mate or cross term is discarded.

Let E_i=Cone(ε_(Pi)) for i=0,1,2, using (7.2)--(7.3). These are three
explicit finite perfect objects. Because P0,P1,P2 generate D and the
cone of a natural transformation is exact in the enhanced category,

    F^a ε is invertible  iff  F^a E_i=0 for all three i.        (7.4)

Thus the proposed construction was a finite map problem with exact seeds.
It would need (A,Q,γ,ρ,homotopy) satisfying (4.1), a nonzero killed
object, unbounded A-lifetimes, and the uniform extinction in (7.4).
Section 8 proves that these conditions cannot all hold, without assuming
a bound on the mortality of A. The chain formulas remain valid.

## 8. Conservative quotient inheritance closes this interface

Constructing provenance for this stronger argument: /root. It was
communicated after sections 4--7, as a new construction discriminator.

Here is its slightly more general exact scope. Suppose F preserves an
admissible subcategory C⊆D, restricts to A, and induces a conservative
functor Fbar on the quotient D/C. Let F⊣G, and suppose F^a ε is
invertible. For Y in C, the actual counit gives

    F^(a+1)GY ≅ F^aY.

Applying the quotient q yields Fbar^(a+1)q(GY)=0. Conservativity of
Fbar therefore implies GY∈C. Thus G preserves C UNDER the eventual
counit hypothesis; no unconditional preservation was assumed.

The restricted adjunction is A⊣G|C, so G|C=A^R. Its actual counit is
the restriction of ε, and it satisfies A^a ε_A invertible. In our
case C is the mixed two-plus-two category. Claim52 gives the opposite
eventual test for A as well. Since thick(Im A)=C, the right adjoint
A^R is conservative. Its eventual unit then forces the actual unit
to be invertible. Thus A is fully faithful. Its image is admissible
and therefore thick; image generation forces A to be an equivalence.

Now a killed object of F has zero quotient image because Fbar is
conservative, and hence belongs to C. The equivalence A has no killed
objects, so F itself is conservative. Its eventual counit is therefore
an isomorphism. The triangle identity and conservativity then make
the unit an isomorphism: F is an equivalence.

For the particular construction, Fbar=Id and thick(Im F)=D. Thus
an eventual unit also implies that F is an equivalence directly,
because G is conservative and the fully faithful image generates D.
Consequently the complete conclusion is

    either intrinsic eventual test holds
       iff F is an equivalence.                              (8.1)

In particular a nonzero A-killed object excludes BOTH tests for every
choice of Q,γ,ρ and its lifting homotopy in section 4. Unbounded A
lifetimes, if independently constructed, would not repair this gluing.
This closes only the interface preserving C with conservative quotient
and dense A-image. It does not close all endofunctors on the27-dimensional
source, or force their kernels to preserve either exceptional block.

## Provenance and scope

The three-vertex free source, explicit two-survivor bar projector, and
coupled extension/mortality reduction are constructing work of
/root/regular_ext_construction. Root requested that the extension retain
the missing cross terms and potential unbounded mortality instead of
reimposing the previously closed four-orthogonality scheme. The mixed
two-object source, its local generator, and the zero-class four-cell
object are preceding constructing-agent inputs; the symmetric intrinsic
test theorem for that source is /root plus /root/adjoint_construction.
The stronger conservative-quotient inheritance in section 8 is the root's
constructing argument, and is the final scope of the failed interface.
No ordinary GSC algebra or numerical injective dimension is claimed.

## Canonical implications

An eventual counit restricts to a preserved admissible subcategory when
the induced quotient functor is conservative; preservation by the right
adjoint follows from the eventual condition. This closes the displayed
dense triangular extension over the mixed2+2 source, despite its retained
nonzero extension and lift maps. The full27-dimensional source and returns
not preserving that subcategory remain outside this obstruction.
