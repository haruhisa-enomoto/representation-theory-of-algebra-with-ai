# Regular-row injective syzygies expose the reverse source

Correction (2026-10-15T08:18:11+09:00): [DB handedness and replacement arguments](2026-10-15-081811-correct-dual-dimension-vectors-and-retain-column-exclusions.md) correct the dual dimension vectors used below. The historical argument is retained here.

Date: 2026-10-15T07:19:17+09:00
Agent: assistant (pi)
Status: proved/agent; not independently audited or owner-checked.
Scope: a source-summand test for arbitrary regular-row B-coefficients,
a uniform radical-square-zero exclusion, and the changed Q_B source.
No counterexample or qualifying finite regular side is obtained.

The [independent-lift exclusion](2026-10-15-070043-independent-regular-row-lifts-retain-a-simple-syzygy.md)
does not require a common right regular parameter after all. A direct
projection in the SECOND injective syzygy exposes the reverse-arrow
projective source. The argument retains its module actions and covers
the two-parameter attempt that initially escaped the perfect-source quotient.
The older proofs retain their constructing-agent provenance; no independent
audit is supplied here.

## 1. Context and a general split-source lemma

Use the regular-row data of claim123 over any field, with right modules
and traversal-order products:

    S=k(0 --a_0,a_1--> 1 --b--> 0)/(ba_0,ba_1),
    B=S/(a_1b),       C=B/(a_0b),
    K=w(N)⊕v(N),     a_0v=w, a_1v=wΦ, bK=0,
    M=K⊕kx,         h(x)=a_1b, h(K)=0,
    xa_i=w(u_i),     bx=v(n),       Φn=u_1b.

Here N is a finite right B-module, Φ∈End_B(N), u_i∈Ne_1 and
n∈(soc N)e_0. Let A=[[S,S],[M,S]], with its actual pairings. Write
Q_i=e_iA and P_i=f_iA, with lower arrows c_i,d and forward bridges g,τ.
In particular dx=v(n), c_0v=w and c_1v=wΦ.

Put I_1=D(Ae_1), s=dim Ne_1>0. Suppose

    Φ(Ne_1)=0.

If π:N→T and ι:T→N are B-linear maps with

    πι=1_T,       π(n)=0,       Φι=0,

then

    bar T^s is a direct summand of Ω_A² I_1.               (1)

A bar means upper inflation through A→B. No assumption that N factors
through C is used in (1).

### The actual cover, inclusion and projection

The left socle of Ae_1 has w(Ne_1) at f_0 and possibly a subspace of
span{a_0,a_1} at e_0. Thus the minimal cover of I_1 is

    Q_0^a⊕P_0^s→I_1,       0≤a≤2.

The lower generators are dual to w(Ne_1). Their c_0-images are a basis
of D(v(Ne_1)), while their c_1-images are zero because Φ(Ne_1)=0.
Consequently the s vectors c_1 in the selected P_0 copies lie in the
cover kernel Z and are independent top vectors at f_1. No selected
P_0 identity coefficient can occur in Z. Its remaining lower f_0
components are cycles, whose c_i-products vanish. An incoming τ-image
from a negative upper component vanishes; from a Q_0 component it stays
in that Q_0 component and cannot reach a selected lower c_1 vector.

Select the resulting P_1^s in the minimal cover of Z. Each maps its
negative part v(N) to w(ΦN). Hence v(ι(T)) is in the second kernel.
There is an A-linear map

    rad P_1→bar T,       v(z)↦π(z),       d↦0.             (2)

Indeed rad P_1 consists of v(N) and kd. Its only incoming primitive
product is dx=v(n), killed by π; dc_i=0 and dw(N)=0. The right B-action
commutes with π, and the forward bridges kill v(N). These are all
radical generator actions.

On the whole second kernel, projection to any selected P_1 coordinate
lands in rad P_1 by minimality. Compose it with (2). The inclusion
z↦v(ι(z)) is its section because Φι=0. Different selected copies give
orthogonal sections and retractions. This proves (1).

## 2. A recurring reverse-arrow source

Let V=e_1B=e_1C as a right module, with basis q at 1 and qb at 0.
In every regular-row context there is an actual exact sequence

    0→bar N→P_1 --τ--> Q_1→bar V→0.                      (3)

The kernel of Q_1→bar V is spanned by τ,bg. Multiplication by τ is
injective on the lower S-part of P_1 and kills precisely v(N), since
h(K)=0. Both covers are minimal. Thus

    Ω² bar V≅bar N.                                      (4)

Whenever V is a direct summand of N, (4) makes bar V recur in its own
second syzygy, proving pd_A bar V=∞. This is a module recurrence, not
a conclusion from a numerical resolution prefix.

## 3. The radical-square-zero right family

Assume additionally

    N(a_0b)=0,       Ne_1b≠0,       n∉Ne_1b,
    Φ(Ne_1)=0.                                           (5)

Then both regular injective dimensions of A are infinite. This allows
arbitrary right C-modules, arbitrary regular parameters and arbitrary
compatible primitive lifts; no perfect-source hypothesis is required.

To prove this, split the b-action. Since C is radical-square-zero,
the images of both a_i lie in ker b, and im b lies in their common
kernel. A complement U to ker b in Ne_1 maps isomorphically onto Ne_1b.
Choose a complement to Ne_1b in Ne_0 containing n. Such a complement
exists by (5), and n remains a simple vector because it is in the socle.
These choices give the actual right-module decomposition

    N=V^v⊕N',       v=rank b>0,       n∈N',

with b=0 on N'. Thus projection onto V^v kills n. Also Φ kills that
summand, since it kills Ne_1 and is B-linear. Equation (1) puts
bar V^(vs) into Ω²I_1. Equations (3)–(4) give pd I_1=∞ and hence

    id(_A A)=∞.                                          (6)

For the opposite side, n supplies a right socle vector at 0. If N also
has socle at 1, the sincere-socle argument of claim89 applies: the left
dimension vectors (4,2) of DB and (dim N,dim N) of K rule out the
required identification with E[-1]. Claim88 gives id(A_A)=∞.

Otherwise b:Ne_1→Ne_0 is injective, and the radical-square-zero
relations force Na_0=Na_1=0. Writing r=dim Ne_0, s=dim Ne_1, the
condition n∉Ne_1b gives r>s≥1. These are exactly the hypotheses of
the opposite one-arrow window in Section 5 of the preceding note:
left multiplication by b^op injects V into the larger U, all reverse
arrows kill the negative kernel, and the indecomposable dual at vertex1
would require negative-top multiplicity one rather than r≥2. That
argument uses r>s, not the earlier source parameter μ. It proves
id(A_A)=∞ here as well.

In particular Φn≠0 together with Φ(Ne_1)=0 automatically implies
both n∉Ne_1b and Ne_1b≠0, by Φn=u_1b. This subsumes the preceding
independent-lift exclusion, including its reverse-only case.

## 4. The Loewy-three Q_B cannot be imported as a perfect source

The general projection (1) also supplies a mandatory source test outside
C. Here it rules out a different attempted coefficient N=Q_B⊕L_0.
Its actual right Q_B has p_0,p_1,c at 0 and z_0,z_1,z_2 at 1, with

    p_0a_0=z_0,       p_0a_1=p_1a_0=z_1,
    p_1a_1=z_2,       z_0b=c,

and all other radical actions zero. In a REGULAR-row context, Q_B is
not supplied with the finite resolution previously constructed for the
different injective-left kernel.

In fact, if Q_B is a summand of the current N, then

    pd_A bar V=pd_A bar Q_B=∞.                            (7)

Let R_∞ have dimension (1,1), a_0=0,a_1=1,b=0. It always has the
actual minimal resolution

    0→P_1 --(τ,-c_0)--> Q_1⊕P_0 --(a_0,g)--> Q_0→bar R_∞→0. (8)

Its composite is zero. The negative part of the first map is -1_N,
and its lower S-part is injective through τ. In the last cokernel,
a_0b is killed by a_0 and a_1b by gx; the result is exactly R_∞.
The remaining middle kernel is w(N) and the two lower vectors generated
by (τ,-c_0), proving exactness, just as in the finite-source construction.

Inside Q_B the span of z_0,c is V. The quotient J_∞ has dimension
(2,2), a_1 the identity and a_0 a single nilpotent Jordan block. It has
a filtration with two factors R_∞. Hence pd bar J_∞≤2 by (8), and

    0→bar V→bar Q_B→bar J_∞→0.                            (9)

If pd bar V=d were finite, (4) and the Q_B summand of N would give
d≥2 and pd bar Q_B≤d-2. Equation (9) would then imply

    d≤max{pd bar Q_B,pd bar J_∞-1}≤max{d-2,1}<d.

Thus V has infinite pd; (9) proves the same for Q_B, giving (7).

Take n as the L_0 generator, set Φn=c and ΦQ_B=0, and use
u_0=z_2,u_1=z_0. These are compatible actual lifts with a nonzero right
a_0b-action, Φ(Ne_1)=0 and π_Q(n)=0. Equation (1) makes Q_B mandatory
in the injective resolution, so the left regular dimension is infinite.
The right socle is sincere, giving opposite infinity as above. The new
ordinary dimension is36, not the older injective-left dimension43.

## 5. Scope of the probes and the remaining boundary

The two-regular-parameter input

    N=R_1⊕R_2⊕L_0⊕e_1B over GF(5),
    Φr_0=Φr_1=n, Φn=s, Φz_i=Φq=Φs=0,
    u_0=z_0, u_1=z_1+q,

has dimension36 and satisfies (5). Its actual R_1,R_2 both have pd2,
but it has both regular dimensions infinite by Section 3. The exact
QPA prefix gave right injectives [None,None,1,2] and opposite injectives
[2,2,None,None] through five. Decomposing a small injective-kernel
summand then exposed a reverse-source profile and an actual S_0-isomorphic
summand in its second syzygy. Those diagnostics guided (1), but are not
the evidence for the all-field theorem.

The regular-left Q_B⊕L_0 input of Section 4 was also constructed over
GF(5). Its Q_B pd was unresolved through six, and right injectives gave
[None,None,1,2] through five. Section 4, not the prefix, now excludes it.
No opposite prefix was run for this input.

A different dimension32 input N=R_1⊕R_2⊕L_0 has b=0, Φr_i=n,
Φn=Φz_i=0, u_0=z_0,u_1=z_1. It lies outside (5) because Ne_1b=0.
Both source pds are two; both injective lists through five have the same
bounded pattern above. This input has no finite regular certificate,
and is not classified by this note. Nonzero Φ-actions on Ne_1 are also
outside the stated source projection.

All probes used QPA0.2.1 over GF(5), after the recorded passing preflight.
The actual presentations and exact JSONL outputs are in
`.research-scratch/gorenstein-symmetry-counterexample/2026-10-15-independent-regular-lifts/`.
No data/ files were produced. No infinity statement here is inferred
from a bounded unknown or an unchecked dimension-vector identification.

## Canonical implications

Strengthen claim123 by the general split-source test (1) and replace its
one-parameter independent-lift exclusion by the stronger full C-coefficient
exclusion (5). Preserve the previous quotient argument and opposite
cell-window proof with their provenance. Record the changed regular-left
Q_B⊕L_0 input as closed, not as a transfer of the older perfect Q_B.

The two-parameter b=0 continuation and cases with nonzero Φ(Ne_1) remain
unresolved. No qualifying finite regular side or goal-task completion is
established.
