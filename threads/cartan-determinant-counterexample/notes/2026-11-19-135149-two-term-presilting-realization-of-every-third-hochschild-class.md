# Universal two-term presilting realization

Date: 2026-11-19T13:51:49+09:00
Agent: /root/dg
Status: proved/agent, not independently audited or owner-checked.

Use Claim 133's left
projective convention, and traversal-order multiplication on maps
between them (or take opposite endomorphism algebras throughout).
Write G=[[Delta,U],[V,D]], e=old sum, f=new sum, J=U tensor_D V and
J -> I subset Delta its old pairing. The new pairing VU=0. Let

    P=Ge,     Q=Gf tensor_D V,    X=[ Q --ev--> P ]

in cohomological degrees -1,0, split into n summands using the old
idempotents. Then the two-stage dg model K=(J -> Delta) of Claim 133
is a dg subalgebra of End^bullet_G(X), and the inclusion is a
quasi-isomorphism. In degree zero send a to right multiplication on
P and to 1 tensor r_a on Q. In degree -1 identify J with Hom(P,Q)
by the old projective adjunction. The commutator differential takes
j to (r_pi(j),0), since the other composite is VU=0. This lies in the
indicated copy of Delta since I acts trivially on V. Degree-minus-one
products vanish; composing with the lifted Delta gives exactly the
prescribed bimodule action. The quotient in degrees 0,1 is contractible:
its map is End_D(V) -> Hom_D(V,V), the identity up to sign, since
f applied to ev gives the identity on V. This verifies in particular
the actual dg products, not only the Euler matrix.

RHom(Gf,X)=0, since f ev is invertible. The two-term silting object
X plus Gf[1] generates perf G by the cone triangle and has no positive
self-maps: X is presilting by the preceding dg calculation, and
Hom(X,Gf[1+i])=0 for i>0 by the range of the projective complexes.
Thus the construction is a projection in a genuine full silting
object. The input O,N,kappa is arbitrary. J can always be chosen
to be *one* external tensor: the injection of N into finitely many
copies of D_k(O^e) can be written as N -> (D_k(O)^r) tensor D_k(O),
with the appropriate left/right regular dual actions. D=k then uses
only one new vertex. For Claim 133's explicit example choose instead
J=(X plus X) tensor Y, reducing G from dimension 28 to 24
(14+6+3+1). Its old dga and the negative determinant are preserved.

For a finite-global-dimension ordinary ambient take the basic ADR
algebra of G, using the opposite convention if needed. It has
the ordinary corner G on all original projectives and is
quasihereditary, hence finite-global-dimensional. Reference for
the ADR generator and smoothness: Orlov arXiv:1402.7364v5, source
in the repository, section on finite-dimensional algebras, or
Conde arXiv:1506.07923v2, TeX lines 208--214, 328--333. Extension along the projective
corner embeds the additive category of projectives fully faithfully
in the ambient projectives, hence does so on their dg categories
of bounded complexes. The same X now has the required two-term
presilting realization in a smooth ambient. The missing condition
is admissibility of thick(X) there. For a smooth proper ambient and
proper End(X), admissibility is equivalent to its smoothness: either
use admissible component smoothness, or use smoothness of End(X) to
see that restriction Hom(X,-) and the dual adjoint take values in
perfect modules. Thus finding a smooth ambient realizes *every* such
datum and cannot by itself detect the CDC examples.

In fact the ambient can itself be made two-stage dg and smooth.
Inside perf ADR(G) take a left add(X)-approximation F:Lambda -> X'
and let Z=Cone(F), where Lambda is the ordinary smooth ambient and its
regular projective sits in degree zero. The approximation exists by
finite-dimensional Hom. Z is still two-term projective. Then X+Z is
silting: Hom(X,Z[i])=0 for i>0 by the approximation triangle and the
two-term ranges, Hom(Z,X[1])=0 by the approximation property, higher
positive Hom(Z,X[i]) by degree, and Hom(Z,Z[1])=0 by the triangle
and Hom(Z,Lambda[2])=0. The triangle also shows generation. Removing
duplicate summands preserves the selected copy of X (or retain the
original dg corner before passing to a basic equivalent). Its dg end
is smooth proper, connective and of amplitude <=1 by derived Morita
invariance and the two-term range. Thus every datum of Claim 133 has
an explicit realization as dg corner of a smooth proper two-stage
source. This includes the negative, singular datum, so even the
ambient amplitude bound supplies no automatic admissibility.
