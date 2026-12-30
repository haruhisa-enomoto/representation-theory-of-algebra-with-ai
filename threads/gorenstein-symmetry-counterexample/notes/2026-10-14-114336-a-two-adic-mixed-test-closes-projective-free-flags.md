# A two-adic mixed test closes projective-free flags

Date: 2026-10-14T11:43:36+09:00
Agent: assistant (pi)
Status: proved/agent; not independently audited or owner-checked.
Scope: necessary integer-lattice conditions for the fixed-source ordinary
flags. This closes the proposed projective-free finite-gap input, not GSC
and not every regular dimension of those flags.

## 1. Source and statement

Use the source over k=F₂(q), with the actual bimodule coefficient and all
branch/comparison maps as in the
[controlled construction](2026-10-14-113757-controlled-tachikawa-coefficients-and-projective-free-bounds.md).
Write its dimension matrix as

    D=6T+THT,       T=16K,
    K=[[4,2,2,1], [2,2,1,1], [2,1,2,1], [1,1,1,1]].

Indices 0,1,2,p denote (e,e),(e,f),(f,e),(f,f). The symmetric source S has
Cartan matrix

    B=[[2T,D^t],[D,2T]]
     =32[[K,3K+8KH^tK],[3K+8KHK,K]].                (1)

Let N be the basic nonprojective right witness, M_n=Ω_S^(-n)N,
J_n=I_S(M_n), and retain exactly the six vertices

    e=1-p_+-p_-.

Let A_n=F(S,M_n,e) be the ordinary flag, and k_ε its right augmentation.
If BOTH

    pd((k_ε)_(A_n))<∞,       id(_(A_n) A_n)<∞,        (2)

hold for n≥1, then the actual integer H must satisfy

    H_(1,p), H_(2,p), H_(p,1), H_(p,2) are even,
    H_(p,p)≡4H_(0,p)≡4H_(p,0)  (mod 8).            (3)

In particular H_(p,p) is divisible by four.

For the projective-free coefficient F_min, the bounds from the preceding
note make (3) impossible. Thus its ninth-cosyzygy input, and the same
finite-augmentation/finite-left strategy in EVERY degree n≥1 with this
six-vertex deletion, are closed. The argument does not claim that every
one of these algebras has both regular dimensions infinite: a finite side
with nonperfect augmentation is outside (2).

## 2. Eliminating the augmentation coefficient over Z_(2)

Here Z_(2) denotes the rational numbers with odd denominator. This is
arithmetic on integer dimension vectors; it is not a change from the
source field F₂(q) to a field of characteristic zero.

For any one of these flags write M=M_n, J=J_n, C=M_(n+1), and let j be
the multiplicity vector of the projective J. Its Cartan matrix is

    C_A=[[B_(e,e), (dimvec C)_e],
         [(dimvec J)_e^t, 1+j^t(dimvec C)]].          (4)

All components of M and C are even. Therefore every retained entry of
the last column is even and the last diagonal entry is odd.

If the augmentation has finite projective dimension, its finite Euler
vector α satisfies α C_A=(0,...,0,1). The last equation modulo two shows
that α_f is odd.

Finite LEFT regular injective dimension makes every RIGHT injective
vector an integer combination of the projective rows. The last row of
C_A^t minus the last row of C_A is

    (-(dimvec M)_e^t,0).

Consequently ((dimvec M)_e^t,0) is also an integer combination γ of the
projective rows. Subtract (γ_f/α_f)α from γ. This has last projective
coefficient zero and coefficients in Z_(2), while its retained dimension
coordinates are still (dimvec M)_e. We have proved

    (dimvec M)_e ∈ row-lattice_(Z_(2))(B_(e,e)).       (5)

No nonsingularity of either Cartan matrix was used. This is the joint
condition that an augmentation-only Cartan search misses.

## 3. The actual cosyzygy coefficients

The [higher-flag note](2026-10-14-082943-fourfold-augmentation-congruences-and-positive-coefficient-obstructions.md)
gives actual rational projective coefficients a_n with dimvec M_n=B a_n.
Put

    r=K^(-1)p=(1,-2,-2,4)^t,       ν=T^(-1)p=r/16.

In the six retained coordinates, a_n is congruent modulo integers to
(-1)^n(ν,-ν). Its two omitted coordinates are

    n=3m:     ((2m+1)/4, -(2m+1)/4),
    n=3m+1:   ((2m+3)/4,  (2m+1)/4).                (6)

The fourfold augmentation congruence of claim103 implies that, outside
n≡2 modulo 3, we need m+1 divisible by four. Write ℓ=m+1. In these
remaining cases n=3m is odd and n=3m+1 is even.

The n≡2 modulo 3 case is already incompatible with (2): J_n∈add(eS),
and the full-envelope tilting argument gives both regular dimensions
infinite for the nonprojective M_n (claim105).

Assume now (2) in one of the two cases of (6). By (5), choose a column
z over Z_(2), supported in the retained coordinates, such that

    (Bz)_e=(Ba_n)_e.

Set d=16(z-a_n). After absorbing retained integral parts of a_n into z,
there are columns u,v over Z_(2) and a sign η such that

    d_upper=ηr+16u,       d_lower=-ηr+16v,

    n=3m:    η= 1,       u_p=-ℓ/2, v_p= ℓ/2;
    n=3m+1:  η=-1,       u_p=-ℓ/2, v_p=-ℓ/2.         (7)

These are actual dimension identities, not permission to choose a new
coefficient or module with the same rational class.

## 4. Reduction of the retained equations

The six retained coordinates of Bd are zero. Substitute (7) into (1),
divide the retained equations by eight, and reduce modulo two. The terms
16u,16v leave the necessary conditions

    (KH p)_(0,1,2)≡0,
    (KH^t p)_(0,1,2)≡0                 (mod 2).      (8)

The displayed K makes (8) equivalent to evenness of H_(p,p) and the four
entries in the first line of (3). Define the actual integral columns

    c=(H^t p-H_(p,0)r)/2,
    b=(H p-H_(0,p)r)/2.

Their integrality follows from (8) and r=(1,-2,-2,4). Because K is
unimodular and Kr=p, the retained equations become

    u+3v+8H^tKv-ηc = λr,
    3u+v+8HKu+ηb = μr                           (9)

for λ,μ in Z_(2). Taking their p-components and reducing modulo four,
the 8H-terms disappear. The values u_p+3v_p and 3u_p+v_p in (7) are
multiples of four, since 4 divides ℓ. The right sides have p-components
4λ and 4μ. Therefore

    c_p≡b_p≡0 (mod 4).

By their definitions this is exactly

    H_(p,p)-4H_(p,0)≡0,
    H_(p,p)-4H_(0,p)≡0                   (mod 8),

proving (3). The proof is valid for nonsymmetric H and singular Cartan
matrices as well.

## 5. The projective-free coefficient fails the mixed test uniformly

The controlled-construction note proves

    H_min=H_*-P,       P≥0,
    H_*=[[1,1,1,0], [1,0,0,2], [1,0,0,2], [0,2,2,-2]],

and each row and column of P has sum at most the corresponding entry of
(3,3,3,2). In particular 0≤P_(p,p)≤2.

If (3) held, H_(p,p)=-2-P_(p,p) would be divisible by four. This forces
P_(p,p)=2. The row and column bounds then force all other entries in row
and column p of P to vanish. Hence

    H_(0,p)=H_(p,0)=0,       H_(p,p)=-4,

contradicting H_(p,p)≡4H_(0,p) modulo eight.

This closes (2) for F_min in all degrees n≥1. For n≥3, using another
retained subset cannot recover the intended mixed route: retaining a
distinguished vertex gives the regular Cartan obstruction, while deleting
another type gives an actual augmentation loop, as in claim103. Those
are separate arguments; the loop alone is not a proof of regular infinity.

In particular the specified A_9 built from F_min is NO LONGER an open
finite-gap input. This is a structural obstruction to the two required
finite projective dimensions. It does not identify which one must be
infinite, and does not supply a GSC counterexample.

## 6. The controlled base also fails its augmentation test

This is a separate check of the particular coefficient H_*, not an
identification of H_min. Let D=6T+T H_*T. Exact rational multiplication gives

    (D+2T)^(-1)p=(-69/2432,67/1216,67/1216,-31/304)^t,
    (D-2T)^(-1)p=(-67/5952,21/992,21/992,-19/496)^t.

The two scalar Schur complements at p are therefore

    σ_+=-304/31,       σ_-=-496/19.

For the ninth-cosyzygy flag, the augmentation Euler coefficient of its
new projective is

    α_f=1/(1+8σ_+-σ_-)=-589/30243.

It is not an integer. Thus this particular controlled-base augmentation
also has infinite projective dimension. The computation is the displayed
four-by-four rational identity and the actual Cartan Schur formula; it
is not inference from a resolution prefix.

## 7. What remains available

The construction realizes every H=H_*+Z with Z entrywise nonnegative by
actual projective bimodule additions, and then rebuilds Λ,S,N. Such
coefficients need not be positive symmetric matrices. They must now pass
(3), the full integral Cartan test, the actual augmentation-ideal test,
and finally the two finite projective-dimension assertions of claim99.
No surviving finite-side hypothesis has been proved.

In particular passing the augmentation Euler equations alone is not
enough. Exploratory integer-array calculations found formal classes
where those equations hold in large degrees; the mixed test above still
excludes their projective-free use. Those scans are not needed for this
proof and remain scratch, without being promoted to computational
certificates or algebra realizations.

## Canonical implications

The prior projective-free ninth-cosyzygy input is retired for the
finite-gap mechanism. Its failure is uniform under increasing the
cosyzygy degree in the stated mixed route. The new reusable condition
(3) applies to actual projective additions as well. The controlled
realizable cone is available, but its unmodified base is already closed
for augmentation perfection.

All new results retain agent-proof provenance. There is no claimed finite
regular side, no GSC counterexample, and no new durable data output.
