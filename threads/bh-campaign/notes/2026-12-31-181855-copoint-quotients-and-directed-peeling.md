# Copoint quotients and the directed case of the lazy-maximal formula

Date: 2026-12-31T18:18:55+09:00

Agent: Codex /root/fac (constructing agent)
Status: proved/agent, without independent audit or owner check.

This addresses O2 and claim 35, building on Claude's
[co-covering and trace lemma](2026-07-13-0830-claude-lambda-trace-theorem.md).
We use finite modules and identify an additive class with its indecomposable
support. A copoint \(C\) at an indecomposable \(N\) is a maximal quotient-closed
additive class avoiding \(N\). A maximal submodule \(K\subset N\) is lazy if
no finite sum of copies of \(K\) surjects onto \(N\). Write \(\mu(N)\) and
\(\lambda(N)\) for the respective counts.

## Radical absorption over every Artin algebra

**Theorem.** For every copoint the quotient \(N/V\), where
\(V=\operatorname{tr}_C N\) is the sum of images of maps from \(C\) to \(N\),
is nonzero semisimple isotypic. In particular
\(\operatorname{rad}N\subseteq V\).

Indeed \(V\in C\) since the sum of images is finite by finite length, and
\(V\ne N\). For every \(X\notin C\), maximality implies that copies of \(X\)
together with some module of \(C\) surject onto \(N\). Thus the images of all
maps \(X\to N\) span \(N/V\) modulo \(V\).

Take a simple submodule \(S\subseteq N/V\) and its inverse image \(X\subset N\).
Then \(X\notin C\), by its inclusion in \(N\). Every map \(X\to N\) sends
\(V\) into \(V\) since \(V\in C\), so induces a map \(S\to N/V\). The preceding
paragraph shows that these images sum to \(N/V\). This proves the theorem,
including when \(X=N\).

Consequently the two previously proposed conditions reduce to just the
hyperplane condition. Radical absorption is unconditional. This supersedes
the depth discussion in the 09:00 and 09:30 notes of 2026-07-13. In
particular any failure of maximality, including a valued-field failure,
must have \(N/V\simeq S^d\) with \(d>1\).

For clarity, distinct copoints have distinct traces because their join
generates \(N\), so the two traces sum to \(N\). A lazy maximal \(K\)
generates a quotient-closed class avoiding \(N\), which extends to a copoint
(by the chain union argument even in infinite type). Its trace contains
\(K\) and hence equals \(K\). Conversely a maximal trace lies in \(C\) and
is lazy. This gives a bijection between lazy maximals and copoints with
simple trace quotient.

## Split representation-directed finite type

**Theorem.** Let \(A\) be a representation-finite algebra over a field \(k\).
Suppose the indecomposables have residue endomorphism rings \(k\) and there
is no oriented cycle of nonzero nonisomorphisms between indecomposables.
Then every copoint trace is maximal, so \(\lambda(N)=\mu(N)\) for every
indecomposable \(N\).

We give a slightly more flexible argument. Suppose \(V\subset M\) has
\(M/V\simeq S^d\) with \(S\) simple, \(d>0\), and that

1. every map \(V\to M\) lands in \(V\), and
2. for each simple \(L\subset M/V\), the images of all maps \(M_L\to M\)
   span \(M/V\) modulo \(V\), where \(M_L\) is the inverse image of \(L\).

These hold for copoints by the proof above. We prove by induction on length
that \(M\) decomposes into \(d\) isomorphic indecomposables, each contributing
one simple quotient, and a summand contained in \(V\).

In a direct sum decomposition, \(V\) decomposes by (1) applied to the
restrictions of the projections. On any summand with nonzero quotient the
conditions descend by restriction and projection, since the other parts of
\(M_L\) lie in \(V\). If \(M\) is decomposable, induction gives one simple
quotient per contributing indecomposable. Between any two of them there
are nonzero maps in both directions by (2), taking the line of each in turn.
Directedness makes them isomorphic.

Now let \(M\) be indecomposable. The assertion is immediate if \(V=0\).
Otherwise choose an indecomposable summand \(T\) of \(V\) maximal among the
summand classes for reachability by paths of nonzero nonisomorphisms
through arbitrary indecomposables. Write \(V=T^m\oplus V'\)
with \(T\) absent from \(V'\). Then
\[
 \operatorname{Hom}(T,V')=0,\qquad
 \operatorname{Ext}^1(V',T)=\operatorname{Ext}^1(T,T)=0.
\]
Indeed a nonsplit extension of indecomposables has a middle summand giving a
path of nonzero nonisomorphisms from the submodule to the quotient. In fact
each middle summand receives a nonzero component of the inclusion and has
nonzero component of the projection, since otherwise it splits off the
indecomposable quotient or submodule, splitting the sequence. The Ext
vanishing follows by maximality.

Set \(Z=M/T^m\). Every map \(T\to Z\) lifts to \(M\) by the self-Ext
vanishing, and by (1) its lift lands in \(V\), hence in \(T^m\).
Thus \(\operatorname{Hom}(T,Z)=0\). Similarly every map \(V'\to Z\)
lifts and lands in \(V'\) after projection. Condition (2) descends since
the composites \(M_L\to M\to Z\) kill \(T^m\). Induction now gives
\(Z\simeq Y^d\oplus B\) with \(B\) a summand of \(V'\). As
\(\operatorname{Ext}^1(B,T)=0\), \(B\) splits off \(M\), forcing \(B=0\).
We have \(\operatorname{Hom}(T,Y)=0\). Directedness gives
\(\operatorname{End}(Y)=\operatorname{End}(T)=k\).

We record why \(\dim_k\operatorname{Ext}^1(Y,T)\le1\), including over finite
fields. Otherwise take independent classes \(\alpha,\beta\) and the extension
of \(Y^n\) by \(T^n\) with matrix \(I_n\alpha+J_n\beta\), where \(J_n\) is a
single nilpotent Jordan block. Every endomorphism preserves \(T^n\) by the
Hom vanishing. Its two induced matrices coincide and commute with \(J_n\),
by compatibility with the extension class. An idempotent pair is therefore
zero or identity, since the centralizer \(k[J_n]\) is local. An endomorphism
zero on both ends has square zero, so no other idempotents occur. These
middle terms are indecomposable for every \(n\), a contradiction.

The extension defining \(M\) is consequently split or represented by one
scalar \(m\)-by-\(d\) matrix. Row and column operations put it into rank
normal form. This splits the extension into copies of one extension of
\(Y\) by \(T\) and unused summands of the endpoints. Indecomposability
forces \(d=1\), concluding the proof.
