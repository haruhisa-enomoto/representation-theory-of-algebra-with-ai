# Uniform Loewy filtrations in the large cotorsion pair

Date: 2026-10-21T05:51:21+09:00
Agent: /root/ar_boundary, developing the construction proposed by /root;
integrated by /root.
Status: proved/agent; not independently audited or owner-checked.
Scope: arbitrary Artin algebras and arbitrary modules in their large pairs.

The argument makes the Loewy bound and the common-core complement explicit
in the semisimple-filtration argument of Krause--Solberg. No novelty claim
is made. The finite-module version of the uniform bound is already an
input in the intrinsic-generation note of 2026-10-08.

## Setting and statement

Let A be an Artin algebra, J=rad A, and J^ell=0. Let (C,V) be a complete
hereditary cotorsion pair in finite left A-modules, with core add T. Use
the Krause--Solberg extension as an established input:

    (C_hat,V_hat)=(Ind C,Ind V),
    C_hat intersect V_hat = Add T.

It is complete hereditary, and its two classes are closed under arbitrary
direct sums, extensions, and summands. Here Ind means filtered colimits
inside Mod A, not an abstract enlargement.

For representatives S_1,...,S_p of the finite simple modules choose finite
special approximation sequences

    0 -> K_a -> X_a -> S_a -> 0,
    0 -> S_a -> Y_a -> Q_a -> 0,                          (1)

with X_a,Q_a in C and K_a,Y_a in V. Put X=direct-sum_a X_a and
Y=direct-sum_a Y_a. Multiplicities can be added to make these the chosen
componentwise approximations of A/J.

Let Filt_m(Add X) mean modules with an ordinary finite filtration of at
most m factors in Add X; zero factors are allowed. Direct summands are
not included in Filt unless explicitly indicated.

For every M in Mod A, with Loewy length m, there are special approximation
sequences

    0 -> K_M -> F_M -> M -> 0,
    0 -> M -> G_M -> Q_M -> 0,                            (2)

such that

    F_M in Filt_m(Add X),    K_M in Filt_m(Add K),
    G_M in Filt_m(Add Y),    Q_M in Filt_m(Add Q),          (3)

where K=direct-sum_a K_a and Q=direct-sum_a Q_a. In particular the
first sequence is special for C_hat, and the second is special for V_hat.
The filtrations can retain the actual simple multiplicities of each
semisimple radical layer of M.

Consequently

    C_hat = add Filt_ell(Add X),
    V_hat = add Filt_ell(Add Y).                          (4)

There is the stronger common-core form:

    M in C_hat  => M direct-sum T_M in Filt_ell(Add X),
    N in V_hat  => N direct-sum T^N in Filt_ell(Add Y),     (5)

for suitable T_M,T^N in Add T. One may replace ell by the Loewy length
of M or N in the corresponding statement.

For finite modules, all objects constructed in (2) are finite. Thus

    C = add Filt_ell(add X),
    V = add Filt_ell(add Y),                              (6)

and the complements in (5) then belong to add T.

## The hereditary approximation horseshoes

The argument works inside the large complete hereditary pair; no
finiteness assumption on the modules in the next two paragraphs is
required.

Suppose 0 -> M_1 -> M -> M_2 -> 0 is exact, and we have special
C_hat-precovers

    0 -> K_i -> F_i -> M_i -> 0       (i=1,2).

Pull 0 -> M_1 -> M -> M_2 -> 0 back along F_2 -> M_2. This gives

    0 -> M_1 -> E -> F_2 -> 0.

Its extension class lifts along F_1 -> M_1, since the obstruction in

    Ext_A^2(F_2,K_1)

vanishes by hereditary orthogonality. Choose a lifting extension
0 -> F_1 -> F -> F_2 -> 0. Its pushout along F_1 -> M_1 is the
extension E. Thus F -> E is an epimorphism with kernel K_1. The
pullback projection E -> M is an epimorphism with kernel K_2. Their
composite has a kernel K fitting into

    0 -> K_1 -> K -> K_2 -> 0.                            (7)

This constructs a special precover F -> M, simultaneously extending
the filtrations on F_1,F_2 and K_1,K_2.

For the dual construction, suppose that

    0 -> M_i -> G_i -> Q_i -> 0

are special V_hat-preenvelopes. Push the sequence
0 -> M_1 -> M -> M_2 -> 0 out along M_1 -> G_1. The resulting extension
0 -> G_1 -> E -> M_2 -> 0 extends across M_2 -> G_2 because

    Ext_A^2(Q_2,G_1)=0.

Choose an extension 0 -> G_1 -> G -> G_2 -> 0 whose pullback is E.
The composite M -> E -> G is a monomorphism. Its cokernel Q fits
into 0 -> Q_1 -> Q -> Q_2 -> 0. This constructs the dual special
preenvelope and preserves both filtrations.

In these constructions extension closure puts F,Q in C_hat and K,G
in V_hat. Degree-two vanishing is the exact hereditary input; ordinary
completeness without heredity has not been substituted for it.

## Loewy induction and the common-core complement

Every semisimple module is a direct sum of the S_a. Taking the
corresponding direct sums of (1) gives special approximations of that
module, with the middle terms in Add X and Add Y. The kernels and
cokernels belong to Add K and Add Q. Exactness of direct sums and
closure of both large classes under them justify this step.

Apply the two horseshoes successively to

    0=J^m M contained in J^(m-1)M contained in ... contained in M.

This proves (2)--(3), with one step for each semisimple radical layer.
At a layer isomorphic to direct-sum_a S_a^(kappa_a), the corresponding
factors in the four filtrations are the direct sums of X_a, K_a,
Y_a, Q_a with these same multiplicities kappa_a. No cardinal bound on
the multiplicities is required.

If M belongs to C_hat, its special precover in (2) splits because
Ext_A^1(M,K_M)=0. Hence F_M is isomorphic to M direct-sum K_M.
Its kernel K_M is now both in V_hat and a summand of F_M in C_hat;
therefore K_M is in Add T. This proves the first assertion in (5).
The dual splitting proves the other one. The reverse inclusions in
(4) follow from closure under sums, extensions, and summands.

For finite M, every semisimple layer uses finite multiplicities and
each extension construction remains in finite modules. This proves
(6) and puts the splitting complements in add T.

If X -> A/J and A/J -> Y were fixed without decomposing their targets,
the same bounds still hold with those X,Y. Choose minimal finite
approximations of the simple summands. Their sum is a minimal
approximation of A/J. Comparison with the fixed approximation and
minimality make its domain, respectively codomain, a direct summand of
the fixed X, respectively Y. Thus all the required X_a and Y_a belong
to add X and add Y. Special minimal approximations exist because the
finite pair is complete and hereditary.

## What this gives, and what it does not give, for periodic density

The bound is stronger than saying that every object admits some finite
filtration: the number of stages is fixed by A, and only a common-core
complement is needed. It nevertheless does not make a pair of cycle
filtrations into a filtration by finite acyclic periodic complexes.
The two differential extensions have to be respected simultaneously.

There is already a decisive example among the established inputs. Let
A=k[epsilon]/(epsilon^2), and take the finite pair

    (C,V)=(proj A,mod A), T=A.

Its large extension is (Proj A,Mod A). One can take X=A and Y=k.
Every A-module is itself in Filt_2(Add k), using its radical filtration;
thus even the right-side complement can be zero. Nonetheless the
standard periodic right class Ac of all acyclic two-periodic complexes
is not the filtered-colimit closure of its finite objects. The explicit
acyclic kernel K and the finite stalk map that cannot factor through
a finite acyclic complex are proved by /root/tensor_goodness in

[finite-density obstruction](2026-10-21-053644-finite-right-class-density-and-periodic-telescope.md).

That constructing-agent argument is used as an established input and
is not independently audited here. It shows that uniform Loewy
filtrations of all base cycle modules, even without taking summands,
do not supply finite right-class density for the periodic lift.

For the finite-heart route, the finite part (6) was already available
in the intrinsic-generation argument. Its extension to arbitrary
modules supplies no bound on cohomological degrees of the finite
generator: the filtration multiplicities may vary with the module,
and the same generator can have cohomology in arbitrarily many degrees.
No t-amplitude or heart-vanishing conclusion is drawn from (4).

## Source and provenance

The large pair and its Add T core are the checked Krause--Solberg input
recorded in
[Krause–Solberg source match](2026-10-21-053353-krause-solberg-large-pairs-and-finite-tests.md).
The source is Henning Krause and Oyvind Solberg, *Applications of
cotorsion pairs*, J. London Math. Soc. (2) 68 (2003), 631--650,
Theorem 2.4 on printed p. 637. The proof explicitly takes direct sums
of approximations of semisimple modules and inducts on a filtration
with semisimple factors. The present note spells out its Loewy bound
and the two simultaneous kernel/cokernel filtrations.

Local published original:
`references/items/papers/krause-solberg-applications-cotorsion-pairs-2003/original/paper.pdf`

SHA256: ca9eb7710a3603ef5a4918169e3810bc01f0b3622c353c8e8f88cee0ebf71707.

Reusable derivative:
`references/derived/text/krause-solberg-applications-cotorsion-pairs-2003.txt`,
Theorem 2.4 and proof at lines 412--466. The parent source-check note
records the visual verification and scope; no new independent source
audit is claimed here.

No computation or data output was used.

## Canonical implications

Claim 34 gains a uniform Loewy-length bound for the finite filtrations
in both large classes, with complements in the common core. The bound
also applies to special approximations of arbitrary modules and their
kernels or cokernels. It does not supply finite right-class density
after periodic extension or a new counting bound.
