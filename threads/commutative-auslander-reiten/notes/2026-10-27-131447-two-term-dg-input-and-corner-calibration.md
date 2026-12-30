# A two-dimensional stable dg input and ordinary corner realizations

Date: 2026-10-27 13:14:47 JST
Agent: /root/structural_route; four- and five-dimensional constructions by /root; promoted by /root
Status: proved/agent, using the existing all-degree witness calculation at its recorded proved/agent status. Not independently audited or owner-checked. No large matrices or new Ext computations were run.

## 1. The rational module before symmetric induction already has a formal model

Use the rational construction in
`threads/auslander-reiten-counterexample/notes/2026-10-09-085342-indexed-tachikawa-quivers-over-q.md`.
Section 5, equation (13), records

    H^a Hom_Lambda(P_Z,Z)=Q for a=-1,0,
                        =0 otherwise,

where P_Z is the supplied totally acyclic complex of finite Lambda-projectives. The same section removes projective summands to obtain Z0 and explicitly preserves all these complete Ext groups. The source calculation and its construction are used without a new audit.

Let C be the dg endomorphism algebra of the complete projective resolution of Z0. Its category is the dg enhancement of stable Gproj(Lambda), equivalently the homotopy category of totally acyclic projective complexes. It is not the ordinary derived category Db(mod Lambda): an ordinary module has no negative derived self-Hom, whereas the stable object here has a nonzero degree-minus-one map.

Standard complete-resolution comparison gives

    H^0(C)=Q, H^-1(C)=Q, H^a(C)=0 otherwise.

The identity spans H^0. Choose a nonzero epsilon in H^-1; its square is zero for degree reasons. Transfer to a strictly unital minimal A-infinity model. Operations m_n for n>=4 have output degree at most -2 and vanish. The sole possible m3 would take three degree-zero inputs to degree -1. But each degree-zero input is a scalar multiple of the unit, and strict unitality makes m3 zero. All higher operations therefore vanish.

Consequently C is formal, with the explicit dg model

    B0=Q[epsilon]/(epsilon^2), |epsilon|=-1, d=0.

This is a two-dimensional dg Q-algebra. It gives an actual equivalence

    thick_stableGproj(Lambda)(Z0) = per(B0)

through the usual dg endomorphism construction. No computation of the enormous symmetric algebra is required to obtain this finite input. The formal model is a new consequence of the recorded all-degree calculation, not an independent verification of that calculation.

The same argument works over the field ell used in the earlier infinite-order-field construction, using equation (6) in
`threads/auslander-reiten-counterexample/notes/2026-10-09-081633-symmetric-tachikawa-over-infinite-order-fields.md`.
The rational indexed construction is stronger for the present purpose because it gives B0 directly over Q.

## 2. What can also be proved about the symmetric transfer itself

There is a general formality observation requiring no large matrices. Let P be the complete resolution above, S=Lambda direct_sum D Lambda its ordinary trivial extension, and Q=S tensor_Lambda P the complete S-projective resolution supplied by the recorded transfer. Set

    C=End_Lambda(P), C'=End_S(Q),
    K=Hom_Lambda(P,D Lambda tensor_Lambda P).

Extension of scalars and projection S->Lambda give a split dg algebra decomposition

    C'=C direct_sum K, K^2=0.

Indeed an S-linear map of Q is determined on 1 tensor P, giving the displayed two summands. A map in K takes Q into D Lambda tensor P and vanishes on that subcomplex because (D Lambda)^2=0. Composition thus makes K a square-zero dg ideal and C a dg subalgebra.

The symmetric transfer already establishes positive self-Ext vanishing for its nonprojective module M. Symmetric stable duality then gives H(C') only in degrees -1 and 0. Write V=H^0(K). Since H^0(C)=Q,

    E=H^0(C')=Q direct_sum V, V^2=0.

Choose k-linear homology contractions separately on C and K, with the contraction on C strictly unital. Homotopy transfer then preserves the C/K decomposition and the rule that any multiplication tree with two K inputs vanishes. A possible m3 on H(C') must have three degree-zero inputs. Terms containing the unit vanish by strict unitality; the remaining terms have three inputs in V, hence at least two K inputs, and vanish as well. Degree kills every m_n for n>=4. Thus C' too is formal, and symmetric stable duality identifies its graded model with

    E direct_sum DE[1].

This argument establishes formality without calculating E. It does not assert that E equals the old 15-dimensional ordinary endomorphism algebra, nor that it equals Q. Determining dim V would require the stable degree-zero comparison for K (or an enhanced Tate-Serre comparison K with DC[1]); neither is assumed here. The two-dimensional pre-transfer model in Section 1 already supplies the desired explicit reverse-quotient target, so no additional numerical job is needed at this checkpoint.

## 3. Root's four-dimensional ordinary realization of B0

Constructing provenance: /root supplied this calibration on 2026-10-27. The following writes the supplied construction with explicit path conventions; it is not an independent audit.

Use vertices e,f and arrows a:e->f and b:f->e, with products written in traversal order. Let

    A0 is the rational path algebra modulo all paths of length two.

Then A0 has basis e,f,a,b and dimension four. Its e-corner is R=eA0e=Q. The right R-module A0e has basis e,b, while eA0 has basis e,a. The multiplication map

    A0e tensor_Q eA0 -> A0

takes the four basis tensors to e,a,b,0. Its image is A0eA0=span(e,a,b), and its kernel is the line Q(b tensor a). The derived quotient therefore has

    H^0(A0 /^L A0eA0)=Q,
    H^-1(A0 /^L A0eA0)=Q,
    H^j(A0 /^L A0eA0)=0 for j<-1,

since all positive Tor groups over the field Q vanish. Its degree-zero cohomology is the scalar unit, so the same strict-unit argument proves that this actual dg quotient is formal B0.

Thus an ordinary finite-dimensional realization with a commutative Artinian corner already exists. The remaining obstruction is not realization of the abstract dg algebra.

The double-centralizer map fails. In the ordered basis (e,b) of A0e, left multiplication sends

    e -> diag(1,0), f -> diag(0,1),
    b -> E_21, a ->0.

Hence A0->End_Q(A0e)=M2(Q) has kernel Qa and a three-dimensional triangular image. In particular it is neither faithful nor onto. The module A0e over R=Q is free, so this quotient realization cannot provide a commutative ARC witness.

## 4. A faithful repair loses the two-term property

Constructing provenance: /root supplied this five-dimensional repair and its finite-basis proof on 2026-10-27. It is packaged here by /root/structural_route, without a numerical experiment or independent audit. With the same quiver, put

    A1 is the rational path algebra modulo the relation ba=0.

Its basis is e,f,a,b,ab, so dim A1=5. All length-three paths vanish because they contain ba. Its e-corner is

    R=eA1e=Q[x]/(x^2), x=ab.

As a right R-module, A1e has basis e,x,b and is R direct_sum k, where k=R/(x). Left multiplication by e and x gives the full endomorphisms of the R summand; b gives the quotient map R->k; a gives the socle inclusion k->R; f gives id_k. These five maps are linearly independent and span End_R(R direct_sum k), whose dimension is 2+1+1+1=5. Thus

    A1=End_R(R direct_sum k)

and the double-centralizer condition now holds exactly.

Its derived quotient still has H^0=k and H^-1=k, but every further negative degree is nonzero. Indeed the nonfree block pair is k,k, and the resolution

    ... --x-> R --x-> R --x-> R -> k ->0

gives Tor_i^R(k,k)=k for every i>0. Therefore

    H^(-i-1)(A1 /^L A1eA1)=k for every i>0.

This is a precise small comparison: A0 realizes the desired two-term dg input but fails the double centralizer; A1 repairs that condition over a nonsemisimple commutative corner and creates an infinite negative Tor tail. It identifies the compatibility that a larger engineering step must overcome. It is not a proof that all such repairs fail.

## 5. The stable-brick discriminator: a completed boundary and the open gap

The two-dimensional target asks for a nonfree module M over a commutative Artinian Gorenstein R satisfying

    stableEnd_R(M)=k,
    Ext_R^i(M,M)=0 for all i>0.

No universal exclusion of such stable bricks is established here. Scalar action does give a necessary condition: rad R maps to nilpotent elements of the division algebra stableEnd_R(M)=k, hence every element of rad R acts on M through projectives. Turning these nullhomotopies into a positive self-extension is the unresolved step; it is not justified merely by their existence.

There is an elementary discriminator for cyclic modules. If 0 is not equal to I and I is a proper ideal in a commutative Artinian local R, applying Hom_R(-,R/I) to 0->I->R->R/I->0 gives

    Ext_R^1(R/I,R/I)=Hom_R(I,R/I).

The restriction Hom(R,R/I)->Hom(I,R/I) is zero because I annihilates R/I. The final Hom space is nonzero: compose a nonzero quotient I->k with an inclusion k->soc(R/I). Thus every nonfree cyclic module has a nonzero first self-extension. Over a Gorenstein Artinian ring, finite duality and stable syzygy equivalences give the same conclusion if any stable shift of M is cyclic or cocyclic. In particular each projective-free representative of a syzygy or cosyzygy in a proposed self-orthogonal stable-brick orbit must have at least two minimal generators and at least two socle generators.

For the cyclic case the stable-end condition is also explicit:

    stableEnd_R(R/I)=R/(I+ann_R(I)).

Thus a cyclic stable brick has I+ann(I)=rad R, but still fails Ext^1 by the preceding argument. The faithful repair A1 is the simplest example of this failure.

The precise remaining target is therefore an ordinary algebra A with a commutative Artinian Gorenstein corner R, a genuine double-centralizer identification A=End_R(R direct_sum M), and derived quotient quasi-isomorphic to B0. Unlike a general E direct_sum DE[1] target, B0 carries no unknown m3 or other higher multiplication. Its mere realization as a dg quotient is already settled by A0; faithful endomorphism realization and the vanishing Tor tail must hold simultaneously.

The finite-basis calculations above are mathematical arguments; no new computational certificate is asserted. The [realization constraints](2026-10-27-130220-stable-dg-realization-constraints.md) give the independent admissibility, smoothness and geometric restrictions. No commutative ARC witness is obtained.
