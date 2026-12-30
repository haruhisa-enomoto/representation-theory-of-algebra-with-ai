# Right preprojective coefficients force infinite regular dimensions

Date: 2026-10-15T08:23:01+09:00
Agent: assistant (pi)
Status: proved/agent; not independently audited or owner-checked.
Scope: regular LEFT rows with right coefficient T_m⊕e_1C, for every
m≥1, field, endomorphism and compatible primitive lift. This is not
the parallel theorem about preprojective LEFT columns.

## 0. Handedness correction retained

The [parallel correction](2026-10-15-081811-correct-dual-dimension-vectors-and-retain-column-exclusions.md)
gives dim(DB)_right=(4,2) and dim(_B DB)=(3,3). The same mistaken
left (4,2) comparison also occurs in Section 3 of my
[rank-one reverse-source note](2026-10-15-075219-regular-row-duals-require-an-active-rank-one-reverse-source.md),
which was not listed in that correction. Replace that comparison by
exactly the supplied socle argument: soc(_B K)=w(N) is supported only
at 0, whereas soc(_B DB) contains both simples. The conclusions of that
note are unchanged. Its later invocation of the same argument has this
replacement as well. This is a correction of the stated evidence, not
an independent audit of the other proofs.

## 1. Statement, conventions and source modules

Use right modules and traversal-order multiplication. Retain claim123's
actual regular-row construction:

    S=k(0 --a_0,a_1--> 1 --b--> 0)/(ba_0,ba_1),
    B=S/(a_1b), C=B/(a_0b),
    K=w(N)⊕v(N), a_0v=w, a_1v=wΦ, bK=0,
    M=K⊕kx, h(x)=a_1b, h(K)=0,
    xa_i=w(u_i), bx=v(n), Φn=u_1b.

The ordinary algebra is A=[[S,S],[M,S]], with the actual pairings.
Write Q_i=e_iA and P_i=f_iA for its upper and lower right projectives.
Its lower arrows are c_0,c_1,d and its forward bridges are g,τ.
Thus dx=v(n), xg=c_1d, gc_i=a_iτ and τd=bg. Bars mean upper inflation
through A→B.

Let T_m be the right Kronecker preprojective with p_0,...,p_(m-1) at 0
and z_0,...,z_m at 1:

    p_i a_0=z_i, p_i a_1=z_(i+1), T_m b=0.

Put V=e_1C=e_1B, with q at 1 and s=qb at 0. For

    N=T_m⊕V,       m≥1,

EVERY Φ∈End_B(N) and every compatible primitive lift give

    dim A=28+4m,       id(_A A)=id(A_A)=∞.                (1)

The proof keeps the primitive actions rather than replacing the module
by its dimension vector. In particular it closes both the dimension32
regular-right-coefficient input N=C and the dimension36 higher-source
replacement.

We use two existing actual resolutions. First Ω²bar V=bar N. Second,
bar R_∞, with a_0=0,a_1=1,b=0, has pd2. Together with the uniform
infinite pd of the upper simples, this implies

    pd bar T_j=∞ for every j≥0,                           (2)

where T_0 is the upper simple at 1. Indeed the standard first-coordinate
inclusions give 0→T_(j-1)→T_j→R_∞→0. The last top and last socle
coordinate form the indicated quotient. These sequences remain exact
after upper inflation.

The right socle of N is sincere. Consequently the corrected socle
argument in Section 0 and claims89,88 already give id(A_A)=∞. It remains
to connect an infinite-pd source to a RIGHT injective.

## 2. The actual endomorphism normal form

The simultaneous shift relations give End(T_m)=k. A map T_m→V is
an arbitrary functional on its vertex-0 top, with image ks. A map
V→T_m sends q to an arbitrary vector in span{z_i} and sends s to zero.
Both composites of these off-diagonal maps are zero. Therefore

    Φ|T_m=λ_0·1+ℓ,       ℓ:T_m→ks,
    Φq=λ_1q+u,           u∈T_m e_1,
    Φs=λ_1s.

Also n=θs, since (soc N)e_0=ks. If θ=0, the arbitrary-Φ diagonal
section from the preceding note puts V into Ω²D(Ae_1), so the left
regular dimension is infinite. Assume θ≠0 below.

If λ_0≠λ_1, an invertible change 1+f in this square-zero off-diagonal
endomorphism space conjugates Φ to its scalar diagonal blocks. This
actual B-module change fixes s and transports n and BOTH u_i with Φ.
In the new basis T_m is a Φ-eigensummand with eigenvalue λ_0.

The minimal cover of I_1=D(Ae_1) is P_0^(m+2): the independent two
arrow maps of T_m leave no upper simple in the left socle of Ae_1.
For a basis q_i of Ne_1 with Φq_i=Σ_j p_ij q_j, its kernel has the
selected top vectors

    F_i=c_(1,i)-Σ_j p_ji c_(0,j).

The selected P_1's in its next cover act on their negative parts by

    (z_i)↦(Φz_j-Σ_i p_ji z_i)_j.                         (3)

In a λ_0 coordinate the negative copy of T_m lies in this kernel.
Projection onto T_m is a retraction: on rad P_1 it is
v(z)↦π_T(z), d↦0, which respects dx=v(n) because π_T(n)=0.
Thus T_m splits from Ω²I_1, and (2) excludes finite pd of I_1.

Suppose next λ_0=λ_1=λ but u≠0. Put H=Φ-λ. Then H²=0, and the
basis u,q in Ne_1 gives a length-two Jordan block. The corresponding
part of (3) is

    (z_0,z_1)↦(Hz_0,Hz_1-z_0).

There is a B-linear section of T_m into its kernel,

    z↦(Hz,z).

Read the second selected negative coordinate and project to T_m.
Again π_T(n)=0 makes this an A-linear retraction on the entire second
kernel. This also forces pd I_1=∞.

It remains to consider

    Φ|N=λ·1+ℓ,       ℓ:T_m→ks,       ℓ(V)=0.             (4)

## 3. Active primitive right cycles expose T_m in the other injective

Write u_0b=αs. Compatibility gives u_1b=θλs. Assume
(α,θλ)≠(0,0), and put I_0=D(Ae_0).

Its minimal cover has lower part D(Ne_0)⊗P_0 and one upper Q_0.
Choose the lower generators λ_f dual to w(Ne_0), with λ_f(x)=0.
Their relevant actions are

    λ_f x=f(s)(α c^*+θλ t^*),       c=a_0b, t=a_1b,
    λ_f(w(z_0))=f(z_0)e_0^*,
    λ_f(w(z_1))=f(z_1b)b^*,
    λ_f c_0=v^*f,       λ_f c_1=v^*(fΦ).

On the first cover kernel Z define a map to bar T_m by

    f⊗w(z)↦f(s)π_T(z),

zero on all other components. Its section uses f(s)=1,f(T_m e_0)=0
and the actual copy w(T_m) in that lower projective. This copy lies
in Z because T_m b=0.

Here are the incoming-action checks. The primitive x-coefficient of
every kernel vector annihilates s, because its c^*,t^* image above
cannot be cancelled by the other radical cover images. Lower cycles
send x to n or Φn, both killed by π_T. At f_1, the lower component
of a kernel vector is a combination of

    c_1⊗f-c_0⊗fΦ.

Multiplication by v(z), followed by the proposed projection, gives

    f(s)π_TΦz-f(Φs)π_Tz=0,

using (4). Upper-cover f_1 components map to zero in I_0 and remain in
their own cover coordinates. The projection is B-linear on the negative
part and all forward-bridge products there vanish. These are the full
generator checks. Thus T_m splits from ΩI_0 and has infinite pd.

The only remaining case is

    λ=0, α=0, ΦN⊂ks, Φ(Ne_1)=0,
    n=θs≠0, u_0,u_1∈T_m e_1.                            (5)

## 4. Retain and normalize the primitive right extension

Adjoin the actual primitive x to T_m as a right two-arrow representation,
with xa_i=u_i. Call this representation W; it has dimension (m+1,m+1).
It is the positive-arrow part of the actual upper component of P_0,
not an independently chosen module.

If u_i=p a_i for a common p∈T_m e_0, replace x by x-w(p). This
preserves h(x), bx and all pairings, and makes both u_i zero. Then the
copy of T_m in the cover coordinate indexed by q^* splits from ΩI_1:
project w(N) to T_m in that coordinate and kill everything else.
Primitive arrow products vanish, and the lower incoming Φ-images and
cycle-x products lie in ks and are killed. This gives infinite pd.

Otherwise W is a regular cyclic pencil. This can be seen without a
numerical test. The completed shift pencil has determinant

    Σ_(j=0)^m t^(m-j)(u_(0,j)-t u_(1,j)).                 (6)

It is identically zero exactly when u_(1,0)=u_(0,m)=0 and
u_(0,j)=u_(1,j+1), that is, exactly the split case just treated.
After a field extension, choose t so that a'_0=a_0-t a_1 is invertible
on W. Finite pd would be preserved by this extension, so proving infinity
there suffices. The left row map 1-tΦ is invertible by Φ²=0. Relabel
w by w(1-tΦ); the regular-row form and Φ itself are retained. The
primitive vectors and both right arrows are transported, not reset.
The pairing arrow a_1 and h(x)=a_1b are unchanged.

In suitable compatible bases the completed arrows become

    a_0=I_d, a_1=J,       d=m+1,

where J has ones just above the diagonal and last row
(c_0,...,c_(d-1)). The original T_m occupies the first d-1 top basis
vectors, and x is the last, up to the allowed addition of w(p).
To justify compatibility, the hyperplane occupied by T_m contains no
nonzero J-invariant subspace: such a subspace would be a regular
subrepresentation of the shift block, and successive last-coordinate
conditions force it to be zero. The hyperplane's quotient functional
is consequently cyclic for the dual operator. Its dual cyclic basis
puts J in the stated companion form. Scale the cyclic vector so that
the last top vector has primitive x-coefficient one.

## 5. An explicit trace-polynomial retraction in ΩI_1

Continue in the normalized case of Section 4. Index the P_0^(d+1)
cover of I_1 by the d basis vectors of T_m e_1 and by q. In its kernel
Z, write Y for the d-by-d block at e_0 with rows indexed by those first
d cover copies and columns indexed by the top of W. Its conditions are

    tr Y=tr(YJ)=0.                                      (7)

At e_1 write X for the corresponding d-by-d block with columns in
T_m e_1. There is also a q-column; the complete kernel relation is
tr X plus its q-diagonal coefficient equals zero. All q-cover-row
coordinates and all V-coordinates will be killed by the retraction.
On the displayed blocks a_0,a_1 send Y to Y,YJ.

Let the characteristic polynomial of J be

    t^d-c_(d-1)t^(d-1)-...-c_1t-c_0.

Define matrix polynomials Q_(d-2)=J and recursively

    Q_(j-1)=Q_j J-c_(j+1)J       (j=d-2,...,1).

Cayley--Hamilton gives

    Q_0J=c_0I+c_1J,
    Q_jJ=Q_(j-1)+c_(j+1)J       (j≥1).                  (8)

The maps

    Y↦(tr Q_0Y,...,tr Q_(d-3)Y),
    X↦(tr Q_0X,...,tr Q_(d-2)X)                         (9)

and zero on every other vertex/component define Z→bar T_(m-1).
For d=2 the first tuple is empty, giving the simple T_0 at vertex1.
Equations (7)–(8) show that a_0 sends the first tuple to its initial
coordinate inclusion and a_1 to its final coordinate inclusion.
The b-images lie in the V-socle and are killed. Lower c_1-images under
negative multiplication are in ΦN⊂ks, and lower cycles send x to
n or Φn. All are killed. These are the only additional incoming
actions; hence (9) is A-linear, not just a map of Kronecker profiles.

There is an explicit section. In the last of the d selected cover
copies, take top vectors w(p_i), 0≤i≤d-3, and socle vectors
w(z_i), 0≤i≤d-2. They lie in the kernel and form T_(m-1). In matrix
notation these are E_(d-1,i). Their forward bridges vanish because the
top vectors are in K, not in the primitive x-line. The companion form
and the recursion give

    Q_j e_(d-1)=e_j+c_(j+1)e_(d-1).

Thus (9) composed with this section is the identity. This proves

    bar T_(m-1) is a direct summand of ΩI_1.              (10)

No division by d or characteristic restriction occurs. Equation (2)
now proves infinite pd of I_1. All cases of Φ and all primitive lifts
have been covered, completing (1).

## 6. Matrix-valued finite sources are still available

The actual finite regular-source resolution extends to matrices. For any
regular-row coefficient N, take J∈GL_d(k) such that

    (z_i)↦(Σ_i J_ij z_i-Φz_j)_j

is invertible on N^d. Then the upper module R_J with a_0=I_d,a_1=J,b=0
has pd two. Its resolution has terms P_1^d, Q_1^d⊕P_0^d, Q_0^d.
The Q_1 generator i maps to a_1 in copy i minus Σ_j J_ij a_0 in
copy j; the P_0 generator j maps to g in copy j. The P_1 generator i
maps to τ in Q_1 copy i and to
Σ_j J_ij c_0 in P_0 copy j minus c_1 in P_0 copy i.

The composites vanish by gc_i=a_iτ. The first map is injective on the
lower S-part through τ and is invertible on the negative part by the
stated operator. In the middle kernel, invertibility of J rules out
upper b/x coefficients; the remaining negative part is exactly the
image of that operator. The lower kernel is generated by the displayed
τ-vector and its d-product. Finally g kills the lower row, gx kills
a_1b, and invertibility of J kills a_0b in the cokernel. The cokernel
is precisely R_J. These are radical maps, so its pd is exactly two.

For the tried higher anchor, Φ²=0 and J^(m+1)=νI with ν≠0, so the
operator is invertible by a finite geometric series. This proves its
advertised finite source while (10) separately disproves finite I_1.
A finite matrix source is still not a finite regular dual.

## 7. Diagnostics and the changed right-preinjective input

Over GF(5), radical_anchor.py first used N=T_1⊕V, Φp=p+s,
Φq=q, Φz_i=z_i, n=s, u_0=z_0,u_1=q+z_1. Its first I_1 kernel
had two actual S_1-isomorphic summands. Adding z_1 to u_0 removed those
simple top summands, but an actual T_1-isomorphic summand remained.
The theorem above closes ALL Φ and lifts for this N, not merely those
parameters. No bounded pd prefix supplies that conclusion.

The new preprojective_anchor.py input used m=2, ν=2, Φp_0=Φp_1=s,
Φ(Ne_1)=0, n=s, u_0=z_2,u_1=2z_0. QPA certified pd R_J=2.
Right injectives returned [None,None,1,2] through five. Its first I_1
kernel has vector (14,15,8,4) and top (10,4,4,4). The observed small
(1,2,0,0) profile motivated the explicit T_1 section in (10); the
proof does not infer isomorphism from that profile.

The changed preinjective_anchor.py input instead has N=J_2⊕V, where
J_2 is RIGHT preinjective of dimension (3,2):

    p_0a_0=z_0, p_1a_0=z_1, p_1a_1=z_0, p_2a_1=z_1,
    Φp_1=s, all other Φ-images zero,
    n=s, u_0=z_1,u_1=0.

It has ordinary dimension36 over GF(5), auxiliary R_2 of pd2, and
right injectives [None,None,1,2] through five. Its primitive right
completion is J_1², with actual pairs (p_0,p_1-x;z_0) and (x,p_2;z_1).
That observation is not a claim of perfection. The source is not T_m,
so the present theorem does not classify this input. Its opposite side
is infinite by the corrected sincere-socle argument; no finite left
side is known.

All exploratory scripts and exact outputs are in
`.research-scratch/gorenstein-symmetry-counterexample/2026-10-15-independent-regular-lifts/`.
They used QPA0.2.1 over GF(5) after the refreshed preflight. No data/
files were produced, and bounded unknowns are not infinity evidence.

## Canonical implications

Extend claim123 by (1), and replace its scalar finite-source statement
by the matrix version in Section 6, which contains it. Retain the
rank-one necessary condition and the other source tests at their own
scope. Add the correction notice to the missed rank-one note while
preserving its original text and meaning.

The right preprojective anchor route is closed for every m≥1. The
specified right-preinjective replacement is unresolved on the required
finite side. This is progress on exclusions, not completion of the goal.
