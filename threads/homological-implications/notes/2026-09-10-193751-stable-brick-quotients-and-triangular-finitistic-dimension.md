# Stable-brick quotients and triangular finitistic dimension

Date: 2026-09-10T19:37:51+09:00
Agent: /root/fresh_nakayama_route
Status: proved/agent; complete independent proof audits by /root and /root/fresh_arc_route
Scope: finite-dimensional algebras over every field; LEFT finite modules

The examples in HI132 do not refute detection of finite projective
dimensions by stable bricks. This note proves such detection for two
classes through actual quotients of indecomposable projectives. It
does not establish the proposed equality for an arbitrary algebra.

A stable brick means a nonzero projective-free module whose stable
endomorphism ring, modulo all maps through finite projectives, is a
division ring. We take the supremum of the empty set of positive
stable-brick projective dimensions to be zero when comparing it
with findim.

## 1. Quotienting by a split radical submodule

Let P be an indecomposable projective A-module and let U be a
nonzero direct summand of rad P. Put M=P/U. Then M has simple top,
is indecomposable, and is not projective: otherwise its cover P->M
would split, contradicting indecomposability of P and nonzero U.

Every radical endomorphism of M induces zero on its simple top.
Indeed any endomorphism nonzero on that top is surjective by
Nakayama's lemma and hence invertible. Thus its image lies in rad M.
The chosen splitting rad P=U direct_sum L identifies rad M with L
and gives an A-linear section rad M->rad P. Every radical
endomorphism of M therefore factors through P.

Conversely an endomorphism factoring through a projective cannot
be invertible, since that would make M projective. Consequently

    [proj](M,M)=rad End_A(M),
    End_st-A(M)=End_A(M)/rad End_A(M),                  (1)

which is a division ring. Thus M is an actual stable brick. If
pd_A U=t<infinity, then its minimal projective-cover sequence gives

    pd_A M=t+1.                                       (2)

For t=0 this uses the nonprojectivity already checked. No splitness
of the field or of the residue division ring is assumed.

Suppose now rad² A=0 and X has finite pd d>=1. Its first minimal
syzygy is a nonzero semisimple module of pd d-1. Choose a simple
summand S of maximal pd. Projecting its inclusion in the projective
cover of X to one indecomposable summand P gives a nonzero
injection S->rad P. Since rad P is semisimple, this image is a
direct summand. Equations (1)--(2) produce a stable brick of pd d.

Thus for every radical-square-zero A, every positive finite pd
occurring on a module also occurs on an actual stable brick. This
includes all nonsplit and nonbasic algebras over the chosen field.

## 2. Quotienting by a brick submodule

Here is a separate general quotient criterion; the radical need
not split. Let U be a nonzero ordinary brick embedded by
j:U->P into rad P, with P indecomposable projective, and put
q:P->M=P/U. Again M is indecomposable and nonprojective.

Every alpha in End_A(M) lifts to f in End_A(P), with qf=alpha q.
Such f preserves U. Its restriction to U is independent of the
lift: another lift differs by j a with a:P->U. If a j were a
nonzero endomorphism of the brick U, it would be invertible and
(a j)^(-1)a would split j. A nonzero submodule of rad P cannot
be a direct summand of P, so a j=0. Restriction therefore defines
a unital algebra homomorphism

    rho:End_A(M)->End_A(U).                            (3)

Its kernel is exactly the projective-factor ideal. If rho(alpha)=0,
the lift f kills U and descends to g:M->P, giving alpha=qg.
Conversely, suppose alpha factors as M->Q->M with Q projective.
Lift Q->M across q. Composing with M->Q and q then gives a lift
P->P of alpha that kills U. This proves the converse inclusion.
Consequently

    End_st-A(M) embeds unitally into End_A(U).          (4)

A finite-dimensional unital subalgebra of a division k-algebra is
itself a division algebra: the inverse of any nonzero element is
a polynomial in that element, by its minimal polynomial. Thus M
is a stable brick. The dimension formula (2) also applies when
U has finite pd. No claim that the embedding (4) is surjective
is needed or made.

The two criteria are distinct. A split radical summand need not
be a brick, and a brick submodule need not split inside the radical.

## 3. The exact finitistic dimension of the triangular class

Let R be a nonzero finite-dimensional algebra with findim_left R=0, let
H be a nonzero algebra of finite global dimension g, and let W
be a finite H--R bimodule. Put

    Lambda = [[R,0],[W,H]].

Left Lambda modules are triples (X,Y,phi), with X a left R-module,
Y a left H-module, and phi:W tensor_R X->Y. Old-corner modules
(0,Y) have exactly their H-projective dimensions: their minimal
projective covers, and all subsequent covers, are old-corner
projectives (0,Q).

If W=0, findim Lambda=g. If W is nonzero, put s=pd_H W. Then

    findim Lambda=max(g,s+1).                           (5)

To prove the upper bound, let (X,Y,phi) have finite pd. Restriction
to the R corner is exact and sends projectives to R-projectives.
The findim-zero hypothesis therefore makes X projective. The induced
module (X,W tensor_R X,id) is Lambda-projective, and W tensor_R X
is a summand of a finite direct sum of W. Choose an old-corner
projective Q whose map to Y covers coker phi, and lift that map
to Y. This gives an epimorphism

    (X,W tensor_R X,id) direct_sum (0,Q)
        -> (X,Y,phi)

whose kernel is (0,L), with an exact H-module sequence

    0 -> L -> (W tensor_R X) direct_sum Q -> Y -> 0.

For g>=1 the projective-dimension inequality gives

    pd_H L <= max(s,g-1).

For g=0 the kernel is projective. The old-corner dimension equality
then gives the upper bound in (5). This argument also shows that
every triple with projective X has finite pd, but it does not
assert such a restriction converse for a general Frobenius extension.

Old-corner simples attain g when g>0. The module (R,0,0) has the
minimal projective-cover sequence

    0 -> (0,W) -> (R,W,id) -> (R,0,0) -> 0.

Its nonzero kernel lies in the radical, so its pd is s+1. This
proves the lower bound and (5), including g=0. For W=0 one just
has the product R times H, proving the separately stated case.

## 4. Stable bricks attain the positive value in (5)

If W=0, or if s<g, a simple old-corner module of pd g is already
an ordinary and stable brick whenever g>0. Thus consider W!=0
and s=g. Choose a primitive idempotent e of R with

    pd_H(W e)=g.

Such an e exists by the direct-sum decomposition of W into its
right primitive-idempotent components. Among the nonzero H-submodules
of W e of pd g choose L of least positive k-dimension.

Then L is an ordinary H-brick. For a nonzero noninvertible
endomorphism f of L, both ker f and im f are nonzero proper
submodules of L. Their projective dimensions are at most g,
because gl.dim H=g. If both were below g, the short exact
sequence 0->ker f->L->im f->0 would give pd L<g. Therefore at
least one has pd g, contradicting the choice of L. For g=0 the
same contradiction is immediate, since every nonzero submodule
has pd zero. Thus every nonzero endomorphism is invertible.

The indecomposable Lambda-projective associated to e is

    P=Lambda e=(R e,W e,id).

The module U=(0,L) is a brick submodule of rad P. It need not be
stable under the right R action on W e: being an H-submodule is
exactly what is needed for (0,L) to be a Lambda-submodule. Its
projective dimension over Lambda is g, by the old-corner identity.
Section 2 therefore gives the actual stable brick

    N=Lambda e/(0,L),
    pd_Lambda N=g+1=findim Lambda.                     (6)

If findim Lambda=0 there is no positive value to detect. In all
other cases (6) or an old-corner simple attains it. Consequently

    findim Lambda
      =sup{pd M : M is a finite-pd projective-free stable brick},

with the zero convention stated at the beginning. The theorem
allows arbitrary R with findim_left R=0, arbitrary finite-gl.dim H, and
arbitrary W; there is no bimodule projectivity, commutativity,
locality, split-field or positive-grading hypothesis.

In particular every finite-dimensional local R is allowed, since
such an algebra is right Kasch and hence has left findim zero by
HI132. Self-injectivity is not needed anywhere in this proof.

## 5. Why the proof does not yet cover arbitrary finite-pd modules

For a general finite-pd module of pd d, its first syzygy embeds
in a projective, but a nonzero submodule of that syzygy can have
infinite pd. The minimum-length argument in Section 4 uses the
global bound on EVERY H-module, including the kernel and image
of each endomorphism. A bound only on the finite projective
dimensions does not substitute for that hypothesis.

Thus neither quotient criterion proves the proposed equality for
an arbitrary finite-dimensional algebra. The radical-square-zero
case has semisimple first syzygies; the triangular case has actual
first syzygies in an old corner of finite global dimension. These
are the load-bearing finiteness inputs, not merely examples where
the nilpotent repair happens to terminate.

The SNC-derived chain Q_j from a full regular-orthogonal brick
has its stable-brick property for a different reason: stable
transpose duality and full faithfulness of syzygy retain the
division stable endomorphism ring at every height. An arbitrary
finite-pd module lacks that full all-degree orthogonality input.
No transfer of that argument to the general FDC case is inferred.

The split-radical criterion is due to /root/fresh_nakayama_route. The
brick-submodule criterion and the findim-zero-corner strengthening were
supplied by /root. Both complete arguments were independently checked
by /root/fresh_arc_route, with lead review of the full note.

## Canonical implications

Claim 133 records both projective-quotient criteria, exact-height detection
for radical-square-zero algebras, and attainment of the positive finitistic
dimension in the stated triangular class. The general stable-brick reduction
and FDC remain open. No publication novelty is asserted.
