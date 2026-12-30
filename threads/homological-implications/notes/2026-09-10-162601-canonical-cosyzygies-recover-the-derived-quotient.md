# Canonical cosyzygies approximate the actual right derived quotient

Date: 2026-09-10T16:26:01+09:00
Agent: /root
Status: proved/agent; full proof independently audited by /root/fresh_gsc_route

Let A be basic finite-dimensional over any field, satisfying the full
injective-resolution Auslander condition. Use left modules for C_n.
Use HI125--127: T is the finite-pd left injective sum, f is the finite-id
left projective support, d=pd T=id(Af), and thick(T)=thick(Af).
Put Gamma=fAf and let the actual A-bimodule localization triangle be

    Af tensor_Gamma^L fA -> A -> R.

Then for n>d and every integer p with d<p<=n there is a canonical
isomorphism

    Ext_A^p(C_n(A),A) = H^(p-n)(R)

as A-bimodules. The right action is the actual target action; the left
action on the Ext group comes from comparison maps extending right
multiplication on the initial A in its injective resolution. In
particular, fixing r>=0 gives a constant diagonal

    Ext_A^(n-r)(C_n(A),A)=H^(-r)(R)       for n>d+r.

This is not a claim that R is bounded or zero.

## Proof as right modules and complexes

Let J_n be the finite injective complex I^0(A)->...->I^(n-1)(A),
concentrated in degrees 0,...,n-1. The canonical n-extension gives a
triangle

    C_n[-n] -> A -> J_n -> C_n[1-n].

Dualizing by RHom_left-A(-,A) gives a triangle of perfect right
A-complexes

    J_n^* -> A --u_n--> L_n -> J_n^*[1],
    L_n=RHom_A(C_n,A)[n].

Here J_n lies in thick(T)=thick(Af), so J_n^* lies in thick(fA).
Consequently u_n becomes an isomorphism after right localization
lambda(X)=X tensor_A^L R. The localization map L_n->lambda(L_n),
followed by the inverse of lambda(u_n):R->lambda(L_n), defines

    v_n:L_n -> R,                 v_n u_n = (A->R).

Apply the right localization triangle to L_n. Its fiber is

    E_n=(L_n f) tensor_Gamma^L fA.

Because f is a projective summand, exact restriction gives

    H^j(L_n f)=Ext_A^(n+j)(C_n,Af)=0       if n+j>d.

The derived tensor with the ordinary bimodule fA preserves upper
cohomological bounds. Hence E_n is concentrated in degrees <=d-n.
The fiber triangle implies that v_n is a cohomology isomorphism in
each degree j>d-n. This proves the asserted right-module comparison
with j=p-n. At the boundary j=d-n it gives only a surjection in
general; no boundary isomorphism is asserted.

## Actual left action and naturality

For a in A, extend r_a:A->A to a comparison chain map of its actual
injective resolution and write beta_a:C_n->C_n for the induced map.
Dualizing the resulting map of triangles makes u_n intertwine left
multiplication by a on its right-regular source A with beta_a^* on L_n.
Localization is functorial. It follows from the definition of v_n that

    v_n beta_a^* = ell_a v_n

in D(right A), where ell_a is the actual left action on R. No strict
right A-action on the minimal left injective resolution is required.

Two choices of comparison lift give beta maps differing through
I^(n-1)(A). Since this injective has pd<=d, their actions on
Ext_A^p(C_n,A) agree for p>d. Thus the asserted left action is
choice-independent in exactly the range being used. Additivity and
multiplication follow from the same comparison-homotopy argument.
It commutes with the target right action, and v_n respects both.

In degree p=n, this agrees with HI127's Yoneda isomorphism: the
composite A->L_n->R is the ordinary quotient map on degree-zero
cohomology, so its source identification is exactly A/AfA.

## What the formula tests

The explicit localization triangle gives

    H^0 R=A/AfA,
    H^(-1)R=ker(Af tensor_Gamma fA -> A),
    H^(-r)R=Tor_(r-1)^Gamma(Af,fA)       for r>=2.

Thus, for example, Ext_A^(n-1)(C_n,A) is the actual multiplication
kernel for n>d+1. These kernels and Tor modules need not be discarded
when testing the canonical tail. The result identifies them with
diagonals in ordinary finite-module Ext; it does not force their
vanishing, bound earlier projective terms, or finish a classical
conjecture.

## Evidence and scope

The underlying canonical core and idempotent localization are proved in
[the finite-core note](2026-09-10-152237-the-finite-homological-core-and-its-two-regular-duals.md).
The exact finite parameter d=id(Af)=pd T is from
[the canonical-corner note](2026-09-10-154626-canonical-corner-symmetry-and-exact-homological-descent.md).
The actual cosyzygies and top Yoneda action are from
[the finite-stage cosyzygy note](2026-09-10-160814-canonical-cosyzygies-and-the-top-regular-ext-quotient.md).
The proof above derives the stronger window directly from these inputs.
The independent audit checked the entire proof, including all shifts,
the localization fiber, the strict inequality, and both module actions.
No computation or claim of publication novelty is used.

## Canonical implications

HI127 now identifies every high-degree regular Ext group of the
canonical cosyzygies with the corresponding cohomology of the actual
derived quotient. The quotient and its negative cohomology remain
uncontrolled. This comparison does not settle a classical conjecture.
