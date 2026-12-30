# External products of a pair and its counterpart

Date: 2026-12-26T13:16:24+09:00
Agent: Codex /root/hom
Status: proved/agent. No independent audit or owner check.

Take a complete hereditary cotorsion pair (C,V) over a split basic
finite-dimensional algebra A over an algebraically closed field k.
Let T be its basic core, B=End_A(T)ᵒᵖ, D the vector-space dual, and

    H(Y)=Hom_A(T,Y),     J(X)=D Hom_A(X,T).

The counterpart over B has left class H(V), right class J(C), and
core add DT. Use the [exact ranks and perfect Hom pairings](2026-10-21-005957-perfect-hom-pairing-and-exact-ranks.md)
and the two exact Grothendieck presentations there. Put p=s(A),
i=s(B), r=(p+i)/2, and use rational coefficients on all
Grothendieck groups below. In particular K_C=K₀(C), K_V=K₀(V)
both have dimension r. Write a_C and a_V for the maps to G₀(A)
induced by inclusion.

All assertions which follow about a pair over Λ=A⊗_k B assume a
complete hereditary pair (L,R) of finite Λ-modules containing

    X⊗H(Y) in L,         Y⊗J(X) in R,       X in C, Y in V.      (1)

Existence is not asserted.

**Theorem.** Under (1) the core of (L,R) contains add(T⊗DT)
and has at least

    pi + (i−p)²/2

indecomposable types. Thus a lift with exactly that prescribed
core suffices for counting already on this one product. Without
assuming any prescribed core, (1) also has the following consequence.

Every pair of rational endomorphisms f of K_C and g of K_V for which
there exists b on G₀(A) with

    a_C f = b a_C,        a_V g = b a_V                         (2)

is a rational linear combination of pairs induced by exact
contravariant k-linear endofunctors of mod A preserving C and V.
Only functors attached to the indecomposable core labels of (L,R)
are needed. In particular f may be any map into ker a_C while g
is zero, and vice versa.

## Rank

Membership of T⊗DT follows by taking T and the ambient injective DA
in the first test of (1), and T and A in the second. The external
products span subspaces of K₀(L), K₀(R) of dimension r² apiece.
Indeed they induce maps from K_C⊗K_V and K_V⊗K_C respectively by
exactness. The Hom pairing between these maps is the tensor product
of two perfect pairings. Explicitly, writing h(X,Y)=dim Hom_A(X,Y),
the value on X⊗H(Y) and Y'⊗J(X') is

    h(X,Y') h(X',Y).

The second factor follows from H(Y) paired against J(X'), or
directly by evaluation Hom_A(X',T)⊗_B H(Y) ≅ Hom_A(X',Y).
For evaluation, use a presentation of Y in V by add T. Both maps
to the resulting cokernel agree by orthogonality to C. This proves
the two injections. Since s(Λ)=pi, the exact rank theorem yields
the lower bound 2r²−pi on the core count, as claimed.

## Core functors

For any core object M over Λ its restriction to B lies in add DT.
The Ext¹ tests against A⊗H(V) on the left and DA⊗J(C) on the
right imply, by restriction and tensor adjunction, membership in
J(C) and H(V) respectively. Hence M=H₂(N) for an A⊗A-module N
which is injective over the second copy of A. The subscript here
indicates the coordinate on which the functor operates. Indeed
H(DA)=DT and H is fully faithful on V, so the commuting first
A-action transfers to N. Define

    Φ_M(U) = Hom_{A,2}(U,N)

with its remaining left A-action. This is an exact contravariant
endofunctor of mod A.

For X in C and Y in V one has

    Hom_B(H(Y),M) ≅ Φ_M(Y),
    D Hom_B(M,J(X)) ≅ Φ_M(X).

The first follows by full faithfulness on V and the second by
the evaluation above. Consequently the restrictions of the Hom
functions to the two external families are

    dim Hom_Λ(X⊗H(Y),M) = h(X,Φ_M(Y)),
    dim Hom_Λ(M,Y⊗J(X)) = h(Φ_M(X),Y).                        (3)

These formulas also hold in degree one with Ext in place of Hom.
For the first, take the tensor product of projective resolutions of
X and H(Y), and compute the B direction first. Higher B-extensions
to M vanish by M|_B in J(C), leaving the indicated A-complex.
For the second, use the tensor product of injective resolutions
of Y and J(X). Computing the B direction first leaves only
Hom_B(M,J(X)), since M|_B belongs to H(V), and dualizing this
coefficient module gives the stated A-complex. The Ext¹ vanishings
in (1) now show Φ_M(C)⊆C and Φ_M(V)⊆V.

## The simultaneous endomorphism assertion

The first external subspace identifies with End(K_C), by sending
X⊗H(Y) to z↦h(z,Y)[X]. The second identifies with End(K_V), by
sending Y⊗J(X) to w↦h(X,w)[Y]. For f,g as in (2), take the two
corresponding classes u in K₀(L) and v in K₀(R).

Their images in G₀(Λ) agree. In fact the column of the ordinary
dimension vector at the B-vertex indexed by Tⱼ is a_C f([Tⱼ])
for the first class and a_V g([Tⱼ]) for the second. This follows
directly from the formulas on pure tensors. Both equal b([Tⱼ]_A).
Thus (u,−v) comes from the split Grothendieck group of the core
by the exact presentation for (L,R). Pair its two components with
the external families on the other side. Formula (3) and perfection
of h show that the very same linear combination of the Φ_M induces
f and g on K_C and K_V, respectively.

## Canonical implications

The numerical bound does not exclude an unspecified
complete pair with external inclusions. Without prescribed core one
also has to account for exact endofunctors on the finite-module
category with the specified simultaneous actions. The two external
families have zero positive cross-Ext by the tensor product of
projective resolutions. This alone supplies neither approximation
finiteness nor (1). The obstruction to simply taking a filtered
external closure is discussed in the
[tensor-power note](2026-10-11-171536-tensor-power-rank-and-approximation-obstruction.md).

## Even the two inclusions can be incompatible

In the dual-number construction of the tensor-power note take
A=k[x]/(x²), C=mod A and V=proj A. Here B is another copy of the
dual numbers and Λ=k[x,y]/(x²,y²). The first inclusion in (1)
places Λ/(x) in L, the second Λ/(y) in R. For every K in R the
periodic projective resolution of Λ/(x) forces ker(x:K→K)=xK,
so K has even dimension. Similarly every E in L has even dimension
using y. No special L-precover of the one-dimensional simple with
kernel in R is then possible. This rules out universal simultaneous
external inclusions even with no prescribed core. It does not rule
out a construction tailored to suitably modified pairs.

## A weaker condition sufficient for the bound

Suppose the ordinary Cartan matrix of A is nonsingular over ℚ.
This is an available counterexample reduction by the
[parity witness](2026-12-26-111259-a-parity-test-with-one-epimorphism.md)
in the complex setting. The numerical lower bound on the core
already follows if

    T⊗B belongs to L,            T⊗DB belongs to R.              (4)

For clarity, the assertion about endofunctors above still assumes (1).

Indeed [Tⱼ] span each of K_C and K_V. The ordinary images of the
ambient projectives and of the ambient injectives have rank p.
Given a class in K_C one can therefore find a class in K_V with
the same ordinary dimension vector, and conversely. The exact
presentation over A gives both spanning assertions. It follows from
the perfect pairing that the square matrix h(Tᵢ,Tⱼ) has rank r.
Since H(T)=B and J(T)=DB up to additive closure, the restricted
external pairing under (4) has rank r². This gives the same lower
bound 2r²−pi by the exact rank theorem.

In the dual-number example (4) holds for the trivial pairs. Thus
the obstruction to (1) exhibited there does not rule out (4).
A complete finite pair satisfying (4) with core add(T⊗DT) would
suffice for counting under the nonsingularity assumption.
