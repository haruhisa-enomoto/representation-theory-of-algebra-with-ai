# The quantum source extension retains an infinite proper relative coresolution

Date: 2026-09-11T11:50:44+09:00
Agent: /root
Status: proved/agent, using the exact finite QPA certificate below.
The symbolic tail has been checked by the constructing agent; it has not
had an independent proof audit or owner verification.

## Construction and conclusion

Work over Q, with right modules and traversal-order paths. Let A have
vertices 1,2,3 and arrows

    x:1→1, a:1→2, b:2→1, c:3→2,

with relations

    x²=0, 2xab+abx=0, aba=(1/2)xa,
    bxa=0, bab=−(1/4)bx, cb=0.                    (1)

Its old corner B on vertices 1,2 is the ten-dimensional quantum
endomorphism algebra from HI153. The new source projective R=e_3A has
radical the inflated old simple L=S_2. Thus dim A=12. Put

    X=Ω_A²L, G=A⊕DA.

Then

    Ext_A^n(X,A)=0 for all n>0,
    X is not Gorenstein-projective,
    X has infinite proper add(G)-coresolution dimension. (2)

The last assertion refers to coresolutions that remain exact after
Hom_A(−,G). It rules out this proposed counterexample to the dual of
Marczinzik's proper relative-resolution conjecture. Equivalently, DX is a
semi-Gorenstein-injective right A^op-module with infinite proper
add(A^op⊕D(A^op))-resolution dimension. We do not claim the conjecture
for every module over A or A^op.

The exact conjecture is part (2) at lines 643–648 of René Marczinzik,
*Gendo-symmetric algebras, dominant dimensions and Gorenstein homological
algebra*, arXiv:1608.04212v2, `source/arxiv-source.tex`. Proper relative
resolutions are defined at lines 217–224. The source uses right modules.

## All-degree regular orthogonality

The old projectives P=e_1A and Q=e_2A are also the inflated B-projectives.
Thus a projective resolution of any inflated B-module uses the same old
projectives, over either algebra. In particular X is the inflation of
Ω_B²L.

HI153 proves that B is 2-Iwanaga–Gorenstein and L is self-orthogonal in
every positive degree. Therefore

    Ext_B^n(X,B)=0,
    Ext_B^n(X,L)=Ext_B^(n+2)(L,L)=0, n>0.

Restriction of R to the old corner is L. Computing Hom from the old
projective resolution gives

    Ext_A^n(X,P⊕Q)=Ext_B^n(X,B)=0,
    Ext_A^n(X,R)=Ext_B^n(X,L)=0.

Their direct sum proves the first assertion of (2). This is an all-degree
proof; the separate QPA check through degree twelve is a finite check only.
The source extension also retains a Tachikawa obstruction: the certificate
computes Ext_A^2(DA,A)=Q and Ext_A^3(DA,A)=Q. It is therefore not a
Tachikawa-I counterexample.

## The finite approximation prefix

The indecomposable projectives have dimension vectors

    P=(4,2,0), Q=(2,2,0), R=(0,1,1).

The indecomposable injectives have vectors (4,2,0), (2,2,1), (0,0,1),
with the first isomorphic to P. The certificate stores the actual matrices
of the five modules X_0=X,X_1,...,X_4. The verifier reconstructs them,
computes minimal left add(G)-approximations, and checks their kernels and
cokernels up to actual module isomorphism. The prefix is:

| i | X_i | approximation target | X_(i+1) |
|---|---|---|---|
| 0 | (2,1,0) | (6,4,0) | (4,3,0) |
| 1 | (4,3,0) | (6,5,1) | (2,2,1) |
| 2 | (2,2,1) | (6,5,2) | (4,3,1) |
| 3 | (4,3,1) | (6,4,1) | (2,1,0) |

All four maps are injective. Their cokernel identifications are based on
matrices and isomorphism tests, not dimension vectors alone.

The same verifier computes the first three minimal left add(A)
approximations of X. Their successive kernel vectors are

    (0,0,0), (0,0,0), (0,1,1).

The third kernel is isomorphic to R. A Gorenstein-projective module has
injective minimal left projective approximations with Gorenstein-projective
cokernels at every stage: take a complete projective resolution, and use
Hom(−,A)-exactness and minimality. This finite failure therefore proves
that X is not Gorenstein-projective.

## An explicit infinite tail

For r in Q define N(r) by the vertex spaces Q²,Q,0 and row-action matrices

    x=[[0,1],[0,0]], a=[[1],[0]], b=[[0,r]].       (3)

The arrow c has a zero-dimensional source. These matrices satisfy (1).
The certificate checks

    X_0≅N(−3/8), X_4≅N(3/2).                    (4)

For every r>0, a minimal left add(G)-approximation of N(r) is an
injection into P, and its cokernel is

    N(2r+1/2).                                    (5)

Here is the full calculation of (5). Use bases

    P_1: e_1,x,ab,xab; P_2: a,xa.

Define j_r:N(r)→P on the top basis vector u at vertex 1 by

    j_r(u)=ab−(2r+1/2)x.

If v=ux and w=ua, this forces

    j_r(v)=−2xab, j_r(w)=−2r xa.

It is injective for r>0. The quotient has bases represented by e_1,x
and a; its relation is ab=(2r+1/2)x. This proves the cokernel assertion.

Every map N(r)→P is a linear combination of j_r and the map u↦xab,
v,w↦0. The latter factors through j_r by the endomorphism of P sending
e_1 to x. Thus j_r is a left approximation for maps into P.

For Q, take bases b,bx at vertex 1 and e_2,ba at vertex 2. If a map
N(r)→Q sends u to αb+βbx, compatibility with b forces
α(r+1/4)=0. Hence for r>0 every such map is a multiple of u↦bx,
v,w↦0. Postcompose j_r with the map P→Q sending e_1 to b. The image
of u is

    bab−(2r+1/2)bx=−(2r+3/4)bx,

a nonzero multiple of this generator. Every map N(r)→R is zero:
the old restriction of R is L, while a in (3) surjects onto the
vertex-2 space. Finally, every map into an injective module extends
along the monomorphism j_r. These facts prove the left add(G)
approximation property.

The target P is indecomposable with local endomorphism ring. If an
endomorphism h of P satisfies h j_r=j_r, it is invertible: otherwise
h is nilpotent, contradicting j_r≠0. Thus the approximation is minimal.

Starting with r_0=3/2, formula (5) gives

    r_m=2^(m+1)−1/2, m≥0.

Every r_m is positive. The minimal proper relative coresolution therefore
continues indefinitely after the four certified initial steps. Every N(r_m)
is nonzero and indecomposable: its endomorphism ring is Q[ε]/(ε²), as is
immediate from (3). Its dimension is three, so it is not one of the
indecomposable summands of G, whose dimensions are 6,4,2,5,1.

Minimal proper add(G)-coresolutions detect finite relative coresolution
dimension. Indeed, in the exact structure of Hom(−,G)-exact sequences,
add(G) supplies the injectives; G contains the ordinary injective
cogenerator. Minimal left approximations give minimal injective
coresolutions in this exact structure. A finite proper coresolution
splits into its minimal one and contractible summands, by the usual
successive minimal-approximation argument. Hence a finite one would force
termination of the minimal sequence. The explicit nonterminating tail
proves the final assertion of (2).

## Reproduction and scope

The successful verification command is

    uv run python experiments/homological-implications/quantum_source_extension.py

It uses the Rust QPA Python binding, package `qpa-rust` version 0.1.0,
over Q, with right modules, row matrices and traversal-order paths.
The session's `qpa` preflight passed. No GAP process was used.

The input and output are

- `data/homological-implications/quantum-source-extension.json`;
- `data/homological-implications/quantum-source-extension-verification.json`.

The input preserves all five module matrices from the initial QPA
calculation. The verifier independently reconstructs the algebra and modules,
checks the four actual relative approximation cokernels, the projective
approximation failure, the two isomorphisms (4), regular Ext in degrees
1–12 for X and 1–3 for DA, and two instances of (5). Formula (5) for
all r>0 and its infinite iteration are supplied by the proof above.
The finite checks alone do not assert an infinite tail or infinite
projective dimension.

The earlier scratch calculation checked both regular-Ext sides through
degree twelve. Those extra values are not needed for the durable statement
and are not used as an all-degree claim.

## Canonical implications

HI155 excludes this specific source-extension candidate for the dual
proper SGIRes conjecture. It also records the semi-Gorenstein-projective
but non-Gorenstein-projective module which led to the test. No assertion
about weak-Gorenstein symmetry is made, and no campaign resolution is added.
