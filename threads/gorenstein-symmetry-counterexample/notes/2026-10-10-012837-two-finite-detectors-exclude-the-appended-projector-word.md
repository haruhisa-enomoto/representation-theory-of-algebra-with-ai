# Two finite block detectors exclude the 78848-dimensional appended word

Date: 2026-10-10T01:28:37+09:00
Agent: /root/cotilting_construction; record assembled by /root
Status: proved/agent, not independently audited or owner-checked.
No new QPA calculation is used. This proves both regular dimensions of
the ordinary algebra in the preceding placement note are infinite.

Use the notation and actual functors of
[the ordinary-placement note](2026-10-10-012344-ordinary-placement-and-cyclic-transfer-of-the-mutated-object.md). In particular

    B0=thick(E,F,G), P0={}^perp B0, Π0=j0r0,
    Y=L_FG, Q=S^-1Y[2],
    V=Π0 S²R_Q, U=r0S²R_Qj0.

The ordinary word is hVq and its exact transported tests are recorded in
that note. This argument preserves its additional placement seeds.

## 1. Two elementary mutation blocks

The ordered exceptional block B0 can be written <E,Y,F>. The actual
triangle F[-2]^7→G→Y gives

    RHom(E,Y)=Q[-2]^31⊕Q[-3]^35,
    RHom(Y,F)=Q[1]^7.

Set D=L_YF and J=R_YE. Then

    B0∩Y^perp=thick(E,D),
    B0∩{}^perp Y=thick(J,F).                                 (1)

Both are full two-object exceptional blocks. Their only forward Hom is

    RHom(E,D)=Q^217⊕Q[-1]^240,
    RHom(J,F)=Q^217⊕Q[-1]^240.                               (2)

To see the first formula, apply RHom(E,-) to the universal evaluation
Y[1]^7→F→D. Its source has dimensions217 in degree1 and245 in degree2,
and the target is Q[-2]^5. The degree2 map has rank5: the35-dimensional
degree3 part of RHom(E,Y) is the connecting term
RHom(E,F)[-1]^7, so the induced map is the contraction of the two
seven-dimensional evaluation factors, tensored with the identity of
Ext²(E,F). Thus the cone has dimensions217 and245−5=240 in degrees0,1.
For the second formula apply RHom(-,F) to
J→E→Y[2]^31⊕Y[3]^35. The same evaluation contraction gives the same
rank and the same cone. This uses actual connecting maps, not a generic
maximal-rank assumption.

Each of the two-object blocks is formal: its radical arrows have degrees
0 and1 and all go from its first object to its second. No pair of
radical arrows is composable. A strictly unital minimal A-infinity model
therefore has no higher radical products or higher module operations on
two or more radical inputs. A coefficient module on either block is
controlled by its two graded spaces and its one-arrow actions.

## 2. The forward inner return is conservative

Suppose Z∈P0 and UZ=0. Put X=j0Z and T=R_QX. Then S²T∈B0, so write
T=S^-2T0 for T0∈B0. The mutation image lies in {}^perp Q. By Serre
duality and S²Q=SY[2],

    RHom(T,Q)=RHom(T0,S²Q)=D RHom(Y[2],T0)=0.

Consequently T0∈B0∩Y^perp=thick(E,D).

Also RHom(Q,F)=0. Applying RHom(-,F) to T→X→Q tensor D RHom(X,Q)
and using X∈{}^perp B0 gives RHom(T,F)=0. Equivalently,

    RHom(SF,T0)=0.                                           (3)

The coefficient in(3) on the two-object block in(1) has values

    RHom(SF,E)=Q[-4]^23,
    RHom(SF,D)=Q[-2]^2688⊕Q[-3]^3216.                        (4)

The first is the existing inverse-Serre table. For the second, that
table and the triangle of Y give

    RHom(SF,F)=Q[-4]^67,
    RHom(SF,G)=Q[-4]^384,
    RHom(SF,Y)=Q[-4]^384⊕Q[-5]^469.

Apply RHom(SF,-) to Y[1]^7→F→D. The degree4 contraction has rank67,
by precisely the connecting-map argument of section1. Its cone has
degree2 dimension7·384=2688 and degree3 dimension7·469−67=3216.

Every arrow of(2) starts at E and has degree0 or1. Its action on the
degree4 value at E would land in degree4 or5 at D, where(4) is zero.
Thus the coefficient module is the direct sum of nonzero shifts of
both simple augmentation modules. It is conservative on perfect
objects: if tensor with it vanishes, tensor with both simples vanishes;
the finite radical filtration of the regular two-object algebra then
forces the original perfect object to vanish. Therefore(3) implies
T0=0, and T=0.

It follows that X∈thick(Q). Since Q is exceptional, objects of thick(Q)
are finite direct sums of shifts of Q. But RHom(Q,G)=Q[-2] is nonzero,
so no nonzero such object lies in {}^perp B0. Thus X=Z=0. This proves

    U is conservative.                                      (5)

## 3. The adjoint inner return is conservative

Write S0 for the Serre functor of P0. The right adjoint of r0 is
S j0 S0^-1. Therefore

    U^R=r0 L_Q S^-1 j0 S0^-1.

It is enough to show that A0=r0 L_Q S^-1j0 is conservative. Suppose
A0Z=0, put X=S^-1j0Z, and put T=L_QX. Then T∈B0. As L_Q takes values
in Q^perp and SQ=Y[2], Serre duality gives

    RHom(Q,T)=D RHom(T,Y[2])=0.

Hence T∈B0∩{}^perp Y=thick(J,F).

The backward exceptionality RHom(Y,E)=0 gives RHom(Q,N_E)=0. Also
RHom(X,N_E)=0 since N_E=S^-1E[2] and j0Z∈{}^perp B0. Applying
RHom(-,N_E) to Q tensor RHom(Q,X)→X→T therefore gives

    RHom(T,N_E)=0.                                          (6)

The actual contravariant coefficient on thick(J,F) has values

    RHom(F,N_E)=Q[-2]^23,
    RHom(J,N_E)=Q[-2]^5091⊕Q[-3]^5759⊕Q[-4]^140.             (7)

Indeed the triangle of Y and the existing table give
RHom(Y,N_E)=Q[-1]^161⊕Q[-2]^4. Apply RHom(-,N_E) to
J→E→Y[2]^31⊕Y[3]^35. The induced source has cohomology only in
degrees3,4,5, while RHom(E,N_E)=Q[-2]^100. The map is zero in Db(Q),
so its cone has the displayed dimensions

    5091=100+31·161,
    5759=31·4+35·161,
    140=35·4.

The140-dimensional degree4 coefficient at J is an actual direct summand
of this minimal module. The only possible arrow actions enter J from
the coefficient at F, in degree2, along arrows of degree0 or1. Their
outputs can have degree2 or3, never4. There are no longer radical
strings and hence no higher operation that could attach this summand.
Thus(6) implies RHom(T,L_J)=0 for the simple augmentation coefficient
at J. After discarding the J-supported part of the remaining module,
its quotient is L_F[-2]^23. The resulting triangle and(6) give
RHom(T,L_F)=0 as well. The radical filtration of the regular algebra
then gives T=0, as in section2. This argument does not require the
degree2/3 arrow actions of(7) to vanish.

Now L_QX=0 means X∈thick(Q). Therefore j0Z=S X lies in thick(SQ)=
thick(Y)⊂B0. Since j0Z∈P0, it is zero. Hence A0 and U^R are
conservative:

    U^R is conservative.                                    (8)

## 4. Direct surviving seeds on both sides

There is no need to identify all composed adjunction defects with all
stage defects. Each side has a direct surviving seed from the ordinary
placement construction.

First Π0SF is nonzero. To prove this, the old inverse-Serre table gives

    RHom(SF,E/F/G)=Q[-4]^(23,67,384).                         (9)

On the formal three-object model of B0, all radical arrows have degree2.
All actions and higher actions on(9) are zero by degree, so(9) is a
direct sum of nonzero simple augmentation coefficients at all three
vertices. If SF belonged to B0, its corepresentable Hom functor would
have this nontrivial direct-sum decomposition. Full faithfulness of the
derived Yoneda functor would contradict the exceptionality of SF.
Thus SF∉B0 and Π0SF≠0.

The right P-placement seed in the78848 word is exactly Π0SF, already
inside P0. By(5), every V-power of this object is nonzero. Hence the
right regular injective dimension is infinite.

For the left side, N_F∉B0 by the identical argument with the
contravariant coefficient

    RHom(E/F/G,N_F)=Q[-2]^(288,67,13).                        (10)

Its full-support semisimple decomposition would contradict the
exceptionality of N_F if N_F belonged to B0. Write V=j0f, so U=fj0.
Then

    (V^R)^n=f^R(U^R)^(n-1)r0,    n≥1.

Since U^R=r0f^R is conservative by(8), f^R is conservative too. Thus

    ker((V^R)^n)=ker r0=B0 for every n≥1.

The left B-placement seed is N_F, so it survives every adjoint power.
The left regular injective dimension is therefore infinite as well.

This proves that the ordinary78848-dimensional,88-simple algebra
specified in the placement note has both regular injective dimensions
infinite. The29-dimensional placement, actual isolated-mutation
realization, and complete seed bookkeeping remain positive reusable
constructions. The conclusion excludes this appended word only.
