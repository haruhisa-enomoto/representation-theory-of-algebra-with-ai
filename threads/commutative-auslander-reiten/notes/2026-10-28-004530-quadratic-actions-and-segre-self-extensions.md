# Quadratic actions and unavoidable Segre self-extensions

Date: 2026-10-28 00:45:30 JST
Agent: /root
Status: proved/agent for the general arguments and their consequences;
verified-computationally for the specified rational Hom and Ext calculations.
Not independently audited or owner-checked. Novelty is unassessed.

## 1. Quadratic multiplication can be chosen from an endomorphism

Let S be commutative Noetherian local and let I be a proper ideal containing
an S-regular sequence of length two. For α,β∈S put

    R=S+Iu ⊂ S[u]/(u²−αu−β).

Suppose N is finite and torsionless over S, identify N with its evaluation
image in H=N**, and assume IH⊂N. Then compatible R-actions on N correspond
exactly to endomorphisms F∈End_S(H) satisfying

    F²=αF+β·id_H.                                  (1)

The action is (s+iu)n=sn+iF(n). Isomorphisms are precisely conjugacies
under Aut_S(H,N), the automorphisms of H carrying N onto itself. This applies
to arbitrary multiplicities and ungraded actions. The idempotent
classification for gluings is the specialization α=1, β=0.

The proof extends [the double-dual argument](2026-10-27-231313-double-dual-idempotents-and-segre-couplings.md),
without a new flatness assumption. A regular pair in I is regular on H
and on E=End_S(H), since these are successive dual/Hom modules. Therefore
restriction identifies E with Hom_S(I,E). An action on N extends to H;
its Iu-action must have the form i↦iF. Multiplication gives
ij(F²−αF−β)=0, and a regular element of I cancels this factor. Conversely,
IH⊂N makes every solution of (1) act on N, and (1) verifies multiplication.
Uniqueness of extension and conjugacy follow because Hom_S(H/N,H)=0.

Thus the final ring can be tailored to a chosen quadratic endomorphism;
one need not first fix a gluing or an idealization. The concrete construction
below uses this freedom, but the subsequent theorem obstructs its whole
single-copy homogeneous family.

## 2. The coefficient module and its full Hilbert identities

Over any characteristic-zero field k, set

    S₀=k[a,b,c,d,e,f]/J,
    J=(ae−bd, af−cd, bf−ce,
       a³+b³+c³, a²d+b²e+c²f,
       ad²+be²+cf², d³+e³+f³),
    I₀=(a,e), z=cf,
    N₀=coker(S₀(−2) --(−e,a,z)ᵗ--> S₀(−1)²⊕S₀),
    H₀=N₀**, E=End_{S₀}(H₀), A=End_{S₀}(N₀).

All six coefficient variables have degree one. The established evaluation
map embeds N₀ in H₀, I₀H₀⊂N₀, and H₀ has rank two. The ideal I₀ is
non-Burch. The source has dimension three and depth two; N₀ has depth one.

For clarity, S₀ is a normal domain. It is the Segre product

    (k[x,y,z]/(x³+y³+z³)) # k[s,t],

under (a,b,c,d,e,f)=(xs,ys,zs,xt,yt,zt). The three minors present the
Segre product before imposing the cubic. In degree n≥3, the other four
relations and their multiples give exactly
(x³+y³+z³)k[x,y,z]_{n−3}⊗k[s,t]_n: multiplication by the four degree-three
monomials in s,t spans the latter binary form space. This proves the
presentation. The plane cubic is geometrically smooth in characteristic
zero and hence geometrically integral. Its affine cone is a normal
hypersurface, by the regularity of its punctured spectrum and Serre's
criterion. The displayed Segre product is the weight-zero subring of the
normal domain (k[x,y,z]/(x³+y³+z³))[s,t], with weights 1 and −1 on the
two factors. A fraction of the weight-zero subring integral over it belongs
to this normal polynomial ring and has weight zero, proving normality.

Write h_V(t) for the Hilbert series of a graded k-vector space V. The
[enlarged exact certificate](../../../results/commutative-auslander-reiten/segre-gluing-coefficients.md)
establishes the identities

    h_S₀(t)=1+6t/(1−t)³,
    h_E(t)=4h_S₀(t)−2,
    h_A(t)=h_E(t)−6t/(1−t)−t².                    (2)

These are identities of full finitely presented Hom modules, checked by
their Hilbert numerators; they are not extrapolations from initial values.
Flat extension from Q establishes them over every characteristic-zero
field. In particular, for n≥1,

    dim_k(S₀)_n=3n(n+1),
    dim_k E_n=4 dim_k(S₀)_n,
    dim_k A_n=4 dim_k(S₀)_n−δ_n,

where δ_2=7 and δ_n=6 for n≠2. The certificate also computes the full
minimal generator degrees of A: two in degree zero, six in degree one
and eleven in degree two. There are no negative degrees, and
A_0=E_0=k[ε]/(ε²).

## 3. Every homogeneous quadratic action has self-extensions

Fix any positive integer d, α∈(S₀)_d and β∈(S₀)_{2d}. Give u degree d
and form the connected positively graded ring

    R₀=S₀+I₀u ⊂ S₀[u]/(u²−αu−β).

Let M be any compatible graded R₀-module whose S₀-restriction is N₀,
up to a grading shift. Then

    dim_k Ext¹_R₀(M,M)_d ≥ δ_d ≥ 6.                (3)

Here the subscript denotes internal degree. In particular this entire
family is nonrigid, for every choice of the two homogeneous coefficients
and every compatible action.

By Section 1 its action comes from F∈E_d satisfying (1). First suppose
F is nonscalar over the fraction field of S₀. The rank-two
Cayley–Hamilton identity then implies tr F=α. Traces and determinants
of endomorphisms of H₀ belong to S₀: they are integral over S₀, and S₀
is normal. They also have their indicated homogeneous degrees. Set
D=F−(α/2)id; thus tr D=0.

Consider the k-vector space

    K={G∈E_{2d} : tr G=0 and tr(DG)=0}.

These are at most dim(S₀)_{2d}+dim(S₀)_{3d} scalar linear conditions.
The rank-two identity for two traceless matrices gives

    DG+GD=tr(DG)·id=0.

It holds first over the fraction field and then on the torsionless H₀.
Consequently every G∈K gives an actual R₀-module self-extension: on the
S₀-split middle term N₀(d)⊕N₀, let iu act by the block matrix

    [iF  iG]
    [ 0  iF].

The grading is correct because G has degree 2d and i has degree one;
the first summand is shifted by d. The condition IH⊂N ensures that
all these blocks act on the lattice. The quadratic multiplication holds
because FG+GF−αG=DG+GD=0. Thus these are genuine extensions over the
fixed ring, not merely variations that change β.

Changing an S₀-linear splitting changes G by [F,B] for B∈A_d, extended
to H₀. Conversely, an equivalence of these extensions has precisely
that form. The degree-d scalar maps (S₀)_d·id lie in the kernel of this
commutator map. Its image has dimension at most
dim A_d−dim(S₀)_d and lies in K. Therefore

    dim Ext¹_R₀(M,M)_d
      ≥ dim E_{2d}−dim(S₀)_{2d}−dim(S₀)_{3d}
          −dim A_d+dim(S₀)_d
      = 3 dim(S₀)_{2d}−dim(S₀)_{3d}−3 dim(S₀)_d+δ_d
      = δ_d.

The last equality uses the exact quadratic formula in (2).

If F=h·id is scalar, normality gives h∈(S₀)_d. The action factors
through R₀→S₀, u↦h. Inflation injects Ext¹_S₀(N₀,N₀) into
Ext¹_R₀(M,M), since an R₀-splitting is also S₀-linear. The displayed
one-relation presentation gives

    Ext¹_S₀(N₀,N₀)=(N₀/(a,e,cf)N₀)(2).

The quotient S₀/(a,e,cf) has Hilbert function six in every degree at
least two: it is the fiber product of the two binary cubic rings
k[b,c]/(b³+c³) and k[d,f]/(d³+f³). Thus the degree-d component of this
Ext group has dimension 18 for every d≥1. This proves (3) in the scalar
case too.

## 4. Arbitrary ungraded actions over the associated local rings

Let S be the homogeneous localization or completion of S₀, and transport
I,N and the fixed homogeneous coefficients α,β. Put R=S+Iu. For every
compatible, possibly ungraded R-action on N,

    Ext¹_R(N,N) ≠ 0.                              (4)

Suppose instead that such an action were rigid. Complete first; finite
Ext commutes with completion. Keller–Murfet–Van den Bergh,
arXiv:0803.0720v3, Proposition 7.1, supplies a graded model over R₀.
Its exact source and hypotheses are recorded in the
[isotypic note](2026-10-27-232833-all-isotypic-segre-coefficient-actions.md).
No Cohen–Macaulay condition is required there.

The completed S-endomorphism ring of N is local. Indeed A is finite over
S₀, nonnegatively graded, and A_0=k[ε]/(ε²); the positive part of
A/mA is nilpotent. This proves localness after localization or completion.
The homogeneous-component splitting argument in
[Section 5 of the mixed coefficient note](2026-10-27-234033-mixed-segre-coefficients-and-extension-ranks.md)
then says that a graded S₀-model of this indecomposable completion is a
single shift of N₀. Briefly, take homogeneous components of a completed
split identity. Its degree-zero part is a finite sum equal to one in
the local ring A_0, so one summand is a unit. It splits off a shifted
N₀; indecomposability leaves no other summand. Section 3 contradicts
rigidity of the resulting graded R₀-model. This proves (4).

The local assertion does not require the given action itself to be
homogeneous. It does require the final ring's α,β to have the stated
homogeneous degrees. Arbitrary inhomogeneous coefficients and multiple
copies with coupled actions are outside this theorem.

## 5. One explicit action removes first regular Ext but still fails

The same certificate constructs F∈E_1 with

    F²=(−ac−ef)·id_H₀,    πFj=b+d,

where j and π are the previously certified degree-zero cross maps.
Its restrictions aF,eF to N₀ are the matrices

    A=[ −c²       f²           −b−d ]
      [  0         0              0 ]
      [ −b²c+abf   a²f+bef        c² ],

    B=[ 0         0              0  ]
      [ −c²       f²           −b−d ]
      [ a²f+bef  −d²f+aef       −f² ].

Take β=−ac−ef, X=au,Y=eu of degree two. The final ring is exactly

    R₀=S₀[X,Y]/(eX−aY, X²−βa², XY−βae, Y²−βe²).

The normal-form reduction to S₀⊕I₀u proves this presentation, using the
regular-pair relation among a,e. Let M have its original coefficient
presentation and X,Y-actions A,B. The full rational module computation gives

    Ext¹_R₀(M,R₀)=0,
    h_Ext²_R₀(M,R₀)(t)=10+6t,
    ann Ext²_R₀(M,R₀)=(a,b,d,e,X,Y,c²,cf,f²).

Thus the second regular-target Ext has length 16 and is supported only
at the homogeneous maximal ideal. The first self-Ext has dimension one
as an R₀-module, minimal generator degrees 0,0,1,1, and a nine-dimensional
internal-degree-one component. It is nonzero as the uniform theorem predicts.

The exact invocation, backend version, assertions and local output paths
are in the linked computation summary. No result from an interrupted
larger calculation is used here. These Ext statements have the precise
module and rational-field scope specified above; the uniform exclusion
comes from Sections 2–4, not from a finite search.

## Canonical implications

The double-dual interface now covers arbitrary quadratic multiplication,
not only idempotents. Tailoring multiplication genuinely allows a
single-copy action that removes first regular Ext. Nevertheless every
homogeneous quadratic final ring, of every positive weight d, leaves
the fixed Segre coefficient module nonrigid under every local action.
The obstruction is a space of actual self-extensions over the unchanged
ring. It includes changes in the quadratic coefficients and is not a
failure of only one selected endomorphism. Larger coefficient modules,
other coefficient inputs and inhomogeneous final rings remain possible.
No counterexample or universal ARC proof is obtained.
