# Two coupled Jordan inputs have periodic injective syzygies

Date: 2026-10-15T09:11:24+09:00
Agent: /root
Status: verified-computationally, exactly two GF(5) algebras and four
explicit two-step syzygy cycles; not independently audited or owner-checked.

## Question and exact scope

The larger Jordan coupling in
[the top-to-socle note](../../threads/gorenstein-symmetry-counterexample/notes/2026-10-15-090352-coupled-top-to-socle-actions-retain-two-infinite-regular-sides.md)
was outside its uniform theorem. This computation closes two of its concrete
points: lambda=1 and lambda=2 over GF(5), with alpha=(0,1).
Both regular injective dimensions are infinite for each of these two algebras.
No other field, lambda, lift, or multiplicity is classified here.

## Algebra, modules, and conventions

Use traversal-order paths and

    S=k(0 --a_0,a_1-->1 --b-->0)/(ba_0,ba_1), B=S/(a_1b), k=GF(5).

The left B-module L has p,w_0,w_1 at 0 and v_0,v_1 at 1, with

    bp=v_0, bw_i=0,
    a_0v_0=w_0, a_0v_1=w_1, a_1v_0=0, a_1v_1=w_0.

Set K e_0=K e_1=L. Right a_0 identifies the two columns and right b
is zero. Right a_1 is the left-linear map Phi defined by

    Phi(p)=lambda p+w_1,
    Phi(w_1)=lambda w_1+w_0, Phi(w_0)=lambda w_0,
    Phi(v_1)=lambda v_1+v_0, Phi(v_0)=lambda v_0.

Take M=K direct_sum kx, h(x)=a_1b, h(K)=0, with the remaining
primitive actions bx=xa_0=0 and xa_1=w_1 in K e_1. These give the
ordinary context A=[[S,S],[M,S]] with its actual h-pairings. Its dimension
is 32. The program constructs it directly by a quiver and relations.

The vertex order is e_0,e_1,f_0,f_1, upper then lower. Computations use
right modules, first over A and then over A.opposite(), retaining this
vertex order. The tested injectives are I=D(Ae_1), index 1 over A,
and J=D(A.opposite() f_1), index 3 over the opposite algebra.

## Certificate and implication

At each lambda the certificate verifies

    H=Omega_A^4 I != 0, H nonprojective, Omega_A^2 H isomorphic to H;
    H'=Omega_(A.op)^4 J != 0, H' nonprojective,
    Omega_(A.op)^2 H' isomorphic to H'.

The fourth and sixth syzygy vectors are:

| lambda | Side | Fourth and sixth vector | Period |
| --- | --- | --- | --- |
| 1 | A | (7,5,7,5) | 2 |
| 1 | A.opposite() | (7,3,7,3) | 2 |
| 2 | A | (7,5,7,5) | 2 |
| 2 | A.opposite() | (7,3,7,3) | 2 |

The vectors alone are not the certificate. Both directions of each
isomorphism are saved as vertex matrices. The verifier reconstructs the
module homomorphisms and checks both compositions against the identities.
It also checks six successive projective covers on each side: projectivity,
surjectivity, equality of cover and target tops, injectivity of the kernel
map, zero composite, and the dimension equality giving exactness. Module
fingerprints and cover vectors tie the saved cycle maps to these kernels.

A nonzero nonprojective module isomorphic to its second syzygy cannot have
finite projective dimension. Hence the two selected injectives have infinite
pd. Since each is a summand of the relevant dual regular module, this proves
id(_A A)=id(A_A)=infinity at both specified points. This uses actual module
isomorphisms, not bounded resolution nontermination.

## Implementation and regeneration

Program:
[certify-coupled32-jordan-cycles.py](../../experiments/gorenstein-symmetry-counterexample/certify-coupled32-jordan-cycles.py).
Backend qpa-rust 0.2.1, exact GF(5), Python 3.12.11.
The QPA preflight passed. No random candidate search is used; verification
uses the saved isomorphism matrices, irrespective of which valid maps the
generator selects.

From the repository root:

```bash
uv run python experiments/gorenstein-symmetry-counterexample/certify-coupled32-jordan-cycles.py --generate data/gorenstein-symmetry-counterexample/coupled32-jordan-cycles.json
uv run python experiments/gorenstein-symmetry-counterexample/certify-coupled32-jordan-cycles.py --verify data/gorenstein-symmetry-counterexample/coupled32-jordan-cycles.json
```

Generation and verification both completed successfully. Each reports two
cases and four cycles. The local untracked artifact is
`data/gorenstein-symmetry-counterexample/coupled32-jordan-cycles.json`.
Its current SHA-256 is `0e6dde11b6691c4f393b51d0fa66c10d8c2a6f6faa021f79af2ba757fbbcb0eb`; the hash identifies this saved snapshot,
not an invariant of regenerated timestamps or choices of cycle maps.

## Canonical implications

The two specified dimension-32 points no longer lack infinity proofs:
both are excluded in either orientation. The full Jordan family remains
outside the uniform top-to-socle theorem, and the other seven exploratory
points have only their recorded bounded tests. No finite regular side or
GSC counterexample is obtained. This closed finite test is evidence in the
active construction map, not a new independent claim-catalog entry.
