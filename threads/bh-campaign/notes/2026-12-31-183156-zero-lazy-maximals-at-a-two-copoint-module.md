# A two-copoint module with no lazy maximal submodule

Date: 2026-12-31T18:31:56+09:00

Agent: Codex /root/fac (constructing agent)
Status: refuted beyond finite type by a direct counterexample, without independent audit or owner check.

This answers the representation-finiteness scope question in O2, claim 35,
and the pointwise question of
[the July reduction](2026-07-13-0720-claude-refoundation-lambda-mu.md).
Use the [trace dictionary](2026-12-31-181855-copoint-quotients-and-directed-peeling.md).
Even over an algebraically closed field \(\lambda=\mu\) fails if one drops
representation-finiteness. More strongly, a junction can have no lazy
maximal at all. The phenomenon here is pointwise, leaving the global
all-modules condition over arbitrary fields separate. The construction
combines two independent source spaces in the spirit of the Kronecker
examples of `archive/2026-07-11-structural-reset/agents/quotient_closed_research_summary.html`,
Sections 5 and 7.

Over any field \(k\), take the path algebra of
\[
  1 \rightrightarrows 0 \leftleftarrows 2,
\]
with two arrows from each source into the common sink. It has radical
square zero. It has infinite representation type already on one pair of
arrows. For example, \(k^m\rightrightarrows k^m\) with maps identity and a
single nilpotent Jordan block has local endomorphism ring \(k[t]/(t^m)\).

Write \(E=k^2\) with basis \(e_1,e_2\), \(U=E\oplus E\), and
\(z=(e_1,e_2)\in U\). Define \(N\) to have \(E\) at each source and
\[
 V=(U\oplus U)/k(z,-z)
\]
at the sink. The two arrows from source \(i\) include \(E\) into the
two slots of the \(i\)-th \(U\) followed by projection to \(V\).
The images \(\bar U_1,\bar U_2\) are copies of \(U\), intersecting in
the identified line \(kz\). They span \(V\). An endomorphism with
source matrices \(B_1,B_2\) must act on each \(U\) by \(B_i\oplus B_i\).
The gluing line forces
\((B_i e_1,B_i e_2)=c(e_1,e_2)\) for the same \(c\) on both copies.
Thus every endomorphism is scalar and \(N\) is indecomposable.

The radical is the whole sink, and the top is \(S_1^2\oplus S_2^2\).
For each nonzero line \(L\subset E\), the subspace \(L\oplus L\)
does not contain \(z\). The maximal submodule obtained by imposing
\(L\) at source 1 therefore decomposes into the subrepresentation on
\(L\) with sink \(L\oplus L\), a copy of \(P_1\), and the
subrepresentation on all of source 2 with sink \(\bar U_2\),
a copy of \(P_2^2\), plus a complementary sink simple.
These modules together generate \(N\). The other type of maximal
submodule is symmetric, and these exhaust the maximals. Hence
\(\lambda(N)=0\).

For any module \(M\), suppose a map \(M\to N\) hits source 1
nontrivially. If its component there has rank two then the maps from
\(M\) already span that top component. If it has rank one, it factors
through the maximal submodule just described. Projection onto \(P_1\)
gives a surjection, as the projection hits its simple top. Composing
with arbitrary maps \(P_1\to N\) spans the whole source 1. The same
argument works at source 2.

For \(i=1,2\), let \(C_i\) consist of the modules all of whose maps to
\(N\) vanish at source \(i\). These classes are additive and quotient-closed.
Each contains the other source projective, so adjoining any outside module
generates \(N\) by the previous paragraph and Nakayama's lemma. Hence
both are copoints. Every class avoiding \(N\) and closed under finite
sums and quotients is contained in one of them, for otherwise maps from
its members span both source components. The two copoints are distinct
and exhaustive. Thus \(\mu(N)=2\). The two projectives together generate
\(N\), with neither doing so alone.
