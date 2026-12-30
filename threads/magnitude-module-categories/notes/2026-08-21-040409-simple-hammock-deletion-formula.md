# Simple hammocks and primitive-idempotent deletion

Date: 2026-08-21T04:04:09+09:00
Agent: Codex (GPT-5)

## Scope

Let `A=kQ/I` be a basic representation-finite, representation-directed
algebra over an algebraically closed field.  For a simple module `E`, let `e`
be the corresponding primitive idempotent and put `B=A/AeA`.  This note
separates the change in magnitude surplus under `A -> B` into a nonnegative
Ringel--Vossieck hammock term and one explicit boundary term.

Write

```text
S(A)=chi(A-mod)-rank(A)=2E_A-A_A,
```

where `E_A` and `A_A` denote the numbers of meshes and arrows in the
Auslander--Reiten quiver of `A`.

## Euler excess of a finite hammock

Let `H` be a finite Ringel--Vossieck hammock.  Give its vertices their hammock
depths `0,...,L`, where `L=||H||`, and write

```text
v_d = number of vertices at depth d,
a_d = number of arrows from depth d to depth d+1,
N_H = sum_d v_d,
A_H = sum_d a_d,
p_H = number of projective vertices of H.
```

A finite hammock is thin, has a unique source and sink, and all its arrows
raise depth by one.  Its translation lowers depth by two.  For `0<=d<L`,

```text
a_d-a_{d-1}=v_{d+1}-v_{d-1},
```

with `a_{-1}=v_{-1}=0`.  Indeed, translation bijects the nonprojective
vertices at depth `d+1` with the noninjective vertices at depth `d-1` and
matches the arrows entering the former with those leaving the latter.  Every
projective vertex other than the source has exactly one incoming arrow, and
every injective vertex other than the sink has exactly one outgoing arrow.
The unmatched boundary contributions are therefore

```text
(number of projectives at depth d+1)
  - (number of injectives at depth d-1)
=v_{d+1}-v_{d-1}.
```

Since `v_0=1`, induction gives

```text
a_d=v_d+v_{d+1}-1.
```

Summing, and using `v_0=v_L=1`, gives the exact arrow count

```text
A_H=2N_H-L-2.                                      (1)
```

The number of meshes of `H` is `N_H-p_H`.  Define its reduced mesh Euler
excess by

```text
e(H)=N_H-A_H+(N_H-p_H)-1.
```

Equation (1) yields

```text
e(H)=L-(p_H-1).                                    (2)
```

Ringel--Vossieck identify a finite hammock with `H(S)` for a
representation-finite poset `S`, where the elements of `S` are the projective
vertices other than the source.  Thus `|S|=p_H-1`.  Their Section 8 proves
`||H(S)||>=|S|`, with equality exactly for a hammock of type `A`, equivalently
when `S` has width at most two or the hammock function is identically one.
Consequently

```text
e(H)>=0,
e(H)=0  iff H is of type A.                         (3)
```

The hammock definitions and thinness are in
`references/derived/text/ringel-vossieck-hammocks.txt`, lines 39--145; the
poset reconstruction is at lines 1060--1068; and the length inequality and
equality characterization are at lines 1069--1110.

## The simple composition hammock

Let `H_E` be the full subquiver of the Auslander--Reiten quiver of `A` on the
indecomposable modules having `E` as a composition factor.  Ringel--Vossieck,
Section 10, prove that `H_E` is a finite hammock whose hammock function is the
composition multiplicity `dim_E`.  They also identify

```text
A-mod/[B-mod]  ~=  k(H_E).
```

See `references/derived/text/ringel-vossieck-hammocks.txt`, lines 1250--1363.
In particular, (2)--(3) apply to `H_E`.

Put

```text
N_E = number of vertices of H_E,
A_E = number of arrows internal to H_E,
p_E = number of projective vertices of H_E,
e_E = 2N_E-A_E-p_E-1 = ||H_E||-(p_E-1) >= 0.
```

Here projective means projective in the induced hammock translation quiver;
it need not mean projective as an `A`-module.

## Exact deletion identity

The indecomposable `B`-modules are exactly the indecomposable `A`-modules
outside `H_E`.  Let

```text
x_E = number of A-Auslander--Reiten arrows with exactly one endpoint in H_E,
c_E = number of irreducible B-arrows not already internal complement arrows
      of the A-Auslander--Reiten quiver.
```

Every irreducible `A`-map between `B`-modules remains irreducible after
restriction to `B-mod`: a nontrivial factorization in `B-mod` would already be
one in `A-mod`.  Hence `c_E>=0` and the arrows of the `B`-quiver are precisely
the old internal complement arrows together with these `c_E` new arrows.

If `n=rank(A)`, then `rank(B)=n-1` and

```text
N_A=N_B+N_E,
E_A-E_B=(N_A-n)-(N_B-(n-1))=N_E-1,
A_A-A_B=A_E+x_E-c_E.
```

It follows that

```text
S(A)-S(B)
 = 2(N_E-1)-A_E-x_E+c_E
 = e_E + delta_E,                                  (4)

delta_E = p_E-1+c_E-x_E.                            (5)
```

Thus the representation-directed inequality would follow by induction on
rank from the concrete boundary lemma

```text
x_E <= p_E-1+c_E.                                   (6)
```

The first summand `e_E` in (4) is already nonnegative by hammock theory.  It
measures the intrinsic width of the simple composition hammock.  The still
unproved term `delta_E` measures how its external boundary is repaired by new
irreducible arrows after deletion.

## Discriminating computation

The exact QPA deletion probe was rerun with

```text
uv run python tools/research_preflight.py --profile qpa
uv run python .research-scratch/magnitude-module-categories/idempotent-deletion-probe.py
```

using the repository Python `qpa` binding to the source-faithful Rust QPA
engine (incidental port commit
`d4ffd709c8bbe9e82be2413cd05c5d20c85aaf99`), `GF(2)`, QPA right modules,
and the path-algebra presentations encoded in
`.research-scratch/paper-conjecture-resolutions/magnitude-realizable-corpus.py`.
Indecomposables were completed by the maintained Auslander--Reiten knitting
API, not by a length-bounded census.

Across all 380 primitive-idempotent deletions of the 75-algebra corpus, no
knitting cap was hit and no instance had `S(A)<S(B)`.  Among the 373 directed
deletions, the count identity (4) held in every case and (6) had no failure.
The exact boundary-defect distribution was

```text
delta_E=0: 332
delta_E=1:  28
delta_E=2:  13.
```

This is finite diagnostic evidence only.  It neither proves (6) nor supplies
coverage beyond the stated corpus.

## Current obstruction

Iyama's rejective-subcategory theorem constructs the new almost-split
sequences after passage to `B-mod` by restricting a minimal projective
resolution and proves that the remaining cokernel is semisimple; see
`references/derived/text/iyama-tau-categories-II.txt`, lines 1587--1737.  The
three integers in (5) strongly suggest the Euler characteristic of that
restriction comparison:

```text
degree 2: p_E-1,
degree 1: x_E,
degree 0: c_E.
```

What is not yet proved is the precise complex or an injection assigning every
crossing arrow either to a non-source projective point of `H_E` or to a new
irreducible `B`-arrow.  Establishing that construction is the current directed
frontier.

## Canonical implications

- Add the exact simple-hammock deletion formula as Claim 3.
- Make the boundary inequality (6), interpreted through Iyama's restriction
  complex, the primary directed route.
- Keep the full conjecture open: neither the boundary lemma, the equality
  characterization, nor the nondirected case has been proved.
