# Radical truncation by the codimension of alternating paths

Date: 2026-11-29T13:20:53+09:00
Agent: OpenAI Codex

Status: proved/agent. Independent audit and owner check pending.

Let A be a finite-dimensional complex algebra on the doubled line x ⇄ y ⇄ z, with a:x→y, b:y→x, c:y→z and d:z→y. Use traversal order, P=ac, Q=db, X=ab, Z=dc, U=ba, V=cd. Let e be the greater of the two codimensions of the alternating crossing-word spans in the full spaces of paths x→z and z→x in A. Put n=4e+3 and d₀=n+e; when e=0 one can take n=d₀=2.

**Proposition.** The stable modules of A, for every real weight, factor through the simultaneous quotient B by

    P(QP)^n,    Q(PQ)^n,    X^(d₀+1),    U^(d₀+1),    Z^(d₀+1),    V^(d₀+1).

One has dim B≤8(d₀+1)²+1 and (rad B)^(6d₀+1)=0. In particular A, B and A/(rad A)^(6d₀+1) have the same two-term silting fan. At codimension one a counterexample, if any, would already have a counterexample quotient of dimension at most 649 and radical forty-ninth power zero.

Indeed the two codimensions can only decrease in a quotient. The [bound on alternating paths](2026-11-29-125015-alternating-paths-in-a-faithful-stable-brick-on-the-doubled-line.md) gives the first two zero paths in the faithful image of each stable module. Each crossed block there has dimension at most d₀. The nilpotent actions of X and Z on these blocks give X^d₀ P=Q X^d₀=P Z^d₀=Z^d₀ Q=0. The two diagonals (X^(d₀+1),U^(d₀+1),0) and (0,V^(d₀+1),Z^(d₀+1)) are therefore central in this faithful image. A central radical element kills a brick, proving the remaining vanishings.

In the fixed quotient B both crossed blocks have dimension at most d₀, since their alternating spans have dimension at most n and the original codimension bound stays valid. A path returning to x either is a power of X or factors as a path x→z followed by one z→x. Thus the x-corner has dimension at most d₀+1+d₀², and the z-corner satisfies the same bound. For the idempotent f=e_x+e_z this gives dim(fBf)≤2(d₀+1)². The two blocks between f and y each have dimension at most dim(fBf), by stripping the unique first or last arrow at the specified leaf. At y, stripping both arrows gives dim(e_y B e_y)≤1+dim(fBf). Adding the four bounds proves the dimension assertion.

To bound path lengths, consider a nonzero path from a leaf to a leaf. Its prefixes ending at a fixed leaf v are independent in the space from the starting leaf to v. In a linear relation among such prefixes factor out the shortest participating one. The remaining multiplier in the v-corner has a nonzero scalar term and is invertible, a contradiction. Dually the suffixes starting at a fixed leaf are independent. For a path x→z this bounds the numbers of visits to x and z separately by d₀, using suffixes and prefixes respectively. For a path starting and ending at x and visiting z, the number of visits to z is at most d₀. The x-visits before the last z are bounded by d₀ by applying the suffix argument to the prefix ending at that z. The x-visits after that z are bounded by d₀ by applying the prefix argument to the suffix beginning there. The same argument applies upon interchanging the leaves. A path passing through both leaves thus makes at most 3d₀ leaf visits. Between consecutive such visits there are two arrows, and the path can have at most one additional arrow at either end. Its length is at most 6d₀. A path using just one arm has length at most 2d₀+1 by the four pure power relations. This proves the radical bound.

Inflation identifies the stable modules at each weight, hence the semistability walls, for A and both quotients. The chamber theorem gives the claimed equality of fans, as in the [normal-element argument](2026-11-27-042622-normal-nilpotent-quotients-and-acyclic-tensor-algebras-with-frobenius-vertices.md).
