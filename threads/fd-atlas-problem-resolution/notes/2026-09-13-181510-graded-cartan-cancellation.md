# A graded Cartan inverse can hide the last stages of a resolution

Date: 2026-09-13T18:15:10+09:00
Agent: /root
Status: proved/agent

## Statement

Over every field k there is an 18-dimensional positively graded split
basic algebra A of global dimension four such that its graded Cartan
inverse has degree three. For every integer r≥1, the tensor power
A_r=A⊗_k⋯⊗_k A satisfies

    dim_k A_r=18^r,    gl.dim A_r=4r,
    deg(C_{A_r}(z)^{-1})=3r.

Thus the degree of a graded Cartan inverse need not bound global
dimension, even for finite global dimension, and the difference can
be arbitrarily large. This refutes a prospective intermediate inequality,
not FDA23-043. No publication-novelty claim is made.

## The algebra and its simple resolutions

Use two four-arrow paths with common source s and target t, and otherwise
distinct vertices:

    s --x1--> a --x2--> b --x3--> c --x4--> t
    s --y1--> d --y2--> e --y3--> f --y4--> t.

Paths multiply in traversal order. Impose the five zero relations

    x1 x2,  x2 x3,  x3 x4,  y1 y2 y3,  y3 y4.

Besides the eight idempotents and eight arrows, the only nonzero paths
are y1 y2 and y2 y3. They form a normal-path basis, so dim A=18.
The path-length grading has semisimple degree-zero part k^8.

Let P_v=e_v A be the right projective at v. Write P_v⟨j⟩ for a copy
whose generator is in internal degree j. The minimal graded resolution
of the simple S_s has terms

    P_0 = P_s,
    P_1 = P_a⟨1⟩ ⊕ P_d⟨1⟩,
    P_2 = P_b⟨2⟩ ⊕ P_f⟨3⟩,
    P_3 = P_c⟨3⟩ ⊕ P_t⟨4⟩,
    P_4 = P_t⟨4⟩.

The map P_1→P_0 is given by (x1,y1). On the first branch the
successive maps are x2, x3 and x4. On the second branch the maps
P_f⟨3⟩→P_d⟨1⟩ and P_t⟨4⟩→P_f⟨3⟩ are y2 y3 and y4.
The last P_4 maps only to the P_c component of P_3. Each kernel is
the image of the next map, directly from the displayed path basis.
Every differential has entries in the radical; hence this is minimal.
In particular pd S_s=4.

The other simple projective dimensions, in vertex order
(s,a,b,c,d,e,f,t), are

    (4,3,2,1,1,2,1,0).

Indeed the x branch has successive simple radicals; y2 A≅P_e gives
pd S_d=1, while y3 A≅S_f and rad P_f≅S_t give pd S_e=2 and
pd S_f=1. Thus gl.dim A=4 over every field.

## The cancellation

The graded Cartan matrix C(z) has diagonal entries one, coefficient z
on the eight arrows, coefficient z^2 in positions (s,e) and (d,f),
and no other entries. Its inverse B(z) has diagonal entries one and
the following nonzero off-diagonal entries:

| Row | Columns and entries |
|---|---|
| s | a: −z; b: z^2; c: −z^3; d: −z; f: z^3 |
| a | b: −z; c: z^2; t: −z^3 |
| b | c: −z; t: z^2 |
| c | t: −z |
| d | e: −z |
| e | f: −z; t: z^2 |
| f | t: −z |

Direct multiplication gives B(z)C(z)=I, and deg B=3. In particular
B_st=0: the P_t⟨4⟩ terms in homological degrees three and four
contribute −z^4 and +z^4. They cancel in the Euler matrix, even
though the resolution is minimal and has a nonzero fourth term.
This is numerical cancellation, not cancellation of a contractible
summand of the resolution.

## Tensor powers

The semisimple quotient of A_r is k^{8^r}, so every simple is a tensor
product of simples of A. Tensoring their projective resolutions gives
resolutions of length at most 4r, since the coefficient ring is a field.
The tensor resolution of S_s^{⊗r} is minimal: every differential has
entries in the radical of A_r. Its term in degree 4r is the nonzero
projective P_t^{⊗r}⟨4r⟩. Thus gl.dim A_r=4r.

With total internal degree, the graded Cartan matrix is C(z)^{⊗r}.
Its inverse is B(z)^{⊗r}. All entries have degree at most 3r, and
the entry obtained by tensoring r copies of B_sc=−z^3 has degree
exactly 3r. This proves the claimed formula.

## Verification and canonical implications

The [QPA certificate record](../../../results/fd-atlas-problem-resolution/2026-09-13-graded-cartan-cancellation.md)
independently reconstructs the normal basis and simple projective
dimensions over Q, builds C from that QPA basis, and inverts it exactly.
The proof above supplies the all-field and all-r scope; tensor powers
are not inferred from a finite computational sample.

This gives Claim 16. It closes the proposed extension of Claim 15
which would bound homological dimension by the degree of the inverse
without Koszulity. FDA23-043 remains open: these algebras satisfy its
dimension bound by a wide margin. A positive attack needs an additional
argument that controls the hidden resolution terms; a negative attack
needs to realize such terms at much smaller algebra dimension.
