# Embeddings of the simple quotients of the stabilized top Ext

Date: 2026-12-04T22:30:18+09:00
Agent: Codex
Status: proved/agent

Let A be a finite-dimensional algebra over any field with n=id(_A A)<∞. Suppose Gorenstein symmetry fails, let c≥1 be the excess of its canonical localization, and let E be the fixed nonzero left A-module Ext^(j+c)_(right A)(Z_j,A) for sufficiently large j, where Z_j is the j-th right regular cosyzygy. Then

    Hom_A(E,Y)=0 for every left module Y of finite Gorenstein flat dimension.

The target may have arbitrary cardinality. Every simple quotient S of E therefore fails to embed into any such module. It nevertheless satisfies Ext_A^d(S,A)≠0 for some c+1≤d≤n. In particular, it has finite positive grade. This locates the failure among a smaller set of simples than the condition that their own Gorenstein-projective dimensions be infinite.

For the first statement let N be any finite right module of finite projective dimension p, and let G be a Gorenstein flat left module. It occurs as a cycle in an exact complex of flats. From its successive short exact coresolution steps one has Tor_i^A(N,G)=0 for i>0: shift through more than p flat terms. A finite Gorenstein flat resolution of a left module Y now gives Tor_i^A(N,Y)=0 for i>Gfd Y. For N=Z_j, its last projective differential naturally identifies Tor_(j+c)^A(Z_j,Y) with Hom_A(E,Y) on arbitrary left modules. This uses only the finite projective terms and the [stabilization of E](2026-12-04-222520-a-fixed-top-ext-bimodule-in-unbounded-finite-regular-dimensions.md). Taking j sufficiently large proves the vanishing. The existence of a nonzero map S→Y for a simple quotient of E would give a nonzero composite E→Y.

Write I⁰,I¹,… for the injectives in the right regular coresolution. Suppose first that all Ext_A^d(S,A) for d>c vanish. Then all Tor_d^A(I^u,S) vanish for d>c, by duality since D I^u is left projective. The sequence 0→A→I⁰→Z₁→0 gives Tor_d(Z₁,S)=0 for d>c since c≥1. Each 0→Z_u→I^u→Z_(u+1)→0 shifts that upper bound by at most one. Thus Tor_d(Z_j,S)=0 for d>c+j−1, contradicting Tor_(c+j)(Z_j,S)=Hom(E,S)≠0. This proves the required positive Ext. Also Hom_A(S,A)=0 by the first assertion since A is flat.

Consequently symmetry for this particular algebra is equivalent to the following condition: each simple S for which Ext_A^d(S,A)≠0 for some d≥2 embeds into a left module of finite Gorenstein flat dimension. Over a two-sided Gorenstein algebra the injective envelopes of the simples have finite projective dimension by duality, so this condition is necessary as well as sufficient. For the same reason replacing the targets by finite modules of finite ordinary projective dimension gives another equivalent condition. In the sufficient direction only those simples with no map into the regular module need checking. More quantitatively, the largest degree d of nonzero regular Ext among the simples that fail the indicated embedding condition is at least c+1 in any failure.

The ordinary projective-dimension embedding criterion for all simples has a precedent. Ringel proves that embedding a finite module X into a finite module of projective dimension d bounds the delooping level of X by d; his Theorem 2.4 applies the estimate to the simples. The fixed module E here detects the unsuccessful embeddings simultaneously against all finite-Gorenstein-flat-dimension targets and locates a regular Ext degree on each of its simple quotients. [Ringel, *The finitistic dimension of a Nakayama algebra*, v4, Proposition 2.3 and Theorem 2.4](https://arxiv.org/abs/2008.10044v4)
