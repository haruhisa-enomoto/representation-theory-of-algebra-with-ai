# Dominant dimension, tilting and one-sided relative resolutions

Date: 2026-09-10T23:17:16+09:00
Agent: /root, from independent arguments by /root/dell_generator_cogenerator and /root/last_layer_audit
Status: proved/agent

Use finite right modules over a finite-dimensional algebra A over any field.
These results concern the two conjectures in Marczinzik,
*Gendo-symmetric algebras, dominant dimensions and Gorenstein homological
algebra*, arXiv:1608.04212v2, `source/arxiv-source.tex`, lines 624--648:
IDPD says a nonprojective module of infinite dominant dimension has infinite
projective dimension; SGIRes says a noninjective module N with
Ext_A^{>0}(DA,N)=0 has infinite proper add(A direct_sum DA)-resolution
dimension. The proper-resolution definition is at lines 217--224.
Neither unrestricted conjecture is resolved here.

## The tilting restriction of IDPD is exactly Nakayama

For a fixed A, the following are equivalent:

1. Infinite dominant dimension of A implies selfinjectivity of A.
2. Every classical tilting A-module of infinite dominant dimension is projective.
3. Every classical tilting A-module of projective dimension at most one and
   infinite dominant dimension is projective.

Let Dom_infinity(A) denote the modules admitting an infinite coresolution
by projective-injective modules. It is extension-closed by the injective
horseshoe construction. It is also closed under kernels of epimorphisms.
Indeed, for 0->X->Y->Z->0 with Y,Z in this class, embed Y into its
projective-injective envelope Q. Then Q/X is an extension of Z by Q/Y,
both in Dom_infinity(A). Its projective-injective coresolution, appended
to 0->X->Q->Q/X->0, gives the required coresolution of X. Minimal
injective coresolutions are direct summands of the constructed ones.

If T is classical tilting and has infinite dominant dimension, its finite
add(T)-coresolution of A and this kernel closure imply domdim A=infinity.
Under (1), A is selfinjective, and a finite-pd module over A is projective.
This proves (1)=>(2), while (2)=>(3) is immediate.

Conversely suppose domdim A=infinity but A is not selfinjective. Write

    0 -> A -> I^0 -> C -> 0

for its first minimal injective step. The module I^0 is projective-injective,
C has infinite dominant dimension, and pd C=1. If C were projective the
sequence would split, making A injective. Put T=I^0 direct_sum C.
Its positive self-Ext vanishes: only Ext^1(C,C) needs checking. Any map
A->C lifts to A->I^0 because A is projective; that lift extends across
A->I^0 because I^0 is injective. Thus Hom(I^0,C)->Hom(A,C) is onto.
All cross Ext groups with I^0 vanish, and pd C=1 kills higher degrees.
The displayed sequence is a tilting coresolution of A by add(T).
Therefore T contradicts (3), proving the equivalence.

In particular IDPD_R(A)=>NC(A). The cosyzygy argument already occurred
inside the July 21 repair of the endomorphism-algebra implication in HI51;
this makes its fixed-algebra consequence explicit. The tilting restriction
is equivalent strength, not a resolution or a new way around Nakayama.

For a general noninjective M in Dom_infinity(A), put M_i=Omega^{-i}M.
The class of its finite projective-injective coresolution segment is
detected by

    Ext_A^{n+1}(M_{n+1},M)
      = Ext_A^1(M_1,M)
      = End_A(M)/(maps factoring through injectives).

The class corresponds to id_M. The last equality uses the extension
property of the injective envelope of M. This is the costable quotient;
replacing it by the quotient by projective-factor maps is unjustified.
Finite pd M does not kill these classes, since M is their second argument.

## One finite regular injective dimension suffices for SGIRes

Assume only id(A_A)=d<infinity. If a finite N has a finite ordinary
add(A direct_sum DA)-resolution and

    Ext_A^i(DA,N)=0 for 1<=i<=d,

then N is injective. In particular SGIRes_R(A) holds. Neither properness
of the resolution nor finite injective dimension of the left regular
module is required.

First, if N has finite injective dimension e>0, then

    Ext_A^e(DA,N) != 0.                                  (1)

In a minimal injective resolution ending in I^{e-1}->I^e->0 with
I^e nonzero, vanishing of this Ext would make
Hom(DA,I^{e-1})->Hom(DA,I^e) onto. Since I^e belongs to add(DA),
id_{I^e} would lift. The last differential would split, shortening
the injective resolution, a contradiction.

Second, for 0->X->Y->Z->0 the long Ext sequence gives

    id Z <= max(id Y, id X-1)

whenever the right side is finite, with the usual zero-module convention.
Each term of the given finite resolution has injective dimension at most d:
projective terms use id(A_A)=d and injective terms have dimension zero.
Induction from the left of that resolution therefore gives id N<=d,
independently of its length. Equation (1) and the assumed vanishing force
id N=0.

The source's positive case, lines 651--668, assumes that A is
Iwanaga--Gorenstein. This proof uses only the indicated right regular
injective dimension. It does not yield Gorenstein symmetry: dualizing
the entire argument changes the regular side whose finite injective
dimension is required. Without the finite-id hypothesis, projective
terms in the relative resolution may have infinite injective dimension;
the argument supplies no finite resolution to which (1) can be applied.

## Provenance and canonical implications

/root/dell_generator_cogenerator proved the tilting equivalence and isolated
the costable obstruction. /root/last_layer_audit proved the one-sided
SGIRes criterion. /root independently checked the closure construction,
the explicit tilting module, the quotient identifying the segment class,
and the two injective-dimension arguments. No computation was used.

Strengthen HI51 by the fixed IDPD=>NC consequence, its exact tilting
restriction, and the one-sided SGIRes criterion. The renewed full-resolution
goal and the two unrestricted conjectures remain open. No publication
novelty is certified.
