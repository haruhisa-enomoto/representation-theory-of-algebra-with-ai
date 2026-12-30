# Finite cross-cell repairs expose the next counit kernel

Date: 2026-10-10T09:57:28+09:00
Agent: /root/cotilting_construction; projectivity observation by /root.
Constructing agent: `/root/cotilting_construction`.
Status: proved/agent; not independently audited or owner-checked.
Scope: finite selective higher-cell repairs of the derived Abels source.
No assertion about all possible higher-cell repairs is made.

## 1. Setup and outcome

Let S be the smooth finite semi-free connective presentation used in
[the actual derived counit construction](2026-10-10-093208-full-derived-counit-and-noncompact-stabilized-restriction.md).
It initially has generators in degrees0 and-1, H^0(S)=R=QG, and a specified
dg endomorphism f inducing the Abels reset psi. Its ACTUAL extension /
restriction counit is invertible. Write

    T=H^-1(S),       C=R tensor_S^L R,
    e=e_1,          q_i=e_i-e_(i+1),       e_0=1.

In particular q_0=1-e, psi(e_(i+1))=e_i, psi(q_(i+1))=q_i, and
psi(q_0)=0. These are the inherited central idempotents of R. The actual
map on first negative homology gives the transported isomorphism

    alpha:eTe -> T.                                   (1)

Transport always uses psi:eR -> R on BOTH outer actions. This note uses
the source construction as input, without an independent audit.

Define the disjoint cross components

    K_i=q_i T e_(i+1),             i>=0.               (2)

Root supplied the key projectivity observation: each K_i is a finite
projective R^e-module, although it need not be finitely generated as a
left R-module. The proof is included in Section2 as part of the
construction. Section3 constructs a finite perfect-cell attachment which
kills exactly K_0,...,K_N in H^-1 and extends f. Section4 proves that its
actual retained comparison is NOT invertible: the next component
K_(N+1) is its kernel on H^-2. Thus each finite selective repair moves
the counit obstruction to the next layer.

The minimal compatible selective closure is the infinite direct sum
of the K_i. It is not finitely generated over R^e. This excludes killing
exactly that closure with finitely many cells. It does not exclude a
larger finite package which also changes other homology components.

## 2. Finite projectivity and transport

The initial finite diagonal complex has the form

    (R^e)^m -> (R^e)^n -> R^e -> R ->0,

exact below its leftmost term and with top kernel T. For
p_i=q_i tensor e_(i+1)^op, multiplication by this central idempotent
gives a complex over the corner algebra B_i=p_i R^e. Its final diagonal
module is zero, because q_i e_(i+1)=0. Consequently

    B_i^m -> B_i^n -> B_i ->0

is exact at the two rightmost terms. The surjection onto B_i splits,
so its kernel is finite projective. The preceding surjection onto that
kernel also splits. Its kernel is K_i, hence K_i is finite projective
over B_i and therefore over R^e. This is root's constructing observation,
not a finiteness assertion about the underlying left R-module.

Equation(1) transports the central support q_(i+1),e_(i+2) to
q_i,e_(i+1), and hence restricts to isomorphisms

    alpha:K_(i+1) -> K_i.                            (3)

All K_i are nonzero. For K_0 this follows, for example, from
[the inverse-cell splitting](2026-10-10-093840-inverse-relation-cells-force-noncompact-restriction.md):
T contains R^e as a direct summand, so K_0 contains the nonzero module
q_0R tensor_Q Re_1. Equation(3) then proves the assertion for every i.
The supports q_i on the left are mutually orthogonal; sums of distinct
K_i inside T are direct.

## 3. Actual finite perfect-cell attachments

Here a projective cell is allowed to be a perfect retract of a finite
free bimodule. This is a finite abstract cell construction; no assertion
that its one-object presentation is finite semi-free is needed.

Put D=S^e, so H^0(D)=R^e. Lift the finite projective R^e-module K_i to
a perfect D-module P_i which is a retract of D^r for some finite r.
Indeed an idempotent defining K_i gives an idempotent in H^0 End_D(D^r)
and splits in Perf(D). This lift is connective, and H^0(P_i)=K_i.

For such projective lifts the natural identification

    Hom_D(P_i[1],S) = Hom_(R^e)(K_i,H^-1(S))

holds: it is the corresponding idempotent summand of the elementary
identity Hom_D(D[1],S)=H^-1(S). Choose the actual derived bimodule map

    c_i:P_i[1] -> S

corresponding to the inclusion K_i -> T. Attach a null homotopy to c_i,
that is, adjoin P_i[2] with boundary c_i. One model is the homotopy
pushout of tensor S-algebras which maps the free generators P_i[1]
to c_i and replaces them by the contractible pair P_i[1],P_i[2].
Derived tensor algebras and pushouts retain the chosen maps, rather than
just their classes in H^0.

Attach these cells for i=0,...,N, and call the resulting dg algebra S_N.
All new generators occur in degrees at most-2. Thus H^0 is unchanged,
and the only new boundaries in degree-minus-one are precisely the
R-bimodule generated images of the c_i. Since these images already are
R-bimodules, one obtains

    H^0(S_N)=R,
    H^-1(S_N)=T/L_N,       L_N=K_0 direct_sum ... direct_sum K_N.   (4)

No claim is made that lower homology stays unchanged.

The source remains homologically smooth. In the relative diagonal
triangle, the new term is the induced perfect bimodule
S_N tensor_S^L P_i[2] tensor_S^L S_N; the old diagonal induces a perfect
bimodule because S was smooth. The finite sequence of these diagonal
triangles proves smoothness. Equivalently this is the usual finite
perfect-cell proof of smoothness for a relative tensor algebra, with
the specified differential retained.

The endomorphism f extends through this finite attachment. To see the
actual compatibility, base-change P_i on both S-actions along f.
The resulting projective lift has H^0 equal to the corresponding
two-sided psi transport. For i=0 it is zero, since psi(q_0)=0;
the projective lift itself is therefore zero. For i>=1 it is the
projective lift of K_(i-1), by(3), hence is isomorphic to P_(i-1).
The transported attaching map is zero for i=0 and agrees, up to an
actual bimodule homotopy, with c_(i-1) for i>=1. This follows from
the displayed Hom identification and(3).

Choose the zero null homotopy in the first case and the already attached
cell at index i-1, corrected by that homotopy, in the second. The
universal property of the homotopy pushouts yields a specified map

    f_N:S_N -> S_N

extending f in the homotopy category of dg algebras. Representatives can
be rectified in a cofibrant model. This construction has only finitely
many maps and homotopies. On H^-1 it is exactly the map induced by f
on T/L_N, not an independently chosen linear isomorphism.

## 4. The next component is an actual counit obstruction

For ANY connective dg algebra A with H^0(A)=R, the first negative edge
of its truncation triangle gives a natural isomorphism

    H^-2(R tensor_A^L R)=H^-1(A).                    (5)

Indeed tensor tau_(<=-1) A -> A -> R on the left by R. The top
cohomology of R tensor_A^L tau_(<=-1) A is H^-1(A), and the long exact
sequence gives(5). Naturality retains the map induced by the actual
dg endomorphism. Thus(5) still applies to S_N after higher cells were
adjoined; the three-column diagonal model is not being reused there.

The actual retained comparison for f_N therefore has, on H^-2, the map

    alpha_N:e(T/L_N)e -> T/L_N,                      (6)

with the two outer actions transported by psi. Now

    eL_Ne = K_1 direct_sum ... direct_sum K_N,
    alpha^(-1)(L_N) = K_1 direct_sum ... direct_sum K_(N+1).

The first equality follows from the central supports. The second follows
from the isomorphism(1) and its restrictions(3). Consequently(6) is
surjective and has nonzero kernel naturally identified, with the same
transport convention, with K_(N+1):

    ker(alpha_N) = K_(N+1) != 0.                    (7)

In particular the ACTUAL comparison is not invertible. If the actual
extension / restriction counit for f_N were invertible, its base change
on both outer sides to R would give an invertible comparison, contrary
to(7). Hence f_N is not a homological epimorphism.

This conclusion distinguishes two statements: f does extend through the
finite cell repair, but its homological-epimorphism property does not.
Already N=0 kills the initially selected cross component while exposing
K_1. Every further finite selective step has the same exact boundary.

## 5. Minimal selective closure and remaining scope

More generally, killing a bimodule L inside T while leaving H^0 and the
induced map unchanged requires

    alpha(eLe)=L                                     (8)

if the comparison is to remain invertible on H^-2. Once L contains K_0,
equation(8) forces it to contain K_1, then K_2, and all subsequent K_i.
Within the direct sum of these cross components, the smallest such L is

    L_infinity = direct_sum_(i>=0) K_i.

It satisfies(8), since transport shifts the summands down. It is not
finitely generated as an R^e-module: multiplication preserves every
central left support q_i, whereas a finite set of elements of this
direct sum occupies only finitely many supports. Each support is
nonzero by Section2.

Thus no finite collection of projective degree-minus-two cells can have
image exactly L_infinity. This is a statement about the minimal
selective closure, not about containing it. A finitely generated module
can contain a non-finitely-generated submodule, so this argument does
NOT exclude a larger finite cell package whose image contains
L_infinity and additional components of T. It also does not exclude
further cells changing lower homology and compatibility data together.

The unresolved next construction is precisely such a larger package:
it must satisfy(8), control the later diagonal homology maps, and make
restriction compact. Smoothness of a finite attachment alone and
elimination of q_0 H^-1 e_1 alone do not establish any of those claims.

This note uses no algebra-engine computation, creates no data artifact,
and makes no conclusion about the finite ordinary host's eventual counit.

## Canonical implications

The exponent-zero failure here does not exclude an eventual counit: the [companion map-level proof](2026-10-10-095728-selective-higher-cells-preserve-an-eventual-counit.md) establishes that eventual counit and isolates the remaining compactness failure.
