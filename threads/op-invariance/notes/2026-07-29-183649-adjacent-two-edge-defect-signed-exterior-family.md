# Signed exterior reversal for every adjacent two-edge defect

Date: 2026-07-29T18:36:49+09:00
Agent: Codex
Type: proof and exact computation
Strand: cyclic covering and signed 0-Hecke transfer
Campaign: universal OP resolution

## Theorem

Let `n>=4`, and let

```text
G_n = K_n - {{0,1},{0,2}}.
```

On the canonical reduced-word automaton of `G_n`, for every word `w` and
every positive exterior degree `k`,

```text
tr B_w^(k) = tr B_(w^rev)^(k),
where B_i^(k) = Lambda^k E_i + q Lambda^k U_i.          (1)
```

Consequently the signed virtual character of claim 19 is
inversion-invariant on every word for `G_n`.  In the covering scope of
claims 15 and 17--19, cyclic OP follows whenever the full-orbit Coxeter
graph is a complete graph with two adjacent edges removed.

The case `n=4` is paw and was already proved by the exact finite
certificate in
`2026-07-29-093853-signed-exterior-block-duality-four-graphs.md`.
Ranks `n=5,6,7` are checked directly below.  Put `s=n-3`; the stable
argument treats `s>=5`.

## 1. A finite equality-pattern automaton

Write `v_i=alpha_i` and `e_ij=alpha_i+alpha_j`.  The small positive roots
are exactly

```text
v_i,
e_ij                 when {i,j} is an edge of G_n,
alpha_0+alpha_1+alpha_a,
alpha_0+alpha_2+alpha_a     for a>=3.                  (2)
```

This follows directly from the small-root reflection recursion.  A first
addition gives an edge root.  The only possible second addition crosses
one of the two commuting pairs `{0,1}` and `{0,2}`; every other candidate
has a pairing outside `{0,-1}`.  Reflecting the displayed list gives no
new root.

For `s>=3`, every reachable automaton state belongs to one of 45
`S_s x S_2` equality-pattern templates, and every state in the unique
nontrivial recurrent component belongs to one of 40 templates.  Here
`S_s` permutes the ordinary vertices and `S_2` swaps `1,2`.  A recurrent
state uses at most three ordinary labels.  Exact enumeration of the
templates and their generator transitions gives, for `s>=2`,

```text
A_s = (s^3+15s^2+78s+12)/2                            (3)
```

recurrent states.  The exceptional `s=1` component has 50 states.

This is a finite symbolic classification, not a rank extrapolation.
Rank seven has four ordinary labels.  It contains every state template
together with a fresh ordinary generator; canonicalization under
`S_4 x S_2` checks closure, all transition types, and strong
connectivity.  Formula (3) is the orbit count of the 40 templates.

## 2. Recurrent exterior subsets

If a finite set `X` of automaton states is recurrent, some word acts
injectively and cyclically on `X`.  The same word permutes every pair in
`X`.  Therefore

```text
every pair contained in a recurrent exterior subset is recurrent.  (4)
```

Thus recurrent exterior subsets are cliques in the graph of recurrent
pairs.

Put

```text
C_s = s^3+15s^2+62s+7,
D_s = 2(s^2+6s+1),
c_s = s(s^2+6s-1)/3.                                  (5)
```

The recurrent-pair graph has 85 equality-pattern edge templates, each
using at most three ordinary labels.  Its nontrivial SCCs are exactly

```text
c_s blocks of size 3, two blocks of size D_s,
and one block of size C_s.                             (6)
```

Again rank seven contains every edge template and every fresh-generator
transition.  It has 879 recurrent pairs, with SCC profile

```text
3^52, 82^2, 559^1,
```

which is (5)--(6) at `s=4`.

Clique enumeration in this explicit template graph gives:

- 47 compatible triple templates, of which 46 are recurrent;
- 10 compatible four-set templates, of which 9 are recurrent;
- no five-clique.

At rank seven there are `2s(s-1)=24` copies of each exceptional
triple/four-set template.  Every generator advance from one of them is
unreadable, has a collision, or contains a pair absent from (6).
Hence no exceptional clique can return.  Relation (4) then proves that
the complete nontrivial diagonal-SCC decomposition is

```text
degree 1:  one A_s block,

degree 2:  c_s three-blocks, two D_s blocks, one C_s block,

degree 3:  c_s three-blocks, two D_s blocks,
           one block of dimension 2D_s,

degree 4:  one D_s block,

degree >4: none.                                       (7)
```

The support bound three makes rank seven universal: three labels realize
the object, and the fourth realizes every fresh-letter transition.

## 3. Laurent transport and radicals

For one diagonal SCC block `V`, a nondegenerate Laurent form `J` with

```text
J B_i = B_i^T J                                        (8)
```

gives reversal invariance of its character.  If `J` is singular, its
radical `K` is invariant, and (8) gives a nondegenerate form on `V/K`.
It is then enough that the character of `K` be reversal-invariant.
For a pair of SCCs, the same transport equations pair one block with the
reverse character of the other.

Every three-state block in degree two pairs with another by

```text
[  1   q  q^2 ]
[ q^2  1   q  ],
[  q  q^2  1  ]
```

whose determinant is `(q-1)^2(q^2+q+1)^2`.  The degree-three transport
is obtained by replacing `q` with `q^-1`; its determinant is `q^-6`
times the same polynomial.

For the large blocks, the canonical top forms have radicals

```text
dim K_A = (s^3+12s^2+9s-10)/2,
dim K_C = (s+1)(s^2+12s-6),
dim K_D = 2(s^2+s-1).                                  (9)
```

At rank seven, sparse row reduction gives 19 symmetry-orbit seeds for
`K_A`, 19 for `K_C`, and 3 for `K_D`.  Their maximum ordinary supports
are respectively four, three, and two labels.  Relabeling these seeds
gives row spaces with the dimensions (9).  Label-generic leading terms
prove independence, while the finite equality-pattern action gives the
following diagonal character multiplicities.

For `K_A`:

```text
zero set              multiplicity
{0}                   (s^2+s-2)/2
{0,1},{0,2},{1},{2}   (s^2+3s-2)/2 each
{0,a}                 1 for each ordinary a
{a}                   (s^2+7s-6)/2 for each ordinary a.       (10)
```

For `K_C`:

```text
zero set              multiplicity
{0}                   s^2
{0,1},{0,2}           s^2+3s-2 each
{1},{2}               s^2+2s-1 each
{0,a}                 3 for each ordinary a
{a}                   s^2+8s-7 for each ordinary a.           (11)
```

For `K_D`:

```text
zero set              multiplicity
{0,1},{0,2}           s-1 each
{0,a}                 2 for each ordinary a
{a}                   2(s-1) for each ordinary a.             (12)
```

Let `I` be the ideal generated by commutators of the block generators.
The same template action gives

```text
dim I K_A=s,       dim I K_C=2s,       I K_D=0.         (13)
```

Every nonzero space in (13) is a sum of the one-dimensional character
on which generator `0` acts by zero and all other generators act by one.
Thus `I^2K=0`.  The quotient `K/IK` is commutative by construction, so
both layers have one-dimensional composition factors and the radical
character is reversal-invariant.

The computation is exact over `Q(q)`.  Rank-nine lifting gives the full
radical dimensions

```text
346, 714, 82
```

and commutator-image dimensions `6,12,0`.  Rank nine realizes every
coefficient pattern in a seed equation: at most four seed labels and at
most two additional labels occur.  This proves the annihilation and
commutator identities uniformly.  The generic leading rows give (9);
ranks five through eight independently check (9)--(12).

The three degree-three/four `D`-shaped blocks have exactly the `D`
profile, the `D` profile, and its double.  Their radicals are already
triangular in the displayed character basis.

## 4. Nondegeneracy of the quotients

Subtracting (9) from the block dimensions gives

```text
rank(A/K_A) = (3s^2+69s+22)/2,
rank(C/K_C) = 2s^2+56s+13,
rank(D/K_D) = 10s+4.                                  (14)
```

It suffices to prove nondegeneracy after the specialization `q=1`.
The group `S_s x S_2` commutes with the form.  Young symmetrizers reduce
the calculation to multiplicity-space Gram matrices.  The stable
nonzero ranks are:

```text
block  tail/parity       multiplicity  Gram rank
A      ()/- , ()/+          26,40        20,29
       (1)/-, (1)/+         26,41        16,23
       (2)/-, (2)/+          4,10         0,2
       (1,1)/-, (1,1)/+      2,5          0,1

C      ()/- , ()/+          47,57        33,40
       (1)/-, (1)/+         51,66        27,35
       (2)/-, (2)/+          7,14         0,2
       (1,1)/-, (1,1)/+      7,14         0,2

D      ()/- , ()/+           9,9          7,7
       (1)/-, (1)/+          9,9          5,5.          (15)
```

The Specht dimensions weighted by (15) sum exactly to (14), so all
remaining Young tails lie in the radical.

The exact nonzero-entry support bounds for the forms are six ordinary
labels for `A`, four for `C`, and two for `D`.  After applying a Young
symmetrizer of tail size `d`, every Gram entry is therefore a polynomial
in `s` of degree at most `support-d`.  Exact samples at

```text
A: s=5,...,11,     C: s=5,...,9,     D: s=5,6,7
```

determine every entry.  Up to nonzero rational constants, the quotient
minors are

```text
block  tail/parity   determinant
A      ()/-           (s-1)^8 s^24
       ()/+           (s-2)^2 (s-1)^16 s^32
       (1)/-          (s-2)^4 (s-1)^4
       (1)/+          s (s-1)^6 (s-2)^10
       (2)/+          1
       (1,1)/+        1

C      ()/-           (s-1)^10 s^35
       ()/+           (s-1)^15 s^41
       (1)/-          (s-1)^10
       (1)/+          (s-2)^2 s^2 (s-1)^13
       (2)/+          1
       (1,1)/+        1

D      ()/-, ()/+     (s-1)^2 s^8
       (1)/-, (1)/+   (s-1)^2.                        (16)
```

All are nonzero for `s>=5`.  The exact constants and signs are in
`data/op-invariance/cyclic_adjacent_defect_uniform_certificate.json`.
Thus every quotient in (14) is self-dual.

### Correction caught during consolidation

The first scratch interpolation used an incorrect five-label support
bound for `A`.  In fact one form entry uses six ordinary labels.  At
`s=11`, one even-trivial diagonal entry differs from the degree-five fit
by `-360`.  The seventh exact sample gives the corrected determinant

```text
2^76 3^9 (s-2)^2 (s-1)^16 s^32,                       (17)
```

which is the `A`, `()/+` line of (16).  Formula (17), not the discarded
degree-five fit, is load-bearing.

## 5. Finite ranks and conclusion

For `n=5,6,7`, the exact `Q(q)` profiles of `(A,C,D)` are

```text
n=5: (118,86,32), (199,133,66), (34,24,10),
n=6: (204,128,76), (355,199,156), (56,34,22),
n=7: (314,173,141), (559,269,290), (82,44,38),
```

where each triple is `(dimension, top rank, radical dimension)`.
The longest off-diagonal radical paths are two for `A,C` and one for
`D`.  The higher blocks have profiles `D,D,2D,D`, and all three-state
blocks have the transports of Section 3.  Together with the paw
certificate at `n=4`, this closes every finite base case.

Every diagonal SCC in (7) now has reversal-invariant character: a
nondegenerate self-transport, an opposite block transport, or a
self-dual quotient plus the two-step radical filtration.  Singleton
diagonal blocks are one-dimensional characters.  Additivity of trace
over the SCC filtration proves (1).

The machine-readable summary is
`data/op-invariance/cyclic_adjacent_defect_uniform_certificate.json`; the
reproduction guide is
`results/op-invariance/cyclic_adjacent_defect_uniform_certificate.md`.

## Canonical implications

- Claim 20 extends from complete and one-edge-defect graphs to every
  adjacent two-edge defect `K_n-{e,f}` with `e cap f` nonempty.
- The first unresolved two-edge complement is therefore the disjoint
  defect `K_n-{{0,1},{2,3}}`.
- The consolidation correction replaces the false five-label `A` support
  bound by the proved six-label bound and determinant (17).
