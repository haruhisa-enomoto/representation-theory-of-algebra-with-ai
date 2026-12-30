# First Hochschild homology: exact transfer and an actual Ext countermodel

Date: 2026-09-09T05:47:33+09:00
Agent: /root/gsc_n2 and /root/gsc_n2/tau_orbit_transport_audit; integration by /root
Status: proved/agent
Provenance: /root/gsc_n2 proposed the relation-ab example and the transfer
attack. Its child independently proved and audited the two arguments.
/root checked the explicit resolutions, both Ext actions, the chain-cone
calculation and the stable-endomorphism comparison before integration.

The canonical notation is that of [the evaluated defect](2026-09-09-045428-canonical-ext-actions-diagonal-corners-and-target-grade.md)
and [its Hochschild vanishing](2026-09-09-052002-canonical-hochschild-coinvariants-and-summand-obstructions.md):
pd D(A)=2, W is the minimal approximation kernel, L=Ext¹(W,W),
and alpha:A→Sbar=End(W)/[injectives] carries the specified two actions.
Neither a nonzero canonical W nor a new classical counterexample is asserted.

## A. Exact obstruction to transfer

Let alpha:A->S be any unital k-algebra map and let E be an S-bimodule,
also viewed as an A-bimodule by restriction. Put

    Omega^1_(S/A)=ker(S tensor_A S --multiplication--> S).

This is the module of relative noncommutative differentials, with
d(s)=1 tensor s-s tensor 1. No injectivity, surjectivity, or flatness
of alpha is assumed.

### A.1. The exact low-degree sequence

There is an exact sequence

    HH_1(A,E) -> HH_1(S,E)
      -> E tensor_(S^e) Omega^1_(S/A)
      -> HH_0(A,E) -> HH_0(S,E) -> 0.                 (1)

In the tensor product, E is the right S^e-module with
e dot (s tensor t^op)=t e s; the differentials are the corresponding
left S^e-module.

Here is a direct chain proof, including the degree-one term. The
Hochschild complexes C_n(A,E)=E tensor_k A^(tensor n) and C_n(S,E)
have the chain map induced by alpha. In degree zero it is the
identity on E. Its mapping cone has degree-n term

    C_n(S,E) + C_(n-1)(A,E)

and differential (c,b)|->(d_S c+alpha_*(b),-d_A b).
It has zero degree-zero homology. Every degree-one cycle is uniquely
of the form (c,-d_S c), with c in C_1(S,E), and boundaries identify
their c components modulo

    im d_2^S + im[C_1(A,E)->C_1(S,E)].

Consequently its first homology is

    (E tensor_k S)/(im d_2^S+E tensor_k alpha(A)).     (2)

The usual presentation d(st)=s d(t)+d(s)t identifies (2) with
E tensor_(S^e) Omega^1_(S/A): the Hochschild degree-two boundaries
impose the Leibniz relation, and the A-image imposes d(alpha(a))=0.
The cone homology sequence now gives (1).

### A.2. The canonical consequence is an equality, not a vanishing

For the canonical bimodule E=Ext^1(W,W)=L, the already audited
trace theorem gives HH_0(A,E)=HH_1(A,E)=0. Thus (1) specializes to

    HH_1(S,E)=E tensor_(S^e) Omega^1_(S/A).            (3)

This is the exact additional quantity that must vanish to transfer
the degree-one statement. Sufficient conditions include:

* the coefficient tensor on the right of (3) vanishes;
* Omega^1_(S/A)=0;
* alpha is a ring epimorphism, equivalently multiplication
  S tensor_A S->S is an isomorphism.

The last condition need not mean surjectivity of alpha. None of
these conditions has been established for the actual canonical map.
In general a map of algebras always gives the quotient statement for
HH_0, but it does not give surjectivity in HH_1.

### A.3. The right approximation itself preserves all stable endomorphisms

One map-specific simplification is available. For the canonical
right injective approximation

    0 -> W --i--> T_0 --f--> Z_2 -> 0,

cosyzygy and relative syzygy induce mutually inverse ring isomorphisms

    End(W)/[injectives] = End(Z_2)/[injectives].        (4)

For surjectivity towards End(W), extend i h:W->T_0 over i for any
h:W->W, using injectivity of T_0. The resulting endomorphism of T_0
induces z:Z_2->Z_2 with kernel map h. Conversely every z lifts to
T_0 because f is a right injective approximation.

For injectivity, suppose the induced h factors as W->I->W with I
injective. Extend its first map to T_0->I and subtract the resulting
endomorphism T_0->I->W->T_0 from the chosen lift. The adjusted lift
vanishes on W, so factors through f:T_0->Z_2. It follows that z
factors through T_0 and is zero in the injective quotient. The
usual choice-independence of kernel and cokernel lifts gives (4).

Under (4), the canonical map alpha is precisely the map on stable
endomorphism rings induced by the double cosyzygy of A. Thus the
possible relative-differential obstruction is already present in
the passage from A to Z_2; the subsequent right approximation does
not add new endomorphism classes. This does not make alpha a ring
epimorphism or eliminate the right side of (3).

## B. A realized Ext bimodule with all Hochschild homology zero

Over any field k, let A be the bound quiver algebra

    a,A:1->2,    b,B:2->3,    relation ab=0.

Paths follow the arrows, and modules are right modules. Its basis
consists of the three idempotents, the four arrows, and Ab,AB,aB;
thus dim A=10. Its global dimension is two: S_2 has a length-one
projective resolution and S_3 is projective, while S_1 has resolution

    0 -> P_3 --(b,0)--> P_2^2 --(a,A)--> P_1 -> S_1 -> 0.

Here P_i=e_iA. Let X have dimension vector (1,1,0), with a=1,A=0,
and let Y have dimension vector (0,1,1), with b=1,B=0. Set W=X+Y.

### B.1. Projective resolutions and the four Ext groups

The minimal resolutions are

    0 -> P_2+P_3 --(A,aB)--> P_1 -> X -> 0,
    0 -> P_3 --B--> P_2 -> Y -> 0.                    (1)

For the first sequence, the kernel of P_1->X has basis A,Ab,AB,aB:
the first three form the projective generated by A and the last is
an independent copy of P_3. The second sequence is immediate from
the kernel generated by B. Both modules have projective dimension
one.

Applying Hom to (1) gives

    Ext^1(X,X)=k,
    Ext^1(Y,Y)=k,
    Ext^1(X,Y)=k^2,
    Ext^1(Y,X)=0.                                    (2)

For the mixed group Ext^1(X,Y), the two coordinates are
Hom(P_2,Y)=Y_2 and Hom(P_3,Y)=Y_3; there is no image to quotient
out because Hom(P_1,Y)=Y_1=0. For either self-Ext, the differential
from Hom of the projective cover is zero because A acts as zero on
X and B acts as zero on Y. All higher Ext groups vanish by (1).

Direct arrow commutativity also gives

    End(X)=End(Y)=k,
    Hom(X,Y)=0,
    Hom(Y,X)=k f,

where f is the identity at vertex 2 and zero elsewhere. Thus
S=End(W) is the three-dimensional triangular algebra, with radical
generated by f=p_X f p_Y.

### B.2. The two radical actions are independent

Let E=Ext^1(W,W), with target actions on the left and source actions
on the right. Choose coordinates (r,s) for
p_Y E p_X=Ext^1(X,Y) as in (2).

Target pushforward by f keeps the P_2 coordinate and kills the P_3
coordinate, so

    f dot (r,s)=r in Ext^1(X,X).

For source pullback, lift f:Y->X to P_2->P_1 by e_2|->a. This
sends the generator B of Omega Y to aB, the second summand of
Omega X in (1). The map on first syzygies is therefore inclusion
into that P_3 summand. Consequently

    (r,s) dot f=s in Ext^1(Y,Y).                      (3)

Idempotent commutators kill the whole off-diagonal part of E, and
the remaining commutator map is

    p_Y E p_X -> p_X E p_X + p_Y E p_Y,
    (r,s) |-> (r,-s).

It is an isomorphism over every field. The length-one bimodule
resolution of the one-arrow algebra S therefore gives

    HH_0(S,E)=HH_1(S,E)=0,
    HH_i(S,E)=0 for i>=2.                             (4)

Nevertheless both diagonal self-Ext groups in (2) are nonzero.
Thus W has no rigid indecomposable direct summand.

### B.3. The injective quotient does not alter this endomorphism algebra

No nonzero endomorphism of W factors through an injective. Since X
and Y have nonzero self-Ext, neither is injective, and neither of
their identity maps can factor through an injective. The ideal of
endomorphisms factoring through injectives is consequently contained
in k f: multiplying a map with nonzero diagonal coefficient by the
corresponding idempotents would otherwise make such an identity
factor through an injective.

The map f cannot factor through an injective either. Such a
factorization would make its target pushforward on Ext^1(X,Y) zero,
contradicting the first equation of (3). Therefore

    End(W)/[injectives]=End(W)=S.

### B.4. An explicit canonical hypothesis fails

The module I_1=S_1 is injective, since vertex 1 is a source. Apply
Hom(-,X) to the displayed resolution of S_1. Its first two Hom
terms are k and k^2, with differential 1|->(1,0); the final Hom
term is X_3=0. Thus

    Ext^1(S_1,X)=k^2/k(1,0)=k.

In particular W does not belong to (D A)^perp. The example is not a
canonical approximation kernel and is not a counterexample to any
classical conjecture. It shows that finite pd, absence of higher
self-Ext, the injective quotient, and even simultaneous vanishing
of HH_0 and HH_1 of the actual endomorphism Ext bimodule do not
alone force a rigid indecomposable summand.

## Canonical implications

The canonical degree-one transfer obstruction is the stated relative
noncommutative-differential tensor. Even eliminating it would not, by
itself, force a rigid indecomposable summand: the ten-dimensional example
already has all Hochschild homology zero over its actual stable
endomorphism ring. Orthogonality to D(A) remains load-bearing. The
separate cokernel criterion uses that hypothesis to extract a
self-orthogonal module under additional, explicit map conditions.
