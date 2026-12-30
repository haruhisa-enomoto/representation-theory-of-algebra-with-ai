# A changed exceptional set and a coupled three-projector word

Date: 2026-10-10T01:07:00+09:00
Agent: /root/cotilting_construction; record assembled by /root
The universal-extension construction in section6 was proposed by `/root`;
the explicit algebra and its dimensions below were derived by this strand.
Status: `proved/agent` for the stated identities, positive constructions,
and all-power exclusion in section9. No independent audit or owner check.
The exact word has neither eventual test; it does not yield a GSC target.
Its ordinary realization interface is not claimed to have been completed.

## 1. Fixed conventions and the first changed set

Work over Q in D=Db(A25-mod), with its fixed enhanced structure, all
idempotents split, and Serre functor S. The source ordinary exceptional
triple (E,F,G) has only forward Ext² groups, of dimensions5,31,7.
Write B0=thick(E,F,G), P0={}^perp B0, j0:P0→D, r0=j0^R, and
Π0=j0r0=R_G R_F R_E. Each P_i below is a smooth proper admissible
phantom, equivalent to P0; its Serre functor is S_i=r_i S j_i.
Right mutation is R_Z=Cone(Id→Z⊗D RHom(-,Z))[-1]. Left mutation is
L_Z(X)=Cone(Z⊗RHom(Z,X)→X).

Set N=N_E=S^(-1)E[2], the already materialized ordinary module of dimension19.
The exceptional set (F,G,N) changes the phantom embedding. Its first
inverse-Serre table, in that order, is concentrated in degree4 and has
matrix

    [[67,384,1224],
     [13, 76, 243],
     [ 5, 31, 100]].

The upper-left four entries are the previous first-return table; the last
column in its first two rows comes from the completed second-return
E-column; the last row follows from SN=E[2] and Serre covariance.
Thus this changed set alone does not evade the existing degree-pure
conservative-return criterion at the second twist.

More generally a single adjacent helix replacement gives an equivalence
V:P0→P1 induced by R_N. If K01=r0j1, its actual comparison triangle is

    K01 V → Id_(P0) → X⊗D RHom_(P0)(-,X),   X=r0N.

The finite split-rank theorem therefore makes K01 and its right adjoint
conservative. Its left adjoint is conservative as well, by Serre
conjugation. This is a categorical obstruction to the most immediate
one-object replacement, not just an Euler computation.

## 2. A controlled mutation produces a two-degree block

Put

    Y=L_FG=Cone(F[-2]^7→G),
    Q=N_Y=S^(-1)Y[2]=L_(N_F)(N_G).

Here N_F=S^(-1)F[2] and N_G=S^(-1)G[2] are the existing ordinary modules.
The maps are the universal evaluation maps for the seven-dimensional
Ext² space; they are not arbitrary maps with the same class.
The mutated triple (E,Y,F) is exceptional. Its relevant Hom complex is

    RHom(E,Y)=Q[-2]^31 ⊕ Q[-3]^35.                 (1)

Indeed applying RHom(E,-) to F[-2]^7→G→Y gives a map from
Q[-4]^35 to Q[-2]^31. That map is zero in D(Q), and its cone gives (1).
The reverse Hom complex vanishes. The same formulas hold for (N,Q), by
applying S^(-1)[2] to both arguments.

Starting from the full semiorthogonal decomposition

    D=<E,Y,F,P0>,

rotate E and then Y to the right with the ambient inverse Serre functor.
This gives

    D=<F,P0,N,Q>.

Mutating P0 successively across N and Q gives decompositions

    D=<Y,F,N,P1>,      D=<F,N,Q,P2>.

Thus B1=thick(Y,F,N)=thick(F,G,N), B2=thick(F,N,Q), and
P_i={}^perp B_i. Let V1=R_N|P0:P0→P1 and V2=R_Q|P1:P1→P2.
Both are mutation equivalences. The ordered replacement is crucial: this
is not a claim that an arbitrary pair of changed modules is exceptional.

The outside block

    C=thick(N,Q)

is equivalent to the perfect category of the two-vertex graded Kronecker
algebra with31 arrows of degree2 and35 arrows of degree3, and no reverse
arrows. There are no two composable radical arrows, so a strictly unital
minimal A-infinity model has no higher radical products. The displayed
model is therefore formal. A single shift cannot put all its arrows in
one degree. The original ordinary-derived-hereditary argument consequently
does not directly apply. Section6 supplies a different ordinary model,
which has global dimension2 rather than1.

For reference the changed exceptional triple (F,N,Q) has forward Hom
complexes

    RHom(F,N)=Q[-2]^23,
    RHom(N,Q)=Q[-2]^31 ⊕ Q[-3]^35,
    RHom(F,Q)=Q[-2]^384 ⊕ Q[-3]^469.

All backward Hom complexes vanish. The last formula follows from the
known first inverse-Serre table and the triangle defining Q. Composition
through N is zero by degrees. These assertions involve the actual
mutation triangle and previously computed Hom groups; no new QPA run
was used.

## 3. A general two-projector/one-Serre obstruction

This obstruction does not require the particular block C. For any two
admissible smooth proper subcategories P0,P2 with right projectors Π0,Π2,
consider W=Π0Π2 S. Put K=r0j2:P2→P0 and L=K^L=l2j0, where l2=j2^L.
The return of W on P0 is

    U=r0 W j0=K S_2 L.                            (2)

The identity r2 S j0=S_2 l2j0 follows directly from Serre duality.
For every Z∈P0,

    RHom(Z,UZ)=RHom(LZ,S_2LZ)=D RHom(LZ,LZ).

Consequently ker U=ker L. Also im U⊂im K and ker L∩im K=0:
if KZ lies in ker L, adjunction identifies its identity with an element
of RHom(LKZ,Z)=0. If U²Z=0, then UZ∈ker L∩im K, so UZ=0.
Therefore

    ker U²=ker U.

Writing W=j0f gives W^n=j0U^(n-1)f for n≥1, hence
ker W³=ker W². The previously established actual-adjunction stabilization
lemma says that an eventual counit for W then forces the eventual unit.
If the corresponding ordinary word has a finite right regular dimension,
it therefore has a finite left regular dimension too. For the reverse implication there is an equally explicit stabilization
argument. Serre conjugation gives K^R=S_2 L S_0^(-1), so

    U^R=K L S_0^(-1).

Adjunction gives ker(KL)=ker L. If a value KZ of U^R lies in
ker(L S_0^(-1)), then

    RHom(S_0^(-1)KZ,KZ)=RHom(L S_0^(-1)KZ,Z)=0.

Its left side is D RHom(KZ,KZ), forcing KZ=0. Thus
ker((U^R)^2)=ker(U^R). The factorization
(W^R)^n=f^R(U^R)^(n-1)r0 and application of r0 imply stabilization of
ambient adjoint kernels by the second power as well. Applying the same
actual-adjunction stabilization lemma to W^R now proves the reverse
finite-side implication. No faithfulness of f^R is needed.

This excludes the two-projector, one-Serre design before testing C.
A cyclic change of starting position merely changes the same finite
cyclic ordinary construction. The result does not address two Serre
stages or three genuinely different projector placements.

## 4. The three-projector design and its exact kernel tests

Use the three embeddings above and set

    W=Π0Π1Π2 S,       K_ij=r_i j_j,
    B=K_01 K_12:P2→P0,       L_20=K_02^L:P0→P2.

The adjacent comparisons satisfy

    K_01 V1 → Id_(P0) → X⊗D RHom_(P0)(-,X),
    K_12 V2 → Id_(P1) → Z⊗D RHom_(P1)(-,Z),  Z=r1Q.

Thus K_01,K_12 and their left and right adjoints are conservative by the
split-rank theorem. In particular B and B^R are conservative. The actual
return on P0 and its actual right adjoint are

    U=B S_2 L_20,
    U^R=K_02 S_2^(-1) B^R.                       (3)

It follows that

    ker U=ker L_20,
    ker U^R=(S_2^(-1)B^R)^(-1)(ker K_02).         (4)

These are different categorical tests. The adjoint comparison K_02 has
not been replaced by its class or by B. The Serre-sandwich proof from
section3 would require B=K_02, which is not established and does not
follow from adjacent mutation equivalences.

Let V=V2V1:P0→P2 and b:C→D. The nonadjacent comparison has the actual
triangle

    K_02 V = r0 R_C j0 → Id_(P0) → F_C F_C^L,
    F_C=r0b,                 F_C^L=b^Lj0.        (5)

Its correction factors through the whole graded two-object block C.
The31/35 arrow differential supplies the coupling; (5) is not a displayed
direct sum of rank-one corrections. The kernel of K_02 is equivalent,
via V, to the kernel of the leftmost functor in (5). The kernel of L_20
is the corresponding left-adjoint comparison problem. Formula(3) alone does not give a nonzero kernel or an eventually killed
seed. Section9 decides these comparisons for the concrete changed set:
both kernels are zero.

The actual transported mutation seed categories simplify without losing
maps. Put

    Ctot=thick(B0,B1,B2)=thick(E,F,G,N,Q).

The forward seeds of the three blocks generate
thick(B0,Π0B1,Π0Π1B2)=Ctot, by their mutation triangles. Their backward
counterparts generate S^(-1)Ctot by the adjoint triangles. Thus the
unshifted word tests are exactly

    forward:  W^a Ctot=0 for one common a,
    adjoint: (W^R)^b S^(-1)Ctot=0 for one common b.               (6)

Write f=r0Π1Π2 S, so W=j0f. The tests can equivalently be made entirely
on P0 using U^(a-1)f(Ctot) and (U^R)^b r0(S^(-1)Ctot), allowing a
one-step adjustment of the exponent. For the backward equivalence use
(W^R)^n=f^R(U^R)^(n-1)r0 and apply r0 for the converse; no conservativity
of f^R is assumed.

This is a concrete coupled detector for a changed exceptional set. Its
ordinary realization remains conditional on section7. The additional
finite-block argument in section9 excludes the word before completing
that realization.

## 5. Why inserting an extra mutation is not an ordinary realization

The exceptional complex Q has H⁰=N_G and H¹=N_F^7. It is not a shifted
ordinary module in the original heart. The braid identity

    R_(N_F) R_Q = R_(N_G) R_(N_F)

realizes a composite using ordinary modules, but it cannot be inverted:
a mutation is not an ambient autoequivalence. Inserting the N_F stage
changes the word. In the immediate whole-projector arrangement it
completes the rotated original block and returns to a single extra
mutation of a Serre functor, already covered by the split-rank obstruction.
The same issue occurs for Y. Claim30 in its current ordinary-module form
does not by itself realize either isolated R_Y or R_Q.

## 6. An explicit ordinary1153-dimensional model of the coupled block

This construction was proposed by the lead. Set A0=N, V0=Q[2], r=31,s=35.
Then RHom(A0,V0)=Q^r⊕Q[-1]^s and RHom(V0,A0)=0. Form the universal
extension triangle

    V0^s → T → A0 → V0[1]^s.                    (7)

The last map corresponds to a basis of Ext¹(A0,V0). Applying the Hom
functors to (7), its universal connecting map is an isomorphism Q^s→Q^s.
It follows that

    Hom(T,V0)=Q^r,       Hom(V0,T)=Q^s,
    End(T)=Q⊕Q^(rs),     End(V0)=Q,

and every nonzero-degree Hom between T and V0 vanishes. The negative
vanishing also follows from the same triangles, since the pair(A0,V0)
has no negative Hom and (7) is an extension. T⊕V0 generates C by (7),
so it is a tilting generator of C.

Every map T→V0 factors through T→A0, and every map V0→T factors through
the first arrow of(7). Thus V0→T→V0 is zero. The rs compositions
T→V0→T form an independent basis of the radical of End(T), by the
injective Hom(T,V0^s)→End(T) segment. They square to zero. In particular
T is indecomposable. Up to the standard End/opposite convention, the
ordinary end algebra has two vertices t,v, r arrows t→v, s arrows v→t,
and all paths v→t→v zero. Its basis consists of two identities, r+s
arrows, and rs remaining length-two paths. Therefore

    dim End(T⊕V0)=2+r+s+rs=1153.

This algebra has global dimension2. With the displayed right-module
path convention, rad P_t=P_v^r, while rad P_v=S_t^s. Hence pd S_t=1
and pd S_v=2. This proves the upper bound and equality because r,s>0.
This ordinary model makes the coupled block finite and explicit; it is
not hereditary, and its embedding C→D is still a perfect complex of
bimodules rather than an established ordinary degree-zero bimodule.

## 7. A common derived-equivalent heart for every word stage

A backward HRS tilt puts every required stage object into one common
heart up to individual shifts. Take the torsion pair(T,Ft) whose torsion
class is the smallest torsion class containing N_F. Its torsion-free
class consists of modules M with Hom(N_F,M)=0. The existing degree table
gives

    F,G,N_E,N_G ∈Ft,       N_F∈T.

For N_E,N_G this follows from Serre covariance and ordinary Hom(F,E)=
Hom(F,G)=0; for the original F,G it follows from
RHom(N_F,X)=D RHom(X,F)[−2]. Since H⁰(Q)=N_G and H¹(Q)=N_F^7,
the backward tilted heart

    H=<Ft,T[−1]>

contains F,G,N_E,N_G,Q. The actual triangle N_G→Q→N_F[−1]^7 is its
extension presentation in H.

The lead proposed checking the remaining original object E by the full
Hom evaluation. The exact rational QPA calculation gives

    dim Hom(N_F,E)=5,
    evaluation N_F^5→E is surjective,
    image dimension vector=(3,2,1)=dim_vector(E).

Thus E∈Fac(N_F)⊂T, and E[−1]∈H. The projector Π0 can use
(E[−1],F,G); Π1 can use(F,G,N_E), since B1=thick(F,G,N_E);
and Π2 uses(F,N_E,Q). A mutation is unchanged by an individual shift
of its exceptional object. Therefore every actual stage object of the
three-projector word belongs to this common H. The auxiliary complex Y
is not itself needed as a separate stage.

Moreover the realization of H is a derived equivalence. This positive
step was identified by the lead. For every ordinary projective P_i,
Serre covariance gives

    Hom(N_F,P_i)=Hom(F,S P_i[−2])=0,
    Ext¹(N_F,P_i)=Hom(F,S P_i[−1])=0,

because S P_i is an ordinary injective. In particular all projectives
belong to Ft, so mod A=Fac(Ft): this is a cotilting torsion pair.
Chen–Han–Zhou, *Derived equivalences via HRS-tilting*,
[arXiv:1804.05629v2](https://arxiv.org/abs/1804.05629v2), Theorem A and its
cotilting specialization, prove the realization equivalence. Exact local
locators are `references/items/arxiv/1804.05629v2/source/arxiv-source.tex`,
lines84–95 and583–599. Their standard heart is <Ft[1],T>; our H is that
heart shifted[−1], so composing the standard realization with the shift
gives the required equivalence Db(H)→D. The cited v2 identity and source
were checked during this construction; no different HRS convention is
being silently used.

The finite-projective-generator question for this heart is decided negatively in the companion [torsion-class argument](2026-10-10-010700-the-common-tilted-heart-has-no-finite-generator.md). Its sink quotient is a four-arrow Kronecker brick with negative Euler self-pairing; exact quotient descent and Asai's finite-generator criterion show that Tors(N_F) is not functorially finite. Consequently H has no finite generator. The simultaneous placement and derived realization above remain valid, but this heart cannot itself be mod Λ for a finite-dimensional algebra. Other hearts and enlargements are not excluded by this result. Section9 separately excludes the three-projector word, regardless of its realization.

## 8. Finite computation provenance and current scope

The only new QPA calculation in this note is the five-map evaluation in
section7. Program `experiments/gorenstein-symmetry-counterexample/check_liu_shen_nf_to_e_evaluation.py` contains the complete copied
A25 presentation and original E,F,G matrices; it imports no experiment.
It reads N_F from the previously certified six-module rational bundle
`higher_serre_modules.json`, SHA256

    d011cf6373d12a095bb499984b95c6ef0d89ae886bb13170c589b6012ae2a9bf.

The existing session preflight passed for qpa-rust0.1.0. The program
constructs all five QPA Hom-basis maps, their evaluation from a QPA direct
sum, and the actual QPA image and surjectivity test. The output
`data/gorenstein-symmetry-counterexample/liu_shen_nf_to_e_evaluation.json` retains all five Hom-basis vertex matrices and
the evaluation matrix, with the input hash and engine version. It took
0.074 seconds over Q and is finished. The established finite scope is
exactly the Hom dimension and this epimorphism; no torsion-class census,
new higher Ext table, endomorphism-algebra allocation, or regular
injective resolution was run.

The categorical results in sections1–6 and the heart deductions are
constructing-agent arguments, not independently audited or owner-checked.
The two-projector theorem is a completed obstruction. The three-projector
word has explicit nonadjacent kernels and actual transported seed tests;
section9 subsequently proves both tests fail. The particular common heart has no finite generator by the companion note; an ordinary realization through a different construction remains open.

## 9. The concrete nonadjacent kernels are zero

The lead requested a finite categorical detector after section4. The
orthogonal conventions matter:

    ker K_02=P2∩B0,
    ker L_20=P0∩S^(-1)B2.

In particular the second intersection is not P0∩B2. Applying S transports
it equivalently to B0^perp∩B2, since S(P0)=B0^perp.

### The kernel of K_02

An object Z∈P2∩B0 satisfies RHom(Z,N)=0. On B0 the coefficient module
RHom(-,N) has values Q[-2] of dimensions100,23,4 at E,F,G respectively.
The original formal model of B0 has its radical in degree2. In a minimal
strictly unital model all coefficient actions vanish by degrees: an
operation with n radical arrows on a degree2 coefficient has output
degree2+2n+1−n=n+3>2. Thus this right module is a direct sum of shifts of
all three simple augmentation modules, with each occurring positively.

Consequently RHom(Z,N)=0 implies RHom(Z,S_i)=0 for all augmentation
simples and all shifts. The finite radical filtration of the regular
B0-module then gives RHom(Z,B0)=0. Since Z is perfect, B0 generates its
perfect category, and its identity must vanish. Thus Z=0 and K_02 is
conservative.

### The kernel of L_20 and both finite test complexes

Write C=thick(N,Q), with its formal two-object model from section2.
Within B2=<F,C>, the condition RHom(F,Z')=0 identifies Z' uniquely up to
isomorphism with L_F Z for Z∈C; this is the usual left-mutation equivalence
C→F^perp∩B2. This reduction is a mutation equivalence, not the false
assertion that F^perp∩B2 literally equals C.

The two remaining tests for Z'∈B0^perp are the actual complexes

    D_G(Z)=RHom(G,Z),
    D_E(Z)=Cone(RHom(E,F)⊗RHom(F,Z) → RHom(E,Z)),                (8)

where the second arrow is composition. The first identity uses
RHom(G,F)=0. This derives both tests before passing to numerical values.

The first coefficient module M_G=RHom(G,-)|C has values

    M_G(N)=Q[-2]^4,
    M_G(Q)=Q[-2]^76 ⊕ Q[-3]^91.                              (9)

The only radical arrows of C have degrees2 and3 and go from N to Q.
A binary coefficient action from degree2 or3 would land in degree at
least4, where (9) is zero. There are no composable pairs of radical arrows,
so higher module operations on two or more radical inputs are absent;
strict units remove the remaining higher terms. Thus M_G is formal and
semisimple, with full support on both vertices.

For completeness the coefficient module for (8)'s second test has values

    D_E(N)=Q[-2]^100 ⊕ Q[-3]^115,
    D_E(Q)=Q[-2]^1647 ⊕ Q[-3]^3936 ⊕ Q[-4]^2345.              (10)

The map in(8) is actually zero in the derived category of C-coefficient
modules, not just zero on their cohomology at the two objects. Both
RHom(F,-)|C and RHom(E,-)|C are formal semisimple by the same argument as
(9). Its source, after tensoring with RHom(E,F)=Q[-2]^5, has cohomology in
degrees4,5, while its target has cohomology in degrees2,3. A degree-zero
minimal A-infinity module morphism has no object component. A one-arrow
component has degree−1 and would send a source of degree at least4 and
an arrow of degree at least2 to degree at least5, again absent in the
target. Longer radical components are impossible. The morphism is zero,
and its split cone gives(10), including3936=2016+5·384 and2345=5·469.

Either (9) or (10) is already a conservative coefficient module on C.
Here is a direct proof for(9). If a perfect right C-module Z tensors to
zero with M_G, then it tensors to zero with both simple left augmentation
modules, since both appear as shifted direct summands of M_G. It therefore
tensors to zero with C_0 and with the radical of C, which is a semisimple
left module. The radical triangle then implies Z tensor_C^L C=Z=0.
This proves conservativity without assuming a hereditary ordinary model.
The detector can also be written explicitly on the1153-dimensional
ordinary model. Use covariant representations of the Hom category on
(T,V0), fixing the opposite convention this way. Let L_t,L_v be its two
simples. Let J have vector spaces J(T)=Q^35 and J(V0)=Q, with the35
arrows V0→T acting as the standard basis inclusions and all31 arrows
T→V0 acting as zero. The relations are satisfied, and

    0→L_t^35→J→L_v→0.                           (11)

The simple coefficient at N transports to L_t. The simple coefficient
at Q transports to J[2]: applying that coefficient to the universal
extension triangle gives values Q[2]^35 at T and Q[2] at V0, with exactly
the indicated maps. Its cohomology is in one degree, so this is an actual
ordinary module with a shift, not just a dimension-vector identification.
Hence the complete G-detector on the ordinary model is

    M_G ≃ J^76 ⊕ J[−1]^91 ⊕ L_t[−2]^4.          (12)

Similarly the E-detector is

    M_E ≃ J^1647 ⊕ J[−1]^3936 ⊕ J[−2]^2345
                 ⊕ L_t[−2]^100 ⊕ L_t[−3]^115.  (13)

If a perfect right module tensors to zero with(12), it tensors to zero
with J and L_t; (11) then gives zero tensor with L_v. The regular algebra
has a finite filtration by these simples, so the perfect module is zero.
This is a finite ordinary1153-dimensional-algebra detector with explicit
coefficient modules and maps. No large ordinary End matrix was needed.

Thus D_G(Z)=0 forces Z=0, so B0^perp∩B2=0. Consequently L_20 is
conservative. By Serre conjugation its right adjoint K_02 is conservative
as well, consistent with the direct first argument.

### Both transported tests fail at every power

All factors in U=B S_2 L_20 and U^R=K_02 S_2^(-1)B^R are now
conservative. Write W=j0f as in section4. Since r0f^R=U^R is
conservative, f^R is conservative. For every n≥1,

    (W^R)^n=f^R(U^R)^(n-1)r0,
    ker((W^R)^n)=ker r0=B0.

The backward transported seed category S^(-1)Ctot contains
S^(-1)E=N[−2]. Its projection r0N is the already established nonzero
phantom object X used in the earlier mixed-word construction. Therefore
this seed survives every adjoint power. The adjoint test in(6) fails.

The forward kernels also stabilize immediately:
W^n=j0U^(n-1)f and U is conservative, so ker W^n=ker f for all n≥1.
If the forward test in(6) held, its actual eventual counit together with
this stabilization would force the eventual unit by the existing
actual-adjunction stabilization lemma. That would make the adjoint test
hold, contrary to the surviving N[−2] seed. Hence the forward test fails
too. These are all-power categorical nontermination proofs.

Accordingly any ordinary realization with precisely these transported
regular-side tests has both regular injective dimensions infinite. The
heart and1153-dimensional block are positive reusable constructions,
but this particular changed-set word is closed as a GSC target. This
conclusion does not exclude other changed exceptional sets or other
coupled words whose coefficient detectors have nonzero actions.

The [computation manifest](../../../results/gorenstein-symmetry-counterexample/liu-shen-nf-heart-tests.md) supplies the exact finite scopes and replay commands. The object Q itself now has an [actual projective model](2026-10-10-010700-exact-projective-model-of-the-mutated-object.md).
