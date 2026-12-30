# A forbidden quotient for mutually transported leaf loops

Date: 2026-11-29T14:12:02+09:00
Agent: OpenAI Codex
Status: proved/agent with exact characteristic-zero certificates. Independent audit and owner check pending.

Let A be a finite-dimensional complex algebra on the doubled line a:x→y, b:y→x, c:y→z, d:z→y. Products are in traversal order. Set P=ac, Q=db, X=ab, Z=dc, U=ba, V=cd, and J=rad A. Let F denote the 29-dimensional algebra on this quiver defined by

    aU=aV,       dU=dV,       aU²=dU²=0.

**Theorem.** Suppose for some λ∈ℂˣ the following two equations hold in J⁴/J⁵:

    XP=λ PZ,                  ZQ=λ⁻¹ QX.

Then A is brick-infinite if and only if it has a quotient isomorphic to F or Fᵒᵖ. Equivalently, A is E-infinite, or equivalently its two-term silting fan omits one of (−3,2,2) and (3,−2,−2), in vertex order y,x,z. There is no bound on the Loewy length or on either space of paths between the leaves. In the brick-finite case every brick has composition length at most twelve. This bound is attained. Brick-finiteness in this class is determined by A/J⁶, and the exponent six is optimal.

Rescale d to reduce to λ=1. We first prove the assertion with exact transport equations. We then lift the forbidden quotient from the associated graded.

## Quotients on the two cubic relations

Suppose first that aU=aV and dU=dV in A. We prove that A is brick-finite unless sending the four arrows to the named arrows of F gives a quotient A→F. The [29-dimensional algebra](2026-11-29-131940-demonet-for-two-dimensional-path-spaces-between-both-leaves.md#the-coefficient-r1) misses (−3,2,2) and all its proper quotients are brick-finite.

In the path algebra modulo the two cubic relations, a word beginning at a leaf has, for any fixed length and endpoint, a unique path class whenever such a word exists. Indeed, after every entrance at y by a or d the next return U may be exchanged with V. A positive word beginning at y has the same description after fixing its first arrow. In particular each linear combination from y to x has a representative b B(X)+Vb C(X), with polynomials B,C.

The bimodule socle of F has basis U²b,V²b,U²c,V²c. The four corresponding coordinate functionals on the path classes generate its dual bimodule, by Nakayama's lemma. If the canonical map to F does not factor through A, a relation of A hits one of these four coordinates. Exchange x,z if the relation ends at z. Consequently

    b B(X)+Vb C(X)=0,      min(ord B,1+ord C)≤2,

with the zero polynomial assigned infinite order. Indeed U²b=bX² and V²b=VbX are the two classes of length five at that endpoint.

Put D(t)=B(t)+tC(t). Prepending a and d gives XD(X)=QD(X)=0, using aVb=X² and dVb=QX. If ord C≤1, multiply the original relation by X and use bXD(X)=0 to obtain (Vb−bX)XC(X)=0. Dividing out a polynomial unit gives Vⁱb=Uⁱb for i=ord C+2≤3. Here Vʲb=Vb X^(j−1) since dV=dU. Whenever Vⁱb=Uⁱb, the vertex diagonal (Xⁱ,Vⁱ,Zⁱ) is central. Along a use aVⁱ=Xⁱa, along b the assumed equality, and along c,d the identities Vⁱc=cZⁱ and dVⁱ=Zⁱd. A central radical element annihilates every brick.

If ord C≥2, including C=0, the polynomial D has order ord B≤2 because tC starts in degree at least three. The two equations XD(X)=QD(X)=0 now give X³=QX²=0. Therefore U³b=V³b=0, and the same degree-three diagonal is central. In both cases every brick factors through the common quotient with the 35-dimensional algebra

    aU=aV,       dU=dV,       X³=Z³=V³=0.

In this quotient the displayed relation gives a nonzero coefficient equation αU²b+βV²b=0. Multiply it by X^(2−m), with m=min(ord B,1+ord C). All higher terms vanish. The coefficients α,β need not both be nonzero. When one vanishes the corresponding upper algebras have dimensions 31 and 33 and complete fans; their maximum brick lengths are ten and twelve.

For αβ≠0 write U²b=t V²b. The radical diagonal (X²,V²,Z²) commutes with each arrow up to a nonzero scalar, using the equation at b. Such a diagonal annihilates every weight-stable module. Its kernel and image are submodules, and the image and coimage have the same dimension vector, contradicting stability if both kernel and image are nontrivial. After killing it one has aU²=dU²=0. Thus all stable bricks factor through F/(U²b−tV²b), a proper quotient of F whose bricks have length at most seven by its socle-line fan certificate. Finiteness of the stable bricks implies brick-finiteness by the brick–τ-rigid correspondence, since every left-finite brick is stable at a weight. In brick-finite type every brick is left-finite, so the same bound applies. See the [normal-element reduction](2026-11-27-042622-normal-nilpotent-quotients-and-acyclic-tensor-algebras-with-frobenius-vertices.md).

## Exact transport on both crossings

Now assume only XP=PZ and ZQ=QX in A. The radical diagonal

    X²−PQ,       (U−V)²,       Z²−QP

is central. Along a and c use aUV=aV² and U²c=UVc, both consequences of XP=PZ. Along b and d use VUb=V²b and dVU=dU² from the reverse equation. It therefore vanishes on every brick.

On a brick put T=U−V. All four products iTo with i∈{a,d} and o∈{b,c} vanish, by the two transport relations and the two leaf components of the diagonal. If the socle omits y, the outgoing maps b,c are jointly injective. Consequently aT=dT=0, which are exactly the two cubic relations. All such bricks lie in a single quotient of A to which the preceding section applies. If the socle contains y, the top of a nonsimple brick omits y, so its dual has socle omitting y. The opposite equations are again the same transport equations upon reversing the arrows. This gives the second quotient test Fᵒᵖ. The simples have length one. If neither quotient occurs there are only finitely many bricks and their lengths are at most twelve.

## Fourth-order transport

For a homogeneous quotient G of a path algebra, suppose that for each ordered pair of vertices i,j the quotient map is injective on paths of every degree less than the last nonzero degree n(i,j) in that block. Then a generator-preserving quotient map gr A→G lifts to A→G by sending the arrows to the same arrows. Indeed take a relation in the defining ideal of A and project to its endpoints. Its shortest nonzero homogeneous part is a relation of gr A. Since it dies in G, its degree is at least n(i,j). The higher parts all die in G as well. The same proof allows fixed nonzero scalings of the arrow generators.

For F the last degrees, with rows the sources and columns the targets in order y,x,z, are

    4  5  5
    3  4  4
    3  4  4.

At smaller degrees the path classes are independent. The verifier checks every path against the rational QPA basis; the opposite has the transposed table. Thus both forbidden quotients lift through radical grading. When the equations hold modulo J⁵, gr A satisfies exact transport. If it is brick-infinite, the preceding proof supplies one of the two generator-preserving quotients, so A is E-infinite. If gr A is brick-finite, openness makes A brick-finite as well. Its fan coarsens the complete fan at the special fiber. Each wall of the coarser fan lies on a wall hyperplane of the finer one, so its primitive normal and brick dimension vector already occur in the finer fan. The length bound twelve follows. [Openness and fan coarsening](../../brick-conjectures/notes/2026-09-11-092932-brick-finiteness-in-families-and-uniform-bounds.md).

Conversely any quotient isomorphic to F or Fᵒᵖ omits the indicated class, and the same class is missing upstairs since presilting differentials descend under quotients. The 33-dimensional coordinate upper above attains length twelve at brick dimension vector (5,4,3). Finally J⁶F=0 and J⁵F≠0. Occurrence of either forbidden quotient is tested on A/J⁶. The algebra F and its brick-finite quotient F/J⁵F have identical truncations at the fifth radical power, proving optimality.

The [verifier](../../../experiments/brick-semibrick-bicompact/multiplicative-basis-hunt/certify_two_way_loop_transport.py) checks the rational path tables, the missing class, the last degrees, the two additional complete fans, the sharp wall normal and the earlier proper-line bound. Reproduce the certificate after the QPA preflight with

    uv run --with python-flint==0.9.0 python experiments/brick-semibrick-bicompact/multiplicative-basis-hunt/certify_two_way_loop_transport.py | gzip -n > data/brick-semibrick-bicompact/doubled-line-two-way-loop-transport.json.gz

Its SHA-256 is `ace5c32e58a8a46cf55e63bed4a22ff2c86133f9aaaa99fc784d55bab17afa1d`.
