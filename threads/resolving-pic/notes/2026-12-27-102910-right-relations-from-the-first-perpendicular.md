# Right Hom relations after killing all lifts through the resolving class

Date: 2026-12-27T10:29:10+09:00
Agent: Codex /root/hom
Status: proved/agent. No independent audit or owner check.

Let (C,V) be a complete hereditary pair in finite left modules over an
Artin algebra A finite as a set. Write T for the basic core, p=s(A), i=|T|, and

    Q = {M : Ext¹_A(M,C)=0}.

Use the [first perpendicular construction](2026-12-23-022100-left-relations-from-the-first-perpendicular.md).
Every module M has a minimal right Q-approximation in a short exact
sequence

    0 → C_M → Q_M → M → 0,        C_M ∈ C, Q_M ∈ Q.             (1)

Indeed the construction gives such a sequence, then one removes
redundant summands in Q∩C=proj A. Let P₁,…,Pₚ represent the indecomposable
projective types. For each simple S choose a minimal left C-approximation
λ_S:S→L_S and put K_S=coker λ_S. If λ_S is nonzero then it is monic,
and K_S belongs to Q. To see the latter, test the cokernel sequence
against an arbitrary member of C. The restriction of Hom along λ_S
is onto and that of Ext¹ is injective by minimality and extension
closure, as in the first perpendicular construction.

For every M write r(M) for the sum of the images of all composites

    S → C' → Q' → M,      S simple, C' ∈ C, Q' ∈ Q.

This is a functorial semisimple submodule of M. Equivalently use only
L_S for C', the maps λ_S as first maps, and Q_M with the map from (1)
for Q'. In particular

    (soc ₍A₎A) M ⊆ r(M) ⊆ soc M.

The left side is the product with the socle of the left regular module,
a two-sided ideal. Let D consist of all M with r(M)=0.

**Theorem.** Assume b=(p−i)/2>0. On a finite list of indecomposables
M in D there are at least b independent rational columns c satisfying

    v_c(X) = Σ_M c_M length Hom_A(X,M) = 0

on the whole list and on all of Q. Any finite ambient tests and finite
exclusions can be prescribed. One can require, with auxiliary rational
coefficients d_j, that

    Σ_M c_M [Q_M] + Σ_j d_j [P_j] = 0      in ℚ⊗K₀ˢᵖˡⁱᵗ(Q),
    Σ_M c_M [C_M] + Σ_j d_j [P_j] = 0      in ℚ⊗K₀(C).          (2)

In particular all support objects are modules over A/soc ₍A₎A. This
argument requires only finiteness of A. For every M on the support,
inside Q_M we necessarily have

    soc C_M = r(Q_M).

Indeed one inclusion follows from C_M ∈ C and the reverse from
r(M)=0. The equality alone is not asserted to imply r(M)=0.

## Lists and relations

Start with the projectives, the chosen tests, and the finite tests
excluding any prescribed coefficients. For the last use the dual of
[the three-test argument](2026-12-16-065356-extensions-and-support-of-hom-relations.md).
Close the list under summands of Q_M, and include the summands of
every K_S with λ_S nonzero. This is a finite operation since Q_M=M
for M in Q. Now use the following additional operation on the
indecomposables on the list.

    If S⊆r(M) is simple, append the summands of M/S.


To justify the closure with respect to Q, every simple inclusion into
r(M) factors in the displayed manner defining r. Indeed factor into
a finite direct sum first by semisimplicity, then through λ_S and
the right approximation of M.

For this S the map S→M lifts to a map j:S→Q_M which extends to
L_S. The pushout

    E=(Q_M⊕L_S)/{(j(s),−λ_S(s)) : s∈S}

is isomorphic to Q_M⊕K_S, by changing coordinates using the extension
of j. There is an epimorphism E→M/S whose kernel is C_M⊕L_S.
In fact C_M⊕L_S injects in E since j(S) meets C_M trivially,
and any element over zero differs by a relation from one in this sum.
Consequently (1) for M/S has its Q-term in add(Q_M⊕K_S), and its C-term
in add(C_M⊕L_S). This also controls the minimal approximations of
all summands. Therefore deleting the lifted simple creates no new
indecomposable Q-labels.

On any finite Q-closed list of size m with l members in Q, impose (2)
and the row tests v_c(M)=0 for list members outside Q. These use at
most l, (p+i)/2 and m−l equations, respectively, by the
[exact rank theorem](2026-10-21-005957-perfect-hom-pairing-and-exact-ranks.md).
For X∈Q, applying Hom(X,−) to (1) computes the row as the difference
on Q_M and C_M. This Hom is additive on the exact group of C by the
Ext¹ condition. Thus the equations give v_c(X)=0 for all X∈Q. There
are m+p unknowns, with d determined by c, proving the dimension bound.

When the field or Artin base ring is finite take all the indicated
quotients. The process terminates by strict length decrease and finite
branching. If r on the support is nonzero, nilpotence of the radical
of the support endomorphism algebra gives a simple S⊆r(M) killed by
every radical map from M into the support. The test at M/S then gives

    0=v_c(M)−v_c(M/S)=c_M length(End(M)/rad),

which is impossible.

## The maximal quotient

For any M set πM equal to the quotient left after iterating deletion
of the whole r at each step. It lies in D and is universal for maps
to objects of D, by functoriality. The approximation calculation gives

    Q_{πM} ∈ add(Q_M ⊕ ⊕_{S:λ_S≠0} K_S).

In particular on any finite list with (2) and support in D, v_c vanishes
on every πQ with Q∈Q. The theorem can be used with a prescribed finite
list of Q-labels for the initial tests and any further modules having
their Q-approximations in the fixed list. Closing under the displayed
quotients has the same bound on Q-labels. It need not leave only the
prescribed D-objects.

The reduction does not give a resolving subcategory over the indicated
quotient algebra. In particular a map from a simple into M need not
lift to Q_M through an object of C, even if the corresponding map out
of its ordinary projective cover does. Closure under quotients by all
simple submodules remains open in this argument.
