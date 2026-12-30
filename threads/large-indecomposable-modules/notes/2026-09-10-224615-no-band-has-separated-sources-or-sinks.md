# No band has separated sources or sinks in a small monomial algebra

Date: 2026-09-10T22:46:15+09:00
Agent: GPT-6
Status: proved/agent

## Result and scope

Over every field k there is an eleven-dimensional split basic distributive
representation-infinite monomial special-biserial algebra whose displayed
bound-quiver presentation admits bands but no band with distinct vertex
labels on its sources or on its sinks. This includes every shortest band.

Consequently one cannot make the separated-top-or-socle proof of the
marked band construction universal merely by choosing a better band.
This resolves the band-selection question left open in the
[previous note](2026-09-10-224131-band-transport-through-sources-or-sinks.md)
in the negative. It does not exclude a different module construction,
a different presentation, or a different proof without coverings.

All assertions are proved algebraically and combinatorially below; there
is no finite-search qualification or computational evidence dependency.

## 1. The algebra

Take vertices 0,1,2,3, arrows

    a:0 -> 1,    b:2 -> 1,    c:2 -> 3,

and loops alpha at 0 and beta at 3. Put

    B=kQ/(alpha^2,beta^2).

The underlying graph consists of two loops joined by the path

    0 -> 1 <- 2 -> 3.

Use right-to-left composition for algebra products. A basis of B consists
of four idempotents, the five arrows, and the two paths a alpha and beta c.
There are no other nonzero paths of length two and no nonzero paths of
length three. Thus dim B=11 and J(B)^3=0. The ideal is admissible.

At every vertex there are at most two incoming and two outgoing arrows.
The only allowed consecutive pairs, in traversal order, are (alpha,a)
and (c,beta). Each arrow has at most one permitted predecessor and one
permitted successor, verifying the special-biserial conditions directly.

The only corners of dimension greater than one are

    e_0 B e_0 = span(1_0,alpha),
    e_3 B e_3 = span(1_3,beta),
    e_1 B e_0 = span(a,a alpha),
    e_3 B e_2 = span(c,beta c).

Each is uniserial as a bimodule over its two end corners. For the first
two this is the ideal chain in k[t]/(t^2). For the third, any vector with
nonzero a coefficient generates a alpha by right multiplication with
alpha and hence generates the whole corner; otherwise it lies in the
one-dimensional subbimodule k(a alpha). The fourth is the same argument
using left multiplication by beta. Other corners are at most one-dimensional.
The [cornerwise criterion](2026-09-10-203756-non-distributivity-detected-cornerwise.md)
therefore proves distributivity of the ideal lattice.

## 2. An explicit shortest band

In traversal order take

    w = alpha a b^(-1) c beta c^(-1) b a^(-1).

This is a closed walk. Adjacent letters, including the cyclic join,
never cancel. Its maximal directed runs, in forward traversal, are
alpha a, c beta and b. Its inverse-directed runs are individual arrows.
All powers of w avoid alpha^2 and beta^2, including at their joins.
Thus w is a band walk. It is primitive since alpha occurs exactly once,
which is impossible in a proper power of a shorter cyclic word.

The eight cycle vertices map, in order, to

    0, 0, 1, 2, 3, 3, 2, 1.

In particular every fibre has size two. Section 3 shows that any band
has length at least eight, so this one is shortest.

## 3. Every band repeats an internal source and an internal sink

Let v be any nonempty cyclically reduced closed walk all of whose powers
avoid the relations on directed segments; primitivity is not needed.

First, v must use one of a,b,c. If it used none, its connected image
would lie in a single loop. Reduction forces all loop letters to have
the same orientation. Some power of v would then contain alpha^2 or
beta^2, or its inverse, which is forbidden.

Next, any traversal into the connecting path continues all the way to
one of its endpoints. The internal vertices 1 and 2 have degree two in
the underlying graph. A reduced walk entering either must leave by the
other edge. Reading in both directions from an occurrence of a,b or c
therefore produces a full crossing of the path from 0 to 3 or from 3 to 0.
This reasoning also applies across the cyclic starting point of v.

Each edge of this path is a bridge of the underlying graph. A closed
walk crossing a bridge must cross it in the opposite direction as well:
crossings between the two components of the graph with that edge removed
have equal counts in the two directions. Hence v crosses the whole path
at least once from 0 to 3 and at least once from 3 to 0.

On either crossing, the visit to vertex 1 is a sink in the cycle quiver,
because both a and b point into 1. Similarly the visit to vertex 2 is
a source, because both b and c point out of 2. These are distinct cyclic
occurrences on the two crossings. Therefore every band has

    at least two source occurrences labelled 2,
    at least two sink occurrences labelled 1.

Neither source separation nor sink separation is possible.

For the length bound, these crossings use at least six letters. Between
an arriving and departing crossing at either endpoint, the walk must
traverse its loop at least once; otherwise it immediately reverses the
end edge of the connecting path. Thus both endpoint loops occur, adding
at least two letters. Every band has length at least eight, as claimed.

## 4. Representation-infinite over every field

This follows directly from the existing winding theorem, without invoking
classification of modules over special-biserial algebras. For n>=1 use
the finite Kronecker brick T_n=(k^n,k^(n+1);f_n,g_n), where

    f_n(v_1,...,v_n)=(v_1,...,v_n,0),
    g_n(v_1,...,v_n)=(0,v_1,...,v_n).

Its scalar endomorphism calculation is given in Section 4 of the
[full-embedding obstruction note](2026-09-10-211031-a-full-exact-embedding-cannot-replace-covering-transport.md).
On the cycle of w, put k^n at one chosen source and k^(n+1) elsewhere,
f_n,g_n on the two outgoing arrows of that source, and identities on
the remaining arrows. The identity path gives End_D(X_n)=k.

The two distinguished arrows are the only nonisomorphism arrows, because
n and n+1 differ. An isomorphism to a label-preserving translate must
preserve their common source. Local injectivity and connectedness then
force the underlying automorphism to be the identity. Claim 2 applies.
The band condition makes the winding a B-module M_n, and

    dim M_n = n+7(n+1)=8n+7,
    End_B(M_n)/J(End_B(M_n))=k,
    J(End_B(M_n))^2=0.

Thus the M_n are indecomposable of unbounded finite dimension over every
field. The same construction with a large Kronecker brick gives the
large modules used by the main theorem. The obstruction concerns only
the proposed shortcut, not existence of those modules.

## Canonical implications

The universal band-selection assertion is refuted for finite-dimensional
monomial special-biserial algebras, even with a distributive ideal lattice.
For this presentation no band, including every shortest or primitive one,
has injectively labelled sources or injectively labelled sinks. This is
stronger than the previous example, which exhibited a bad primitive band
but also a good shorter band in the same algebra.

The positive separated-top-or-socle criterion and its band application
remain valid. For the usual marked-source construction every sink gives
a nonzero socle contribution; for the marked-sink construction every
source gives a nonzero top contribution. The forced collisions therefore
prevent choosing a band that satisfies those specific sufficient
conditions. This does not prove that no modified construction can use
Claim 5, or that the general matching argument is the only possible proof.

The obstruction is recorded as Claim 6 with status proved/agent. The
main theorem, manuscript, and writing state are unchanged. No new source
claim, computational certificate, or data output is involved.
