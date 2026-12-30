# Finite-id regular duals split off the self-injective factor

Date: 2026-09-14T06:26:27+09:00
Agent: /root
Status: proved/agent

Let A be a nonzero finite-dimensional algebra over any field k.
Use finite left modules, W=DA, and

    E=Hom_A(W,A),       (a h b)(w)=h(w a)b.

Regular duality changes the module side. No splitness, basicness,
grading, or finiteness of a finitistic dimension is assumed.

## 1. The structural statement

Without any Ext hypothesis, the following are equivalent:

    E is injective as a right A-module;                    (1)
    A=B times C, where B is self-injective and
       Hom_C(DC,C)=0.                                     (2)

Either factor may be zero. In (2), B is exactly the trace of W
in A on either side, and C has no nonzero projective-injective
modules. Condition (2) also makes E projective-injective on
both sides. Thus left and right injectivity of this particular
canonical bimodule are equivalent, as conclusions of the theorem,
not an assumed symmetry.

Under the full Tachikawa hypothesis, the following additional
conditions are equivalent to (1)--(2):

    id(E_A)<infinity;                                     (3)
    id(_A E)<infinity.                                    (4)

In that case C inherits

    Ext_C^i(DC,C)=0 for every i>=0, including Hom.          (5)

For connected A satisfying the full hypothesis, this gives the
following necessary condition for a counterexample:

    either E=0, or both one-sided injective dimensions
    of E are infinite.                                   (6)

In particular, finite injective dimension of E has not proved
the conjecture: it still leaves the possible factor (5), and
that finiteness has not itself been established universally.

## 2. Full vanishing turns finite injective dimension into injectivity

Assume Ext_A^{>0}(W,A)=0 and id(E_A)<=d<infinity, with d>=0.
Dualizing a projective resolution of W gives an exact sequence

    0->E->P_0*->P_1*->P_2*->...                           (7)

of right modules, with every P_i* projective. Write C_0=E and
0->C_i->P_i*->C_(i+1)->0 for its successive short exact sequences.
Source dimension shifting gives

    Ext_(Aop)^1(C_1,E)=Ext_(Aop)^(d+1)(C_(d+1),E)=0.

For d=0 the equality requires no shifting. The first sequence
in (7) therefore splits, and E is projective as a right module.

Now DE is a left injective module of finite projective dimension.
It belongs to add(W), so full Tachikawa vanishing gives
Ext_A^{>0}(DE,A)=0. A finite module of finite projective dimension
and with all positive regular Ext zero is projective. Indeed,
if its minimal projective resolution ended in nonzero degree t,
vanishing of Ext^t would split its last differential after
regular duality, contradicting minimality. Thus DE is projective,
and E is injective on the right. This proves (3) implies (1).

The zero module causes no exception: use an integer bound d>=0
rather than a particular convention for its homological dimension.
The left-side assertion will follow by opposition after proving
the unconditional structural statement.

## 3. An injective regular dual splits evaluation

Assume only that E_A is injective. For a projective cover
pi:P_0->W, its dual is a monomorphism

    pi*:E->P_0*.

It splits by injectivity, so E is also projective. Dualizing
the splitting and using naturality of evaluation gives

    P_0 --pi--> W --delta_W--> W**=E*,

whose composite is a split epimorphism. Hence delta_W is
surjective. Its target P=E* is projective, so delta_W splits:

    W=P direct_sum K,       K=ker delta_W,       K*=0.     (8)

The last equality follows since delta_W* is an isomorphism:
the identity delta_W* delta_E=id_E and projectivity of E
show this directly. Both P and K are injective, being
summands of W, and P is projective-injective.

Moreover add(P) contains every finite projective-injective
left module. Each indecomposable injective occurs in W; a
projective-injective cannot occur in K because K*=0.

Let nu=DA tensor_A -, the equivalence from finite projectives
to finite injectives. We have

    nu(P)=D(P*)=DE.

This is projective-injective since E is both injective and
projective. It follows that nu sends add(P) into add(P).
On the finite set of indecomposable projective-injective
isomorphism classes it is injective, hence a permutation:

    nu(add(P))=add(P).                                   (9)

## 4. The trace idempotent is central

Let I be the trace of the right module W in A. The ordinary
evaluation-kernel identity is

    DK=A/I.                                             (10)

For completeness, duality sends the left-linear maps W->A
bijectively to the right-linear maps W->A. The annihilator
in A=DW of the intersection of the kernels of the former
maps is the sum of the images of their duals, namely I.
This proves (10). By (8), K is injective, so Q=A/I is
projective as a right A-module.

Choose a complete family of primitive orthogonal idempotents,
and let e be the sum of those e_i for which Ae_i is
projective-injective. Equation (9) shows

    Ae_i is injective iff e_i A is injective.            (11)

Indeed D(e_i A)=nu(Ae_i) is projective precisely when it is
in add(P), and (9) identifies its inverse image under nu.

Independently of (9), e_i belongs to the right trace I
exactly when e_i A is injective. If e_i belongs to the trace,
finitely many trace maps give an epimorphism from copies of W
onto e_i A, which splits because e_i A is projective.
The converse follows by realizing e_i A as a summand of
copies of W. Therefore e_i is in I exactly for the indices
occurring in e.

If e_i is not in I, the nonzero quotient e_i Q of e_i A is
projective. Since e_i A is indecomposable, the quotient map
splits only by being an isomorphism. Thus e_i I=0 for these
indices. For e_i in I one has e_i I=e_i A. Consequently

    I=eA,       (1-e)Ae=0.                              (12)

All modules in add(Ae)=add(P) are therefore annihilated on
the left by 1-e. By (9) this applies to
nu(Ae)=D(eA), giving eA(1-e)=0 as well. Thus e is central.

We obtain the actual algebra decomposition

    A=eAe times (1-e)A(1-e)=B times C.                   (13)

The regular B-module is projective-injective, so B is
self-injective. In the second factor the right trace is zero;
finite duality then gives Hom_C(DC,C)=0 on the left as well.
This proves (1) implies (2).

Conversely, in (2) the regular dual is the direct product of
Hom_B(DB,B) and zero. The first is projective over the
self-injective algebra B, hence injective, on both sides.
Thus (2) implies (1). Both traces are B, and C has no
projective-injective module since any such module would
supply a nonzero map DC->C.

Opposition preserves (2). Also D identifies Hom_A(DA,A)
with Hom_(Aop)(DA,A) as the corresponding bimodules: for a
right-linear dual g the actions are (a g b)(w)=a g(bw).
The full positive Ext hypothesis passes to Aop by finite
duality. Applying section 2 there proves (4) as well.
Finally all Hom and Ext groups split over (13), proving (5)
and the connected-algebra conclusion (6).

## 5. The canonical endomorphism algebra cannot acquire finite id

There is a further consequence for the existing endomorphism route.
For a finite generator-cogenerator M put

    Gamma=End_A(M)^op,        H=nu_A M,
    F=Hom_Gamma(D Gamma,Gamma).

The [bimodule comparison](2026-09-14-042602-the-endomorphism-tower-retains-both-dual-annihilators.md),
section 1, identifies F with Hom_A(H,M), with right Gamma
action by postcomposition. For every finite H, one has

    Hom_A(H,M) is right Gamma-injective
       iff H is A-projective.                           (14)

If H is projective, reduce to H=A. Then
Hom_A(A,M)=M=D Hom_A(M,DA) is right injective because
DA belongs to add(M). Conversely choose an epimorphism
P_0->H with P_0 projective. Injectivity splits
Hom_A(H,M)->Hom_A(P_0,M). Yoneda on add(M), using P_0
in add(M), realizes the retraction by a map H->P_0.
Since Hom_A(-,M) is faithful, their composite on H is the
identity. The epimorphism splits and H is projective.

For the canonical choice M=A direct_sum DA, H contains DA.
Thus (14) gives, without any Ext assumption,

    F is injective on the right iff A is self-injective.

Applying the same result to Aop, whose canonical endomorphism
algebra is Gammaop, gives the assertion on the left too.
If Gamma satisfies full Tachikawa vanishing, section 2
therefore implies

    A not self-injective
      => id(_Gamma F)=id(F_Gamma)=infinity.              (15)

In particular, in Claim 12's finite-pd propagation branch,
every new regular dual in a hypothetical counterexample's
canonical tower has infinite injective dimension on both
sides, even though its right projective dimension stays
bounded. Projectivity of these duals must not be confused
with projective-injectivity: in the right Yoneda convention
of (14), projective-injectives correspond to projective
original modules, not to injective original modules.

## Canonical implications

The finite-id route has an exact boundary. Under full
Tachikawa vanishing it splits off a self-injective factor
and leaves a factor whose canonical injective cogenerator
has regular Hom and all regular Ext zero. Neither existence
of finite id nor exclusion of that remaining factor is
proved. The canonical endomorphism tower does not provide
finite id for its new regular duals in a counterexample.

These are direct agent proofs, not owner-checked statements
or novelty-certified literature claims. Universal Tachikawa I
remains open.
