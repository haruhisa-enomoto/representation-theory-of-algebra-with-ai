# Four pointed projective-core contexts have two infinite regular dimensions

Date: 2026-10-15T17:00:53+09:00
Agent: /root
Status: verified-computationally over GF(5); the same certificates extend
to every field of characteristic five. Not independently audited or owner-checked.

## Question and exact scope

Do balanced right coefficients with a pointed e_2B summand avoid the
injective source obstruction in the simple-left crossed family?

All four algebras below have dimension43 and BOTH regular injective
dimensions infinite. Their fourth right-injective syzygies contain a
specific module which returns as a summand of its own second syzygy.
These are actual module-map certificates, not repeated dimension vectors
or nonterminating resolution prefixes.

The later [nonformal source theorem](../../threads/gorenstein-symmetry-counterexample/notes/2026-10-15-173911-nonformal-source-returns-and-sincere-complements.md)
extends the two-sided conclusion for all four examples to every field:
their complementary modules all vanish at2. This is a separate
proved/agent argument, not an enlargement of the computations' GF(5) scope.

Use the family of
[claim139](../../threads/gorenstein-symmetry-counterexample/notes/2026-10-15-155654-rank-one-complexes-and-pointed-simple-negative-rows.md),
with m=2,

    S=k(0 --a_0,a_1-->1 --b-->2 --c-->0)/(ca_0,ca_1),
    B=S/(a_1b),  N=e_2B⊕N',  n=e_2 in the first summand.

The ordinary algebra is A=[[S,S],[M,S]], where
M=kx⊕ky⊕(L_2⊗N), h(x)=a_1b, h(y)=a_1bc,
xc=y, cx=n, cy=nc, and the left radical kills L_2⊗N.
The complement N' is one of the following right B-modules. Every module
listed in the second column is supported at0,1, with b=c=0.

| Case | Complement N' and its forward-arrow actions | dim N at (0,1,2) |
|---|---|---|
| regular0 | R_0⊕S_1; R_0 has dimension(1,1), a_0=1,a_1=0 | (2,2,1) |
| regular1 | R_1⊕S_1; R_1 has dimension(1,1), a_0=a_1=1 | (2,2,1) |
| projective | dimension(1,2), a_0=(1,0),a_1=(0,1) | (2,2,1) |
| injective | dimension(2,1), a_0=(1,0)^t,a_1=(0,1)^t | (3,1,1) |

Here S_1 is the right simple at1. The names projective and injective
refer to the two-arrow Kronecker algebra on0,1, not to projectivity or
injectivity over A. All four coefficients pass the necessary Euler test
in the [exceptional-deletion note](../../threads/gorenstein-symmetry-counterexample/notes/2026-10-15-164449-exceptional-deletion-and-pointed-nonformal-obstructions.md).
None has invertible c:Ne_2→Ne_0, so its exceptional-deletion classification
does not already close these examples.

## Certificate and consequence

Vertices are ordered e0,e1,e2,f0,f1,f2, with upper e and lower f vertices.
All computations use right modules and traversal-order paths. Let

    Q=bar(e_2B), dim Q=(1,0,1,0,0,0), c_Q=1,
    I=D(Ae_0).

For EACH case the verifier checks that Q is nonprojective, End_A(Q)=k,
and constructs module maps with invertible composites proving

    Q is a direct summand of Ω_A²Q,
    Q is a direct summand of Ω_A⁴I.                         (1)

The recorded fourth-syzygy vectors are:

| Case | dim Ω⁴I |
|---|---|
| regular0 | (10,10,5,2,0,2) |
| regular1 | (6,6,3,0,0,0) |
| projective | (6,6,3,0,0,0) |
| injective | (3,1,1,3,0,3) |

The first splitting forces pd Q=∞, and the second then forces pd I=∞.
Thus id(_A A)=∞. The verifier also computes

    (dim Ext_A¹(Q,e_iA), dim Ext_A¹(Q,f_iA))_(vertex order)
       = (0,0,0,1,1,0).

In particular dim Ext_A¹(Q,A)=2. The first splitting in (1), together
with dimension shifting, gives nonzero Ext_A^(2r+1)(Q,A) for every r≥0.
Therefore id(A_A)=∞ as well. Section4 of the linked theoretical note
proves this right-side obstruction for every field and arbitrary
complement; the new finite computation supplies the missing left-side
attachments for exactly the four displayed inputs.

Scalar extension preserves the exact sequences, the invertible composites,
and these Ext spaces. Hence the two-sided conclusion extends from GF(5)
to all characteristic-five extensions. The left-side attachment is not
asserted in other characteristics or for other complements.

## Reproduction manifest

- Program: [verify_pointed_projective_core_obstructions.py](../../experiments/gorenstein-symmetry-counterexample/verify_pointed_projective_core_obstructions.py).
- Local output: `data/gorenstein-symmetry-counterexample/pointed-projective-core-obstructions.json`.
- Run: 2026-10-15T17:00:53+09:00, by /root.
- Backend: Python binding `qpa-rust`0.2.1; Python3.12.11; field GF(5).
- Inputs: the four fixed presentations above; no sampling or search.
- Output: algebra dimensions and Cartan matrices, source and injective
  syzygy vectors, explicit section/retraction matrices with invertible
  composites, and Ext¹ dimensions to every indecomposable projective.
- All four prescribed certificates passed in one complete run. No
  independent mathematical or second-engine audit was performed.

From the repository root:

```bash
uv run python experiments/gorenstein-symmetry-counterexample/verify_pointed_projective_core_obstructions.py \
  --output data/gorenstein-symmetry-counterexample/pointed-projective-core-obstructions.json
```

To reconstruct the prescribed certificates and compare them with a saved
local output, replace `--output` by `--verify` with the same path.
The machine-readable file is ignored by Git; the verifier and this
manifest specify its complete mathematical scope without that file.
