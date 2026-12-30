# Finite and periodic examples with a simple left negative factor

Date: 2026-10-15T16:03:08+09:00
Agent: /root
Status: verified-computationally over GF(5); proved/agent for the
characteristic-five extension of the two infinity certificates.
Not independently audited or owner-checked.

## Scope and outcome

Four specified ordinary algebras have the following regular injective
dimensions. The two finite entries use complete resolutions of all six
indecomposable injectives on each side. The two infinite entries use actual
syzygy isomorphisms, not bounded nontermination.

| Number m of forward arrows | Negative right coefficient N | Algebra dimension | Left/right regular dimensions over GF(5) |
| ---: | --- | ---: | --- |
| 2 | e_1B | 41 | 6/6 |
| 2 | e_0B | 43 | 6/6 |
| 2 | S_2 | 39 | infinity/infinity |
| 3 | S_2 | 48 | infinity/infinity |

Here B and the points in N are specified below. The last dimension48
algebra is a six-vertex algebra; it is different from the four-vertex
partial-reverse examples in the parallel regular-row construction.
No unrestricted family conclusion is inferred from these four computations.

The later [nonformal source theorem](../../threads/gorenstein-symmetry-counterexample/notes/2026-10-15-173911-nonformal-source-returns-and-sincere-complements.md)
proves both regular dimensions infinite for the two simple-core examples
over every field, and for the full simple-core family with m≥2. That
extension is a separate proved/agent argument; the computations below
retain their GF(5) scope.

## Presentations and conventions

Paths multiply in traversal order. Let

    S=k(0 --a_0,...,a_(m-1)-->1 --b-->2 --c-->0)/(ca_i),
    B=S/(a_(m-1)b).

The negative bimodule is L_2⊗N, with L_2 the LEFT simple at 2.
The crossed map has two primitive lifts x,y with h(x)=a_(m-1)b,
h(y)=a_(m-1)bc, xc=y, and cx=n. The points are

    n=b in e_1B;  n=a_0b in e_0B;  n=1 in the right simple S_2.

The full crossed definition and the formality test are in the
[construction note](../../threads/gorenstein-symmetry-counterexample/notes/2026-10-15-155654-rank-one-complexes-and-pointed-simple-negative-rows.md).

The ordinary algebra A=[[S,S],[M,S]] has vertex order
e0,e1,e2,f0,f1,f2. It has upper arrows a_i,b,c, lower arrows A_i,B,C,
vertical arrows g_i:e_i→f_i, and x:f0→e2. Its common relations are

    ca_i=CA_i=0,
    g0 A_i=a_i g1,  g1 B=b g2,  g2 C=c g0,
    g0 x=a_(m-1)b,  x g2=A_(m-1)B.

For N=S_2 add BCx=0 and Cxc=0. For N=e_jB, j=0 or1, add an arrow
z:f2→e_j and relations

    Bz=0,  g2 z=0,  z g_j=0.

For j=1 add Cx=zb. For j=0 add Cx=za_0b and za_(m-1)b=0.
These are exactly the presentations constructed by the verifier.

QPA uses right modules. Put I_v=D(Av). The projective dimensions of
the right injectives compute id(_A A); the same calculation over A^op
computes id(A_A). The opposite vertex order is unchanged.

## Completed finite resolutions

| N | Right injective projective dimensions | Opposite injective projective dimensions |
| --- | --- | --- |
| e_1B | 5,5,6,1,1,2 | 2,2,1,6,6,2 |
| e_0B | 5,5,6,1,1,2 | 2,2,1,6,6,6 |

Every earlier syzygy is tested nonprojective and every specified final
syzygy projective. Thus the maxima are exact. Independently of these
numerical values, the construction note proves both dimensions finite
over every field for these inputs: their formality classes vanish and
their four-term coefficient complexes are exact. The value six is only
claimed over GF(5).

## Two actual periodic sources

For each of the two simple-coefficient cases, the verifier checks

    Ω_A^7 S_e2 ≅ S_e2,
    Ω_(A^op)^7 S_f2 ≅ S_f2,
    Ω_A^4 I_e1 ≅ (S_e2)^(m-1),
    Ω_(A^op)^4 I_f1 ≅ (S_f2)^(m-1).

Both simples are nonprojective. A positive syzygy return of a nonprojective
module rules out finite projective dimension. Their actual occurrences in
the selected fourth injective syzygies therefore prove both regular
injective dimensions infinite. The isomorphisms are checked by QPA;
matching dimension vectors alone is not used as evidence.

For reference the first four right injective syzygies, including degree
zero, have vectors

    m=2: (2,1,0,0,0,0), (4,3,4,6,4,4), (1,0,1,3,3,3),
         (0,0,0,1,0,1), (0,0,1,0,0,0);
    m=3: (3,1,0,0,0,0), (9,8,9,12,9,9), (2,0,2,8,8,8),
         (0,0,0,2,0,2), (0,0,2,0,0,0).

Extending scalars from GF(5) preserves the finite exact projective-kernel
sequences and their isomorphisms. The two simples remain nonprojective:
the split basic quiver and their nontrivial projective covers remain the
same after extension. Consequently both infinity conclusions hold over
every field of characteristic five. No other characteristic is classified
by these computations.

## Reproduction and local artifact

The deterministic verifier is
[verify_simple_left_negative_rows.py](../../experiments/gorenstein-symmetry-counterexample/verify_simple_left_negative_rows.py).
It constructs these four algebras and only their prescribed resolutions
and source returns. QPA performs every algebra, module, projectivity, and
isomorphism calculation. It does not repeat a discovery search.

The completed run at 2026-10-15T16:01:40+09:00 used qpa-rust 0.2.1,
Python 3.12.11, and exact GF(5) arithmetic. From the repository root:

```bash
uv run python tools/research_preflight.py --profile qpa
uv run python experiments/gorenstein-symmetry-counterexample/verify_simple_left_negative_rows.py --output data/gorenstein-symmetry-counterexample/simple-left-negative-rows.json
```

To reconstruct an existing record:

```bash
uv run python experiments/gorenstein-symmetry-counterexample/verify_simple_left_negative_rows.py --verify data/gorenstein-symmetry-counterexample/simple-left-negative-rows.json
```

The Git-ignored local output is
`data/gorenstein-symmetry-counterexample/simple-left-negative-rows.json`.
Its manifest is schema version1, the displayed vertex order, dimensions
41,43,39,48, the two finite profiles above, all their syzygy vectors,
the four degree-seven returns and four degree-four attachments, successful
isomorphism checks, and runtime versions. There is no randomness.
Reconstruction uses the same engine and is not independent verification.
