# Computation: a small endomorphism seed and its degree-one obstruction

Date: 2026-10-09T19:45:02+09:00
Agent: /root
Status: verified-computationally for the specified finite scope

## Scope and construction

Over Q, form the ten-dimensional algebra C with arrows x:e→e, u:e→f,
t:f→e and relations x²=0, utu=3xu, tut=6tx. Construct

    B=End_C(P_e⊕P_f⊕ΩS_f⊕I_f),    E=B⋉DB,

using right modules and row-order composition. The vertex order is the
displayed order of summands. The distinguished right B-simple is X=S_3;
the same notation denotes its inflation to E. The
[proof note](../../threads/auslander-reiten-counterexample/notes/2026-10-09-194502-endomorphism-seed-degree-one-obstruction.md)
explains why the computed coefficient groups obstruct this specific
two-branch replacement of the ARC core.

The program checks:

- complete presentations of B and E, of dimensions 30 and 60;
- projective dimensions of every right and left B-injective, with maximum 4;
- Ω²_B X=S_4, Hom_B(X,B)=0, and regular Ext in degrees 1–12;
- self-Ext of X over B through degree 12;
- Ext_B^1(Ω⁴_B X,Ω⁴_B X), which has dimension one;
- self-Ext through degree 9 of S_3 and S_4 over E;
- the evaluated derived-induction module Y=(X⊗_B^L E)[-1] and
  stableHom_E(X,Y[a]) for a=−2,−1,0,1,3,9.

It neither constructs an ARC pair nor establishes an unrestricted self-Ext
pattern. In particular the degree-nine self-extension prevents using the
displayed E-simple as an ARC witness.

## Program and reproduction

Program:
[check_endomorphism_seed_obstruction.py](../../experiments/auslander-reiten-counterexample/check_endomorphism_seed_obstruction.py).

Run from the repository root:

```bash
uv run python experiments/auslander-reiten-counterexample/check_endomorphism_seed_obstruction.py --output data/auslander-reiten-counterexample/endomorphism-seed-obstruction.json
```

To check the saved presentations, fourth-syzygy self-Ext, core resolution
prefixes and coefficient groups without rebuilding the endomorphism algebra:

```bash
uv run python experiments/auslander-reiten-counterexample/check_endomorphism_seed_obstruction.py --verify data/auslander-reiten-counterexample/endomorphism-seed-obstruction.json
```

This verifier uses the same QPA engine; it checks serialization and the
specified stored objects, and is not an independent implementation. The
generation mode additionally checks the injective projective dimensions
and the stated degree-12 seed prefixes.

Backend: Python QPA, `qpa-rust` 0.1.0, Python 3.12.11. All coefficients
are exact rationals. Paths multiply in traversal order. Projective lists
use one-based labels; saved module indices are zero-based. There are no
input certificates, random choices, floating-point calculations or GAP calls.

QPA constructs the basic endomorphism algebra and its multiplication table.
The host encodes the dual bimodule action defining B⋉DB. Products in the
resulting structure-constants algebra, spans, coordinates, quotient algebras,
projective covers, syzygies, injective envelopes, Hom and Ext use QPA.
A basis closure gives a seven-arrow presentation of E with 57 border
relations. The independent path images and quotient dimension identify it
with B⋉DB. Minimality of the relation list is not claimed.

The derived-induction module is constructed from the cokernel of the
induced sixth resolution differential followed by four cosyzygies. The
certified injective projective dimensions justify that finite construction.

## Decisive results

The right and left B-injective projective dimensions are respectively
(0,2,4,0) and (0,0,2,4). Thus B has injective dimension four on both sides.
Only Ext_B^4(X,P_4) is nonzero among the checked positive regular groups;
it has dimension one. Positive self-Ext of X over B vanishes in the checked
degrees 1–12. The fourth syzygy has vector (2,1,1,1) and self-Ext¹ of
dimension one.

For each of the E-simples S_3,S_4, the self-Ext dimensions are zero in
degrees 1–8 and one in degree 9. The coefficient Y has vector (8,5,6,4),
and its checked stable Hom dimensions from S_3 are

    a:         −2  −1   0   1   3   9
    dimension:  0   1   1   0   0   0.

The separate proof uses these finite groups to show that the specified
two-branch construction would retain Ext¹ of dimension one.

## Local output

Untracked output:
`data/auslander-reiten-counterexample/endomorphism-seed-obstruction.json`.

The successful run took about 2.9 seconds. Its output has 76742 bytes and
SHA-256
`a07119f789a22ed584a726f36297120cb2716c3f2c7fda2032cb2ad39bdd6a38`.
It stores both presentations, the original endomorphism summands, the
path-basis embedding of E, finite resolution multiplicities, the relevant
syzygy and coefficient matrices, dimensions, versions and scope. Timestamp
and runtime change on regeneration. No final ARC matrices are included.
