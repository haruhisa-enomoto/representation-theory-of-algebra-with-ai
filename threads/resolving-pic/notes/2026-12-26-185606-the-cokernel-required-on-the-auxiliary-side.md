# A necessary preinjective summand in the cokernel of the auxiliary action

Date: 2026-12-26T18:56:06+09:00
Agent: Codex /root
Status: proved/agent. No independent audit or owner check.

Use the [ramified folded example](2026-12-26-172400-ramification-in-deformations-of-two-marks.md),
with d=4. The proof applies with d>1 for the same data with a
pushforward of that degree and the periodic resolution at the chosen
mark. Write e for the full auxiliary idempotent and E=eAe. Let

    M(Y)=B ⊗_A Y,       D(Y)=Hom_E(W,eY),       β_Y:M(Y)→D(Y),
    K(Y)=ker β_Y,       L(Y)=coker β_Y.

Here β is induced by the action of W=eA(1−e) since the reverse
product is zero. The functor D in this note is exact since W is
left projective. On restriction to the Kronecker algebra H, use
p(Z),m(Z) for the number of preprojective and preinjective summands
of Z, with multiplicities. Put

    b_d(Z)=Σ min(n−1,d),

over the preinjectives O(−n)[1] with n≥2 in Z. The notation uses
the projective-line realization in the construction.

**Theorem.** Suppose a complete hereditary pair (C,V) has one
of the marks X in its core, with basic core generator T. Then

    p(M(T)) > p(D(T)),          p(L(T))=0,
    0 ≤ b_d(L(T))−d (p(M(T))−p(D(T))) ≤ b_d(D(T)).              (1)

In particular L(T) must have preinjectives. Its preinjective summands
must contribute at least d in the truncated sum.
This is a restriction on possible larger complete
pairs. No nonexistence conclusion for those pairs is asserted.

## From the left class

By [regularity of positive Tor](2026-12-26-184340-regularity-of-positive-tor-for-the-folded-pushforward.md)
and the [crossing rank argument](2026-12-26-185448-crossing-ranks-and-the-first-derived-quotient.md),
for each Y in C the positive Tor terms Z_n(Y)=Tor_n^A(B,Y) are
H-regular and M(Y) has no preinjective summand. The rank formula is

    (d−1)p(M(Y)) = r((1−e)Ae ⊗_E eY) − r((1−e)Y),               (2)

where r is dimension at 1 minus dimension at 0. Indeed the kernel N
of the action in (2) has r(N)=d r(M(Y)) by the crossing rank argument,
and its cokernel is M(Y).

For generic unmarked z the inflated regular simple R_z belongs to V.
To see this take the finite sum of the simple precovers in C as a
filtration generator. For each summand Y, Ext¹_A(Y,R_z) vanishes at
all but finitely many points. The two edge spaces in the hyper-Ext
calculation are Ext¹_B(M(Y),R_z) and Hom_B(Z₁(Y),R_z). The latter
vanishes off the finite regular support. The former is the Kronecker
Ext¹ since R_z is orthogonal to every marked R_b in the output
of the crossing, by the folded diagonal calculation. This Ext¹
vanishes off the regular support of M(Y) because M(Y) has no
preinjective summand. Passing to extensions and summands gives
the assertion. In particular (2) computes the exact functional
dim Hom_A(−,R_z) on C for generic z. Indeed this holds on a finite
spanning list, and both sides are additive, using that (1−e)Ae is
right E-projective. A spanning list is given by the simple precovers
and the core by the [exact rank theorem](2026-10-21-005957-perfect-hom-pairing-and-exact-ranks.md).

## From the right class

For Y in V let C₀,C₁ be the kernel and cokernel of

    Y → Hom_E(eA,eY).

Both are inflated B-modules and C₁=L(Y). The middle coinduced object
has no derived Hom from X by adjunction. Splitting the displayed
map into its image sequences and using Y in V gives

    Ext_A^n(X,C₁) ≅ Ext_A^{n+2}(X,C₀)                  (n≥0).

In particular Ext¹ and Ext³ into C₁ have the same dimension, by
periodicity into C₀. By the [tail formula](2026-12-26-172400-a-periodic-resolution-of-the-two-marks.md#high-extensions-into-an-inflated-b-module)
the entire cokernel of y−b x on C₁ is accounted for by the image
of x t x from ker(y−a x), using the branch a,b,t of X. This is
impossible on any preprojective summand, since the image of t
lands in ker(y−b x), which projects to zero on that summand, and
its cokernel there has dimension one. This proves p(L(Y))=0.

Consequently for generic z the map

    Hom_B(D(T),R_z) → Hom_A(T,R_z)

is injective. Its kernel consists of maps from L(T), and these
vanish generically. The [injective complex test](2026-12-26-185448-an-injective-complex-test.md)
excludes surjectivity because R_z belongs to V and its injective
dimension changes from finite to infinite on inflation. The two
dimensions are p(D(T)) and p(M(T)), giving the strict inequality.

## The numerical gap

Suppress T in M,D,K,L. Write F=P_f ⊗ᴸ_H −, the derived pushforward.
The map θ:U⊗_B M→N of the positive Tor calculation factors through
U⊗_B β. Indeed apply U→(1−e)Ae⊗_E W and evaluate W on D. Thus
the kernel of H⁰(Fβ) is a submodule of the regular kernel of θ.
It has no preinjective summands. For its rank u we have

    0 ≤ u ≤ m(H⁰(FD)) = b_d(D).

Indeed the quotient of ker θ by ker H⁰(Fβ) has rank −u and embeds
in H⁰(FD). The dimension of the kernel of a generic pencil on a
submodule is bounded by the kernel dimension on the ambient module.
This dimension counts the preinjectives and is at least u on the
quotient. For the last equality the pushforward of O(−n) has d
summands of degrees ≤−1. The number of those of degree −1 is
dim H⁰(O(d−n))=max(0,d+1−n) by the projection formula.
The shifted terms contributing in degree zero therefore number
min(d,n−1). This also gives

    r(H^{−1}(FZ))=d m(Z)−b_d(Z)

for any H-module Z. The negative cohomology consists of copies of
the one-dimensional projective at vertex 1.

Since H is hereditary, the fiber of β on restriction is isomorphic
to K ⊕ L[−1] in the derived category. Apply F and take cohomology,
using H^{−1}(FM)=0. We obtain

    0 → H^{−1}(FD) → H⁰(FK) ⊕ H^{−1}(FL) → ker H⁰(Fβ) → 0.

K has no preinjectives since it embeds in M. Thus r(H⁰(FK))=d p(K).
Also r(M)−r(D)=r(K)−r(L), so the preceding rank calculations give

    u = d (p(M)−p(D)) + b_d(D) − b_d(L).

This proves both inequalities in (1). Even when u=0, a map of
modules with regular kernel can lose rank on the generic pencil
cokernels. The preinjective contribution in L measures that loss
when D has no preinjectives.
