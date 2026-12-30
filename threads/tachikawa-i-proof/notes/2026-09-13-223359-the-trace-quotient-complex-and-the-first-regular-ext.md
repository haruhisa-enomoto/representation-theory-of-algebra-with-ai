# The trace-quotient complex and the first regular Ext

Date: 2026-09-13T22:33:59+09:00
Agent: /root
Status: proved/agent

Let A be a nonzero finite-dimensional algebra over any field. Set

    W=DA, I=tr_(Aop)(W,A), Q=A/I, K=DQ,

and suppose Q!=0. The canonical trace calculation identifies K with
the evaluation kernel of the left module W. Let I_A^bullet be the
minimal injective resolution of the left regular A, in degrees >=0.
Define

    d=domdim(_A A)=inf{j>=0 : I_A^j is not projective},
    g=grade_A K=inf{j>=0 : Ext_A^j(K,A)!=0},

with either infimum equal to infinity if its set is empty, and
Ext^0=Hom. Write fin.dim(Q) for the little finitistic dimension of
finite left Q-modules. Sections 1--3 require no Tachikawa hypothesis.

## 1. A genuine minimal projective complex over Q

The complex

    R^bullet=Hom_A(K,I_A^bullet)                     (1)

consists of finite projective left Q-modules. The action comes from
End_A(K)=Qop, so precomposition makes Hom_A(K,-) a left Q-module.
For a primitive idempotent p of A there is a natural identification

    Hom_A(DQ,D(pA))
       =Hom_(Aop)(pA,Q)=Qp.                         (2)

This also gives a convenient complex-level description:

    R^bullet
       = Q tensor_A Hom_A(W,I_A^bullet).            (3)

The second factor in (3) is a complex of finite left projectives,
obtained by the inverse Nakayama equivalence on injective terms.
It is minimal, because that equivalence preserves radical maps.
Reducing its matrices modulo I sends entries in rad A to rad Q.
Consequently R^bullet is itself a minimal complex of projectives:

    im(d_R^j) subset (rad Q) R^(j+1).               (4)

Neither (1) nor (3) asserts a derived base-change formula. In
particular no homological-epimorphism property of A->Q is used.
The actual cohomology is, by the injective resolution in (1),

    H^j(R^bullet)=Ext_A^j(K,A).                     (5)

For each indecomposable injective D(pA), the module Qp in (2) is
zero exactly when D(pA) is projective. Indeed Qp=0 iff p belongs
to I. If p belongs to I, finitely many trace maps, followed by
left multiplication by p, give an epimorphism from a finite sum
of W onto the projective right module pA. It splits, making pA
injective. The converse follows because an injective pA belongs
to add(W), and its inclusion in A contributes to the trace.
Duality finishes the equivalence.

Thus R^j=0 exactly when I_A^j is projective. Its first nonzero term
is in degree d if d is finite; if d is infinite, R^bullet=0.
In particular

    g>=d,   and d=infinity implies g=infinity.      (6)

## 2. Exact finite-pd modules from a vanishing prefix

Assume d is finite. Suppose H^j(R)=0 for d<=j<d+n, with n>=1.
Set

    T_n=coker[R^(d+n-1)->R^(d+n)].

Then there is an exact sequence of finite left Q-modules

    0->R^d->R^(d+1)->...->R^(d+n)->T_n->0.         (7)

It is a minimal projective resolution: (4) makes the kernel of
each cover radical, and R^d is nonzero. Hence

    pd_Q T_n=n.                                    (8)

For n=0 take T_0=R^d. In particular, if g is finite, this
constructs a module of projective dimension g-d; if g is infinite,
it constructs one of every nonnegative projective dimension.
There is no finite computation or coverage cutoff in this argument.

It follows that if f=fin.dim(Q)<infinity and d<infinity, then

    d <= g <= d+f.                                  (9)

Otherwise a vanishing prefix of length f+1 would contradict (8).
Together with (6), this proves, under finite fin.dim(Q),

    Ext_A^j(K,A)=0 for all j>=0
       iff domdim(_A A)=infinity.                  (10)

## 3. The zero-finitistic-dimension case

If fin.dim(Q)=0, equations (6) and (9) give the exact equality

    grade_A K=domdim(_A A),                         (11)

including the value infinity. This applies when Q is right Kasch,
meaning every simple right Q-module embeds in Q_Q, and hence when
Q is local or semisimple.

For completeness, the Kasch implication retains the proof in
[homological-implications:124](../../homological-implications/notes/2026-09-10-144025-right-kasch-thickening-preserves-full-orthogonality.md),
section 4. A nonzero final term Qp in a minimal finite left
projective resolution contains an element x with x rad Q=0,
using the right Kasch condition. Every entry of the final
differential is radical, so the differential kills x and cannot
be injective. Thus no positive finite left projective dimension
occurs. This argument does not require a split base field.

## 4. What this says under the Tachikawa hypothesis

Now assume Ext_A^{>0}(W,A)=0. The trace identity in Claim 4 is

    Ext_A^j(K,A)=Ext_(Aop)^(j+1)(W,I), j>=0.        (12)

Consequently, if fin.dim(Q) is finite,

    Ext_(Aop)^{>0}(W,I)=0
       iff domdim(_A A)=infinity.                  (13)

If d is finite, the first nonzero positive Ext from the right W
to I occurs between d+1 and d+fin.dim(Q)+1; when fin.dim(Q)=0
its degree is exactly d+1.

This describes the limitation of the trace-orthogonality attack.
Even if that orthogonality and finite fin.dim(Q) were established,
the consequence provided here would be infinite dominant
dimension, not self-injectivity. Applying the Nakayama conjecture
at that point would still be an unproved step. Conversely,
orthogonality of K with finite dominant dimension would force
fin.dim(Q)=infinity by the explicit modules (7).

The condition that Q have finite little finitistic dimension is
not established universally, and (13) does not establish its
left-hand side. The full Tachikawa hypothesis has not eliminated
either alternative or forced K=0.

## Canonical implications

The quotient Q supports the actual minimal projective complex (1),
without any Ext-preserving quotient assumption. Its first term
and first cohomology relate dominant dimension to grade of K,
with the exact finite-pd witnesses (7)--(8) and bound (9).
These results give a sharper obstruction to the trace route;
they are not a universal resolution or a novelty certification.
No computation engine was run, and no data files were produced.
