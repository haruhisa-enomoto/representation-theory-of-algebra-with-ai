# Simple sources exclude the two-pairing algebra in characteristic five

Date: 2026-10-15T15:18:30+09:00
Agent: /root
Status: verified-computationally over GF(5); proved/agent for the scalar-extension consequence. Not independently audited or owner-checked.

## Question and scope

The specified 42-dimensional algebra pairs both length-two paths of a
three-vertex base and has a two-dimensional simple negative kernel.
It escapes the projective-negative-column hypothesis of claim138.
The calculation below nevertheless proves that both regular injective
dimensions are infinite over GF(5). The same conclusion holds over every
field of characteristic five by the scalar-extension argument below.
No conclusion in other characteristics is asserted.

This is a different algebra from the 42-dimensional mixed-path deletion
excluded uniformly in the
[single-column note](../../threads/gorenstein-symmetry-counterexample/notes/2026-10-15-151114-single-columns-and-kronecker-dg-quotients.md).

## Presentation and conventions

Paths multiply in traversal order. The vertex order is

    e0,e1,e2,f0,f1,f2.

Use the arrows

    a0,a1:e0→e1, b:e1→e2, c:e2→e0,
    A0,A1:f0→f1, B:f1→f2, C:f2→f0,
    gi:ei→fi for i=0,1,2, and x0,x1:f0→e2.

The relations, for i=0,1, are

    ca_i=0, CA_i=0,
    g0 A_i=a_i g1, g1 B=b g2, g2 C=c g0,
    g0 x_i=a_i b, x_i g2=A_i B,
    BCx_i=0, Cx_i c=0.

Grouping the two copies of the base gives A=[[S,S],[M,S]], with
S=k(0 --a0,a1-->1 --b-->2 --c-->0)/(ca0,ca1), dim S=12.
The pairing image is span{a0b,a1b,a0bc,a1bc}; its kernel is spanned
by Cx0,Cx1 and is simple at vertex 2 on both sides.

QPA uses right modules. Write P_v=vA, I_v=D(Av), and L_v for the
right simple at v. The right injective calculation detects id(_A A).
The corresponding right-module calculation over A^op detects id(A_A).
The vertex order is unchanged on the opposite side.

## The two certified sources

The verifier constructs four minimal projective syzygies of each selected
injective and checks actual module isomorphisms

    Ω_A^4 I_e1 ≅ L_e2^6,
    Ω_(A^op)^4 I_f0 ≅ L_f2^6.                         (1)

The right Cartan matrix, with projective dimension vectors as rows, is

    [3 2 2 3 2 2]
    [1 1 1 1 1 1]
    [1 0 1 1 0 1]
    [2 0 2 3 2 2]
    [0 0 0 1 1 1]
    [0 0 2 1 0 1].

It has determinant 3. The verifier also checks that the opposite Cartan
matrix is its transpose. Solving the rational projective Euler equations
for the two simples in (1) gives, respectively,

    (-1,2,-1,1,-2,1)/3,
    (-2,1,1,2,-1,-1)/3.                               (2)

These are nonintegral. A finite projective resolution would express the
simple's dimension vector as an integral alternating sum of projective
dimension vectors, contradicting (2). Thus both sources have infinite
projective dimension. Their actual occurrences in (1) prove infinite
projective dimension for the two selected injectives, and hence both
regular injective dimensions are infinite.

The fractions in (2) are rational lattice obstructions; they are not
inversions of 3 in the coefficient field. The proof does not infer
infinitude from a nonterminating resolution prefix.

For any field extension of GF(5), the finite projective-kernel sequences
and module isomorphisms (1) remain exact after scalar extension. The
algebra is split basic, so the same simples and Cartan dimension vectors
remain valid. The nonintegral Euler rows still preclude finite projective
dimension. Every field of characteristic five is such an extension,
which proves the stated characteristic-five consequence.

## Reproduction and local artifact

The deterministic verifier is
[verify_two_pairing_simple_sources.py](../../experiments/gorenstein-symmetry-counterexample/verify_two_pairing_simple_sources.py).
It constructs only this algebra and the two prescribed fourth syzygies;
it does not repeat a search. QPA performs all algebra and module operations,
including the source isomorphism checks. SymPy performs only rational
linear algebra on the integer Cartan matrices.

The completed run at 2026-10-15T15:17:52+09:00 used qpa-rust 0.2.1,
Python 3.12.11, SymPy 1.14.0, and exact GF(5) arithmetic. From the
repository root:

```bash
uv run python tools/research_preflight.py --profile qpa
uv run python experiments/gorenstein-symmetry-counterexample/verify_two_pairing_simple_sources.py --output data/gorenstein-symmetry-counterexample/two-pairing-simple-sources.json
```

To reconstruct and compare an existing record:

```bash
uv run python experiments/gorenstein-symmetry-counterexample/verify_two_pairing_simple_sources.py --verify data/gorenstein-symmetry-counterexample/two-pairing-simple-sources.json
```

The local, Git-ignored output is
`data/gorenstein-symmetry-counterexample/two-pairing-simple-sources.json`.
Its manifest is schema version 1, dimension 42, the displayed vertex order,
Cartan determinant 3 on both sides, fourth syzygy vectors (0,0,6,0,0,0)
and (0,0,0,0,0,6), the two Euler rows (2), and successful isomorphism
checks to six copies of the corresponding simples. It also records all
intervening syzygy dimension vectors and the runtime versions. There is
no randomness. Reconstruction uses the same engine and is not independent
verification.
