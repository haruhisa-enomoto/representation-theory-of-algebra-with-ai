# A chain action with unavoidable first self-extensions

Date: 2026-10-27T20:02:03+09:00
Agent: /root/canonical_engineering; promoted by /root.
Status: `proved/agent`, not independently audited or owner-checked.

This note settles the explicit residual suggested by the mixed exact-pair
calculation. Let `N=B²⊕C`, and let T send the second free generator to
the generator of C, the generator of C to h times the first free
generator, and the first free generator to zero. Every commutative
finite-free central B-algebra action on N which contains T satisfies

    dim_Q Ext_R¹(N,N) ≥ 3.                               (1)

The proof permits arbitrary additional generators and arbitrary
coefficient corrections. It does not assume a monogenic tower or a
direct-sum decomposition preserved by the action.

## 1. Fixed coefficient data

Use the ring and exact pair from
[the exact-pair coefficient note](2026-10-27-185816-exact-zero-divisors-and-coefficient-coupling.md):

    B=Q[v,x,y,z]/(v²,z²,xy,vx+2xz,vy+yz,vx+y²,vy−x²),
    ell=v+x−z,       h=−6v+2x−y−6z,
    Ann_B(ell)=(h),  Ann_B(h)=(ell).

Write m for the radical of B and `V=B₂=soc B`. Thus dim B=8,
dim V=3, and m³=0. Set `C=B/(ell)`. Then C has dimension four and
radical square zero. Multiplication by h identifies C with (h), and
identifies `rad C` with V.

Order the summands of N as `B₁,B₂,C`, and denote their generators by
e₁,e₂,c₀. In column convention the chosen action is

        [0 0 h]
    T = [0 0 0].                                       (2)
        [0 1 0]

An entry from B to C includes the quotient map B→C. An entry h from
C to B is the canonical injection `c↦hc`. Thus

    T e₂=c₀,       T c₀=h e₁,       T e₁=0,
    T²=hE₁₂,       T³=0.

Here `E_ij` denotes the elementary map between the two free B
summands, extended by zero on C.

## 2. The full B-linear centralizer

By the exact pair, an arbitrary B-endomorphism of N has the form

        [a b hf₁]
    Z = [c d hf₂],                                      (3)
        [g₁ g₂ e]

with a,b,c,d in B and f₁,f₂,g₁,g₂,e in C. Bars denote reduction
modulo ell. Comparing ZT and TZ gives exactly

    g₁=f₂=0,       f₁=g₂,
    a_bar=d_bar=e,  c_bar=0.                            (4)

For instance the free/free block of the commutator is

    (ZT−TZ)_free = h [−g₁  f₁−g₂; 0  f₂],              (5)

and the injection C→B given by h makes the corresponding equations
exact. The two cross blocks give the remaining equations in (4).
The C/C equation follows from these. Hence the entire centralizer is

                    [a b   hf]
    X(a,b,c,k,f) =   [c a+k  0],                        (6)
                    [0 f  a_bar]

where

    a,b∈B,          c,k∈(ell),          f∈C.

These parameters are unique. Its dimension is therefore

    8+8+4+4+4=28.

Equivalently

    X=aI+fT+Y(b,c,k),
    Y(b,c,k)=[0 b 0; c k 0; 0 0 0].                    (7)

The notation fT is independent of the chosen lift of f to B because
ell T=0. One has `TY=YT=0`. Two Y matrices commute exactly when

    bc'−b'c=0,       bk'−b'k=0,       kc'−k'c=0.          (8)

These formulas retain every coefficient, including the m-valued
free/free mixing which was left open in the earlier note.

Let a₀ denote the constant coefficient of a and f₀ the constant
coefficient of f. Multiplication in the centralizer gives

    a₀(XX')=a₀(X)a₀(X'),
    f₀(XX')=a₀(X)f₀(X')+f₀(X)a₀(X').                  (9)

For the second equality, the normalized upper cross block in a
product is `a_bar f'+f a'_bar`: the c,k terms disappear modulo ell.
Thus a₀ is an algebra map to Q, and f₀ is a derivation to Q for that
augmentation. This explicit derivation will eliminate any need to
choose a presentation or cotangent-space basis of R.

## 3. Local reduction and the cyclic branch

Let R be a finite free commutative B-algebra acting on N. Suppose
there is an element `tau∈R` whose action is T. Every element of R
acts through (6), because it commutes with tau and with B.

The centralizer has no nontrivial idempotents. Indeed on the
coefficient top `N/mN`, an element (6) has the matrix

    [a₀ b₀ 0; 0 a₀ 0; 0 f₀ a₀].                        (10)

If an idempotent has a₀=0, this matrix is both nilpotent and
idempotent, so is zero. Its image is then contained in mN. Since the
idempotent is B-linear, its image P satisfies P=mP and is zero by
Nakayama. If a₀=1, apply the same argument to its complement.

Decomposing an arbitrary commutative Artinian R into local factors,
exactly one factor can therefore act nontrivially on N. That factor
is B-free: it is a B-projective summand of R, and B is local. It
suffices to prove (1) for this local factor. Write n for its radical.
The map `R→Q` obtained from a₀ is a unital algebra map, hence identifies
its residue field with Q. For every r∈n, a_r belongs to m.

If some r∈n has `b_r∉m`, then e₂ generates N over R. Indeed c₀ is
`tau e₂`, and (6) gives

    b_r e₁ = r e₂ − (a_r+k_r)e₂ − f_r c₀.

The coefficient b_r is a unit in B, so e₁ is generated as well.
Thus `N≅R/I` for a proper ideal I. It is not R-free: any R-free
module is B-free, whereas N has B-length 20, not divisible by 8.
Therefore I is nonzero.

The three-dimensional subspace `V e₁` is contained in soc_R N.
For r∈n, the first column of (6) is `(a_r,c_r,0)^t`, with both
a_r and c_r in m, which annihilates V. The usual cyclic-module
identity now gives

    Ext_R¹(N,N)=Hom_R(I,N).

The maps from `I/nI` to `V e₁` form a subspace of this Hom space of
dimension `3 dim_Q(I/nI)≥3`. This proves (1) in the cyclic branch.

## 4. Three self-extensions in the remaining branch

It remains to suppose

    b_r∈m        for every r∈n.                         (11)

Let epsilon:R→Q be the residue map a₀ and define

    d(r)=f₀(r).

Equation (9) says precisely that

    d(rs)=epsilon(r)d(s)+d(r)epsilon(s),
    d(B)=0,                 d(tau)=1.                  (12)

For each s∈V define the B-linear endomorphism

    S_s=sE₂₁                                             (13)

of N, with zero action on C. In the branch (11), every radical
action annihilates S_s on both sides. This can also be checked
directly from (6): all coefficients multiplying s lie in m, and
the reduction of s in C is zero. Consequently

    rho(r)S_s=epsilon(r)S_s=S_s rho(r).                  (14)

Define a Q-linear action cocycle by

    delta_s(r)=d(r)S_s.

Equations (12)–(14) give, for r,r' in R,

    delta_s(rr')=rho(r)delta_s(r')+delta_s(r)rho(r').     (15)

Thus

    r ↦ [rho(r) delta_s(r); 0 rho(r)]                    (16)

is an R-action on the vector space `N⊕N`, and it is a self-extension
of N. It is split over B because d(B)=0.

If this extension split over R, there would be a Q-linear map
Z:N→N with

    delta_s(r)=Z rho(r)−rho(r)Z

(up to the immaterial opposite sign convention). Its restriction to
B forces Z to be B-linear. Applying the equality to tau would give

    [Z,T]=S_s.

But (5), valid for every B-endomorphism Z, shows that the free/free
(2,1) entry of [Z,T] is identically zero. The same entry of S_s is
s. The extension is therefore nonsplit whenever s≠0.

The construction is Q-linear in s, and the identical argument applies
to every nonzero linear combination of coefficients in V. It proves
an injection

    V → Ext_R¹(N,N),                                    (17)

establishing the bound (1) in the remaining branch. In particular
additional commuting generators cannot turn these classes into
boundaries: their restrictions to B still force every possible
splitting gauge to be B-linear, and the single equation at tau
already rules out that gauge.

## 5. Scope and consequence

The theorem excludes every finite free commutative central B-algebra
action on `B²⊕C` containing the specified chain operator (2). It uses
neither relative Frobenius duality nor regular-target Ext vanishing;
the first self-Ext obstruction already prevents an ARC example.
The cyclic branch is included, as are nonlocal acting rings after
the explicit local reduction.

No general claim is made about all actions on B²⊕C, or about an
operator whose higher coefficient corrections cannot be removed to
put it in the exact form (2). Such a changed leading operator is a
genuine residual outside this result.

The QPA task preflight succeeded with qpa-rust 0.2.1. No native
calculation was needed: the complete centralizer, action cocycles,
and independence of the extension classes are proved by the displayed
exact matrix identities. No data output was produced.

## Canonical implications

The exact three-node chain left by the mixed-action classification is now
excluded under all finite-free commutative enlargements retaining that
operator. Higher corrections to the chain itself and other actions on
B²⊕C remain outside the theorem. The campaign remains unresolved.
