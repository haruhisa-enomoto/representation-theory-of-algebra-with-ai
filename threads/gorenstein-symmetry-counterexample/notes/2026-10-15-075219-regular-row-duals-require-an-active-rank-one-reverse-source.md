# Regular-row duals require an active rank-one reverse source

Date: 2026-10-15T07:52:19+09:00
Agent: assistant (pi)
Status: proved/agent; not independently audited or owner-checked.
Scope: all right C-coefficients with nonzero reverse action; a separate
perfect-source obstruction when that reverse action is zero.
No GSC counterexample or qualifying finite regular side is established.

Correction: the left DB dimension comparison in Section 3 is invalid.
[The explicit correction](2026-10-15-082301-right-preprojective-coefficients-force-infinite-regular-dimensions.md), Section 0, replaces it by the left-socle obstruction without changing the conclusions.

The [preceding source projection](2026-10-15-071917-regular-row-injective-syzygies-expose-the-reverse-source.md)
assumed Φ(Ne_1)=0. For the right projective V=e_1B, an actual diagonal
section removes that assumption altogether. Thus introducing a nonzero
or resonant Φ-action at vertex1 does not rescue the independent-lift
construction. A different factorization argument also excludes its
specified two-parameter b=0 replacement.

These are constructing-agent continuations. The cited proofs retain their
provenance and have not received an independent audit here.

## 1. Actual context and statement

Use right modules, traversal-order products, and any field k. Put

    S=k(0 --a_0,a_1--> 1 --b--> 0)/(ba_0,ba_1),
    B=S/(a_1b),       C=B/(a_0b).

For a finite right B-module N and Φ∈End_B(N), take

    K=w(N)⊕v(N),     a_0v(z)=w(z), a_1v(z)=w(Φz), bw(N)=0,
    M=K⊕kx,         h(x)=a_1b, h(K)=0,
    xa_i=w(u_i),     bx=v(n),       Φn=u_1b,

where u_i∈Ne_1 and n∈(soc N)e_0. Let A=[[S,S],[M,S]] with the
actual h-pairings. Denote its upper and lower right projectives by
Q_i=e_iA and P_i=f_iA. Lower arrows are c_0,c_1,d; forward bridges
are g,τ. Thus dx=v(n), gc_i=a_iτ, τd=bg, and xg=c_1d.
A bar denotes upper inflation through A→B.

There are two exclusions.

**Nonzero reverse action.** If N is a right C-module and Ne_1b≠0, then

    id(A_A)=∞.                                           (1)

The left regular dimension is also infinite unless

    dim Ne_1b=1 and 0≠n∈Ne_1b.                            (2)

No condition on Φ or the primitive lifts beyond the crossed identities
is imposed. Condition (2) is a necessary surviving case, NOT a finite-side
certificate.

**Zero reverse action with a perfect source.** Suppose

    N=W⊕L_0,       Nb=0,       Φ(Ne_1)=0,

where L_0 is the right simple at 0 and the upper inflated W is nonzero
and perfect over this same A. Then both regular dimensions are infinite,
for every compatible primitive lift. In particular this excludes the
two-parameter dimension32 input with W=R_1⊕R_2 over GF(5).

## 2. A diagonal section for arbitrary Φ

Put I_1=D(Ae_1), s=dim Ne_1. Assume there is a B-linear retraction

    π:N→V⊂N,       V=e_1B,       π(n)=0.                 (3)

Then

    bar V is a direct summand of Ω²I_1.                  (4)

This assertion allows arbitrary right B-actions, not just C-actions.
Since V⊂N, the actual recurrence Ω²bar V=bar N from the preceding
note makes bar V infinite-pd. Thus (3) forces id(_A A)=∞.

Here is the section, with Φ retained. Choose a basis q_1,...,q_s of
Ne_1 such that q_1 generates the selected V and π(q_1)=q, where q is
the standard generator of V. Write

    Φq_i=Σ_j p_ij q_j.

The lower part of the minimal cover Q_0^a⊕P_0^s→I_1 is indexed by
the dual basis of w(Ne_1). In its kernel Z, the following are independent
top vectors at f_1:

    F_i=c_(1,i)-Σ_j p_ji c_(0,j).                         (5)

Indeed dualizing Φ gives the transpose matrix. Their c_1-coefficients
cannot arise from incoming radical actions: the cover kernel has no
P_0 identity coefficient, lower cycles have zero c_i-products, and
upper negative components have zero τ-products. Q_0 components stay in
their own cover coordinates. Select the resulting P_1^s in a minimal
cover of Z.

On the selected negative parts the differential is

    (z_1,...,z_s)↦(Φz_j-Σ_i p_ji z_i)_j.                 (6)

Consequently the tuple (q_1,...,q_s) is a cycle. Its b-product is the
tuple (q_1b,...,q_sb). Define a map from bar V to the second kernel by

    q↦(v(q_i))_i,       qb↦(v(q_ib))_i,                  (7)

with zero coordinates in the other cover summands. Formula (6) vanishes
on both tuples because Φ is B-linear. The source relations hold:
(q_ib)a_j=0, and all forward bridges kill the negative kernel. Thus (7)
is an actual A-linear inclusion, not a dimension-vector identification.

Projection of the whole second kernel onto the first selected P_1
coordinate lands in rad P_1 by minimality. Compose it with

    rad P_1→bar V,       v(z)↦π(z),       d↦0.             (8)

This map is A-linear because its only problematic primitive action,
dx=v(n), is killed by (3). Its composite with (7) is the identity.
This proves (4). Notice that no individual q_i need span a Φ-stable
submodule. That was the missing feature in the resonant attempt.

## 3. Cartan and opposite-side constraints

Put r=dim Ne_0, s=dim Ne_1. The actual right Cartan matrix is

    H=[[3,2,3,2],
       [1,1,1,1],
       [r+1,s,3,2],
       [r,s,1,1]].

The old 2-by-2 block is unimodular. As in claim101, equality of the
regular row lattices is equivalent to equality of the row lattices of

    F=[[2-r,2-s],[1-r,1-s]] and F^t.

Thus either finite regular dimension requires

    |r-s|=1.                                             (9)

For completeness, if r=s then row_Q F is the diagonal line, whereas
row_Q F^t is spanned by (2-r,1-r), so the lattices already differ
rationally. Otherwise put d=r-s and write F=[[a,b],[c,e]]. Then

    F^t F^(-1)=I+(d+1)/d * [[c,-a],[e,-b]].

Integrality forces d to divide every entry of F, since gcd(d,d+1)=1.
But a-c=b-e=1, hence |d|=1. Conversely |d|=1 makes both lattices
all of Z². This is integer Cartan arithmetic over Z, not a restriction
on the characteristic of k.

Now suppose N is a C-module with nonzero b-action. If its right socle
is sincere, claim89 would identify a hypothetical perfect left dual
with E[-1]. The incompatible left dimension vectors (4,2) of DB and
(dim N,dim N) of K rule this out. Claim88 gives (1).

If the right socle is only at 0, b is injective. The radical-square-zero
relations then force Na_0=Na_1=0, and r≥s≥1. If r=s, claim101 and
the preceding lattice calculation exclude either finite side. If r>s,
the opposite one-arrow cell window in Section 5 of the
[independent-lift note](2026-10-15-070043-independent-regular-row-lifts-retain-a-simple-syzygy.md)
applies: b^op injects the negative V-row into the larger U-row, both
reverse arrows kill that kernel, and the indecomposable dual at vertex1
would require r=1 instead of r>s≥1. This proof places no condition on
Φ; its right negative actions remain the given ones. It gives (1) in
the remaining case.

## 4. Why only the rank-one active lift survives when Nb≠0

For a right C-module, splitting the b-map gives

    N=V^v⊕N',       v=dim Ne_1b>0,       N'b=0.

If v≥2, a nonzero linear projection of the V copies can kill the
V-component of n, giving (3). If n=0, any projection works. If
n∉Ne_1b, choose the complement to Ne_1b in Ne_0 to contain n;
the corresponding actual V-splitting again gives (3). These choices
preserve both a_i-actions because their images lie in ker b and they
kill Ne_1b.

The only remaining possibility is precisely (2). Combining Section 2
with (1) proves the first exclusion. In particular the entire nonzero
Φ(Ne_1) resonant replacement of the earlier independent lift is closed.

## 5. The finite-factor obstruction when Nb=0

First, both upper simples S_0,S_1 have infinite pd in every regular-row
context. The preceding notes prove this for S_0. They also give an
actual pd2 resolution of R_∞, with a_0=0,a_1=1,b=0. Its exact sequence

    0→S_1→bar R_∞→S_0→0

proves the assertion for S_1.

Now take N=W⊕L_0 as in Section 1. Because b=0, a common kernel of the
two arrows in W would split off S_0; a complement to their joint image
would split off S_1. Perfection of bar W therefore implies that W is
generated at 0 and that its two arrow maps have zero common kernel.
It follows from Φ(Ne_1)=0 that ΦW⊂L_0. Also n∈L_0.

Let a be the upper-projective multiplicity in the minimal cover

    Q_0^a⊕P_0^s→I_1,       s=dim Ne_1>0.

If a>0, a nonzero linear combination of a_0,a_1 kills N and x. The
regular-arrow maps of W are therefore proportional. The generation
and common-kernel conditions make W a direct sum of copies of one
(1,1) regular module R, and the same scalar combination kills u_0,u_1.
The actual upper R⊂I_1 receives every negative and primitive action.
It is perfect because it is a summand of W. Its quotient has a direct
S_0 summand, so I_1 cannot be perfect.

Suppose a=0 and write Z=ΩI_1⊂P_0^s. Its lower f_1 part is generated
by c_(1,j), because Φ(Ne_1)=0. Its lower f_0 part is spanned by the
two cycles C_(i,j)=c_(i,j)d. Incoming radical actions at f_0 hit only
the C_(1,j): c_(1,j)d=C_(1,j), and primitive upper lifts multiply by
g to combinations of C_(1,j).

If n=0, the vectors C_(0,j) are thus split copies of the infinite-pd
simple F_0 in Z. This excludes perfect I_1.

If n≠0, write L_0=kn. Then Φn=0, and the submodule

    X^s=span{C_(0,j),w_j(n):1≤j≤s}⊂Z,
    C_(0,j)x=w_j(n),                                    (10)

is a sum of copies of X=(f_0 --x--> e_0), with other radical actions
zero. The previous actual cover gives Ω²X=bar N, and N contains S_0,
so X has infinite pd.

Put Z'=Z/X^s. Its lower f_0 part is generated by c_(1,j)d, so a
minimal projective cover of Z' needs no P_0. It has the selected P_1^s
for the c_(1,j), and otherwise only upper Q_i. Lift that cover to Z.
The upper generators can be lifted with no L_0-coordinate. Their
images avoid X^s: their a_i-products lie in W, their b-products vanish,
and their g-products are combinations of C_(1,j), whose x-products
are Φn=0. Upper Q_1 images also have zero b- and τ-products.

Hence the attaching map ΩZ'→X^s is zero on these upper cover
coordinates. On each selected P_1 it is exactly

    v(z)↦w_j(Φz),       d↦0.                             (11)

On the whole cover kernel this factors through bar W^s. Namely, first
project each selected coordinate into rad P_1 and apply
v(z)↦π_W(z), d↦0. This is A-linear because π_W(n)=0. Then use the
B-linear map Φ:W→kn followed by the inclusion into the upper part of
X. Since bar W is perfect, the attaching map is zero in the singularity
category. Thus the actual extension (10) splits there:

    Z ≅ X^s⊕Z'  in D^b(mod A)/Perf(A).

Since X is nonzero in that category, Z and I_1 are not perfect. The
right socle of N is sincere, through L_0 and W at vertex1, so claim89
gives opposite infinity as in Section 3. This proves the second exclusion.

## 6. Closed probes and the next actual input

The dimension32 b=0 input in two_regular_no_reverse.py has

    N=R_1⊕R_2⊕L_0, Φr_0=Φr_1=n, Φn=Φz_i=0,
    u_0=z_0,u_1=z_1

at GF(5). Both regular sources are genuinely pd2, but Section 5 now
closes both regular sides. Its earlier bound-five outputs were not an
infinity certificate.

The resonant_reverse.py input also has dimension32, with

    N=R_2⊕L_0⊕V,
    Φr=r+n, Φn=s, Φs=s, Φz=z, Φq=q+z,
    n outside Nb, u_0=z,u_1=q.

Its nonzero Jordan action on Ne_1 genuinely escaped the previous
Φ(Ne_1)=0 theorem, but the diagonal section (7) now excludes it.
Both lists through five were [None,None,1,2] and [2,2,None,None].

A different input in radical_anchor.py meets the surviving condition (2):

    N=e_0C⊕V, p a_0=z_0, p a_1=z_1, q b=s,
    Φp=p+s, Φz_i=z_i, Φq=q, Φs=s,
    n=s, u_0=z_0, u_1=q+z_1.

It is dimension32 over GF(5), with r=2,s=3 and Cartan determinant -1.
The auxiliary upper R_2 has pd2 but is NOT a summand of N. Its opposite
regular dimension is infinite by (1); the necessary left finite side
is not certified. Both bounded injective lists through five have the
same pattern above. This is a changed primitive lift in the b-image,
not a higher-bound repeat of the independent-lift family.

The exact presentations and exploratory JSONL outputs are under
`.research-scratch/gorenstein-symmetry-counterexample/2026-10-15-independent-regular-lifts/`.
These runs used QPA0.2.1 over GF(5), with the refreshed preflight passing.
No data/ files were produced; no bounded unknown is used as infinity evidence.

## Canonical implications

Strengthen claim123's C-coefficient exclusion to (1)–(2), with no
Φ(Ne_1)=0 condition, and retain its previous arbitrary-B split-source
lemma at its actual stated scope. Add the finite-factor exclusion of
Section 5. The older one-parameter source tests remain stronger when
Φ(Ne_1)≠0, so they are not discarded.

The independent-lift, resonant replacement, and specified b=0
multi-parameter inputs are closed. The rank-one radical-anchor input
remains unresolved on the left. No goal task is complete.
