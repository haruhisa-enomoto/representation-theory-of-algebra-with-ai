# Higher delooping and the last terms of finite projective resolutions

Date: 2026-11-18T10:20:22+09:00
Agent: Codex /root
Status: proved/agent, without independent audit or owner check.

Let A be a finite-dimensional basic algebra over a field. For a primitive
idempotent e_i, let S_i be the top of the left projective Ae_i. Right
finitistic dimension here is the supremum of the projective dimensions
of finite right modules of finite projective dimension.

Let e be a nonzero sum of primitive idempotents and let the right
finitistic dimension of eAe be b<∞. Suppose that every left simple
outside e has derived delooping level of order b+2 at most t. Then

    right finitistic dimension of A ≤ t+b+1.                         (1)

In particular, for a two-simple algebra, finite derived delooping
level of order two for either left simple bounds the right finitistic
dimension by one more than that level.

There is a stronger conclusion specific to Gorenstein symmetry.
Suppose n=id(_A A)<∞ and id(A_A)=∞. For k≥1 let f_k sum the
idempotents of the finite-grade left simples with infinite derived
delooping level of order k. Then f_k is nonzero and

    right finitistic dimension of f_k A f_k ≥ k−1.                   (2)

At least two distinct finite-grade left simples have infinite derived
delooping level of order two. One of them has infinite ordinary-order
derived delooping level. All these statements hold over nonsplitting
fields as well.

## The Tor calculation

Write Ω for syzygy in finite left modules. The ordinary delooping
level of order k of U is at most a if Ω^a U is a retract in the stable
category of Ω^(a+k)Y for some finite Y. A certificate for the derived
level of order k at most a consists of an exact sequence

    0 → D_l → ⋯ → D_0 → U → 0,    l≤a,

where the ordinary level of order k+i of D_i is at most a−i.
An ordinary retract at an earlier index persists after applying
additional syzygies. These conventions also appear in the
[higher delooping note](../../homological-implications/notes/2026-09-10-205257-flat-triangular-gluing-and-derived-delooping.md).

Let N be a finite right module with finite pd d. If the derived level
of U of order k is at most a, then

    Tor_j^A(N,U)=0 whenever j>a and j+k>d.                           (3)

For a certificate as above and each i≤l, one has j−i>a−i.
After shifting a−i times, the stable retract for D_i makes
Tor_(j−i)(N,D_i) a summand of Tor_(j+k)(N,Y_i)=0 for its witness Y_i.
The Tor degree after the first shift is positive, so maps through
projectives induce zero. The long exact sequences for successive
kernels of the certificate now give (3). Indeed, a class in
Tor_j(N,U) maps injectively through Tor_(j−1) of the first kernel
and successively to Tor_(j−l)(N,D_l)=0.

For ordinary levels there is a uniform index when n=id(_A A)<∞.
If the ordinary level of any order k of M is finite, the retract
already exists at index n. The stable syzygy functor is fully faithful
on modules with zero positive regular Ext. For a map ΩX→ΩY,
extend its composite into the projective cover of Y across the cover
of X using Ext¹(X,P)=0. This lifts it from a map X→Y. If the syzygy
map factors through a projective, extend the first factor in the same
way and subtract the factorization from the lift. The remaining map
on X factors through the cover of Y. This proves stable fullness and
faithfulness. Both Ω^n M and Ω^(n+k)Y, and all their further syzygies,
belong to this class. A split pair at an index beyond n therefore
descends to n. An earlier split pair can be shifted up to n.

## Restriction to the corner

Take a minimal right projective resolution of N. The summand e_i A
occurs in degree j precisely when Tor_j(N,S_i)≠0, since tensoring with
the simple kills the differentials. If d≥t+b+2, (3) excludes every
simple outside e from the last b+2 terms, in degrees d−b−1 through d.
Multiply this exact terminal segment on the right by e and take the
cokernel of its last map at degree d−b−1. Restriction is exact. All
terms are right eAe-projectives, the term in degree d is nonzero, and
the matrices remain radical since rad(eAe)=e(rad A)e. This gives a
minimal resolution of length b+1 over eAe, contrary to the definition
of b. This proves (1). A primitive corner is Artinian local and has
right finitistic dimension zero. A radical map between nonzero finite
free modules there cannot be injective, as can be seen on an element
killed on the left by the radical in a source summand.

For (2) choose a finite-grade left simple whose injective envelope I
has infinite pd, using [claim 82](2026-11-18-091820-finite-grade-simples-and-infinite-delooping.md).
For N_q=DΩ^q I, its right pd d_q is finite and d_q≥q. No primitive
projective associated to an infinite-grade simple U occurs anywhere
in its minimal right resolution. Indeed Ext^j(U,I)=0 for every j
including zero, by the choice of the socle of I. All regular Ext of U
vanishes as well. The syzygy sequences of I then give
Ext^j(U,Ω^q I)=0 for every j, whose dual computes Tor_j(N_q,U).
These are the [finite-grade corner witnesses](2026-11-18-094020-gorenstein-symmetry-descends-to-the-finite-grade-corner.md).

Fix k. The finite-grade simples with finite derived level of order k
have a common bound a since there are finitely many types. Use a=0
if there are none. Choose q large enough that d_q−k+1>a. Formula (3)
places the last k terms in add(f_k A). The term in degree d_q proves
f_k≠0. For k≥2 the same exact restriction gives a module of pd k−1
over f_k A f_k. For k=1 take the nonzero terminal projective itself.

One has f_1≤f_2 since an order-two certificate gives an order-one
certificate by absorbing one syzygy into each witnessing module.
Equation (2) for k=2 rules out a primitive f_2, and (2) for k=1
gives the asserted choice of two distinct types. More generally, if
eAe has finite right finitistic dimension b in an asymmetric A,
some finite-grade simple outside e has infinite derived level of
order b+2. Otherwise the same last b+2 terms of N_q would all
restrict to eAe-projectives.

## Canonical implications

Claim 86 records the corner bound and the two-simple obstruction.
It controls specified higher delooping levels before one reaches
the corner of all finite-grade simples of infinite Gorenstein-projective
dimension in claim 84.
